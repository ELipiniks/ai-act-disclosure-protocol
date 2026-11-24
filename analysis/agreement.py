#!/usr/bin/env python3
"""Inter-rater agreement for the codebook study (codebook v1.2).

Input: one coding sheet per rater, as exported by the coding form (CSV, UTF-8 with a
byte order mark, columns rater_id, tool_id, item_id, score, score_D0_only,
score_without_U, ...). Units are
tool x item for items G1.1 ... G8.6 (35 items x 6 tools = 210 units). Context rows
C1/C2 are skipped. The sheets are validated first: an empty or unknown code stops
the run with a list of the offending rows.

Scores 0, 1, 2 are ordinal. NA, UNCLEAR and CONTRADICTION are treated as missing
values in the primary analysis (codebook, section 10) and reported as counts. A
sensitivity analysis uses nominal alpha on the six codes 0, 1, 2, NA, UNCLEAR,
CONTRADICTION.

Measures (codebook, section 10):
- Krippendorff's alpha, ordinal metric (coincidence-matrix form, Hayes and
  Krippendorff 2007), with a nonparametric percentile bootstrap CI over units
  (fixed seed). Alpha is undefined when a subset shows no variation (one observed
  value, or zero expected disagreement): it is then returned as NaN and written
  as "undefined" (the krippendorff package also refuses such data).
- Gwet's AC1 for several raters with missing data (Gwet 2008).
- Percent agreement (mean pairwise agreement over pairable units) and unanimity share.
Breakdowns: pooled, per group G1-G8, per tool; all raters and raters without the
codebook author; final score vs D0-only score vs score without tier U; binary
(>= 1 vs 0); six codes nominal.

Usage:
  python3 agreement.py --author A --out results sheets/rater_*.csv
"""
import argparse
import csv
import itertools
import math
import os
import random
from collections import Counter, defaultdict

MISSING = None
ORD = {"0": 0, "1": 1, "2": 2}
NOMINAL5 = {"0": "0", "1": "1", "2": "2", "NA": "NA", "N/A": "NA", "UNCLEAR": "UNCLEAR", "CONTRADICTION": "CONTRADICTION"}


# ---------------------------------------------------------------- measures
def _pairable_units(units):
    """units: list of lists of values (None = missing). Keep units with >= 2 values."""
    return [[v for v in u if v is not None] for u in units if sum(v is not None for v in u) >= 2]


def kripp_alpha(units, level="ordinal"):
    """Krippendorff's alpha from the coincidence matrix (Krippendorff 2011)."""
    us = _pairable_units(units)
    if not us:
        return float("nan")
    cats = sorted({v for u in us for v in u}, key=lambda x: (str(type(x)), x))
    idx = {c: i for i, c in enumerate(cats)}
    k = len(cats)
    o = [[0.0] * k for _ in range(k)]
    for u in us:
        m = len(u)
        for a, b in itertools.permutations(range(m), 2):
            o[idx[u[a]]][idx[u[b]]] += 1.0 / (m - 1)
    n_c = [sum(row) for row in o]
    n = sum(n_c)
    if k == 1:
        return float("nan")  # no variation: alpha undefined

    def delta2(c, d):
        if level == "nominal":
            return 0.0 if c == d else 1.0
        if level == "interval":
            return float(cats[c] - cats[d]) ** 2
        if level == "ordinal":
            lo, hi = min(c, d), max(c, d)
            s = sum(n_c[g] for g in range(lo, hi + 1)) - (n_c[c] + n_c[d]) / 2.0
            return s ** 2
        raise ValueError(level)

    do = sum(o[c][d] * delta2(c, d) for c in range(k) for d in range(k))
    de = sum(n_c[c] * n_c[d] * delta2(c, d) for c in range(k) for d in range(k))
    if de == 0:
        return float("nan")  # no expected disagreement: alpha undefined
    return 1.0 - (n - 1) * do / de


def gwet_ac1(units, categories):
    """Gwet's AC1 for multiple raters, units with r_i >= 2 for observed agreement."""
    q = len(categories)
    allu = [[v for v in u if v is not None] for u in units]
    allu = [u for u in allu if len(u) >= 1]
    n = len(allu)
    if n == 0 or q < 2:
        return float("nan")
    # observed agreement over units rated by >= 2 raters
    pa_terms = []
    for u in allu:
        r = len(u)
        if r < 2:
            continue
        cnt = Counter(u)
        pa_terms.append(sum(c * (c - 1) for c in cnt.values()) / (r * (r - 1)))
    if not pa_terms:
        return float("nan")
    pa = sum(pa_terms) / len(pa_terms)
    pi = {c: sum(Counter(u)[c] / len(u) for u in allu) / n for c in categories}
    pe = sum(p * (1 - p) for p in pi.values()) / (q - 1)
    if pe == 1:
        return float("nan")
    return (pa - pe) / (1 - pe)


