# Prompts of the AI-assisted population screening (25 October 2026)

The population was pre-screened by an AI assistant (Claude, Anthropic), which ran the screening as general-purpose sub-agents. Each file in this folder contains, verbatim, the task prompt given to one sub-agent. The prompts are copied from the chat record of the screening session; the turn number is given in each file.

| File | Task | Output in this package |
|---|---|---|
| 01_C_preliminary_population.md | Preliminary re-screen with a widened inter-service criterion (morning of 25.10). The criterion was narrowed again the same day, and the output was used only as a starting point that the later agents had to re-check. | not part of the population table |
| 02_B_ndr_mseg_idps.md | Gartner Peer Insights markets NDR, Network Security Microsegmentation, IDPS | `screening/com/B_ndr_mseg_idps.csv`, `B_notes.md` |
| 03_C_cnapp_cwpp_api.md | Markets CNAPP, CWPP, API Protection | `screening/com/C_cnapp_cwpp_api.csv`, `C_notes.md` |
| 04_D_fw_siem_xdr_prior.md | Markets Network Firewalls, SIEM, XDR and tools from earlier rounds | `screening/com/D_fw_siem_xdr_prior.csv`, `D_notes.md` |
| 05_OSS_stage2_batch1.md | GitHub repositories, stage 2, batch 1 (56 repositories) | `screening/oss/stage2_batch1_result.csv` |
| 06_OSS_stage2_batch2.md | GitHub repositories, stage 2, batch 2 | `screening/oss/stage2_batch2_result.csv` |
| 07_E_commercial_followup.md | Follow-up of the rows left UNCLEAR in the two in-frame markets | `screening/com/E_followup.csv`, `E_notes.md` |

Notes:
- The paths in the prompts point to the assistant's working folder. The files they name are in this package: `PROTOCOL_population_v2.md` is `sample/PROTOCOL_population_v2.md` (the reference to the predecessor paper was anonymised for review), and the batch, CSV and notes files are under `sample/screening/`.
- Stage 1 (AI term filter on 233 repositories) was a script, not an AI step: `scripts/stage1_filter.py`.
- The 28 excluded candidates that could have replaced a selected tool were validated by the first author, with the assistant showing the quotes and links: `screening/validation_28_candidates_lv.md` (the record of 25 October 2026, in Latvian; the name of the first author is removed for review).
