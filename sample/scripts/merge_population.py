"""Merge screening results into one population table (protocol v2.1, 2026-10-25)."""
import csv, json, collections

import os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "..", "screening") + os.sep
OUT = os.path.join(HERE, "..", "population_2026-10-25.csv")
COLS = ["id", "frame", "tool", "component", "vendor", "oss", "licence", "main_url", "what_it_does", "ai_function",
        "ai_input", "ai_output_action", "human_role", "docs_access", "I1", "I2", "I3", "I4", "I5", "excl_code",
        "level", "level_quote", "level_url", "ai_quote", "ai_url", "interservice_quote", "interservice_url",
        "pop_measure", "pop_value", "pop_market", "pop_rank_in_market", "pop_url", "date_checked", "notes"]


def load(path):
    with open(BASE + path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


IN_FRAME = ("GPI:Network Detection", "GPI:Network Security Microse")

# ---------- commercial ----------
B = load("com/B_ndr_mseg_idps.csv")
E = {(r["tool"], r["frame"][:28]): r for r in load("com/E_followup.csv")}
C = load("com/C_cnapp_cwpp_api.csv")
D = load("com/D_fw_siem_xdr_prior.csv")

com = []
for r in B:
    key = (r["tool"], r["frame"][:28])
    row = dict(E.get(key, r))
    row["source_round"] = "E (follow-up)" if key in E else "B"
    com.append(row)
for r in C:
    row = dict(r); row["source_round"] = "C"; com.append(row)
for r in D:
    row = dict(r); row["source_round"] = "D"; com.append(row)

OVR_COM = {
    "FortiGate Next-Generation Firewall": dict(
        pop_value="229", pop_market="Network Security Microsegmentation", pop_rank_in_market="4",
        _note="v2.1: ranking market restricted to in-frame markets. Same Gartner entry has 2837 ratings, #1 in Hybrid Mesh Firewall (outside frame)."),
    "Cisco ACI": dict(I2="N", I3="NA", level="K0", ai_url="https://news-blogs.cisco.com/datacenter/whats-new-with-aci-micro-segmentation",
                      _note="Checked by Claude 25.10: Cisco ACI microsegmentation post (2017-09-01) attributes no function to ML/AI. Provisional K0 (old source)."),
    "Opinnate Network Security Policy Manager": dict(I2="N", I3="NA", level="K0", ai_url="https://www.checkpoint.com/kr/wp-content/uploads/opinnate-nspm-product-details.pdf",
                      _note="Checked by Claude 25.10: Opinnate NSPM product details (partner-hosted PDF, undated) contain no AI/ML wording; automation is rule-based."),
    "FireMon Policy Manager": dict(I2="N", I3="NA", level="K0", ai_url="https://www.businesswire.com/news/home/20260602413827/en/",
                      _note="Checked by Claude 25.10: FireMon release 2026-06-02 attributes AI to FireMon Insights 2.0, not to Policy Manager."),
    "Firewall Analyzer": dict(I2="N", I3="NA", level="K0", ai_url="https://www.algosec.com/products/algosec-horizon",
                      _note="Checked by Claude 25.10: AlgoSec Horizon page describes Firewall Analyzer without AI; AI is attributed to AppViz and the platform."),
}

for row in com:
    for name, ovr in OVR_COM.items():
        if row["tool"].startswith(name) and row["frame"].startswith(IN_FRAME):
            note = ovr.get("_note", "")
            for k, v in ovr.items():
                if k != "_note":
                    row[k] = v
            row["notes"] = (note + " | " + row.get("notes", "")).strip(" |")


def com_status(r):
    fr = r["frame"]
    if r["source_round"] == "D":
        if r["frame"].startswith("outside-frame"):
            return "OUTSIDE-FRAME (market definition fails)"
        t = r["tool"]
        if "Security Onion" in t:
            return "SEE OSS STRATUM"
        if "Elastic" in t:
            return "OUTSIDE-FRAME (SIEM market)"
        return "DUPLICATE (screened in in-frame row)"
    if fr.startswith("GPI:Intrusion"):
        return "OUTSIDE-FRAME (IDPS market retired)"
    if not fr.startswith(IN_FRAME):
        return "OUTSIDE-FRAME (market definition fails)"
    I = [r["I1"], r["I2"], r["I3"], r["I4"]]
    lvl = r["level"]
    if r["I2"] == "N" or lvl == "K0":
        return "EXCLUDED: K0 (no AI)"
    if r.get("excl_code"):
        return "EXCLUDED: " + r["excl_code"]
    if lvl == "K3" and r["I1"] == "Y" and r["I2"] == "Y" and r["I4"] == "Y":
        return "K3 (counted, not coded)"
    if all(x == "Y" for x in I) and lvl in ("K1a", "K1b", "K2"):
        return "INCLUDED"
    if "N" in I:
        return "EXCLUDED: I%d N" % (I.index("N") + 1)
    return "UNCLEAR"


for r in com:
    r["status"] = com_status(r)
    r["stratum"] = "commercial"

# ---------- open source ----------
oss = load("oss/stage2_batch1_result.csv") + load("oss/stage2_batch2_result.csv")
OVR_OSS = {
    "NIPS": dict(I3="UNCLEAR", _note="v2.1 consistency: server-side packet IPS, no internal/LAN/east-west wording found (Claude grep of repo docs 25.10)."),
    "zeek_anomaly_detector": dict(I3="UNCLEAR", _note="v2.1 consistency: conn.log analysis, no internal/LAN/east-west wording."),
    "TracePcap": dict(I3="UNCLEAR", _note="v2.1 consistency: offline analysis of uploaded captures, no internal/LAN/east-west wording."),
    "Poseidon": dict(I3="UNCLEAR", _note="v2.1 consistency: 'nodes on a given (computer) network' is not internal/LAN/east-west wording; 'your network' appears only in a linked blog title."),
    "Security Onion": dict(I3="Y",
        interservice_quote="You'll probably also want to monitor east/west traffic to detect lateral movement. || query_events: This read-only tool allows the assistant to query security events from your local Security Onion instance",
        interservice_url="https://github.com/Security-Onion-Solutions/securityonion-docs/blob/499531f0ee4ccdceb615b611b791b844e5d0c1cb/introduction.rst ; https://github.com/Security-Onion-Solutions/securityonion-docs/blob/499531f0ee4ccdceb615b611b791b844e5d0c1cb/assistant.rst",
        _note="I3-type: chain (official docs repo, branch 2.4, commit 499531f, 2026-03-02; checked by Claude 25.10). AI Assistant is a Pro-licence feature; default SOAI adapter runs in the vendor cloud."),
    "Malcolm": dict(I3="Y",
        interservice_quote="A fresh installation of Malcolm configures several detectors for anomalous network traffic || The purpose of the Connections Tree visualization is to help identify potential avenues for lateral movement within a network",
        interservice_url="https://github.com/cisagov/Malcolm/blob/aa29d73ad5124ab0c6c23257885533faed923601/docs/anomaly-detection.md#L5 ; https://github.com/cisagov/Malcolm/blob/aa29d73ad5124ab0c6c23257885533faed923601/docs/analytics.md#L41",
        _note="I3-type: chain (checked by Claude 25.10)."),
    "Slips": dict(I3="Y",
        interservice_quote="Slips can work with network traffic in real-time, PCAP files, and network flows || It protects clients from threats both inside the local network and online.",
        interservice_url="https://github.com/stratosphereips/StratosphereLinuxIPS/blob/b5061a961b8348353070e168e8ea3c9101961f4b/README.md#L54 ; https://github.com/stratosphereips/StratosphereLinuxIPS/blob/b5061a961b8348353070e168e8ea3c9101961f4b/docs/immune/blocking_in_slips.md#L15",
        _note="I3-type: chain (checked by Claude 25.10)."),
}
for r in oss:
    for name, ovr in OVR_OSS.items():
        if r["tool"].startswith(name):
            note = ovr.get("_note", "")
            for k, v in ovr.items():
                if k != "_note":
                    r[k] = v
            r["notes"] = (note + " | " + r.get("notes", "")).strip(" |")


def oss_status(r):
    I = [r["I1"], r["I2"], r["I3"], r["I4"], r["I5"]]
    lvl = r["level"]
    if r.get("excl_code") and r["excl_code"] not in ("",):
        return "EXCLUDED: " + r["excl_code"]
    if all(x == "Y" for x in I) and lvl in ("K1a", "K1b", "K2"):
        return "INCLUDED"
    if lvl == "K3" and all(x == "Y" for x in [r["I1"], r["I2"], r["I4"], r["I5"]]):
        return "K3 (counted, not coded)"
    if "N" in I:
        return "EXCLUDED: I%d N" % (I.index("N") + 1)
    return "UNCLEAR"


for r in oss:
    r["status"] = oss_status(r)
    r["stratum"] = "open source"
    r["source_round"] = "OSS stage 2"

s1 = load("oss/stage1_excluded.csv")
for i, r in enumerate(s1, 1):
    oss.append({"id": "OSS-S1-%03d" % i, "frame": "GH-API-2026-10-25", "tool": r["full_name"], "oss": "yes",
                "licence": r["license"], "main_url": "https://github.com/" + r["full_name"], "what_it_does": r["description"],
                "I2": "N", "pop_measure": "GitHub stars", "pop_value": r["stars"], "pop_url": "https://github.com/" + r["full_name"],
                "date_checked": "2026-10-25", "notes": "Stage 1: " + r["stage1_reason"],
                "status": "EXCLUDED: stage 1 (no AI/ML term)", "stratum": "open source", "source_round": "OSS stage 1"})

allrows = com + oss
out_cols = ["stratum", "status", "source_round"] + COLS
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=out_cols, extrasaction="ignore", quoting=csv.QUOTE_ALL)
    w.writeheader()
    for r in allrows:
        w.writerow({k: r.get(k, "") for k in out_cols})


