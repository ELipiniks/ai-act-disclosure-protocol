#!/usr/bin/env python3
"""Quote check (codebook v1.2, section 10, "Quote check").

After all sheets have arrived and before agreement is computed, every quote of
two tools drawn at random (seed 20261030) is compared with the evidence pack.
The number of quotes not found in the pack is reported per rater. A rater is
flagged when more than 5% of the checked quotes are not found, or when the
rater declared AI use in the column ai_tools. No code is changed by this check.

Draw: random.Random(20261030).sample(["T1", ..., "T6"], 2).

Matching. The text of every PDF is extracted with pdftotext (poppler), page by
page. Quote and page text are compared after a normalisation that removes only
layout and typography: Unicode NFKC, curly quotes and dashes to plain ones,
soft hyphens and zero-width characters removed, a hyphen at a line end tried
both kept and removed, all whitespace collapsed, case ignored. Words are never
changed. A quote with an ellipsis (... or …) is split there, and its parts must
occur in this order in one document.

Result per quote:
  found at location   found on the page given in the location
  found in document   found in the document given, on another page
  found in other doc  found in another document of the same tool
  not found           not found in the tool's documents. Check these by hand
                      before reporting: the PDF text layer can differ from what
                      is shown on screen.

Usage:
  python3 quote_check.py --pack <coding package folder> --manifest ../evidence_pack/manifest.csv \\
      --out qcheck --sheets sheets/coding_*.csv
"""
import argparse
import csv
import os
import random
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict

SEED = 20261030
TOOLS = ["T1", "T2", "T3", "T4", "T5", "T6"]
LIMIT = 0.05
TRANS = str.maketrans({"‘": "'", "’": "'", "‚": "'", "′": "'", "“": '"', "”": '"', "„": '"', "″": '"',
                       "–": "-", "—": "-", "‐": "-", "‑": "-", "−": "-", " ": " "})
DROP = re.compile("[­​‌‍﻿]")


def drawn_tools():
    return sorted(random.Random(SEED).sample(TOOLS, 2))


def norm(s):
    s = unicodedata.normalize("NFKC", s).translate(TRANS)
    s = DROP.sub("", s)
    return re.sub(r"\s+", " ", s).strip().casefold()


def page_variants(text):
    """Two normalised forms of a page: line-end hyphen removed and kept."""
    return norm(re.sub(r"-\s*\n\s*", "", text)), norm(re.sub(r"-\s*\n\s*", "-", text))


def pdf_pages(path):
    out = subprocess.run(["pdftotext", "-enc", "UTF-8", path, "-"], capture_output=True, check=True).stdout
    return [page_variants(p) for p in out.decode("utf-8", "replace").split("\f")]


def parts(quote):
    return [norm(p) for p in re.split(r"\.\.\.|…|\[\.\.\.\]|\[…\]", quote) if norm(p)]


def found_in(ps, pages):
    """Pages (1-based) on which the parts occur in order, or the whole document when they span pages."""
    hits = []
    for i, variants in enumerate(pages, start=1):
        if any(in_order(ps, v) for v in variants):
            hits.append(i)
    if hits:
        return hits
    for k in (0, 1):
        if in_order(ps, " ".join(v[k] for v in pages)):
            return [0]
    return []


def in_order(ps, text):
    pos = 0
    for p in ps:
        j = text.find(p, pos)
        if j < 0:
            return False
        pos = j + len(p)
    return True


def parse_location(loc):
    m = re.match(r"\s*(T\d-\d\d)\b", loc or "")
    doc = m.group(1) if m else ""
    # the form writes "p. " before the page field, so a rater who typed "p.1" gives "p. p.1"
    m = re.search(r",\s*(?:p\.\s*)+(\d+)", loc or "")
    return doc, int(m.group(1)) if m else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pack", required=True, help="coding package folder with the tool folders")
    ap.add_argument("--manifest", required=True, help="evidence_pack/manifest.csv")
    ap.add_argument("--sheets", nargs="+", required=True)
    ap.add_argument("--out", default="qcheck")
    ap.add_argument("--tools", nargs="*", help="override the draw (only for tests)")
    a = ap.parse_args()

    tools = a.tools or drawn_tools()
    docs = {}
    with open(a.manifest, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            if r["tool_id"] in tools and r.get("present", "Y") == "Y":
                p = os.path.join(a.pack, r["path"])
                if not os.path.exists(p):
                    sys.exit(f"missing PDF: {p}")
                docs[r["doc_no"]] = (r["tool_id"], pdf_pages(p))

    rows, ai = [], {}
    for path in a.sheets:
        with open(path, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                rt = r["rater_id"].strip()
                v = (r.get("ai_tools") or "").strip()
                if v and v.lower() != "none":
                    ai.setdefault(rt, []).append(f"{r['tool_id']}: {v}")
                if r["tool_id"] not in tools:
                    continue
                for n in (1, 2, 3):
                    q = (r.get(f"quote_{n}") or "").strip()
                    if not q:
                        continue
                    loc = (r.get(f"location_{n}") or "").strip()
                    doc, page = parse_location(loc)
                    ps = parts(q)
                    status, where = "not found", ""
                    if doc in docs:
                        hits = found_in(ps, docs[doc][1])
                        if hits and page in hits:
                            status, where = "found at location", f"{doc} p. {page}"
                        elif hits:
                            status, where = "found in document", f"{doc} " + ("across pages" if hits == [0] else "p. " + ", ".join(map(str, hits)))
                    if status == "not found":
                        for d, (t, pages) in sorted(docs.items()):
                            if t == r["tool_id"] and d != doc:
                                hits = found_in(ps, pages)
                                if hits:
                                    status, where = "found in other doc", f"{d} " + ("across pages" if hits == [0] else "p. " + ", ".join(map(str, hits)))
                                    break
                    rows.append([rt, r["tool_id"], r["item_id"], n, q, loc, status, where])

    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "quote_check.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rater_id", "tool_id", "item_id", "quote_no", "quote", "location", "result", "found_at"])
        w.writerows(rows)

    per = defaultdict(Counter)
    for r in rows:
        per[r[0]][r[6]] += 1
    raters = sorted({r[0] for r in rows} | set(ai))
    lines = [f"Tools drawn with seed {SEED}: {', '.join(tools)}" + (" (override)" if a.tools else ""), ""]
    for rt in raters:
        c = per[rt]
        n, miss = sum(c.values()), c["not found"]
        share = miss / n if n else 0.0
        flags = []
        if share > LIMIT:
            flags.append(f"more than {LIMIT:.0%} not found")
        if rt in ai:
            flags.append("AI use declared (" + "; ".join(ai[rt]) + ")")
        lines.append(f"Rater {rt}: {n} quotes checked, not found {miss} ({share:.1%}), "
                     f"wrong page {c['found in document']}, other document {c['found in other doc']}"
                     + (" | report agreement with and without this rater: " + ", ".join(flags) if flags else ""))
    lines += ["", "Quotes marked 'not found' must be checked by hand before the counts are reported."]
    with open(os.path.join(a.out, "quote_check_summary.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
