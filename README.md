# Replication package: AI Act information disclosure of AI-based inter-service defences

**Status:** frozen on 24.11.2026, before independent coding. The frozen state is the commit tagged `freeze-2026-11-24b`, and `codebook/FREEZE.md` records it. The older tag `freeze-2026-11-24` marks an earlier commit of the same day, before the form changes and decision D7, and is not the frozen state. After that tag, the files in `codebook/`, `form/`, `sample/` and `evidence_pack/` do not change, and problems found during coding are logged for a later version.

## Contents

| Path | Content |
| --- | --- |
| `codebook/codebook_v1.2.md` | Coding protocol: scope, frozen AI component list, procedure, sources and tiers, scores and flags, decision rules R1 to R13, the 35 items with anchors, coding sheet, reconciliation and agreement plan |
| `codebook/FREEZE.md`, `codebook/kodu_gramata_v1.2.pdf` | Freeze record of version 1.2 (24.11.2026): hashes of the codebook, its PDF, the forms and the coding package, and what changed from version 1.1 |
| `form/kodesanas_riks_v1.2.html` | Offline rater form (Latvian by default, English toggle). It must sit next to the tool folders of the evidence pack to show the PDFs |
| `form/tests/` | Browser test of the form on a copy of the package with placeholder PDFs: `python3 make_test_pack.py FORM.html OUT` then `python3 test_form.py OUT` |
| `form/src/` | Form sources. Build: `python3 build.py CODEBOOK.md OUT.html [--anonymous] [--examples] [--pdf-base=../]`. The published form is built with `--anonymous --examples` (eight worked examples in the Rules panel, codebook section 11). The raters' package is built without `--anonymous` and with `--adjudicator=` and `--adjudicator-lv=` (name and title). `--lang-field` (a CSV column `lang`) is not used. The build stops if the form items differ from the codebook text |
| `sample/PROTOCOL_population_v2.md` | Population frames, inclusion criteria, autonomy levels and selection rule |
| `sample/population_2026-10-25.csv` | Screened population (407 rows) with criteria, levels, verbatim quotes and popularity |
| `sample/README.md` | Step-by-step reproduction of the search, the two screening stages, the merge and the selection |
| `sample/scripts/`, `sample/data/`, `sample/screening/` | Search, README fetch, documentation grep, stage-1 filter, merge and post-merge edit scripts, with the archived search responses and all screening files |
| `evidence_pack/evidence_pack_urls.csv` | URL, tier, access and notes for every document of the evidence pack |
| `evidence_pack/manifest.csv` | File name, save date, size and SHA-256 of every saved file |
| `evidence_pack/make_manifest.py` | Script that produced the manifest |
| `analysis/` | Quote check, agreement and reconciliation scripts with tests on synthetic sheets, fixed before coding (see `analysis/README.md`) |

## Evidence pack files

The saved provider documents (PDF) are not in this repository, because the rights to redistribute them were not checked. Each document can be retrieved from its URL. `manifest.csv` gives the SHA-256 of the exact copy the raters used. Rows for C0 belong to a calibration tool that was dropped before coding and are kept only for completeness.

## Added after coding

Coding sheets and the outputs of the scripts in `analysis/`.
