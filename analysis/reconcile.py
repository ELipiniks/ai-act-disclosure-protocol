#!/usr/bin/env python3
"""Reconciliation of the coding sheets (codebook v1.1, section 10, steps 2 to 8).

The script is stateless. Every command reads the original sheets and the files
returned so far, so a step can be repeated at any time with the same result.

  lists    Steps 2 and 3. Writes for every rater a list of their own cells that
           are not unanimous, with the other raters' codes, quotes and
           locations, without rater letters. The rater fills in new_score,
           reason and rule and returns the file.
  resolve  Steps 3 to 6. Applies the returned lists (each cell can be changed
           once), then unanimity, then strict majority. Writes the list for the
           adjudicator: the proposed codes with their quotes, without who
           proposed which code.
  final    Steps 6 to 8. Applies the adjudicator's decisions. Writes the final
           codes, the change log and the summary. A cell without a decision is
           reported as unresolved with its lowest and highest proposed code.

Only the column `score` is reconciled. Cells are tool x item, including the
context rows C1 and C2.

Usage:
  python3 reconcile.py lists   --out recon --sheets sheets/coding_*.csv
  python3 reconcile.py resolve --out recon --sheets sheets/coding_*.csv --answers recon/returned/*.csv
  python3 reconcile.py final   --out recon --sheets sheets/coding_*.csv --answers recon/returned/*.csv --decisions recon/adjudicator_decisions.csv

All CSV files are written in UTF-8 with a byte order mark, like the form's sheets,
so that they open correctly in Excel and LibreOffice.
"""
import argparse
import csv
import os
import random
import sys
from collections import Counter, defaultdict

SEED = 20261030
G_CODES = ["0", "1", "2", "NA", "UNCLEAR", "CONTRADICTION"]
C1_CODES = ["yes", "no"]
C2_CODES = ["detects", "recommends", "acts"]
REASONS = ["missed passage", "misread anchor", "unclear rule"]
ORD = {"0": 0, "1": 1, "2": 2}


# ---------------------------------------------------------------- input

def norm_code(item, v):
    v = (v or "").strip()
    return v.upper() if item.startswith("G") else v.lower()


def allowed(item):
    return G_CODES if item.startswith("G") else C1_CODES if item == "C1" else C2_CODES


def die(errors):
    sys.exit("Stopped:\n" + "\n".join(errors[:200]))


