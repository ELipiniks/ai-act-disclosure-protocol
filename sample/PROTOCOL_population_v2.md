# Population protocol v2 (25.10.2026)

Paper: ENASE 2027, "Transparency Without a Standard: A Conformance-Readiness Assessment of AI-Based Inter-Service Defences Against EU AI Act Verification Requirements".
Goal of this step: a reproducible population of AI-based inter-service defences, ranked by popularity, so that 1 open-source and 1 commercial tool can be selected per autonomy level (K1a, K1b, K2).
Snapshot date D = 2026-10-25 (record the actual fetch date per row).

## 1. Scope definition (from the predecessor paper)

The predecessor paper (anonymized for review) uses the taxonomy of Haindl et al. 2024 (IEEE Access, doi 10.1109/ACCESS.2024.3406500). The thesis behind that paper (Sveggen 2024, FH St. Pölten, supervised by Haindl) defines:
"We define inter-service security as the ensemble of strategies, excluding edge-level security mechanisms, dedicated to safeguarding the connections and interactions between microservices."
Edge security there covers "end-user user authentication & authorization, rate limiting & throttling" and the API gateway at the edge.
Owner decision (25.10): any kind of communication counts (HTTP, gRPC, messaging, DNS, network flows, service-mesh telemetry), as long as it is communication inside the protected environment.

## 2. Candidate frames

- F-OSS: GitHub repository search via the GitHub REST API (search/repositories), fixed query strings (listed in `oss/queries.txt`), sorted by stars, run on date D. Raw JSON is kept.
- F-COM: Gartner Peer Insights market pages (https://www.gartner.com/reviews/market/...). A market is in the frame if Gartner's own market definition text explicitly covers monitoring, analysing or controlling network traffic inside the environment (east-west, internal, lateral, between workloads). Quote the definition. Products: those visible on the market page (top 20 by number of ratings). Record the sort used.
- Tools already known from earlier rounds (R3, C) that are not in either frame are listed as "outside frame" and are not ranked.

## 3. Inclusion criteria (all must hold)

- I1 Available: generally available on D, not end-of-sale or end-of-life, the AI component not removed. OSS: not archived, push or release in the 24 months before D (on or after 2024-10-25).
- I2 AI: the provider's own public material attributes a function of the component to machine learning or AI (machine learning, ML, AI, deep learning, neural network, LLM, generative AI, trained model, unsupervised or supervised model). Rules, signatures, heuristics or static thresholds without ML wording do not count (that is K0).
- I3 Inter-service: the provider's own material states that the AI component analyses or acts on communication inside the protected environment between services, workloads, containers, pods, VMs or hosts (east-west, internal, lateral, service-to-service, internal API calls, network flows or packets, DNS, mesh telemetry), or on network-derived security data from that environment (for an assistant: it works on NSM or network logs). Edge-only components (end-user traffic to the application at the perimeter: WAF, WAAP, bot management, edge DDoS, CDN) fail I3. An explicit quote is required. A generic "protects the network" without internal or workload traffic is UNCLEAR, not Y.
- I4 Public documentation: at least one provider page describing the component is readable without a contract, purchase or NDA. Free self-registration is acceptable (record it).
- I5 OSS only: a deployable tool (install or run instructions for live traffic or logs). Not a dataset, a model-training notebook, a course or thesis project, a paper artefact only, or a list ("awesome-*"). Basis: Kalliamvakou et al., "The promises and perils of mining GitHub" (MSR 2014; EMSE 2016): many repositories are personal or inactive.

## 4. Exclusion codes

- E1 help or documentation chatbot (not working on security data or traffic)
- E2 generic library or plugin that is not itself a security tool (counted through the host tool, e.g. OpenSearch AD via Malcolm)
- E3 endpoint-only (files or processes, no communication)
- E4 duplicate engine (same AI engine under two names, count once)

## 5. Level (K) of the AI component

The unit is an AI component together with what happens to its output. If a product has several AI components, classify the one that meets I3. If several meet I3, record each.
- K1a: AI output directly triggers a defensive action (block, isolate, quarantine, kill, drop, deny) without per-action human approval.
- K1b: AI proposes a concrete action or policy and a human approves it before it is applied.
- K2: AI only detects, scores, alerts or explains. Any response is separate human action or user-built automation.
- K3: AI is claimed but public material does not say what it does or what happens with its output.
- K0: no AI (fails I2).
If autonomy depends on configuration, use the highest documented autonomy and note the default.
Every K needs a verbatim quote with URL.

## 6. Popularity

- OSS: GitHub `stargazers_count` from the API on D (exact integer). Also record forks, pushed_at, licence.
- Commercial: Gartner Peer Insights number of ratings ("(N Ratings)") for the product entry, in the market where that product has the most ratings. Record market name, N, the product's position in that market by number of ratings (1 = most), URL, date. Note when the entry is a platform and the AI component is only part of it.
- Never mix stars and ratings. Do not use G2 (ToS).

## 7. Selection rule (applied after screening)

Per level K1a, K1b, K2: the OSS tool with the most stars, and the commercial tool with the lowest position number in its own market. Equal positions in different markets are broken by a seeded random draw (seed declared before the draw). K3 is counted and named, not coded.

## 8. Output columns (CSV, UTF-8, comma, quoted)

id, frame, tool, component, vendor, oss, licence, main_url, what_it_does, ai_function, ai_input, ai_output_action, human_role, docs_access, I1, I2, I3, I4, I5, excl_code, level, level_quote, level_url, ai_quote, ai_url, interservice_quote, interservice_url, pop_measure, pop_value, pop_market, pop_rank_in_market, pop_url, date_checked, notes

Values for I1–I5: Y, N, UNCLEAR, NA. Quotes are verbatim, at most 40 words each, copied from the page, never paraphrased. If WebFetch only gives a summary, mark the quote "SUMMARY-NOT-VERBATIM".
