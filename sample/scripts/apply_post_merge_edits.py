"""Apply the recorded post-merge edits to the merged population table.

merge_population.py writes the table from the screening files. After the merge,
the source quotes of the selected tools were checked and one candidate was moved
by the validation of sample-changing decisions. Those cell edits are recorded in
screening/post_merge_edits.csv and applied here, so that the pipeline reproduces
population_2026-10-25.csv exactly.
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
POP = os.path.join(HERE, "..", "population_2026-10-25.csv")
EDITS = os.path.join(HERE, "..", "screening", "post_merge_edits.csv")

with open(POP, encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
cols = list(rows[0].keys())
by_id = {r["id"]: r for r in rows}
with open(EDITS, encoding="utf-8", newline="") as f:
    edits = list(csv.DictReader(f))
for e in edits:
    by_id[e["id"]][e["column"]] = e["value"]
with open(POP, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols, quoting=csv.QUOTE_MINIMAL)
    w.writeheader()
    w.writerows(rows)
print("applied", len(edits), "edits to", len(rows), "rows")
