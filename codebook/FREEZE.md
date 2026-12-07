# Freeze record, codebook v1.2

Frozen on 24.11.2026 before independent coding. The frozen state is the commit tagged `freeze-2026-11-24b`. The tag `freeze-2026-11-24` points to an earlier commit of the same day (`ae6ccc9`), before the form interface changes and decision D7, and is not the frozen state. Nothing in these files changes during coding. A problem found then is logged for a later version (codebook section 1, Status).

| What | Value |
| --- | --- |
| Codebook text | `codebook/codebook_v1.2.md`, SHA-256 `79260b95ae40fbfa7a1dcf74a8d3777f196bafb9330dde01bfdfb7a469d3e615` |
| Live document | revision 203 of the codebook document, identical to the text above except the byline |
| Exported PDF (in the coding package) | `kodu_gramata_v1.2.pdf`, SHA-256 `45e0eedf0e2962f0c07fbff9aa7cb07bae271c7ed9c1d289c0db7192840267f5`, 16 pages, copy in `codebook/`, rendered from the markdown with the same style as the first export |
| Raters' form (in the coding package) | `kodesanas_riks_v1.2.html`, SHA-256 `39fe1a840d3ea763d3eb93df6d1fa4dd8651023735aefafc1363022baf800b3d` |
| Form in this repository | `form/kodesanas_riks_v1.2.html` (built with `--anonymous --examples`), SHA-256 `2d98339a0f1c179f4429fdfa9d527c79800b23a79bafc3d7e7b6745f9e447c61` |
| Coding package checksums | `SHA256SUMS.txt` of `kodesanas_paka_T1-T6`, 84 files, SHA-256 `3cf74dec9ef326436833aaa1df766f915c07935fc7887928ea110397f85acebe` |
| Coding package archive | `kodesanas_paka_T1-T6_2026-11-24.zip`, SHA-256 `5b82b8ffda2787d70f84ad136e0e65de6a1c9690f820b5c545cbe000fa396b21` |

The 80 evidence PDFs and `atsaucei/manifest.csv` are unchanged from the package of 29.10.2026. Only `README.txt`, the form and the codebook PDF changed.

## What changed from version 1.1

Decision D6 (24.11.2026), six rule clarifications.

1. R2. G8.2, G8.3 and G8.6 are product-level items. For G8.2 a process for all of the provider's AI products counts when the material says it covers this product.
2. G4.1. Score 2 needs an accuracy metric for the output of each AI component in the list (R7).
3. G3.3. NA with several components. Components the provider says do not change are left out when R7 is applied.
4. R9. For G4.4 the "no measure gives 1" rule applies only when the provider does not say what happens on failure.
5. G8.6. A statement that the system is not high-risk counts without mentioning the declaration. A statement about all products counts when it covers this product.
6. Section 1. A component acts only when the provider explicitly states that its output triggers an action, also through a non-AI module. Customer-configured automation that enforces recommendations does not make it act.

Decision D7 (24.11.2026). R1 allows at most three quotes per cell, while R7 needs the anchor met for every AI component, and T1 has five components and T4 four. R7 now says that when the quotes a cell allows are not enough, the rater quotes as many components as the cell allows and gives the doc_no and the page or heading for each of the other components in the justification. R1 points to R7, the justification row in section 10 says so, and the Status paragraph counts seven clarifications. The coding sheet keeps its 21 columns.

Decision D5 (24.11.2026). The eight worked examples are in section 11 and in the Rules panel of the form (`--examples`). The CSV column `lang` is not used (`--lang-field` off), so the coding sheet keeps its 21 columns.

The raters' form is built from these sources without `--anonymous`, with the adjudicator's name and title (`--adjudicator`, `--adjudicator-lv`). `build.py` stops if the 35 items in `form/src/data.json` differ from the codebook text.

## Form interface (24.11.2026, before the freeze)

The form was made simpler for raters with little computer experience. Items, anchors, scores, rules, validation and the coding sheet did not change.

- A fixed "Open PDF" button on the right edge of the screen opens the PDF viewer. The PDF button in the top bar is gone.
- Plain words on the start screen, the tool intro and the question screen. Rule codes such as (R2, R7) are shown after the sentence in grey. A short "How to answer a question?" list is open on the first questions.
- The start screen says that each tool has its own PDFs, that the rater can open and search all of them, and that evidence from any of them counts. It recommends starting with the official product documentation (D0). In the PDF list of each tool the D0 files are marked with a star and listed first, and the other files follow under a heading that says they count too. This follows codebook section 3, where D0, D1 and U all count as disclosure.
- "Backup" is now "Save to file", with "Download progress (file)" and "Load progress from a file". A reminder bar asks for a progress file after 5 answers, and again after 10 more answers or 30 minutes with new answers. The end screen of each tool offers the download too.
- On every question that is not product level, a box lists the tool's AI components by name, says that only information about them counts (R2) and, for several components, that a 2 needs information about each of them and a 1 is given when only some are covered (R7). For T1 and T4 it adds the D7 note on the three quote fields. The table with what each component does, its autonomy and whether it learns is folded under "What each component does".
- The start screen no longer lists the rule on AI tools. The rule stays in codebook section 2 step 4 and in `README.txt` of the package, and the last step of each tool still asks whether an AI tool was used.
- `README.txt` of the package names the new buttons.

## Checks before the freeze

- Browser test of the raters' form (`form/tests/test_form.py`, Chromium, placeholder PDFs): 68 of 68 checks passed. It covers the start screen, the "Open PDF" button, the starred D0 files, the AI components box, the D7 note, the grey rule codes, validation, the 40-word warning, the page field, CONTRADICTION, NA, flag G, the follow-up questions for D1 and U quotes, the reminder bar, `_DRAFT` export, reload, download and load of a progress file, the CSV (222 rows, 21 columns, byte order mark), the check code (SHA-256 of the file), Latvian and English, and no console errors.
- `analysis/test_agreement.py` and `analysis/tests/test_pipeline.py` pass. `agreement.py` reads three sheets exported by the form.
- Every PDF the form lists is in the package (80 of 80), and `sha256sum -c SHA256SUMS.txt` gives 84 of 84 OK, also after unpacking the archive.
- Not tested: Chrome on macOS with the package in Downloads, and Edge on Windows.

## Deviation after the freeze (7 December 2026)

Step 3 of the reconciliation (codebook section 10, also step 6 of section 2) is not carried out. The raters do not receive lists of their disputed cells and do not change any code after submitting. Reason: no further work can be asked from the raters before the submission deadline.

The decision was made when one of three sheets had arrived. That sheet had been checked only for completeness, quote locations and the check code. No codes had been compared and no agreement had been computed.

All other steps stay as frozen. Cells where all raters gave the same code are final. Otherwise a strict majority decides. If there is no majority, the adjudicator decides as in step 6. `reconcile.py resolve` and `final` are run without `--answers`.

Effect. A passage found by one rater only can be outvoted by two raters who did not find it, because information not found is scored 0 (R13). Step 3 was meant for this case. `reconciliation_summary.txt` therefore reports, for each score column, the number of cells where a majority 0 outvoted a rater who gave 1 or 2 with a quote. The paper reports this number and names the effect as a threat to validity.