def pct_agreement(units):
    us = _pairable_units(units)
    if not us:
        return float("nan"), float("nan"), 0
    pair_scores = []
    unanimous = 0
    for u in us:
        pairs = list(itertools.combinations(u, 2))
        pair_scores.append(sum(a == b for a, b in pairs) / len(pairs))
        unanimous += len(set(u)) == 1
    return sum(pair_scores) / len(us), unanimous / len(us), len(us)


def bootstrap_ci(units, fn, b=10000, seed=20261030):
    rng = random.Random(seed)
    vals = []
    nu = len(units)
    for _ in range(b):
        sample = [units[rng.randrange(nu)] for _ in range(nu)]
        v = fn(sample)
        if not math.isnan(v):
            vals.append(v)
    if not vals:
        return float("nan"), float("nan")
    vals.sort()
    lo = vals[int(0.025 * (len(vals) - 1))]
    hi = vals[int(0.975 * (len(vals) - 1))]
    return lo, hi


# ---------------------------------------------------------------- data
SCORE_FIELDS = ("score", "score_D0_only", "score_without_U")


def load(paths):
    rows, errors = [], []
    for p in paths:
        seen = Counter()
        with open(p, encoding="utf-8-sig") as f:  # the form writes a byte order mark
            for i, r in enumerate(csv.DictReader(f), start=2):
                if not r.get("item_id", "").startswith("G"):
                    continue
                if not (r.get("rater_id") or "").strip():
                    errors.append(f"{p} line {i}: empty rater_id")
                for fld in SCORE_FIELDS:
                    if fld not in r:
                        errors.append(f"{p}: column {fld} missing")
                        continue
                    v = (r.get(fld) or "").strip().upper()
                    if v not in NOMINAL5:
                        errors.append(f"{p} line {i} {r.get('tool_id')} {r.get('item_id')}: {fld}={r.get(fld)!r} (allowed 0, 1, 2, NA, UNCLEAR, CONTRADICTION)")
                seen[(r.get("rater_id"), r.get("tool_id"), r.get("item_id"))] += 1
                rows.append(r)
        for k, c in seen.items():
            if c > 1:
                errors.append(f"{p}: {k[1]} {k[2]} appears {c} times for rater {k[0]}")
        if len({k[0] for k in seen}) > 1:
            errors.append(f"{p}: more than one rater_id in one sheet")
    per_rater = Counter(r["rater_id"] for r in rows)
    if len(set(per_rater.values())) > 1:
        errors.append("raters have different numbers of G rows: " + ", ".join(f"{k}={v}" for k, v in sorted(per_rater.items())))
    if errors:
        raise SystemExit("Sheet validation failed:\n" + "\n".join(sorted(set(errors))[:200]))
    return rows


def build_units(rows, raters, value_fn, unit_filter=None):
    """Return (unit_keys, units) where units[i][j] = value of rater j for unit i."""
    data = defaultdict(dict)
    for r in rows:
        key = (r["tool_id"], r["item_id"])
        if unit_filter and not unit_filter(key):
            continue
        data[key][r["rater_id"]] = value_fn(r)
    keys = sorted(data)
    return keys, [[data[k].get(rt) for rt in raters] for k in keys]


def ord_score(field):
    return lambda r: ORD.get((r.get(field) or "").strip().upper())


def bin_score(field):
    def f(r):
        v = ORD.get((r.get(field) or "").strip().upper())
        return None if v is None else int(v >= 1)
    return f


def nom5(r):
    return NOMINAL5.get((r.get("score") or "").strip().upper())


