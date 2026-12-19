# OSS stage-2 screening batch 2

Source: chat record of the screening session, 25 October 2026 (turn 367). Agent tool call, subagent_type=general-purpose.
The text below is the prompt verbatim.

---

You are screening open-source GitHub repositories for a peer-reviewed paper (ENASE 2027) on EU AI Act transparency of AI-based inter-service security defences. Accuracy matters more than speed. Never invent a quote, number or URL.

READ FIRST: the protocol /tmp/claude-0/-home-claude/4253e924-059c-5540-8087-4e3e713a7310/scratchpad/izlase/PROTOCOL_population_v2.md (criteria I1–I5, exclusion codes E1–E4, levels K1a/K1b/K2/K3/K0, output columns). Follow it exactly.

INPUT (all local, already downloaded on 2026-10-25, work from these files, no web needed except where noted):
- Batch file: /tmp/claude-0/-home-claude/4253e924-059c-5540-8087-4e3e713a7310/scratchpad/izlase/oss/stage2_batch2.json — 56 repositories with GitHub metadata (stars, pushed_at, archived, licence, topics, description), head_sha, the path of the saved README (relative to /tmp/claude-0/-home-claude/4253e924-059c-5540-8087-4e3e713a7310/scratchpad/izlase/oss/), and `doc_ai_hits`: lines from the repository's documentation files (*.md, *.rst, *.adoc, *.txt) that contain AI/ML terms, as [file, line, text].
- These repositories passed a stage-1 term filter only (an AI/ML term appears somewhere). Many will fail at stage 2.

FOR EACH REPOSITORY decide, with evidence:
- I1: archived=false and pushed_at on or after 2024-10-25 (from metadata) → Y.
- I2: the project's own material attributes a function of the tool to ML/AI (not merely mentions AI in a changelog, a contributors note, a "not AI" statement, a list of links, an optional unrelated integration). "Anomaly detection" counts only if the method is ML (e.g. random cut forest, isolation forest, autoencoder, a trained model); statistical thresholds or heuristics alone are K0.
- I3: the AI component analyses or acts on communication inside the protected environment: network traffic, flows, packets, Zeek/Suricata logs, pod-to-pod / service-to-service / host-to-host / LAN / east-west traffic, internal API calls, DNS; or (for an assistant) works on network-derived security data from that environment. Edge-only (WAF / reverse proxy in front of the app, bot detection on public endpoints) = N. Host-only (processes, syscalls, files, malware) = E3. Protection of AI agents / LLM prompts = N unless its AI analyses network communication between services.
- I4: the repository itself is public → Y (note if docs are elsewhere).
- I5: a deployable tool with install or run instructions for live traffic or logs. N for: model-training code or notebooks on datasets (NSL-KDD, CICIDS, UNSW-NB15 etc.), paper artefacts, course/tutorial/learning repos, portfolios, awesome-lists, surveys, libraries/frameworks that are not security tools (use E2 for generic libraries).
- Level (only if I1–I5 all Y): K1a / K1b / K2 / K3 per protocol section 5, with a verbatim quote (copy exactly from the README or doc file, at most 40 words) and its location as a GitHub permalink: https://github.com/<full_name>/blob/<head_sha>/<path>#L<line> (for README use the README file name in the repo root if you can infer it, otherwise write README).
- Fill what_it_does, ai_function, ai_input, ai_output_action, human_role, docs_access, licence.
- pop_measure = "GitHub stars", pop_value = stargazers_count, pop_url = html_url, date_checked = 2026-10-25.
- frame = "GH-API-2026-10-25". oss = yes.
For failed repos you may leave the descriptive columns short, but always give the failing criterion and a one-line reason in notes (e.g. "I5 N: training notebooks on CICIDS2017").

Special attention: zeek/zeek, OISF/suricata, arkime/arkime, opnsense/core and other large network tools in this batch: check carefully whether their own docs attribute a function to ML/AI (core feature vs. third-party plugin vs. mention only). If a README is too thin to decide I2/I3 for a repository with ≥ 500 stars, you may open its GitHub page or docs site with WebFetch (budget: at most 15 web calls in total). Mark anything you could not decide as UNCLEAR with the reason.

OUTPUT: write CSV with exactly the protocol section 8 columns, one row per repository (56 rows), to /tmp/claude-0/-home-claude/4253e924-059c-5540-8087-4e3e713a7310/scratchpad/izlase/oss/stage2_batch2_result.csv (use Python csv module, UTF-8, quote all). Final reply under 250 words: counts by outcome (included per level, excluded per criterion), the included repositories with stars and level, and any borderline cases a human must decide.
