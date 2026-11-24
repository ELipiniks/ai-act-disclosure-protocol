# Freeze record, codebook v1.2

Frozen on 24.11.2026 before independent coding. Nothing in these files changes during coding. A problem found then is logged for a later version (codebook section 1, Status).

| What | Value |
| --- | --- |
| Codebook text | `codebook/codebook_v1.2.md`, SHA-256 `f7e112e019a3abbe802002347d3b9f87f412c2548b58a7857335eaaee3d6a02b` |
| Live document | revision 198 of the codebook document, identical to the text above except the byline |
| Exported PDF (in the coding package) | `kodu_gramata_v1.2.pdf`, SHA-256 `55ede4f02b7c9476d7dbbffa67efef38d5b4d15506ff6dc79cbd6a513d499824`, 16 pages, copy in `codebook/` |
| Raters' form (in the coding package) | `kodesanas_riks_v1.2.html`, SHA-256 `61ef78739e3c323bf55725b240fcff13443971975e9d7a55a2d9b9298a2581fd` |
| Form in this repository | `form/kodesanas_riks_v1.2.html` (built with `--anonymous --examples`), SHA-256 `118fe816fb45455eb5fad73d134bee493f4566e4db4b701d13e9a0ceccc3a7fb` |
| Coding package checksums | `SHA256SUMS.txt` of `kodesanas_paka_T1-T6`, 84 files, SHA-256 `0587cba6fe6d7bd8546579ad4fa63c939d22fd29a670eb0b5d389da5ce0f8c3a` |
| Coding package archive | `kodesanas_paka_T1-T6_2026-11-24.zip`, SHA-256 `29144956f107383b9cbebbc474ecaad65dd522465f557f87fe0d5e558745881f` |

The 80 evidence PDFs and `atsaucei/manifest.csv` are unchanged from the package of 29.10.2026. Only `README.txt`, the form and the codebook PDF changed.

## What changed from version 1.1

Decision D6 (24.11.2026), six rule clarifications.

1. R2. G8.2, G8.3 and G8.6 are product-level items. For G8.2 a process for all of the provider's AI products counts when the material says it covers this product.
2. G4.1. Score 2 needs an accuracy metric for the output of each AI component in the list (R7).
3. G3.3. NA with several components. Components the provider says do not change are left out when R7 is applied.
4. R9. For G4.4 the "no measure gives 1" rule applies only when the provider does not say what happens on failure.
5. G8.6. A statement that the system is not high-risk counts without mentioning the declaration. A statement about all products counts when it covers this product.
6. Section 1. A component acts only when the provider explicitly states that its output triggers an action, also through a non-AI module. Customer-configured automation that enforces recommendations does not make it act.

Decision D5 (24.11.2026). The eight worked examples are in section 11 and in the Rules panel of the form (`--examples`). The CSV column `lang` is not used (`--lang-field` off), so the coding sheet keeps its 21 columns.

The raters' form is built from these sources without `--anonymous`, with the adjudicator's name and title (`--adjudicator`, `--adjudicator-lv`). `build.py` stops if the 35 items in `form/src/data.json` differ from the codebook text.

## Checks before the freeze

- Browser test of the raters' form (`form/tests/test_form.py`, Chromium, placeholder PDFs): 43 of 43 checks passed. It covers validation, the 40-word warning, the page field, CONTRADICTION, NA, flag G, the follow-up questions for D1 and U quotes, `_DRAFT` export, reload, backup and restore, the CSV (222 rows, 21 columns, byte order mark), the check code (SHA-256 of the file), Latvian and English, and no console errors.
- `analysis/test_agreement.py` and `analysis/tests/test_pipeline.py` pass. `agreement.py` reads three sheets exported by the form.
- Every PDF the form lists is in the package (80 of 80), and `sha256sum -c SHA256SUMS.txt` gives 84 of 84 OK, also after unpacking the archive.
- Not tested: Chrome on macOS with the package in Downloads, and Edge on Windows.
