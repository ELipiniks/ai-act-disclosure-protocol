# Tool population and sample: how to reproduce

Snapshot date: 25 October 2026. The protocol is in `PROTOCOL_population_v2.md`, the result in `population_2026-10-25.csv` (407 rows).

GitHub search results change over time (stars, pushes, new repositories). A new run therefore gives slightly different numbers. The archived responses of the original run are kept, so every decision can be checked against the state of 25.10.2026.

## Open-source frame (GitHub)

1. **Search.** `scripts/run_search.py` runs the 34 fixed queries in `data/search/queries.txt` against the GitHub REST API (`search/repositories`). Every query gets the same filter `stars:>=50 archived:false fork:false pushed:>=2024-10-25`, results sorted by stars, up to 300 per query. The log with timestamps and result counts is `data/search/search_log.tsv`. No query reached the limit (largest: 48 results). 334 hits, 233 unique repositories (`data/repo_list.txt`).
   ```
   python3 scripts/run_search.py Q01 Q34
   ```
2. **README texts.** `scripts/fetch_readme.py` saves the README of every repository. The raw API responses, the merged repository list and the READMEs of the original run are in `data/gh_search_2026-10-25.tgz`.
3. **Documentation files.** `scripts/clone_docs.sh <owner/repo>` clones only the documentation files (`*.md`, `*.rst`, `*.adoc`, `*.txt`). `scripts/grep_docs.py` finds lines with AI/ML terms and writes `data/docs_ai_hits.json`. The commit of every clone is in `data/clone_heads.tsv`. For an exact repeat, check out that commit.
4. **Stage 1: AI/ML term filter.** A repository passes when an AI/ML term occurs in its description, topics, README or documentation files. 121 are excluded, 112 pass. `scripts/stage1_filter.py` applies the rule to the archived data and checks that it reproduces `screening/oss/stage1_excluded.csv`.
   ```
   python3 scripts/stage1_filter.py
   ```
5. **Stage 2: inclusion criteria I1 to I5.** The 112 repositories were screened against the criteria of the protocol (section 3) in two batches (`screening/oss/stage2_batch*.json` as input, `stage2_batch*_result.csv` as result, one verbatim quote per decision). The pre-screening was done with an AI assistant. Every decision that could change the sample (28 candidates) was verified by the author.

## Commercial frame (Gartner Peer Insights)

6. **Markets.** A market is in the frame when Gartner's own market definition covers traffic inside the environment (east-west, internal, lateral). In frame: Network Detection and Response and Network Security Microsegmentation, 20 most-rated products each (40 products). Other markets were checked and recorded as outside the frame. Files: `screening/com/` (B: in-frame markets, C and D: markets and tools outside the frame, E: follow-up checks), each with its notes.

## Population table and selection

7. **Merge.** `scripts/merge_population.py` merges all screening files into `population_2026-10-25.csv`. `scripts/apply_post_merge_edits.py` then applies 10 recorded cell edits from `screening/post_merge_edits.csv` (source check of the selected tools, and one candidate moved by the validation). The two steps reproduce the published table byte for byte.
   ```
   python3 scripts/merge_population.py && python3 scripts/apply_post_merge_edits.py
   ```
8. **Selection.** Per autonomy level (K1a acts, K1b recommends, K2 detects): the open-source tool with the most GitHub stars and the commercial tool with the best position by number of ratings in its market. Stars and ratings are never compared with each other.
