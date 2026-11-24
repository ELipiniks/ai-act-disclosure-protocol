# Freeze record, codebook v1.2

Frozen on 24.11.2026 before independent coding. Nothing in these files changes during coding. A problem found then is logged for a later version (codebook section 1, Status).

| What | Value |
| --- | --- |
| Codebook text | `codebook/codebook_v1.2.md`, SHA-256 `f7e112e019a3abbe802002347d3b9f87f412c2548b58a7857335eaaee3d6a02b` |
| Live document | revision 198 of the codebook document, identical to the text above except the byline |
| Exported PDF (in the coding package) | `kodu_gramata_v1.2.pdf`, SHA-256 `55ede4f02b7c9476d7dbbffa67efef38d5b4d15506ff6dc79cbd6a513d499824`, 16 pages, copy in `codebook/` |
| Raters' form (in the coding package) | `kodesanas_riks_v1.2.html`, SHA-256 `b2bec450fb93a9a717b9450c02baae06459660d99aa28c853b5b42579b6da6d2` |
| Form in this repository | `form/kodesanas_riks_v1.2.html` (built with `--anonymous --examples`), SHA-256 `2d66aae6fd080f2f67bbd0abd6c1f91ec0c3ad3f855ee4cb6b8ccaec5260140e` |
| Coding package checksums | `SHA256SUMS.txt` of `kodesanas_paka_T1-T6`, 84 files, SHA-256 `17db19341de1f6751f0658ccd92168c1087293423d9782c467732b9a1592c0ab` |
| Coding package archive | `kodesanas_paka_T1-T6_2026-11-24.zip`, SHA-256 `21ef2faa610f26d5bff14b7fd373c4b899cc9e7d48afc8d4e084e1353e8116f9` |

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

## Form interface (24.11.2026, before the freeze)

The form was made simpler for raters with little computer experience. Items, anchors, scores, rules, validation and the coding sheet did not change.

- A fixed "Open PDF" button on the right edge of the screen opens the PDF viewer. The PDF button in the top bar is gone.
- Plain words on the start screen, the tool intro and the question screen. Rule codes such as (R2, R7) are shown after the sentence in grey. A short "How to answer a question?" list is open on the first questions.
- The start screen says that each tool has its own PDFs, that the rater can open and search all of them, and that evidence from any of them counts. It recommends starting with the official product documentation (D0). In the PDF list of each tool the D0 files are marked with a star and listed first, and the other files follow under a heading that says they count too. This follows codebook section 3, where D0, D1 and U all count as disclosure.
- "Backup" is now "Save to file", with "Download progress (file)" and "Load progress from a file". A reminder bar asks for a progress file after 5 answers, and again after 10 more answers or 30 minutes with new answers. The end screen of each tool offers the download too.
- The start screen no longer lists the rule on AI tools. The rule stays in codebook section 2 step 4 and in `README.txt` of the package, and the last step of each tool still asks whether an AI tool was used.
- `README.txt` of the package names the new buttons.

## Checks before the freeze

- Browser test of the raters' form (`form/tests/test_form.py`, Chromium, placeholder PDFs): 63 of 63 checks passed. It covers the start screen, the "Open PDF" button, the starred D0 files, the grey rule codes, validation, the 40-word warning, the page field, CONTRADICTION, NA, flag G, the follow-up questions for D1 and U quotes, the reminder bar, `_DRAFT` export, reload, download and load of a progress file, the CSV (222 rows, 21 columns, byte order mark), the check code (SHA-256 of the file), Latvian and English, and no console errors.
- `analysis/test_agreement.py` and `analysis/tests/test_pipeline.py` pass. `agreement.py` reads three sheets exported by the form.
- Every PDF the form lists is in the package (80 of 80), and `sha256sum -c SHA256SUMS.txt` gives 84 of 84 OK, also after unpacking the archive.
- Not tested: Chrome on macOS with the package in Downloads, and Edge on Windows.
