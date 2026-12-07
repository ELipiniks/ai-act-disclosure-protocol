#!/usr/bin/env python3
"""End-to-end test of agreement.py, reconcile.py and quote_check.py on synthetic sheets.

Usage: python3 test_pipeline.py [--pack PACKAGE]
Without --pack the quote check is skipped (the vendor PDFs are not in this repository).
"""
import argparse
import csv
import json
import os
import random
import subprocess
import sys
import tempfile
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
AN = os.path.dirname(HERE)
MANIFEST = os.path.join(AN, "..", "evidence_pack", "manifest.csv")
PY = sys.executable
FAILS = []


def run(*args, ok=True):
    p = subprocess.run([PY, *args], capture_output=True, text=True, cwd=AN)
    if ok and p.returncode != 0:
        sys.exit(f"FAILED: {' '.join(args)}\n{p.stdout}\n{p.stderr}")
    return p


def check(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        FAILS.append(msg)


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write(path, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


G_COLS = ["score", "score_without_U", "score_D0_only"]


def recon_suite(W, raters):
    sheets = [os.path.join(W, f"coding_{r}_sample_synthetic.csv") for r in raters]
    R = os.path.join(W, "recon")
    tag = f"[{len(raters)} raters]"
    codes = {}
    for s in sheets:
        for r in read(s):
            for c in (G_COLS if r["item_id"].startswith("G") else ["score"]):
                codes.setdefault((r["tool_id"], r["item_id"], c), {})[r["rater_id"]] = r[c].strip()
    open_cells = {k for k, v in codes.items() if len(set(v.values())) > 1}
    per_col = Counter(k[2] for k in open_cells)
    check(per_col["score_D0_only"] > 0 and per_col["score_without_U"] > 0, f"{tag} synthetic sheets disagree also in the sensitivity columns {dict(per_col)}")

    run("reconcile.py", "lists", "--out", R, "--sheets", *sheets)
    for rt in raters:
        L = read(os.path.join(R, "lists", f"list_rater_{rt}.csv"))
        key = lambda x: (x["tool_id"], x["item_id"], x["column"])
        check({key(x) for x in L} == open_cells, f"{tag} list of {rt} holds exactly the {len(open_cells)} non-unanimous cells of all three columns")
        check(all(x["your_code"] == codes[key(x)][rt] for x in L), f"{tag} list of {rt} shows the rater's own code")
        check(not any(o in list(L[0]) for o in raters) and all(x["rater_id"] == rt for x in L), f"{tag} list of {rt} names no other rater")

    # answers: each rater moves a few cells to another rater's code
    rng = random.Random(3)
    ret = os.path.join(R, "returned")
    os.makedirs(ret, exist_ok=True)
    cur = {k: dict(v) for k, v in codes.items()}
    n_changes = 0
    for rt in raters:
        L = read(os.path.join(R, "lists", f"list_rater_{rt}.csv"))
        for x in rng.sample(L, min(8, len(L))):
            k = (x["tool_id"], x["item_id"], x["column"])
            alt = [c for o, c in codes[k].items() if o != rt and c != codes[k][rt]]
            if alt:
                x.update(new_code=alt[0], reason=rng.choice(["missed passage", "misread anchor", "unclear rule"]), rule="R7")
                cur[k][rt] = alt[0]
                n_changes += 1
        write(os.path.join(ret, f"list_rater_{rt}.csv"), L)
    answers = [os.path.join(ret, f"list_rater_{rt}.csv") for rt in raters]

    bad = read(answers[0])
    bad[0].update(new_code="2" if bad[0]["your_code"] != "2" else "1", reason="")
    badp = os.path.join(W, "bad_answer.csv")
    write(badp, bad)
    check(run("reconcile.py", "resolve", "--out", R, "--sheets", *sheets, "--answers", badp, ok=False).returncode != 0, f"{tag} a change without a reason is refused")

    run("reconcile.py", "resolve", "--out", R, "--sheets", *sheets, "--answers", *answers)
    exp = {}
    for k, v in cur.items():
        vals = list(v.values())
        top = Counter(vals).most_common(1)[0][1]
        exp[k] = ("unanimous at coding" if k not in open_cells else "unanimous after round" if len(set(vals)) == 1
                  else "majority" if len(raters) > 2 and top > len(vals) / 2 else "adjudicator")
    A = read(os.path.join(R, "adjudicator_list.csv"))
    akey = lambda x: (x["tool_id"], x["item_id"], x["column"])
    check({akey(x) for x in A} == {k for k, s in exp.items() if s == "adjudicator"}, f"{tag} adjudicator list holds exactly the cells without unanimity or majority ({len(A)})")
    check(all({x[c] for c in x if c.endswith("_code") and x[c]} == set(cur[akey(x)].values()) for x in A), f"{tag} adjudicator sees exactly the proposed codes")
    check(not any(c.startswith("rater") for c in (A[0] if A else {})), f"{tag} adjudicator list has no rater column")

    for x in A:
        x["decision"] = next(x[c] for c in x if c.endswith("_code") and x[c])
    if A:
        A[0]["decision"] = ""
    dp = os.path.join(R, "adjudicator_decisions.csv")
    if A:
        write(dp, A)
        badd = [dict(y) for y in A]
        badd[-1]["decision"] = "CONTRADICTION" if "CONTRADICTION" not in cur[akey(badd[-1])].values() else "UNCLEAR"
        write(os.path.join(W, "bad_dec.csv"), badd)
        check(run("reconcile.py", "final", "--out", R, "--sheets", *sheets, "--answers", *answers, "--decisions", os.path.join(W, "bad_dec.csv"), ok=False).returncode != 0,
              f"{tag} a decision outside the proposed codes is refused")
    run("reconcile.py", "final", "--out", R, "--sheets", *sheets, "--answers", *answers, *(["--decisions", dp] if A else []))
    F = read(os.path.join(R, "final_codes.csv"))
    st = Counter(x["status"] for x in F)
    want = Counter(exp.values())
    if A:
        want["adjudicator"] -= 1
        want["unresolved"] += 1
    check(+st == +want, f"{tag} final statuses {dict(st)}")
    un = [x for x in F if x["status"] == "unresolved"]
    if un:
        ords = sorted(int(c) for c in cur[akey(un[0])].values() if c in "012")
        check(un[0]["final_code"] == "" and (not ords or (un[0]["lowest_proposed"], un[0]["highest_proposed"]) == (str(ords[0]), str(ords[-1]))),
              f"{tag} unresolved cell reports its lowest and highest code")
    log = read(os.path.join(R, "change_log.csv"))
    check(sum(1 for x in log if x["step"] == "3") == n_changes, f"{tag} change log has the {n_changes} round changes")
    fin = {akey(x): x["final_code"] for x in F}
    check(all(fin[k] == Counter(cur[k].values()).most_common(1)[0][0] for k, s in exp.items() if s == "majority"), f"{tag} majority cells carry the majority code")
    Wd = read(os.path.join(R, "final_scores_wide.csv"))
    check(len(Wd) == len({k[:2] for k in codes}) and all(Wd_r[c] == fin.get((Wd_r["tool_id"], Wd_r["item_id"], c), "") for Wd_r in Wd for c in G_COLS),
          f"{tag} wide table has one row per tool and item with the three final columns")
    return sheets


def no_round_suite(W, sheets):
    """Deviation of 7.12.2026: no rater round, resolve and final run without --answers."""
    R = os.path.join(W, "recon_no_round")
    run("reconcile.py", "resolve", "--out", R, "--sheets", *sheets)
    run("reconcile.py", "final", "--out", R, "--sheets", *sheets)
    rows = {}
    for s in sheets:
        for r in read(s):
            rows.setdefault((r["tool_id"], r["item_id"]), {})[r["rater_id"]] = r
    summ = open(os.path.join(R, "reconciliation_summary.txt"), encoding="utf-8").read()
    for c in G_COLS:
        n = 0
        for (t, it), by in rows.items():
            if not it.startswith("G"):
                continue
            v = [by[rt][c].strip().upper() for rt in by]
            top, cnt = Counter(v).most_common(1)[0]
            if len(set(v)) > 1 and cnt > len(v) / 2 and top == "0" and any(
                    by[rt][c].strip() in ("1", "2") and any((by[rt].get(f"{f}_{i}") or "").strip() for f in ("quote", "location") for i in (1, 2, 3))
                    for rt in by):
                n += 1
        block = summ.split(f"\n{c}: ")[1].split("\n\n")[0]
        check(f"majority 0 over a rater who gave 1 or 2 with a quote: {n}\n" in block + "\n", f"[no round] {c}: {n} cells where a majority 0 outvoted a quoted 1 or 2")
    log = read(os.path.join(R, "change_log.csv"))
    check(not any(x["step"] == "3" for x in log), "[no round] no step 3 changes without returned lists")


def location_unit_tests():
    sys.path.insert(0, AN)
    import quote_check as q
    for loc, want in [("T2-01, p. 5", ("T2-01", 5)), ("T2-01, p. p.5", ("T2-01", 5)), ("T2-01, p. p. 12", ("T2-01", 12)),
                      ("T5-03 Detections, p. 7", ("T5-03", 7)), ("T5-03", ("T5-03", None))]:
        check(q.parse_location(loc) == want, f"location {loc!r} gives document and page {want}")


def quote_unit_tests(pack):
    sys.path.insert(0, AN)
    import quote_check as q
    pages = q.pdf_pages(os.path.join(pack, "T2_Malcolm", "t2-01_anomaly-detection.pdf"))
    raw = subprocess.run(["pdftotext", "-enc", "UTF-8", os.path.join(pack, "T2_Malcolm", "t2-01_anomaly-detection.pdf"), "-"], capture_output=True).stdout.decode()
    lines = [x.strip() for x in raw.split("\f")[0].splitlines() if len(x.strip()) > 30]
    two = lines[1] + "\n" + lines[2]
    check(bool(q.found_in(q.parts(two), pages)), "quote copied across a line break is found")
    curly = lines[1].replace("'", "’").replace('"', "“")
    check(bool(q.found_in(q.parts(curly), pages)), "curly quotes and apostrophes are ignored")
    ell = lines[1][:25] + " … " + lines[2][-20:]
    check(bool(q.found_in(q.parts(ell), pages)), "quote with an ellipsis is found when its parts are in order")
    rev = lines[2][-20:] + " … " + lines[1][:25]
    check(not q.found_in(q.parts(rev), pages), "parts in the wrong order are not found")
    check(not q.found_in(q.parts(lines[1] + " extra words"), pages), "an added word makes the quote not found")
    check(q.drawn_tools() == ["T2", "T5"], "the draw with seed 20261030 gives T2 and T5")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pack")
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as W:
        extra = ["--pack", a.pack, "--manifest", MANIFEST] if a.pack else []
        subprocess.run([PY, os.path.join(HERE, "make_synthetic.py"), "--out", W, *extra], check=True, capture_output=True)
        sheets = recon_suite(W, ["A", "B", "C"])
        no_round_suite(W, sheets)
        location_unit_tests()

        p = run("agreement.py", "--author", "A", "--out", os.path.join(W, "agr"), "--boot", "200", *sheets)
        check("units=210" in p.stdout, "agreement.py reads the form sheets with a byte order mark (210 units)")
        S = read(os.path.join(W, "agr", "agreement_summary.csv"))
        check(any(x["subset"] == "without author | pooled" for x in S), "agreement.py reports the subset without the author")
        dup = read(sheets[0]) + read(sheets[0])[:1]
        write(os.path.join(W, "dup.csv"), dup)
        check(run("agreement.py", "--author", "A", "--out", os.path.join(W, "agr2"), "--boot", "10", os.path.join(W, "dup.csv"), *sheets[1:], ok=False).returncode != 0,
              "agreement.py refuses a sheet with a duplicated cell")

        if a.pack:
            exp = json.load(open(os.path.join(W, "expected.json")))["quotes"]
            run("quote_check.py", "--pack", a.pack, "--manifest", MANIFEST, "--out", os.path.join(W, "qc"), "--sheets", *sheets)
            Q = read(os.path.join(W, "qc", "quote_check.csv"))
            for rt, e in exp.items():
                c = Counter(x["result"] for x in Q if x["rater_id"] == rt)
                check(sum(c.values()) == e["checked"] and c["not found"] == e["fake"] and c["found in document"] == e["page"] and c["found in other doc"] == e["doc"],
                      f"quote check rater {rt}: {dict(c)} matches the planted errors")
            summ = open(os.path.join(W, "qc", "quote_check_summary.txt"), encoding="utf-8").read()
            check(summ.count("more than 5% not found") == sum(1 for e in exp.values() if e["fake"] / e["checked"] > 0.05), "raters above 5% are flagged")
            quote_unit_tests(a.pack)
        else:
            print("skip quote check (no --pack)")

    with tempfile.TemporaryDirectory() as W:
        subprocess.run([PY, os.path.join(HERE, "make_synthetic.py"), "--out", W, "--raters", "A", "B"], check=True, capture_output=True)
        recon_suite(W, ["A", "B"])

    print("\nALL TESTS PASSED" if not FAILS else f"\n{len(FAILS)} FAILED")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