def num(x):
    try:
        return int(str(x).split()[0])
    except Exception:
        return 10**9


summary = collections.Counter((r["stratum"], r["status"].split(" (")[0] if r["status"].startswith("OUTSIDE") else r["status"]) for r in allrows)
print("COUNTS")
for k, v in sorted(summary.items()):
    print(k, v)

print("\nINCLUDED by level")
for strat in ("open source", "commercial"):
    for lvl in ("K1a", "K1b", "K2"):
        inc = [r for r in allrows if r["stratum"] == strat and r["status"] == "INCLUDED" and r["level"] == lvl]
        if strat == "open source":
            inc.sort(key=lambda r: -num(r["pop_value"]))
            print(strat, lvl, [(r["tool"][:30], r["pop_value"]) for r in inc])
        else:
            inc.sort(key=lambda r: (num(r["pop_rank_in_market"]), -num(r["pop_value"])))
            print(strat, lvl, [(r["tool"][:30], r["pop_market"][:12], r["pop_rank_in_market"], r["pop_value"]) for r in inc])
print("\nK3")
print([(r["stratum"], r["tool"][:30]) for r in allrows if r["status"].startswith("K3")])
print("\nUNCLEAR")
print([(r["stratum"], r["tool"][:30]) for r in allrows if r["status"] == "UNCLEAR"])
