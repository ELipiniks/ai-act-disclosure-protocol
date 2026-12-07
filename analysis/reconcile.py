#!/usr/bin/env python3
"""Reconciliation of the coding sheets (codebook v1.2, section 10, steps 2 to 8).

Every coded value that enters the results goes through the same predefined
process (PRISMA 2020, item 9: Page et al. 2021, doi:10.1136/bmj.n160). A G row
has three such values: score, score_without_U and score_D0_only. C1 and C2 have
one (score). A "cell" below is one value: tool x item x column.

The script is stateless. Every command reads the original sheets and the files
returned so far, so a step can be repeated at any time with the same result.

  lists    Steps 2 and 3. Writes for every rater a list of their own cells that
           are not unanimous, with the other raters' codes, quotes and
           locations, without rater letters. The rater fills in new_code,
           reason and rule and returns the file.
  resolve  Steps 3 to 6. Applies the returned lists (each cell can be changed
           once), then unanimity, then strict majority. Writes the list for the
           adjudicator: the proposed codes with their quotes, without who
           proposed which code.
  final    Steps 6 to 8. Applies the adjudicator's decisions. Writes the final
           codes, the change log and the summary. A cell without a decision is
           reported as unresolved with its lowest and highest proposed code.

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
G_COLS = ["score", "score_without_U", "score_D0_only"]
STATUSES = ["unanimous at coding", "unanimous after round", "majority", "adjudicator", "unresolved"]


# ---------------------------------------------------------------- input

def norm_code(item, v):
    v = (v or "").strip()
    return v.upper() if item.startswith("G") else v.lower()


def allowed(item):
    return G_CODES if item.startswith("G") else C1_CODES if item == "C1" else C2_CODES


def cols_of(item):
    return G_COLS if item.startswith("G") else ["score"]


def die(errors):
    sys.exit("Stopped:\n" + "\n".join(errors[:200]))


def load_sheets(paths):
    """Return raters, rows {(tool, item): {rater: row}}, cells {(tool, item, col): {rater: code}}, labels."""
    rows, labels, errors, raters = defaultdict(dict), {}, [], []
    for p in paths:
        with open(p, encoding="utf-8-sig", newline="") as f:
            data = list(csv.DictReader(f))
        ids = {r.get("rater_id", "").strip() for r in data}
        if len(ids) != 1 or "" in ids:
            errors.append(f"{p}: needs exactly one rater_id, found {sorted(ids)}")
            continue
        rt = ids.pop()
        if rt in raters:
            errors.append(f"{p}: rater {rt} appears in two sheets")
            continue
        raters.append(rt)
        for i, r in enumerate(data, start=2):
            t, it = r["tool_id"].strip(), r["item_id"].strip()
            for c in cols_of(it):
                if c not in r:
                    errors.append(f"{p}: column {c} missing")
                elif norm_code(it, r[c]) not in allowed(it):
                    errors.append(f"{p} line {i} {t} {it}: {c} {r[c]!r} not allowed")
            if rt in rows[(t, it)]:
                errors.append(f"{p}: {t} {it} appears twice")
            rows[(t, it)][rt] = r
            labels[it] = r.get("item_label", "")
    for k, by in rows.items():
        missing = [rt for rt in raters if rt not in by]
        if missing:
            errors.append(f"{k[0]} {k[1]}: no row from rater(s) {', '.join(missing)}")
    if len(raters) < 2:
        errors.append("at least two sheets are needed")
    if errors:
        die(errors)
    cells = {}
    for (t, it), by in rows.items():
        for c in cols_of(it):
            cells[(t, it, c)] = {rt: norm_code(it, by[rt][c]) for rt in raters}
    return sorted(raters), dict(rows), cells, labels


def evidence(r):
    """Quotes and locations of one row as text lines."""
    out = []
    for n in (1, 2, 3):
        q, loc = (r.get(f"quote_{n}") or "").strip(), (r.get(f"location_{n}") or "").strip()
        if q or loc:
            out.append(f"“{q}” ({loc})")
    return "\n".join(out)


def unanimous(v):
    return len(set(v.values())) == 1


def load_answers(paths, raters, cells):
    """Return {(tool, item, col, rater): (new_code, reason, rule)} and validate them."""
    ans, errors = {}, []
    for p in paths or []:
        with open(p, encoding="utf-8-sig", newline="") as f:
            for i, r in enumerate(csv.DictReader(f), start=2):
                rt, t, it, c = r["rater_id"].strip(), r["tool_id"].strip(), r["item_id"].strip(), r["column"].strip()
                new = norm_code(it, r.get("new_code"))
                if not new:
                    continue
                key = (t, it, c, rt)
                if rt not in raters or (t, it, c) not in cells:
                    errors.append(f"{p} line {i}: unknown rater or cell {key}")
                    continue
                if unanimous(cells[(t, it, c)]):
                    errors.append(f"{p} line {i}: {t} {it} {c} was unanimous and cannot be changed")
                if new not in allowed(it):
                    errors.append(f"{p} line {i}: new_code {new!r} not allowed for {it}")
                if new == cells[(t, it, c)][rt]:
                    continue
                reason = (r.get("reason") or "").strip().lower()
                if reason not in REASONS:
                    errors.append(f"{p} line {i}: reason must be one of {REASONS}, got {r.get('reason')!r}")
                if key in ans:
                    errors.append(f"{p} line {i}: {t} {it} {c} changed twice by rater {rt}")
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
    t, it = k[0], k[1]
    num = [int(x) for x in it[1:].split(".") if x.isdigit()]
    rest = [G_COLS.index(k[2]) if len(k) > 2 and k[2] in G_COLS else 0]
    return (t, 0 if it.startswith("G") else 1, num, rest)


# ---------------------------------------------------------------- steps

def cmd_lists(a):
    raters, rows, cells, labels = load_sheets(a.sheets)
    open_cells = [k for k in sorted(cells, key=sort_key) if not unanimous(cells[k])]
    for rt in raters:
        others = [o for o in raters if o != rt]
        hdr = ["rater_id", "tool_id", "item_id", "item_label", "column", "your_code", "your_quotes"]
        for n in range(1, len(others) + 1):
            hdr += [f"other_{n}_code", f"other_{n}_quotes"]
        hdr += ["new_code", "reason", "rule", "comment"]
        out = []
        for k in open_cells:
            r = rows[k[:2]]
            line = [rt, k[0], k[1], labels.get(k[1], ""), k[2], cells[k][rt], evidence(r[rt])]
            for o in others:
                line += [cells[k][o], evidence(r[o])]
            out.append(line + ["", "", "", ""])
        write_csv(os.path.join(a.out, "lists", f"list_rater_{rt}.csv"), hdr, out)
    with open(os.path.join(a.out, "lists", "README.txt"), "w", encoding="utf-8") as f:
        f.write(INSTRUCTIONS.lstrip())
    n = len(cells)
    per = Counter(k[2] for k in open_cells)
    print(f"raters {raters} | cells {n} | unanimous {n - len(open_cells)} | not unanimous {len(open_cells)} "
          f"({', '.join(f'{c} {per[c]}' for c in G_COLS)}) -> {a.out}/lists/")


def after_round(raters, cells, ans):
    return {k: {rt: ans.get(k + (rt,), (v[rt],))[0] for rt in raters} for k, v in cells.items()}


def classify(raters, cells, cur):
    status, final = {}, {}
    for k in cells:
        codes = list(cur[k].values())
        top, cnt = Counter(codes).most_common(1)[0]
        if unanimous(cells[k]):
            status[k], final[k] = "unanimous at coding", codes[0]
        elif len(set(codes)) == 1:
            status[k], final[k] = "unanimous after round", codes[0]
        elif len(raters) > 2 and cnt > len(codes) / 2:
            status[k], final[k] = "majority", top
        else:
            status[k], final[k] = "adjudicator", None
    return status, final


def adjudicator_options(k, rows, cur):
    """Distinct proposed codes in a seeded random order, each with its evidence, without raters."""
    by_code = defaultdict(list)
    for rt, code in cur[k].items():
        ev = evidence(rows[k[:2]][rt])
        by_code[code] += [ev] if ev and ev not in by_code[code] else []
    codes = sorted(by_code)
    random.Random(f"{SEED}-{k[0]}-{k[1]}-{k[2]}").shuffle(codes)
    return [(c, "\n---\n".join(by_code[c])) for c in codes]


def cmd_resolve(a):
    raters, rows, cells, labels = load_sheets(a.sheets)
    ans = load_answers(a.answers, raters, cells)
    cur = after_round(raters, cells, ans)
    status, _ = classify(raters, cells, cur)
    todo = [(k, adjudicator_options(k, rows, cur)) for k in sorted(cells, key=sort_key) if status[k] == "adjudicator"]
    width = max([len(o) for _, o in todo] or [0])
    hdr = ["tool_id", "item_id", "item_label", "column"]
    for n in range(1, width + 1):
        hdr += [f"option_{n}_code", f"option_{n}_quotes"]
    hdr += ["decision", "comment"]
    out = []
    for k, opts in todo:
        line = [k[0], k[1], labels.get(k[1], ""), k[2]]
        for c, ev in opts:
            line += [c, ev]
        out.append(line + [""] * (2 * (width - len(opts))) + ["", ""])
    write_csv(os.path.join(a.out, "adjudicator_list.csv"), hdr, out)
    c = Counter(status.values())
    print(f"changes in round {len(ans)} | " + " | ".join(f"{s} {c[s]}" for s in STATUSES[:4]) + f" -> {a.out}/adjudicator_list.csv")


def cmd_final(a):
    raters, rows, cells, labels = load_sheets(a.sheets)
    ans = load_answers(a.answers, raters, cells)
    cur = after_round(raters, cells, ans)
    status, final = classify(raters, cells, cur)
    dec, errors = {}, []
    if a.decisions:
        with open(a.decisions, encoding="utf-8-sig", newline="") as f:
            for i, r in enumerate(csv.DictReader(f), start=2):
                k = (r["tool_id"].strip(), r["item_id"].strip(), r["column"].strip())
                d = norm_code(k[1], r.get("decision"))
                if not d:
                    continue
                if status.get(k) != "adjudicator":
                    errors.append(f"line {i}: {k} is not a cell for the adjudicator")
                elif d not in set(cur[k].values()):
                    errors.append(f"line {i}: {k} decision {d!r} is not among the proposed codes {sorted(set(cur[k].values()))}")
                elif k in dec:
                    errors.append(f"line {i}: {k} decided twice")
                else:
                    dec[k] = d
    if errors:
        die(errors)

    log, fin = [], {}
    for k in sorted(cells, key=sort_key):
        for rt in raters:
            if k + (rt,) in ans:
                new, reason, rule = ans[k + (rt,)]
                log.append([k[0], k[1], k[2], rt, cells[k][rt], new, 3, reason, rule])
        st, code, lo, hi, other = status[k], final[k], "", "", ""
        if st == "adjudicator":
            if k in dec:
                code = dec[k]
            else:
                st, code = "unresolved", None
                proposed = sorted(set(cur[k].values()))
                ords = sorted(ORD[c] for c in proposed if c in ORD)
                lo, hi = (str(ords[0]), str(ords[-1])) if ords else ("", "")
                other = " ".join(c for c in proposed if c not in ORD)
        if code is not None and st in ("majority", "adjudicator"):
            step = 5 if st == "majority" else 6
            for rt in raters:
                if cur[k][rt] != code:
                    log.append([k[0], k[1], k[2], rt, cur[k][rt], code, step, "majority" if step == 5 else "adjudicator", ""])
        fin[k] = (code or "", st, lo, hi, other)

    long_rows = [[k[0], k[1], labels.get(k[1], ""), k[2], *fin[k]] for k in sorted(fin, key=sort_key)]
    write_csv(os.path.join(a.out, "final_codes.csv"),
              ["tool_id", "item_id", "item_label", "column", "final_code", "status", "lowest_proposed", "highest_proposed", "other_proposed"], long_rows)
    wide = []
    for t, it in sorted(rows, key=sort_key):
        wide.append([t, it, labels.get(it, "")] + [fin[(t, it, c)][0] if (t, it, c) in fin else "" for c in G_COLS])
    write_csv(os.path.join(a.out, "final_scores_wide.csv"), ["tool_id", "item_id", "item_label"] + G_COLS, wide)
    write_csv(os.path.join(a.out, "change_log.csv"),
              ["tool_id", "item_id", "column", "rater_id", "old_code", "new_code", "step", "reason", "rule"], log)

    # report only: final values where removing sources gives a higher score than keeping them
    order = []
    for t, it in rows:
        if it.startswith("G"):
            v = [fin[(t, it, c)][0] for c in G_COLS]
            if all(x in ORD for x in v) and not ORD[v[0]] >= ORD[v[1]] >= ORD[v[2]]:
                order.append(f"{t} {it}: score {v[0]}, without U {v[1]}, D0 only {v[2]}")

    lines = [f"Raters: {', '.join(raters)}", f"Cells: {len(cells)} (tool x item x column)"]
    for c in G_COLS:
        ks = [k for k in cells if k[2] == c]
        st = Counter(fin[k][1] for k in ks)
        lg = [r for r in log if r[2] == c]
        num = [(r[4], r[5]) for r in lg if r[4] in ORD and r[5] in ORD]
        adj = sum(1 for o, nw in num if abs(ORD[o] - ORD[nw]) == 1)
        changed = {(r[0], r[1]) for r in lg}
        # deviation of 7.12.2026 (no rater round): a passage found by one rater only can be outvoted
        outvoted = sum(1 for k in ks if fin[k][1] == "majority" and fin[k][0] == "0"
                       and any(cur[k][rt] in ("1", "2") and evidence(rows[k[:2]][rt]) for rt in raters))
        lines += [f"\n{c}: {len(ks)} cells"]
        lines += [f"  {s}: {st[s]} ({st[s] / len(ks):.1%})" for s in STATUSES]
        lines += [f"  changes logged: {len(lg)} (step 3: {sum(1 for r in lg if r[6] == 3)}, step 5: {sum(1 for r in lg if r[6] == 5)}, step 6: {sum(1 for r in lg if r[6] == 6)})",
                  f"  cells with at least one change: {len(changed)} ({len(changed) / len(ks):.1%})",
                  f"  changes between adjacent codes (0-1, 1-2) among changes between 0, 1 and 2: {adj} of {len(num)}" + (f" ({adj / len(num):.1%})" if num else ""),
                  f"  majority 0 over a rater who gave 1 or 2 with a quote: {outvoted}"]
    lines += ["", "Reasons in step 3: " + (", ".join(f"{r} {c}" for r, c in Counter(x[7] for x in log if x[6] == 3).most_common()) or "none"),
              f"Final values where fewer sources give a higher score (reported, not changed): {len(order)}"] + [f"  {x}" for x in order]
    with open(os.path.join(a.out, "reconciliation_summary.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


INSTRUCTIONS = """
LV
Šajā sarakstā ir tikai tās Tavas šūnas, kurās vērtētāji nedeva vienādu kodu. Šūna ir rīks, jautājums un kolonna: score, score_without_U vai score_D0_only. Blakus ir pārējo vērtētāju kodi, citāti un vietas, bez vārdiem un burtiem.
Katru šūnu drīkst mainīt vienu reizi. Ja maini, ieraksti new_code un reason: missed passage, misread anchor vai unclear rule. Ja lēmumu noteica noteikums, ieraksti tā numuru kolonnā rule.
Ja nemaini, atstāj new_code tukšu. Neko citu failā nemaini un atsūti to atpakaļ.
Šūnas nevienam neapspried. Sanāksmes nav.
EN
This list holds only your cells where the raters did not give the same code. A cell is a tool, an item and a column: score, score_without_U or score_D0_only. Next to it are the other raters' codes, quotes and locations, without names or letters.
You may change each cell once. If you change it, fill in new_code and reason: missed passage, misread anchor or unclear rule. If a rule decided it, give its number in the column rule.
If you keep your code, leave new_code empty. Change nothing else and send the file back.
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