def load_sheets(paths):
    """Return raters, cells {(tool, item): {rater: row}} and labels {item: label}."""
    cells, labels, errors, raters = defaultdict(dict), {}, [], []
    for p in paths:
        with open(p, encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        ids = {r.get("rater_id", "").strip() for r in rows}
        if len(ids) != 1 or "" in ids:
            errors.append(f"{p}: needs exactly one rater_id, found {sorted(ids)}")
            continue
        rt = ids.pop()
        if rt in raters:
            errors.append(f"{p}: rater {rt} appears in two sheets")
            continue
        raters.append(rt)
        for i, r in enumerate(rows, start=2):
            t, it = r["tool_id"].strip(), r["item_id"].strip()
            code = norm_code(it, r.get("score"))
            if code not in allowed(it):
                errors.append(f"{p} line {i} {t} {it}: score {r.get('score')!r} not allowed")
            if rt in cells[(t, it)]:
                errors.append(f"{p}: {t} {it} appears twice")
            r = dict(r, score=code)
            cells[(t, it)][rt] = r
            labels[it] = r.get("item_label", "")
    for k, by in cells.items():
        missing = [rt for rt in raters if rt not in by]
        if missing:
            errors.append(f"{k[0]} {k[1]}: no row from rater(s) {', '.join(missing)}")
    if len(raters) < 2:
        errors.append("at least two sheets are needed")
    if errors:
        die(errors)
    return sorted(raters), dict(cells), labels


def evidence(r):
    """Quotes and locations of one row as text lines."""
    out = []
    for n in (1, 2, 3):
        q, loc = (r.get(f"quote_{n}") or "").strip(), (r.get(f"location_{n}") or "").strip()
        if q or loc:
            out.append(f"“{q}” ({loc})")
    return "\n".join(out)


def load_answers(paths, raters, cells):
    """Return {(tool, item, rater): (new_code, reason, rule)} and validate them."""
    ans, errors = {}, []
    for p in paths or []:
        with open(p, encoding="utf-8-sig", newline="") as f:
            for i, r in enumerate(csv.DictReader(f), start=2):
                rt, t, it = r["rater_id"].strip(), r["tool_id"].strip(), r["item_id"].strip()
                new = norm_code(it, r.get("new_score"))
                if not new:
                    continue
                key = (t, it, rt)
                if rt not in raters or (t, it) not in cells:
                    errors.append(f"{p} line {i}: unknown rater or cell {key}")
                    continue
                old = cells[(t, it)][rt]["score"]
                if len({c["score"] for c in cells[(t, it)].values()}) == 1:
                    errors.append(f"{p} line {i}: {t} {it} was unanimous and cannot be changed")
                if new not in allowed(it):
                    errors.append(f"{p} line {i}: new_score {new!r} not allowed for {it}")
                if new == old:
                    continue
                reason = (r.get("reason") or "").strip().lower()
                if reason not in REASONS:
                    errors.append(f"{p} line {i}: reason must be one of {REASONS}, got {r.get('reason')!r}")
                if key in ans:
                    errors.append(f"{p} line {i}: {t} {it} changed twice by rater {rt}")
                ans[key] = (new, reason, (r.get("rule") or "").strip())
    if errors:
        die(errors)
    return ans


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def sort_key(k):
    t, it = k
    return (t, 0 if it.startswith("G") else 1, [int(x) if x.isdigit() else x for x in it.replace("G", "").replace("C", "").split(".")])


# ---------------------------------------------------------------- steps

def cmd_lists(a):
    raters, cells, labels = load_sheets(a.sheets)
    open_cells = [k for k in sorted(cells, key=sort_key) if len({r["score"] for r in cells[k].values()}) > 1]
    for rt in raters:
        others = [o for o in raters if o != rt]
        hdr = ["rater_id", "tool_id", "item_id", "item_label", "your_score", "your_quotes"]
        for n in range(1, len(others) + 1):
            hdr += [f"other_{n}_score", f"other_{n}_quotes"]
        hdr += ["new_score", "reason", "rule", "comment"]
        rows = []
        for k in open_cells:
            me = cells[k][rt]
            row = [rt, k[0], k[1], labels.get(k[1], ""), me["score"], evidence(me)]
            for o in others:
                row += [cells[k][o]["score"], evidence(cells[k][o])]
            rows.append(row + ["", "", "", ""])
        write_csv(os.path.join(a.out, "lists", f"list_rater_{rt}.csv"), hdr, rows)
    with open(os.path.join(a.out, "lists", "README.txt"), "w", encoding="utf-8") as f:
        f.write(INSTRUCTIONS.lstrip())
    n = len(cells)
    print(f"raters {raters} | cells {n} | unanimous {n - len(open_cells)} | not unanimous {len(open_cells)} -> {a.out}/lists/")


def after_round(raters, cells, ans):
    """Codes per cell after step 3."""
    cur = {}
    for k, by in cells.items():
        cur[k] = {rt: ans.get((k[0], k[1], rt), (by[rt]["score"],))[0] for rt in raters}
    return cur


def classify(raters, cells, cur):
    """Step per cell: initial (step 2), round (step 4), majority (step 5) or open (step 6)."""
    status, final = {}, {}
    for k in cells:
        init = {r["score"] for r in cells[k].values()}
        codes = list(cur[k].values())
        top, cnt = Counter(codes).most_common(1)[0]
        if len(init) == 1:
            status[k], final[k] = "unanimous at coding", codes[0]
        elif len(set(codes)) == 1:
            status[k], final[k] = "unanimous after round", codes[0]
        elif len(raters) > 2 and cnt > len(codes) / 2:
            status[k], final[k] = "majority", top
        else:
            status[k], final[k] = "adjudicator", None
    return status, final


def adjudicator_options(k, cells, cur):
    """Distinct proposed codes in a seeded random order, each with its evidence, without raters."""
    by_code = defaultdict(list)
    for rt, code in cur[k].items():
        ev = evidence(cells[k][rt])
        by_code[code] += [ev] if ev and ev not in by_code[code] else []
    codes = sorted(by_code)
    random.Random(f"{SEED}-{k[0]}-{k[1]}").shuffle(codes)
    return [(c, "\n---\n".join(by_code[c])) for c in codes]


def cmd_resolve(a):
    raters, cells, labels = load_sheets(a.sheets)
    ans = load_answers(a.answers, raters, cells)
    cur = after_round(raters, cells, ans)
    status, _ = classify(raters, cells, cur)
    rows, width = [], 0
    for k in sorted(cells, key=sort_key):
        if status[k] != "adjudicator":
            continue
        opts = adjudicator_options(k, cells, cur)
        width = max(width, len(opts))
        rows.append((k, opts))
    hdr = ["tool_id", "item_id", "item_label"]
    for n in range(1, width + 1):
        hdr += [f"option_{n}_code", f"option_{n}_quotes"]
    hdr += ["decision", "comment"]
    out = []
    for k, opts in rows:
        line = [k[0], k[1], labels.get(k[1], "")]
        for c, ev in opts:
            line += [c, ev]
        line += [""] * (2 * (width - len(opts)))
        out.append(line + ["", ""])
    write_csv(os.path.join(a.out, "adjudicator_list.csv"), hdr, out)
    c = Counter(status.values())
    print(f"changes in round {len(ans)} | " + " | ".join(f"{s} {c[s]}" for s in STATUSES[:4]) + f" -> {a.out}/adjudicator_list.csv")


def cmd_final(a):
    raters, cells, labels = load_sheets(a.sheets)
    ans = load_answers(a.answers, raters, cells)
    cur = after_round(raters, cells, ans)
    status, final = classify(raters, cells, cur)
    dec, errors = {}, []
    if a.decisions:
        with open(a.decisions, encoding="utf-8-sig", newline="") as f:
            for i, r in enumerate(csv.DictReader(f), start=2):
                k = (r["tool_id"].strip(), r["item_id"].strip())
                d = norm_code(k[1], r.get("decision"))
                if not d:
                    continue
                if k not in status or status[k] != "adjudicator":
                    errors.append(f"line {i}: {k} is not a cell for the adjudicator")
                elif d not in set(cur[k].values()):
                    errors.append(f"line {i}: {k} decision {d!r} is not among the proposed codes {sorted(set(cur[k].values()))}")
                elif k in dec:
                    errors.append(f"line {i}: {k} decided twice")
                else:
                    dec[k] = d
    if errors:
        die(errors)

    log, fin_rows = [], []
    for k in sorted(cells, key=sort_key):
        for rt in raters:
            if (k[0], k[1], rt) in ans:
                new, reason, rule = ans[(k[0], k[1], rt)]
                log.append([k[0], k[1], rt, cells[k][rt]["score"], new, 3, reason, rule])
        st, code, lo, hi, other = status[k], final[k], "", "", ""
        if st == "adjudicator":
            if k in dec:
                code = dec[k]
            else:
                st = "unresolved"
                proposed = sorted(set(cur[k].values()))
                ords = sorted(ORD[c] for c in proposed if c in ORD)
                lo, hi = (str(ords[0]), str(ords[-1])) if ords else ("", "")
                other = " ".join(c for c in proposed if c not in ORD)
        if code is not None:
            step = 5 if st == "majority" else 6 if st == "adjudicator" else None
            if step:
                for rt in raters:
                    if cur[k][rt] != code:
                        log.append([k[0], k[1], rt, cur[k][rt], code, step, "majority" if step == 5 else "adjudicator", ""])
        fin_rows.append([k[0], k[1], labels.get(k[1], ""), code or "", st, lo, hi, other])

    write_csv(os.path.join(a.out, "final_codes.csv"), ["tool_id", "item_id", "item_label", "final_score", "status", "lowest_proposed", "highest_proposed", "other_proposed"], fin_rows)
    write_csv(os.path.join(a.out, "change_log.csv"), ["tool_id", "item_id", "rater_id", "old_code", "new_code", "step", "reason", "rule"], log)

    n = len(cells)
    st = Counter(r[4] for r in fin_rows)
    changed_cells = {(r[0], r[1]) for r in log}
    num = [(r[3], r[4]) for r in log if r[3] in ORD and r[4] in ORD]
    adjacent = sum(1 for o, nw in num if abs(ORD[o] - ORD[nw]) == 1)
    g = [k for k in cells if k[1].startswith("G")]
    lines = [
        f"Raters: {', '.join(raters)}",
        f"Cells: {n} (G items {len(g)}, context rows {n - len(g)})",
    ] + [f"  {s}: {st[s]} ({st[s] / n:.1%})" for s in STATUSES] + [
        f"Changes logged: {len(log)} (step 3: {sum(1 for r in log if r[5] == 3)}, step 5: {sum(1 for r in log if r[5] == 5)}, step 6: {sum(1 for r in log if r[5] == 6)})",
        f"Cells with at least one change: {len(changed_cells)} ({len(changed_cells) / n:.1%})",
        f"Changes between adjacent codes (0-1, 1-2) among changes between 0, 1 and 2: {adjacent} of {len(num)}" + (f" ({adjacent / len(num):.1%})" if num else ""),
        "Reasons in step 3: " + ", ".join(f"{r} {c}" for r, c in Counter(x[6] for x in log if x[5] == 3).most_common()),
    ]
    with open(os.path.join(a.out, "reconciliation_summary.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


STATUSES = ["unanimous at coding", "unanimous after round", "majority", "adjudicator", "unresolved"]

INSTRUCTIONS = """
LV
Šajā sarakstā ir tikai tās Tavas šūnas, kurās vērtētāji nedeva vienādu kodu. Blakus ir pārējo vērtētāju kodi, citāti un vietas, bez vārdiem un burtiem.
Katru šūnu drīkst mainīt vienu reizi. Ja maini, ieraksti new_score un reason: missed passage, misread anchor vai unclear rule. Ja lēmumu noteica noteikums, ieraksti tā numuru kolonnā rule.
Ja nemaini, atstāj new_score tukšu. Neko citu failā nemaini un atsūti to atpakaļ.
Šūnas nevienam neapspried. Sanāksmes nav.
EN
This list holds only your cells where the raters did not give the same code. Next to them are the other raters' codes, quotes and locations, without names or letters.
You may change each cell once. If you change it, fill in new_score and reason: missed passage, misread anchor or unclear rule. If a rule decided it, give its number in the column rule.
If you keep your code, leave new_score empty. Change nothing else and send the file back.
Do not discuss the cells with anyone. There is no meeting.
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["lists", "resolve", "final"])
    ap.add_argument("--sheets", nargs="+", required=True, help="coding sheets from the form, one per rater")
    ap.add_argument("--out", default="recon")
    ap.add_argument("--answers", nargs="*", default=[], help="lists returned by the raters")
    ap.add_argument("--decisions", help="adjudicator_list.csv with the column decision filled in")
    a = ap.parse_args()
    {"lists": cmd_lists, "resolve": cmd_resolve, "final": cmd_final}[a.command](a)


if __name__ == "__main__":
    main()
