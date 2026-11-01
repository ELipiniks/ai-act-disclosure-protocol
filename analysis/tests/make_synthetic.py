#!/usr/bin/env python3
"""Synthetic coding sheets in the exact format of the form export, for testing.

Three raters (A, B, C), six tools, 35 G items plus C1 and C2. Codes start from a
seeded "truth" and each rater deviates in a fixed share of cells. When --pack is
given, quotes of T2 and T5 are real sentences from the PDFs, with planted errors:
per rater a known number of invented quotes, wrong pages and wrong documents.
The planted numbers are written to expected.json.

Usage: python3 make_synthetic.py --out DIR [--pack PACKAGE --manifest MANIFEST] [--raters A B C]
"""
import argparse
import csv
import json
import os
import random
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
COLS = ['rater_id', 'tool_id', 'item_id', 'item_label', 'score', 'flag_G', 'gated_doc', 'tier', 'score_D0_only', 'score_without_U',
        'quote_1', 'location_1', 'quote_2', 'location_2', 'quote_3', 'location_3', 'justification', 'notes', 'start_time', 'end_time', 'ai_tools']
TOOLS = ["T1", "T2", "T3", "T4", "T5", "T6"]
QTOOLS = ["T2", "T5"]
PLANT = {"A": {"fake": 1, "page": 1, "doc": 0}, "B": {"fake": 4, "page": 0, "doc": 1}, "C": {"fake": 0, "page": 2, "doc": 0}}


def items():
    d = json.load(open(os.path.join(HERE, "..", "..", "form", "src", "data.json"), encoding="utf-8"))
    return [(i["id"], d["labels"][i["id"]]) for i in d["items"]] + [(c["id"], d["labels"][c["id"]]) for c in d["context"]]


def sentences(pack, manifest):
    """Per tool: list of (doc_no, file, page, sentence) taken from the PDF text."""
    out, count = {t: [] for t in QTOOLS}, {}
    for r in csv.DictReader(open(manifest, encoding="utf-8-sig")):
        if r["tool_id"] not in QTOOLS or r.get("present", "Y") != "Y":
            continue
        txt = subprocess.run(["pdftotext", "-enc", "UTF-8", os.path.join(pack, r["path"]), "-"], capture_output=True).stdout.decode("utf-8", "replace")
        for pg, page in enumerate(txt.split("\f"), start=1):
            for line in page.splitlines():
                line = line.strip()
                key = re.sub(r"\s+", " ", line).casefold()
                count[key] = count.get(key, 0) + 1
                if 50 <= len(line) <= 140 and re.search(r"[a-z]{4} [a-z]{3}", line):
                    out[r["tool_id"]].append((r["doc_no"], r["file_name"], pg, line))
    # keep only lines that occur once in the whole pack of the two tools, so planted errors are unambiguous
    return {t: [x for x in v if count[re.sub(r"\s+", " ", x[3]).casefold()] == 1] for t, v in out.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--pack")
    ap.add_argument("--manifest")
    ap.add_argument("--raters", nargs="+", default=["A", "B", "C"])
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    its = items()
    truth = {}
    for t in TOOLS:
        for it, _ in its:
            truth[(t, it)] = rng.choice(["0"] * 5 + ["1"] * 3 + ["2"] * 2 + ["NA"]) if it.startswith("G") else \
                rng.choice(["yes", "no"]) if it == "C1" else rng.choice(["detects", "recommends", "acts"])
    sents = sentences(a.pack, a.manifest) if a.pack else None
    os.makedirs(a.out, exist_ok=True)
    expected = {"quotes": {}, "sheets": []}
    for rt in a.raters:
        r2 = random.Random(f"{a.seed}-{rt}")
        rows, quotes = [], []
        for t in TOOLS:
            for k, (it, label) in enumerate(its):
                code = truth[(t, it)]
                if r2.random() < 0.18:
                    code = r2.choice(["0", "1", "2", "UNCLEAR"]) if it.startswith("G") else code
                row = dict.fromkeys(COLS, "")
                row.update(rater_id=rt, tool_id=t, item_id=it, item_label=label, score=code)
                if it.startswith("G"):
                    d0 = wu = code
                    if code in ("1", "2") and r2.random() < 0.3:  # the deciding quote is D1 or U
                        d0 = str(int(code) - 1)
                        wu = code if r2.random() < 0.6 else d0
                    row.update(score_D0_only=d0, score_without_U=wu)
                if code not in ("0",):
                    if sents and t in QTOOLS:
                        doc, f, pg, s = r2.choice(sents[t])
                        row.update(quote_1=s, location_1=f"{doc} {f}, p. {pg}", tier="D0")
                        quotes.append(row)
                    elif t not in QTOOLS:
                        row.update(quote_1=f"Synthetic quote {t} {it}", location_1=f"{t}-01 x.pdf, p. 1", tier="D0")
                if k == 0:
                    row.update(start_time="2026-11-05T08:00:00.000Z", end_time="2026-11-05T10:00:00.000Z", ai_tools="none")
                rows.append(row)
        if sents:
            p = PLANT.get(rt, {"fake": 0, "page": 0, "doc": 0})
            pick = r2.sample(quotes, p["fake"] + p["page"] + p["doc"])
            for row in pick[:p["fake"]]:
                row["quote_1"] = "This sentence was invented for the test and is not in any PDF of the pack"
            for row in pick[p["fake"]:p["fake"] + p["page"]]:
                head, pg = row["location_1"].rsplit(", p. ", 1)
                row["location_1"] = f"{head}, p. {int(pg) + 50}"
            for row in pick[p["fake"] + p["page"]:]:
                other = next(d for d, f, pg, s in sents[row["tool_id"]] if d != row["location_1"].split(" ")[0] and s not in row["quote_1"])
                row["location_1"] = f"{other} y.pdf, p. 1"
            expected["quotes"][rt] = {"checked": len(quotes), **p}
        path = os.path.join(a.out, f"coding_{rt}_sample_synthetic.csv")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write("﻿")
            w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\r\n")
            w.writeheader()
            w.writerows(rows)
        expected["sheets"].append(path)
    json.dump(expected, open(os.path.join(a.out, "expected.json"), "w"), indent=1)
    print("wrote", len(expected["sheets"]), "sheets to", a.out)


if __name__ == "__main__":
    main()