def summarise(label, units, cats, level="ordinal", boot=True):
    a = kripp_alpha(units, level)
    lo, hi = bootstrap_ci(units, lambda s: kripp_alpha(s, level)) if boot else (float("nan"), float("nan"))
    ac1 = gwet_ac1(units, cats)
    pa, unan, npair = pct_agreement(units)
    return {"subset": label, "alpha": a, "alpha_ci_lo": lo, "alpha_ci_hi": hi, "ac1": ac1,
            "pct_pairwise": pa, "pct_unanimous": unan, "pairable_units": npair}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sheets", nargs="+")
    ap.add_argument("--author", required=True, help="rater_id of the codebook author")
    ap.add_argument("--out", default="results")
    ap.add_argument("--boot", type=int, default=10000)
    args = ap.parse_args()
    global bootstrap_ci
    _bc = bootstrap_ci
    bootstrap_ci = lambda u, fn: _bc(u, fn, b=args.boot)  # noqa: E731

    rows = load(args.sheets)
    raters = sorted({r["rater_id"] for r in rows})
    others = [r for r in raters if r != args.author]
    os.makedirs(args.out, exist_ok=True)

    # missing-code counts
    code_counts = Counter((r["rater_id"], (r.get("score") or "").strip().upper() or "BLANK") for r in rows)

    results = []
    groups = sorted({r["item_id"].split(".")[0] for r in rows})
    tools = sorted({r["tool_id"] for r in rows})
    for rset_label, rset in (("all raters", raters), ("without author", others)):
        if len(rset) < 2:
            continue
        sub = [r for r in rows if r["rater_id"] in rset]
        for label, filt in [("pooled", None)] + [(g, (lambda g: lambda k: k[1].split(".")[0] == g)(g)) for g in groups] \
                + [(t, (lambda t: lambda k: k[0] == t)(t)) for t in tools]:
            _, u = build_units(sub, rset, ord_score("score"), filt)
            res = summarise(f"{rset_label} | {label}", u, [0, 1, 2], boot=(label == "pooled" or label in groups or label in tools))
            res["measure"] = "final score, ordinal"
            results.append(res)
        # sensitivities on pooled data
        _, u = build_units(sub, rset, ord_score("score_D0_only"))
        r = summarise(f"{rset_label} | pooled", u, [0, 1, 2]); r["measure"] = "D0-only score, ordinal"; results.append(r)
        _, u = build_units(sub, rset, ord_score("score_without_U"))
        r = summarise(f"{rset_label} | pooled", u, [0, 1, 2]); r["measure"] = "score without tier U, ordinal"; results.append(r)
        _, u = build_units(sub, rset, bin_score("score"))
        r = summarise(f"{rset_label} | pooled", u, [0, 1], level="nominal"); r["measure"] = "binary (>=1 vs 0), nominal"; results.append(r)
        _, u = build_units(sub, rset, nom5)
        r = summarise(f"{rset_label} | pooled", u, ["0", "1", "2", "NA", "UNCLEAR", "CONTRADICTION"], level="nominal"); r["measure"] = "six codes incl. NA/UNCLEAR/CONTRADICTION, nominal"; results.append(r)

    cols = ["measure", "subset", "alpha", "alpha_ci_lo", "alpha_ci_hi", "ac1", "pct_pairwise", "pct_unanimous", "pairable_units"]
    with open(os.path.join(args.out, "agreement_summary.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in results:
            w.writerow({c: (("undefined" if math.isnan(r[c]) else round(r[c], 3)) if isinstance(r[c], float) else r[c]) for c in cols})

    # disagreement list (all raters, final score as written)
    data = defaultdict(dict)
    for r in rows:
        data[(r["tool_id"], r["item_id"])][r["rater_id"]] = (r.get("score") or "").strip().upper() or "BLANK"
    with open(os.path.join(args.out, "disagreements.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["tool_id", "item_id"] + raters + ["status"])
        per_item = Counter()
        for k in sorted(data):
            codes = [data[k].get(rt, "MISSING") for rt in raters]
            distinct = set(codes)
            status = "unanimous" if len(distinct) == 1 else ("majority" if max(Counter(codes).values()) > len(codes) / 2 else "no majority")
            if status != "unanimous":
                per_item[k[1]] += 1
                w.writerow(list(k) + codes + [status])
    with open(os.path.join(args.out, "disagreements_per_item.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["item_id", "tools_not_unanimous"])
        for item in sorted({k[1] for k in data}):
            w.writerow([item, per_item.get(item, 0)])

    with open(os.path.join(args.out, "code_counts.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["rater_id", "code", "count"])
        for (rt, code), c in sorted(code_counts.items()):
            w.writerow([rt, code, c])
    print(f"raters={raters} author={args.author} units={len(data)} -> {args.out}/agreement_summary.csv")


if __name__ == "__main__":
    main()
