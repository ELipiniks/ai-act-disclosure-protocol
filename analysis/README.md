# Analysis scripts

Written and tested before coding starts, so that the analysis is fixed in advance. They implement codebook v1.2, section 10. Input is the coding sheets exactly as the form exports them (CSV, UTF-8 with a byte order mark). Requirements: Python 3.9+, poppler `pdftotext` for the quote check. The tests also need `numpy`, `pandas`, `krippendorff` and `irrCAC`.

## Order of use

1. **Quote check** (before agreement). Draws two tools with seed 20261030 (`random.Random(20261030).sample(["T1", ..., "T6"], 2)` gives T2 and T5) and compares every quote of these tools with the PDF text.
   ```
   python3 quote_check.py --pack <coding package> --manifest ../evidence_pack/manifest.csv --out qcheck --sheets sheets/coding_*.csv
   ```
   Output: `quote_check.csv` (one row per quote) and `quote_check_summary.txt` (per rater: checked, not found, share, flags for more than 5% not found and for declared AI use). Quotes marked "not found" are checked by hand before the counts are reported, because the PDF text layer can differ from what is shown on screen. The normalisation ignores only layout and typography (whitespace, line-end hyphens, curly quotes, dashes, case), never words. The form writes "p. " before the page field, so a rater who types "p.1" gives the location "p. p.1". Since 7 December 2026 the page is read from both forms (before that, such quotes were wrongly reported as on a wrong page). Fixed when one of three sheets had arrived, before the check was run on all sheets.

2. **Agreement** (before any discussion).
   ```
   python3 agreement.py --author <rater_id of the codebook author> --out results sheets/coding_*.csv
   ```
   Output: `agreement_summary.csv` (Krippendorff's α ordinal with bootstrap CI, Gwet's AC1, percent agreement, for all raters and without the author, pooled, per group and per tool, and the sensitivity measures), `disagreements.csv`, `disagreements_per_item.csv`, `code_counts.csv`. If the quote check flags a rater, run it again without that rater's sheet.

3. **Reconciliation**, steps 2 to 8.
   ```
   python3 reconcile.py lists   --out recon --sheets sheets/coding_*.csv
   python3 reconcile.py resolve --out recon --sheets sheets/coding_*.csv --answers recon/returned/*.csv
   python3 reconcile.py final   --out recon --sheets sheets/coding_*.csv --answers recon/returned/*.csv --decisions recon/adjudicator_decisions.csv
   ```
   - `lists` writes `recon/lists/list_rater_<id>.csv` for each rater: their own cells (tool, item and column) that are not unanimous, with the other raters' codes, quotes and locations, without rater letters, plus `README.txt` with instructions (LV and EN). The rater fills in `new_code`, `reason` (missed passage, misread anchor or unclear rule) and `rule`, and returns the file.
   - `resolve` applies the returned lists (one change per cell), then unanimity (step 4) and strict majority (step 5, not with two raters). It writes `adjudicator_list.csv`: the remaining cells with the proposed codes in a seeded random order, each with its quotes, without who proposed it. The adjudicator fills in `decision`.
   - `final` checks every decision against the proposed codes and writes `final_codes.csv` (one row per cell), `final_scores_wide.csv` (one row per tool and item with the three final columns), `change_log.csv` (tool, item, column, rater, old code, new code, step, reason, rule) and `reconciliation_summary.txt` (share of changed cells, share of changes between adjacent codes). A cell without a decision is reported as unresolved with its lowest and highest proposed code (step 7).

   **Deviation of 7 December 2026 (see `codebook/FREEZE.md`).** The rater round (step 3) is not carried out. `lists` is not used, and `resolve` and `final` are run without `--answers`. The summary reports, for each score column, the cells where a majority 0 outvoted a rater who gave 1 or 2 with a quote.

   A cell is one tool, one item and one score column. All three columns (`score`, `score_without_U`, `score_D0_only`) go through the same steps, because every value that enters the results is resolved by the same predefined process (PRISMA 2020, item 9: Page et al. 2021, doi:10.1136/bmj.n160). C1 and C2 have only `score`. The summary also lists final values where fewer sources give a higher score. They are reported, not changed.

## Tests

```
python3 test_agreement.py                         # α and AC1 against Krippendorff's worked example, krippendorff and irrCAC
python3 tests/test_pipeline.py --pack <coding package>   # all three scripts on synthetic sheets
```

`tests/make_synthetic.py` writes three (or two) sheets in the form's format. With `--pack`, quotes of T2 and T5 are real lines from the PDFs, with a known number of invented quotes, wrong pages and wrong documents per rater. The pipeline test checks that the quote check finds exactly the planted errors, that the reconciliation lists, the adjudicator list and the final statuses match an independent computation, and that invalid answers and decisions are refused.
