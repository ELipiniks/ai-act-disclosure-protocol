# Gartner CNAPP, CWPP, API protection screening

Source: chat record of the screening session, 25 October 2026 (turn 365). Agent tool call, subagent_type=general-purpose, run_in_background=true.
The text below is the prompt verbatim.

---

You are screening commercial security products for a peer-reviewed paper (ENASE 2027) on EU AI Act transparency of AI-based inter-service defences. Accuracy matters more than coverage: never invent a number, quote or URL. If you could not verify something, write UNCLEAR or NOT VERIFIED.

READ FIRST (local files):
- Protocol (criteria, levels, output columns): /tmp/claude-0/-home-claude/4253e924-059c-5540-8087-4e3e713a7310/scratchpad/izlase/PROTOCOL_population_v2.md  — follow it exactly.
- Earlier screening data you may reuse as a starting point (re-check anything you reuse, the I3 criterion is now stricter): /tmp/claude-0/-home-claude/4253e924-059c-5540-8087-4e3e713a7310/scratchpad/izlase/C_populacija_25-10.csv and /tmp/claude-0/-home-claude/4253e924-059c-5540-8087-4e3e713a7310/scratchpad/izlase/R3_riki_18-10.csv

YOUR SCOPE: Gartner Peer Insights markets (find exact market URLs under https://www.gartner.com/reviews/market/...):
1. Cloud-Native Application Protection Platforms (CNAPP)
2. Cloud Workload Protection Platforms (if this market still exists; if retired or merged, say so with evidence)
3. API Protection (the market Gartner uses for API security products)

For each market:
a) Quote Gartner's market definition (verbatim sentences on what traffic or workloads it covers) and decide whether it meets the frame rule in protocol section 2 (explicitly covers traffic inside the environment: east-west, internal, lateral, between workloads). Record the URL. Even if the market definition does NOT meet the frame rule, still screen the listed products (the product-level I3 evidence decides inclusion) but mark the frame verdict clearly.
b) List every product visible on the market page with its "(N Ratings)" count and position (1 = most ratings). Record the sort order the page uses.
c) For EVERY listed product, screen it against I1–I4 and E1–E4 using the vendor's own public pages (product page, docs, datasheet). Find: what the product does, which component is AI/ML, what the AI takes as input, what happens with its output, the human role, whether docs are public / free registration / contract. Assign level K1a/K1b/K2/K3/K0 with a verbatim quote and URL (protocol section 5). For I3 you need an explicit quote that the AI component analyses or acts on internal / east-west / service-to-service / workload network traffic or internal API calls. CNAPP posture or vulnerability AI (misconfiguration, code scanning, AI-SPM, chat assistants over posture data) fails I3 unless the AI component itself works on runtime communication between workloads. API products that protect only externally exposed APIs at the edge fail I3; API products whose AI explicitly covers internal/east-west API traffic pass.
d) If a product has more ratings in another market, record that.

Specific products to check carefully because they were in earlier rounds: Palo Alto Cortex Cloud / Prisma Cloud runtime (container network ML), Upwind, CrowdStrike Falcon Cloud Security, Sysdig (Sage, ML policies), FortiCNAPP (Lacework Polygraph), SentinelOne Singularity Cloud, Trend Vision One, Wiz Defend, Orca, Aqua, Akamai API Security (ex-Noname), Traceable / Harness, Salt Security, Cequence, Imperva API Security, Wallarm.

Practical notes: WebFetch returns a summary from a small model, not the raw page, so ask it explicitly for verbatim sentences and mark quotes you could not get verbatim as "SUMMARY-NOT-VERBATIM". Gartner pages load without login. Do not use G2. Budget: about 80 tool calls. Prioritise: definitions and product lists first, then screening in order of rating count.

OUTPUT:
1. CSV with exactly the columns in protocol section 8 (frame = "GPI:<market name>"), one row per product per market, written to /tmp/claude-0/-home-claude/4253e924-059c-5540-8087-4e3e713a7310/scratchpad/izlase/com/C_cnapp_cwpp_api.csv
2. A short markdown note at /tmp/claude-0/-home-claude/4253e924-059c-5540-8087-4e3e713a7310/scratchpad/izlase/com/C_notes.md with: market definitions and frame verdicts, sort order, blocked or unverified items, borderline cases needing a human decision.
3. Your final reply: a compact summary (under 300 words): per market, frame verdict; counts included per level; the top included product per level with ratings and position; main blockers.
