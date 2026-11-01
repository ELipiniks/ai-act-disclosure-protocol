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


def recon_suite(W, raters):
    sheets = [os.path.join(W, f"coding_{r}_sample_synthetic.csv") for r in raters]
    R = os.path.join(W, "recon")
    codes = {}
    for s in sheets:
        for r in read(s):
            codes.setdefault((r["tool_id"], r["item_id"]), {})[r["rater_id"]] = r["score"].strip()
    open_cells = {k for k, v in codes.items() if len(set(v.values())) > 1}

    run("reconcile.py", "lists", "--out", R, "--sheets", *sheets)
    for rt in raters:
        L = read(os.path.join(R, "lists", f"list_rater_{rt}.csv"))
        check({(x["tool_id"], x["item_id"]) for x in L} == open_cells, f"[{len(raters)} raters] list of {rt} holds exactly the {len(open_cells)} non-unanimous cells")
        check(all(x["your_score"] == codes[(x["tool_id"], x["item_id"])][rt] for x in L), f"[{len(raters)} raters] list of {rt} shows the rater's own code")
        others = sorted(codes[next(iter(open_cells))][o] for o in raters if o != rt)
        hdr = list(L[0])
        check(not any(o in hdr for o in raters) and all(x["rater_id"] == rt for x in L), f"[{len(raters)} raters] list of {rt} names no other rater")

    # answers: each rater moves a few cells to another rater's code
    rng = random.Random(3)
    ret = os.path.join(R, "returned")
    os.makedirs(ret, exist_ok=True)
    cur = {k: dict(v) for k, v in codes.items()}
    n_changes = 0
    for rt in raters:
        L = read(os.path.join(R, "lists", f"list_rater_{rt}.csv"))
        for x in rng.sample(L, min(6, len(L))):
            k = (x["tool_id"], x["item_id"])
            alt = [c for o, c in codes[k].items() if o != rt and c != codes[k][rt]]
            if alt:
                x.update(new_score=alt[0], reason=rng.choice(["missed passage", "misread anchor", "unclear rule"]), rule="R7")
                cur[k][rt] = alt[0]
                n_changes += 1
        write(os.path.join(ret, f"list_rater_{rt}.csv"), L)
    answers = [os.path.join(ret, f"list_rater_{rt}.csv") for rt in raters]

    # invalid answers must stop the script
    bad = read(answers[0])
    bad[0].update(new_score="2" if bad[0]["your_score"] != "2" else "1", reason="")
    badp = os.path.join(W, "bad_answer.csv")
    write(badp, bad)
    check(run("reconcile.py", "resolve", "--out", R, "--sheets", *sheets, "--answers", badp, ok=False).returncode != 0, f"[{len(raters)} raters] a change without a reason is refused")

    run("reconcile.py", "resolve", "--out", R, "--sheets", *sheets, "--answers", *answers)
    exp = {}
    for k, v in cur.items():
        vals = list(v.values())
        top = Counter(vals).most_common(1)[0][1]
        exp[k] = ("unanimous at coding" if k not in open_cells else "unanimous after round" if len(set(vals)) == 1
                  else "majority" if len(raters) > 2 and top > len(vals) / 2 else "adjudicator")
    A = read(os.path.join(R, "adjudicator_list.csv"))
    check({(x["tool_id"], x["item_id"]) for x in A} == {k for k, s in exp.items() if s == "adjudicator"}, f"[{len(raters)} raters] adjudicator list holds exactly the cells without unanimity or majority ({len(A)})")
    opt_ok = all({x[c] for c in x if c.endswith("_code") and x[c]} == set(cur[(x["tool_id"], x["item_id"])].values()) for x in A)
    check(opt_ok, f"[{len(raters)} raters] adjudicator sees exactly the proposed codes")
    check(not any(c.startswith("rater") for c in (A[0] if A else {})), f"[{len(raters)} raters] adjudicator list has no rater column")

    # decisions: all but the first, one invalid decision tested separately
    for x in A:
        x["decision"] = next(x[c] for c in x if c.endswith("_code") and x[c])
    if A:
        A[0]["decision"] = ""
    dp = os.path.join(R, "adjudicator_decisions.csv")
    if A:
        write(dp, A)
        badd = [dict(y) for y in A]
        badd[-1]["decision"] = "CONTRADICTION" if "CONTRADICTION" not in cur[(badd[-1]["tool_id"], badd[-1]["item_id"])].values() else "UNCLEAR"
        write(os.path.join(W, "bad_dec.csv"), badd)
        check(run("reconcile.py", "final", "--out", R, "--sheets", *sheets, "--answers", *answers, "--decisions", os.path.join(W, "bad_dec.csv"), ok=False).returncode != 0,
              f"[{len(raters)} raters] a decision outside the proposed codes is refused")
    run("reconcile.py", "final", "--out", R, "--sheets", *sheets, "--answers", *answers, *(["--decisions", dp] if A else []))
    F = read(os.path.join(R, "final_codes.csv"))
    st = Counter(x["status"] for x in F)
    want = Counter(exp.values())
    if A:
        want["adjudicator"] -= 1
        want["unresolved"] += 1
    check(+st == +want, f"[{len(raters)} raters] final statuses {dict(st)}")
    un = [x for x in F if x["status"] == "unresolved"]
    if un:
        k = (un[0]["tool_id"], un[0]["item_id"])
        ords = sorted(int(c) for c in cur[k].values() if c in "012")
        check(un[0]["final_score"] == "" and (not ords or (un[0]["lowest_proposed"], un[0]["highest_proposed"]) == (str(ords[0]), str(ords[-1]))),
              f"[{len(raters)} raters] unresolved cell reports its lowest and highest code")
    log = read(os.path.join(R, "change_log.csv"))
    check(sum(1 for x in log if x["step"] == "3") == n_changes, f"[{len(raters)} raters] change log has the {n_changes} round changes")
    fin = {(x["tool_id"], x["item_id"]): x["final_score"] for x in F}
    maj_ok = all(fin[k] == Counter(cur[k].values()).most_common(1)[0][0] for k, s in exp.items() if s == "majority")
    check(maj_ok, f"[{len(raters)} raters] majority cells carry the majority code")
    return sheets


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
