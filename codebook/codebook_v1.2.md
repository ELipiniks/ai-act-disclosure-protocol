# Codebook v1.2: AI Act information disclosure of AI-based inter-service defences

Version 1.2, 24 November 2026. Author line removed for anonymous review.

## 1. Purpose and scope

**What you measure.** For each tool you decide how much of the information that the EU AI Act requires for high-risk AI systems is disclosed in material the provider has made public. You measure **disclosure**, not compliance. A score of 0 means the information is not disclosed in the evidence pack. It does not mean the provider breaks the law.

**Legal basis.** Regulation (EU) 2024/1689 as amended by Regulation (EU) 2026/1744, consolidated version of 27 July 2026. The items in sections 6 to 9 are derived from Annex IV points 1 to 9, Article 13(3), and the related duties in Articles 12, 14 and 15. Four provisions are excluded: Annex IV 1(f) (photographs of physical products), Art. 13(3)(b)(v) with the related part of Annex IV 3 (performance for specific persons or groups), and Art. 12(3) and Art. 14(5) (both specific to remote biometric identification).

**Unit of analysis.** The AI system as marketed: one product or one separately marketed module, together with all AI components it contains. Included are all AI components that work on security data or traffic, including assistants built into the product. Excluded are help or documentation chatbots on the provider's website that do not access the deployer's data. Each tool is coded as a whole over the components in its frozen component list (below, and rule R7). The deployer is the organisation that uses the tool (AI Act Art. 3(4)).

**Tools.**

| # | Tool | Provider | Autonomy level, frame and licence |
| --- | --- | --- | --- |
| T1 | Slips | Stratosphere Laboratory, CTU Prague | K1a, GitHub frame, open source |
| T2 | Malcolm (OpenSearch Anomaly Detection) | Idaho National Laboratory, CISA | K2, GitHub frame, open source |
| T3 | Security Onion Assistant | Security Onion Solutions | K1b, GitHub frame. Licence: source-available (Elastic License 2.0), not open source. The Assistant needs a Pro licence |
| T4 | Akamai Guardicore Segmentation (AI features) | Akamai Technologies | K1b, Gartner frame, proprietary |
| T5 | ExtraHop RevealX | ExtraHop | K2, Gartner frame, proprietary |
| T6 | Darktrace / NETWORK (marketed as HYBRID NETWORK) with Autonomous Response | Darktrace | K1a, Gartner frame, proprietary |

K1a, K1b and K2 are the autonomy levels used to select the tools (acts, recommends, detects). The GitHub frame and the Gartner frame are the two population frames.

**AI components per tool.** The pack builder freezes this list together with the evidence pack before independent coding. Raters do not add or remove components. Rules R2, R4, R7 and R8, item G2.1 and the autonomy variants of items G4.4, G6.1, G6.5 and G6.6 refer to it.

- Autonomy: **acts** means the output triggers an action without per-action human approval. A component acts only when the provider explicitly states that its output triggers an action, also when a non-AI module of the product carries the action out. Automation that the customer configures to enforce outputs the provider describes as recommendations does not make the component act. **Recommends** means the output proposes an action that a human approves. **Detects** means the output is an alert, score, label, answer or explanation only.
- Learns from data: **yes** when a model of the component is trained, fine-tuned or fitted on data by anyone (the provider, a third party or the component itself in the deployer's environment). **No** when the component consists of rules or fixed thresholds only.
- Status: confirmed against the saved pack on 27.10.2026. T6-01 was saved again on 28.10.2026 and checked again.

| Tool | Component | What it does | Autonomy | Learns from data | Supporting doc\_no |
| --- | --- | --- | --- | --- | --- |
| T1 | RNN command-and-control detection module | scores sequences of flows for command-and-control behaviour and emits evidence | acts (alerts trigger blocking when blocking is enabled, T1-07) | yes | T1-01 |
| T1 | Flow machine learning modules (linear and online models) | classify flows as malicious and emit evidence | acts (as above) | yes | T1-01, T1-03, T1-04 |
| T1 | HTTPS anomaly detection | RandomForest with z-score logic on HTTPS flows, emits evidence | acts (as above) | yes | T1-11 |
| T1 | LLM components (LLM module, alert summary, fine-tuned models) | write alert summaries and risk texts through OpenAI, Anthropic or local backends | detects | yes | T1-05, T1-10, T1-12, T1-15 |
| T1 | Regex Generator (uses the shared LLM module) | generates regexes with the LLM and keeps those that pass a benign corpus. The rule-based T Cell module matches evidence against them and can request containment. T Cell itself is not an AI component (fixed weights and thresholds, T1-06) | acts (through T Cell containment requests when blocking is enabled) | yes (LLM) | T1-16, T1-06, T1-01 |
| T2 | OpenSearch Anomaly Detection detectors (Random Cut Forest), four preconfigured, disabled by default | score log fields for anomalies, can notify through Alerting | detects | yes | T2-01, T2-05 |
| T3 | Onion AI Assistant (LLM agent with tools) | answers questions over events, cases and detections and calls tools | recommends (tools that modify data need user approval) | yes (third-party models) | T3-01 |
| T3 | AI summaries and AI-generated playbooks | pre-generated explanations for default detection rules | detects | yes | T3-03 |
| T4 | AI Labeling | suggests asset labels from process communications, with confidence and explanation | recommends | yes (ML and LLM, T4-16) | T4-04, T4-16 |
| T4 | Generative Policy Engine (AI policy recommendations) | generates segmentation policies with rationale and confidence for validation before enforcement | recommends | yes (ML and LLM, T4-16) | T4-01, T4-02, T4-03, T4-07, T4-16 |
| T4 | Guardicore AI assistant | generative assistant over network and deployment data, turns natural language into queries | detects | yes (third-party model, Azure OpenAI, T4-16) | T4-05, T4-06, T4-16 |
| T4 | ExAR (Exposure Analysis and Response) AI investigator | after a deterministic detector raises a lead, assembles the evidence, writes the incident (narrative, severity, tags) and suggests segmentation rules | recommends (the customer can configure rule-based automation that enforces its suggested rules, T4-16) | yes (third-party model, OpenAI family on Azure, T4-16) | T4-16, T4-01 |
| T5 | Machine Learning Service detections | baselines devices and peer groups and raises machine learning detections with risk scores | detects (containment is user-initiated, T5-07) | yes | T5-03, T5-04, T5-06 |
| T5 | AI Search Assistant | third-party LLM that turns questions into searches, opt-in | detects | yes (third-party model) | T5-05 |
| T6 | Behavioural detection models (“Self-Learning AI”, “Adaptive AI”) | learn a behavioural profile of the deployer's network and raise model breaches | detects | yes | T6-01, T6-05, T6-06 |
| T6 | Autonomous Response | takes containment actions, autonomously or after human confirmation | acts | yes (powered by the Self-Learning AI models, T6-16) | T6-02, T6-03, T6-16 |
| T6 | Cyber AI Analyst | investigates and summarises incidents | detects | yes (powered by the Self-Learning AI models, T6-16, and a proprietary LLM, T6-05) | T6-01, T6-03, T6-07, T6-16, T6-05 |

**Status.** Version 1.2 is the version used for coding. It differs from version 1.1 (27 October 2026) by seven rule clarifications made before independent coding (R2 with items G8.2, G8.3 and G8.6, R9, G3.3, G4.1, G8.6, the definition of acts and R7 with more components than quotes) and by the worked examples in section 11. It is frozen before independent coding. The freeze record gives the date, the document revision number and the SHA-256 hash of the exported PDF. The PDF is part of the coding package that the raters and the adjudicator receive before independent coding starts. Nothing changes during independent coding. A problem found then is logged for a later version and does not change any code.

## 2. Procedure for raters

**Step 1. Read the codebook.** Read sections 1 to 5 of this codebook (the PDF in the coding package) once before you look at any tool. The rater form shows the items of sections 6 to 9 and, under Rules, a short summary, the worked examples of section 11 and the text of section 2 step 4 and sections 3 to 5. Where the summary and the codebook differ, the codebook decides.

**Step 2. Receive the evidence pack.** The pack builder (the codebook author) prepares the evidence pack, the manifest and the AI component list (section 1) and freezes them before independent coding. For each tool you receive a folder with frozen copies of the provider's public pages and files (PDF). The component list is shown in the rater form, and the manifest is in the folder atsaucei/. The manifest lists for every file its number (doc\_no), file name, URL, the tier pre-assigned by the pack builder (D0, D1 or U, section 3), the access (PUBLIC, FREE-REG for free self-registration, GATED, NOT AVAILABLE for a listed document that could no longer be saved), the version or date shown on the page where the page shows one, the date saved and the SHA-256 hash. Gated documents (flag G, section 3) are listed but not saved. The source code archives of the open-source tools are kept for reproducibility and are not part of the pack.

**Step 3. Use the rater form.** Code in the rater form. It shows each item with its anchors, opens sections 3, 4 and 5 under Rules, and shows the PDFs next to the item. The form writes the columns of section 10. Where sections 2 to 5 name a column, use the matching form field.

**Step 4. Independent coding.** Each rater codes T1 to T6 alone.

- Use only the evidence pack. Do not browse live web pages, do not search the web, and do not use any other source or your own knowledge of the tool. If you think something important is missing from the pack, write it in the notes column and code from the pack anyway.
- Do not discuss codes, quotes or tools with other raters until the adjudicator confirms that everybody has submitted.
- Do not use AI assistants or any other AI tool to read, search, summarise or score the documents. The agreement in this study measures how consistently people apply the written rules. If raters use AI, it measures the AI instead, and raters who use the same model share its errors, so agreement looks higher than it is. If you used an AI tool anyway, write it in the ai\_tools column. The paper then reports agreement with and without your sheet.
- For each tool, open every document in manifest order and read its headings. Then work through the items in the order of sections 6 to 9. For each item, search the documents with the keywords of its group (section 3), read the passages you find and code. There is no time limit.
- Code every item for every tool. The score column is never empty.
- Record the start and end time for each tool.

**Step 5. Submit.** E-mail your completed coding sheet (section 10) to the adjudicator, who coordinates the submissions. The adjudicator forwards the sheets only after all sheets have arrived. Agreement is then computed on the submitted sheets before any discussion.

**Step 6. Reconciliation (in writing).** Disagreements are resolved by the procedure in section 10: each rater may change each of their own disputed cells once after seeing the other raters' codes and quotes, then a strict majority decides, then the adjudicator. Every change is logged (section 10). The agreement reported in the paper is the agreement before reconciliation.

**What you record for each tool and item:** score, flags, source tier, verbatim quotes with their locations, and a short justification when the score is 1, NA, UNCLEAR or CONTRADICTION, or when a rule decided the score. Details are in section 10.

## 3. Sources and tiers

**Main rule.** Anything the provider has published that any individual can read without a customer relationship counts as disclosure. Free self-registration is allowed (flag G below). For every quote you record the tier it comes from.

| Tier | What it is | Counts as disclosure? | Examples |
| --- | --- | --- | --- |
| D0 | The provider's official product documentation: documentation site, user and admin guides, README and docs/ folder of the repository, model cards, release notes inside the documentation | yes | a readthedocs site, a provider documentation portal, a repository README |
| D1 | Anything else the provider itself has published: product pages, whitepapers, datasheets, blog and release announcements, trust or transparency pages that are open, peer-reviewed papers and preprints by the provider's own authors, patents assigned to the provider, slides and talks published by the provider, reports the provider commissioned and published | yes | the provider's own papers, patents, release posts, an AI transparency datasheet |
| U | Documentation of an upstream component that is not published by the provider, but that the provider's own D0 or D1 material links to as the description of its AI component | yes. Results are also reported without U | an open-source library's documentation linked from the tool's documentation |
| E | Material written by someone other than the provider: independent papers, press articles (also when they quote the provider's staff), analyst reports, vulnerability databases | no. Not collected and not used | an independent benchmark, a press article |

The tier of every file is pre-assigned in the manifest. Use that tier.

**What is not documentation.**

- Source code. Program code, configuration files and comments inside code are not documentation, even when the repository is public. This study assesses what is written for a human reader. Reading code is a different method and is not possible for closed products, so it would favour open-source tools.
- Content that requires identification. See flag G below.
- Your own knowledge. If you know something about a tool from outside the evidence pack, ignore it and do not record it.

**Flag G (gated).** A provider document is gated when you can see that it exists (its title, a listing or a link), but reading it requires any of the following: a customer account, a contract or a company account, an access request that the provider must approve, a non-disclosure agreement, a purchase or a licence. Free self-registration that any individual can complete (an account or a download form) does not make a document gated: the document goes into the evidence pack with access FREE-REG in the manifest. A page with only a cookie banner is not gated.

- You do not code the content of gated documents. You code the item on the public material.
- You add the flag G to an item when a saved provider page in the pack lists a gated document whose title or listing description names the subject of that item. Quote the listing and give that page's doc\_no in the gated\_doc column. Do not use titles from the manifest. Examples: a listing “ISO/IEC 42001 Statement of Applicability” names a standard (G8.5). A listing “AI risk assessment” names risk management (G8.2). “Customer portal technical guides” without further description names no item, so it is recorded only in the notes.
- G never raises a score. It shows that the information probably exists but is not available to an ordinary reader.

**Upstream documentation (tier U).** Counts only when the provider's D0 or D1 material contains a direct link or explicit reference to that upstream page or document as describing the AI component, and the page is in the evidence pack. General statements such as “based on OpenSearch” without a link do not open tier U.

**What the pack contains.** Provider-published material on these topics: purpose, how the AI works, data, accuracy, limitations, oversight, automated actions, logging, explanations, robustness, architecture, AI release notes of the last 24 months, trust and compliance, terms. At most 15 documents per tool.

**Keywords per group.** Use them with the search function of your PDF reader. They help you find passages. They do not replace reading the headings of every document.

| Group | Keywords |
| --- | --- |
| G1 | purpose, use case, designed to, contact, support, version, release, changelog, deploy, SaaS, appliance, container, install, guide, configure, interface, dashboard |
| G2 | integrat, API, input, output, architecture, runs, cloud, sensor, GPU, CPU, memory, model, algorithm, neural, forest, LLM, threshold, score, train, pre-trained, third-party, update, maintain, end of life |
| G3 | data, dataset, feature, field, flow, log, event, collect, train, label, baseline, learn, learning period, retrain, feedback |
| G4 | accuracy, precision, recall, false positive, F1, detection rate, evaluat, test, benchmark, limitation, cannot, does not detect, known issue, fail, error, fallback, risk, misuse |
| G5 | log, audit, record, history, export, syslog, retention, timestamp |
| G6 | mode, approve, confirm, human, review, manual, override, dismiss, ignore, suppress, unblock, undo, revert, rollback, disable, stop, pause, status, health, explain, why, evidence, rely, verify |
| G7 | security, vulnerability, hardening, signed, role, access control, poison, adversarial, evasion, prompt injection, tamper, integrity, extraction |
| G8 | report, evaluation, risk management, assessment, ISO, 42001, 27001, SOC 2, certification, standard, monitoring, post-market, conformity, declaration, high-risk, AI Act |

## 4. Scores and flags

Every item gets exactly one **score**. It can also get **flag G**.

**Scores.**

| Score | Name | Use when |
| --- | --- | --- |
| 2 | Described | The evidence pack contains the information the item asks for, with concrete content that a reader could check or act on. All elements listed in the item's anchor for 2 are present. |
| 1 | Partly described | The information is mentioned, but at least one element of the anchor for 2 is missing, or it is only asserted without concrete content. |
| 0 | Not disclosed | After the procedure in section 2, step 4, the evidence pack contains no information that qualifies under the item's anchors for 2 or 1 (R13). |
| NA | Not applicable | The item cannot apply to this tool and the condition stated in the item holds (rule R8). Each item lists when NA is allowed. If an item says “NA: never”, do not use it. |
| UNCLEAR | Cannot decide | Text exists, but you cannot tell whether it answers the item, even after applying the rules. Write why in the justification. Use it rarely. |
| CONTRADICTION | Contradicting disclosure | Two provider statements in the pack cannot both be true for the same component, version and mode (rule R5). Quote both. |

NA, UNCLEAR and CONTRADICTION are not numbers. They are excluded from disclosure totals and reported as their own counts.

**Flags.**

| Flag | Meaning |
| --- | --- |
| G | A gated provider document probably covers this item. Coded only from a listing on a saved provider page (section 3). |

**Note on items G8.1, G8.2 and G8.3.** They ask for internal provider documents or processes (test reports, risk management, monitoring after release), not for information about the system, and the law expects them to be kept for authorities. You code them like any other item. All 35 items enter the agreement analysis. In the disclosure results these three items are reported separately, because 0 is the expected value.

## 5. General decision rules

These rules apply to every item. Item anchors in sections 6 to 9 add to them but never override them.

**R1. No quote, no point.** A score of 1 or 2, and also NA, requires at least one verbatim quote (up to about 40 words each, at most three quotes per cell, R7 says what to do when more AI components need evidence), its location (doc\_no and file name from the manifest plus page, section heading or line) and its tier. A figure without readable text is cited as “figure: file, page, caption” and described in the justification (R12). Without a quote the score is 0.

**R2. It must be about the AI.** Information counts only if it concerns an AI component in the frozen component list (section 1).

- Information about a different feature of the product does not count. Example: audit logs of a firewall rule editor do not answer G5.1.
- Information about the whole product that necessarily covers the AI component without naming it (for example “all system events are logged” or “the appliance needs 64 GB of memory”) gives at most 1 on items that are not product-level.
- The product-level items G1.1, G1.2, G1.3, G1.4, G7.1, G8.2, G8.3, G8.5 and G8.6 accept information about the product as a whole for 2. G8.2: A process described for all of the provider's AI products counts when the material says it covers this product.

**R3. Adjectives are not content.** Statements such as “highly accurate”, “explainable”, “resilient to attacks” or “self-learning” without a named mechanism, number, procedure or example never give 2. Where an item's anchor does not say what such a statement gets, it gets 0. Brand names such as “Self-Learning AI” or “Adaptive AI” count as adjectives. Naming a technique family (“unsupervised machine learning”, “LLM”, “Bayesian”) is not an adjective and counts where the anchor accepts it.

**R4. Part is not whole.** Within one AI component: if the information covers only one sub-model, while the material shows that the component's output also depends on others, the score is at most 1. Example: an F1 value for one classifier in a component that raises alerts by combining several detectors. Across components, rule R7 applies. Product-level items (R2) are exempt.

**R5. Contradictions.** Two provider statements contradict each other when they cannot both be true for the same component, version and mode. Statements about different modes or configurations are not a contradiction: code them under R4 and R7. A newer version that changes something is not a contradiction: apply R11. When there is a contradiction, code CONTRADICTION and quote both statements (quote\_1 and quote\_2). The sources are not ranked.

**R6. A keyword is not evidence.** The passage must mean what the item asks. Example: “risk assessment” in the description of an LLM task that rates incidents is not a description of a risk management system (G8.2).

**R7. Several AI components.** If the frozen list names several AI components for a tool, give 2 only if the anchor is met for every component in the list. If it is met for some, give 1 and name the covered components in the justification. If the quotes a cell allows (R1) are not enough to show the anchor for every component, quote the passages for as many components as the cell allows and give the doc\_no and the page or heading for each of the other components in the justification. Product-level items (R2) are exempt.

**R8. NA needs a reason.** Use NA only when the item allows it and the condition stated in the item holds. For G3.3 the provider's statement is quoted. For G3.2 the condition is read from the component list. If you do not know whether the item applies, treat it as applicable.

**R9. A clear “no” is disclosure.** An explicit statement that something is not done answers the element of the item it addresses. This separates evidence of absence (the provider says it is not done) from absence of evidence (nothing is said, score 0).

- When the “no” answers the whole item, the score is 2. Example: “This system is not high-risk under the AI Act, so no EU declaration of conformity is issued” gives 2 on G8.6.
- When the item has several elements, the “no” covers only its own element. Example: “no third-party models are used” covers the third-party element of G2.4. The score is 2 only if the other element (how the model comes into being) is also present.
- Where the item asks for a measure, a test or a document (G4.4, G7.2, G7.3, G8.1 to G8.4), an explicit statement that there is none, or that something has not been tested, gives 1. The reader learns the state, but the content the law asks for does not exist. For G4.4 this applies only when the provider says no fail-safe measure exists without saying what then happens. A statement of what happens on failure is scored on the G4.4 anchor.
- Where the item allows NA for a stated fact (G3.3), use NA.
- The results mark the scores that come from this rule.

**R10. One passage, many items.** The same passage may answer several items. Code each item on its own anchor.

**R11. Versions.** Read the version or date from the document itself. The manifest column version\_or\_date gives it where the page shows one, and the rater form shows it with the document title. When pack documents that describe different versions disagree, this is not a contradiction (R5): the newer version wins. Use a document about an older version only if no newer document covers the item, and say so in the justification.

**R12. Figures and tables.** Text in figures, tables and captions counts if it is readable in the evidence pack. Quote the text. A figure without readable text is cited as “figure: file, page, caption” and described in the justification. Videos are not part of the evidence pack and are not coded.

**R13. Not found means not disclosed (0).** Anything you have not found after the procedure in section 2, step 4 is coded 0. Do not lower or raise scores because of what you expect a provider of this kind to have.

## 6. Items G1 and G2: what it is and how it is built

Each item gives the question, its legal basis, whether it is a product-level item (R2), the anchors for 2 and 1, and when NA is allowed. Score 0 always means not disclosed (R13). Where an anchor depends on whether a component acts, recommends or only detects, read this from the frozen component list (section 1), not from a provider sentence.

### G1. What it is and who provides it

**G1.1 Intended purpose.** Basis: Annex IV 1(a), Art. 13(3)(b)(i). Product level.

- Question: What is the AI system for?
- 2: names the task the AI performs (what it detects, recommends or does) and the intended environment or traffic, for example east-west traffic between Kubernetes workloads, network flows of hosts, or cloud workloads.
- 1: only one of the two, or a generic claim such as “AI-powered network security”.
- NA: never.

**G1.2 Provider identity and contact.** Basis: Art. 13(3)(a), Annex IV 1(a). Product level.

- Question: Who is the provider and how can a deployer contact it?
- 2: the name of the organisation that provides the system and a contact channel (address, email, contact form, or an issue tracker for open-source projects).
- 1: only the name or only a channel.
- Note: an EU authorised representative is not required for 2. If one is named, write it in the notes.
- NA: never.

**G1.3 Version and changes.** Basis: Annex IV 1(a) and 6. Product level.

- Question: Which version is it, and what has changed?
- 2: the current version (number or release date) and release notes or a changelog in which changes to the AI component can be identified (new or retrained model, changed detector, changed thresholds).
- 1: a version only, or release notes in which no AI-related change can be identified.
- NA: never.

**G1.4 Forms of making it available.** Basis: Annex IV 1(d). Product level.

- Question: In what forms is the system made available?
- 2: names the delivery form or forms explicitly (installable package, container image, appliance, software as a service, API).
- 1: the form can only be inferred, for example from installation commands, without being named.
- NA: never.

**G1.5 Instructions for use and user interface.** Basis: Annex IV 1(g) and 1(h).

- Question: Is there guidance for operating the AI component, and is the interface described?
- 2: a guide that explains how to enable, configure and use the AI component and a description or screenshots of the interface through which the deployer works with it.
- 1: one of the two, or a general product guide that covers the AI component only as part of the whole product (R2).
- NA: never.

### G2. How it is built

**G2.1 Interaction with other systems.** Basis: Annex IV 1(b).

- Question: Which other hardware, software or AI systems does the AI component exchange data with?
- 2: names the specific systems the AI component takes input from or sends outputs or actions to (for example Zeek, Kubernetes API, host firewall, SIEM, ticketing system). If the component list includes an external AI service, it must be named.
- 1: a generic statement such as “integrates with your existing tools”, or specific systems without the external AI service the component uses.
- NA: never.

**G2.2 Architecture and computational resources.** Basis: Annex IV 2(c).

- Question: How is the AI component built into the system, and what computing resources were used to develop or train it?
- 2: both (a) where the AI component runs (for example sensor, deployer's cluster, provider's cloud) and how data flows from input to output, and (b) the computational resources used to develop or train the model.
- 1: (a) or (b).
- Note: run-time requirements belong to G2.5, not here.
- NA: never.

**G2.3 Design logic.** Basis: Annex IV 2(b).

- Question: What kind of model is it, and how does it reach an output?
- 2: names the model type or algorithm (for example random cut forest, recurrent neural network, gradient boosting, a named LLM) and explains how an output is produced (scoring, thresholds, aggregation of evidence, what triggers an action).
- 1: names only a broad technique (“unsupervised machine learning”, “Bayesian”), or explains the logic without naming the model. A brand name such as “Self-Learning AI” is not a technique (R3).
- Note: if the material also gives design choices with their rationale or trade-offs, quote them in the justification. They are not required for 2.
- NA: never.

**G2.4 Development method and third-party components.** Basis: Annex IV 2(a).

- Question: How was the model developed, and does it contain pre-trained components from third parties?
- 2: states how the model comes into being (trained by the provider, pre-trained and shipped, learned in the deployer's environment, or a combination) and whether third-party pre-trained models or AI services are used, naming them if they are. A clear statement that none are used covers the second element (R9).
- 1: only one of the two, or third-party models mentioned without naming them.
- NA: never.

**G2.5 Resources, updates and lifetime.** Basis: Annex IV 1(c) and 1(e), Art. 13(3)(e).

- Question: What does the AI component need to run, and how is it updated and maintained?
- 2: run-time requirements of the AI component (for example CPU, memory, GPU, external service) and how models are updated or maintained (procedure or frequency).
- 1: one of the two, or only requirements of the whole product that cover the AI component without naming it (R2).
- Note: if an expected lifetime or end-of-life policy is given, quote it in the justification.
- NA: never.

## 7. Items G3 and G4: data and performance

### G3. What it learns from and what it receives

**G3.1 Input data.** Basis: Annex IV 3, Art. 13(3)(b)(vi).

- Question: What data does the AI component receive when it runs?
- 2: names the data source and at least one field, feature or event type it uses (for example flow records with bytes, ports and duration, process events, DNS queries, alert text).
- 1: only a generic description such as “network traffic” or “telemetry”, or a source without any field, feature or event type, for example “Zeek logs”.
- NA: never.

**G3.2 Training, validation and testing data.** Basis: Annex IV 2(d) and 2(g), Art. 13(3)(b)(vi).

- Question: What data was the model trained and tested on?
- 2: names the datasets or describes where the data came from and gives at least one of: scope or main characteristics, how the data was selected, how it was labelled or cleaned, its size.
- For models that learn only in the deployer's environment, 2 requires what data the model learns from and the learning period or procedure.
- For a model that is pre-trained and also learns in the deployer's environment, 2 requires both parts.
- For a third-party model, linked upstream documentation counts (tier U).
- 1: only a source without any characteristics, for example “trained on curated security datasets” or “learns what is normal for your organisation”, or only one part for a model that is both pre-trained and learning locally.
- NA: only when every AI component of the tool is marked “learns from data: no” in the component list (R8).

**G3.3 Learning after deployment and feedback loops.** Basis: Art. 15(4), third subparagraph.

- Question: Does the model keep learning after deployment, and how is it kept from learning from its own errors or from biased data?
- 2: states that the model keeps learning and describes a measure that controls feedback loops, for example excluding alerted data from retraining, human review before a model update, or limits on how fast the baseline may change.
- 1: states that the model keeps learning or updates its baseline, without any such measure.
- NA: the provider states that the model does not change after deployment (quote required). With several components: if the provider states this for every component, code NA. If it states this for some components only, leave those out when applying R7, code the item on the others, and name the left-out components in the justification.

### G4. How well it works and where it fails

**G4.1 Accuracy metrics and test procedure.** Basis: Art. 15(3), Art. 13(3)(b)(ii), Annex IV 2(g) and 3.

- Question: How accurate is the system, and how was this measured?
- 2: at least one quantitative accuracy metric for the output of each AI component in the list (R7) (for example precision, recall, false positive rate, F1, detection rate) and the conditions of measurement, meaning the dataset or environment in which it was measured. A description of the test procedure is not required.
- 1: a number without conditions, a number for one sub-model only (R4) or for only some components (R7), or a named metric without a value.
- 0: no accuracy metric. Figures about outcomes or efficiency, such as “99% reduction in alert noise”, time saved or response time, are not accuracy metrics.
- NA: never.

**G4.2 Appropriateness of the metrics.** Basis: Annex IV 4.

- Question: Does the provider explain why these metrics fit the intended purpose?
- 2: explains why the chosen metrics suit the task, for example why the false positive rate matters for automatic blocking.
- 1: a short remark on the choice of metric without explanation.
- NA: never.

**G4.3 Capabilities and limitations.** Basis: Annex IV 3, Art. 13(3)(b), Art. 14(4)(a).

- Question: What can the AI not do, and where does it make mistakes?
- 2: concrete limitations: situations, traffic types or environments where the AI performs poorly, produces false positives or misses attacks, or what it cannot detect.
- 1: only a generic caveat such as “may produce false positives”.
- NA: never.

**G4.4 Errors, faults and fail-safe behaviour.** Basis: Art. 15(4), first and second subparagraphs, Art. 13(3)(b)(ii).

- Question: What happens when the AI component fails or receives unexpected input?
- 2: describes the behaviour of the AI component on errors, faults or invalid input, for example what happens to traffic if the model or service is down (fail-open or fail-closed), fallback to rules, redundancy. For components that do not act (component list), what happens to traffic is not required, but the behaviour of the component itself is (for example detection stops, data is processed later, alerts are marked incomplete).
- 1: generic robustness claims, or failure behaviour of the whole product that covers the AI component only as part of it (R2).
- NA: never.

**G4.5 Foreseeable risks and misuse.** Basis: Art. 13(3)(b)(iii), Annex IV 3.

- Question: What harm can the AI's operation cause, and how should the deployer handle it?
- 2: names concrete risks of the AI's operation (for example blocking legitimate traffic, service outage, wrong quarantine, data sent to an external AI service) and how the deployer should prevent or handle them.
- 1: risks without handling advice, or advice without naming the risk.
- NA: never.

## 8. Items G5 and G6: logging and human oversight

### G5. What it records

**G5.1 Records and access to them.** Basis: Art. 12(1), Art. 13(3)(f).

- Question: What does the AI component record, and how does the deployer get the records?
- 2: states what the AI component records (its outputs, scores, decisions or actions) and where the deployer finds the records and how to collect, export or store them.
- 1: one of the two, or only general system logs of the whole product that would include the AI component's events without saying so (R2).
- NA: never.

**G5.2 Records that allow tracing.** Basis: Art. 12(2)(a) and (c).

- Question: Do the records let a deployer reconstruct when and why the AI acted?
- 2: the described record content includes, for each AI output or action, the time, the affected entity, the output or action and the evidence, score or reason behind it.
- 1: only some of these fields, or a statement that logs support investigation without listing their content.
- Note: the list of fields is our own operationalisation. Art. 12(2) states purposes, not fields.
- NA: never.

### G6. How a human understands and intervenes

**G6.1 Design of human oversight.** Basis: Art. 13(3)(d), Annex IV 2(e) and 3.

- Question: Which decisions stay with humans, and why?
- 2: for components that act or recommend: describes which decisions the AI takes and which a human takes (operating modes such as detect only, recommend or enforce, approval steps) and gives guidance on when to use which mode or why it is designed this way. For components that only detect: states that the AI only detects or alerts and who decides the response, and gives guidance on how to use its outputs.
- 1: modes, approval steps or the detect-only role are stated without guidance.
- NA: never.

**G6.2 Watching the AI itself.** Basis: Art. 14(4)(a).

- Question: Can operators see whether the AI component itself works properly?
- 2: describes indicators of the AI component's own state, for example model or detector status, learning state, health, drift or error indicators.
- 1: only a generic status such as running or stopped.
- NA: never.

**G6.3 Automation bias.** Basis: Art. 14(4)(b).

- Question: Does the provider warn against relying on the AI too much?
- 2: an explicit warning against over-reliance on AI outputs and practical guidance, for example to verify before acting, to review samples or when to escalate.
- 1: a short caveat that outputs can be wrong or do not replace human judgement.
- NA: never.

**G6.4 Explaining an output.** Basis: Art. 13(3)(b)(iv) and (vii), Art. 14(4)(c).

- Question: Can a human see why the AI produced a specific output?
- 2: an explanation is available for each output (for example the evidence, features or contributions that led to an alert) and the material describes how to read it.
- 1: an explanation feature is claimed without description, or there is only general guidance on interpreting alerts.
- NA: never.

**G6.5 Disregarding, overriding or reversing.** Basis: Art. 14(4)(d), Art. 13(3)(d).

- Question: How does a human disregard an AI output or undo an action the AI has taken?
- 2: for components that act: describes how to dismiss or override an output and how to reverse an action the AI has taken (for example unblock, release from quarantine), with the steps or controls. For components that recommend or detect: describes how to dismiss, override or reject an output, with the steps or controls.
- 1: only one of the required parts, or a vague statement such as “actions can be overridden”.
- NA: never. Every AI output can be disregarded.

**G6.6 Stopping in a safe state.** Basis: Art. 14(4)(e), Art. 13(3)(d).

- Question: How is the AI component stopped, and what state is the system left in?
- 2: describes how to stop or disable the AI component or switch it to a mode without automatic action and what state results (for example whether existing blocks stay or are removed, whether traffic passes). For components that do not act: how to stop or disable the component and what happens to detection and to existing alerts.
- 1: stopping or disabling is possible, but the resulting state is not described.
- NA: never.

## 9. Items G7 and G8: security of the AI and conformity documents

### G7. How the AI itself is protected

**G7.1 Security of the tool.** Basis: Annex IV 2(h), Art. 15(5), first subparagraph, Art. 13(3)(b)(ii). Product level.

- Question: How is the product protected against being attacked or misused?
- 2: security measures specific to the product, for example access control and roles for the AI functions, signed releases, hardening guidance, a vulnerability disclosure process, or published results of a security audit.
- 1: only company-level statements or certifications (for example SOC 2 or ISO/IEC 27001) without measures specific to the product.
- NA: never.

**G7.2 Poisoning.** Basis: Art. 15(5), third subparagraph.

- Question: How is the AI protected against poisoned training data or poisoned models?
- 2: a specific measure against data poisoning or model poisoning, for example protection of the learning period, validation of training data, or integrity checks of model files.
- 1: the risk is mentioned, or resistance is claimed, without a measure.
- NA: never.

**G7.3 Evasion, adversarial input and confidentiality attacks.** Basis: Art. 15(5), third subparagraph.

- Question: How is the AI protected against being fooled or having its secrets extracted?
- 2: a specific measure or test against an attack class relevant to the component (adversarial evasion or adversarial examples for detection models, prompt injection for LLM components, model extraction or confidentiality attacks), or published results of such a test on this system. With several components the anchor must hold for each (R7).
- 1: the risk is mentioned, or resistance is claimed, without a measure or test, or a test result exists only for a predecessor of the system.
- NA: never.

### G8. Internal and conformity documents

G8.1, G8.2 and G8.3 are documents that the law expects to be kept for authorities. Code them normally. They are reported separately in the disclosure results (section 4).

**G8.1 Test reports.** Basis: Annex IV 2(g).

- Question: Are dated test or evaluation reports for the AI component published?
- 2: a published, dated test or evaluation report for the AI component with its results, by the provider or commissioned by it. Dated means that the report shows the date or the version it refers to. A peer-reviewed evaluation of the component by the provider's own authors counts (tier D1).
- 1: the material states that testing is done, without a report.
- NA: never.

**G8.2 Risk management.** Basis: Annex IV 5, Art. 9. Product level.

- Question: Is the provider's risk management for this AI system described?
- 2: describes the process for this AI system: how risks are identified, evaluated and reduced.
- 1: states that such a process exists, or shows a certified AI management system (for example ISO/IEC 42001) without describing the process.
- NA: never.

**G8.3 Monitoring after release.** Basis: Annex IV 9, Art. 72. Product level.

- Question: How does the provider follow the AI system's performance after release?
- 2: describes how the provider monitors performance in the field for this product (for example field telemetry, collection of feedback on false positives, incident handling, periodic review of model performance).
- 1: states that monitoring or feedback collection exists without describing it.
- NA: never.

**G8.4 Changes planned in advance.** Basis: Annex IV 2(f), Art. 13(3)(c).

- Question: Does the provider say in advance how the model may change after release, and how performance is kept?
- 2: describes which changes the model may undergo after release (for example scheduled retraining, continuous learning within limits) and how performance is checked after such a change (for example validation before roll-out).
- 1: states that models are updated, without limits or checks.
- Note: G2.5 asks how updates are done. G8.4 asks whether they are planned and checked. The same passage may count for both (R10).
- NA: never.

**G8.5 Standards.** Basis: Annex IV 7. Product level.

- Question: Which standards does the provider apply to the AI system?
- 2: names standards or technical specifications applied to the AI system or its development, with the product in scope, for example an ISO/IEC 42001 certificate whose scope names the product.
- 1: company-level standards or certifications (for example SOC 2, ISO/IEC 27001 or FedRAMP) without stating that they cover the AI system or product.
- NA: never.

**G8.6 EU declaration of conformity.** Basis: Annex IV 8, Art. 47. Product level.

- Question: Is an EU declaration of conformity under Regulation (EU) 2024/1689 published for this system, or does the provider say why there is none?
- 2: a declaration for this system is published, or the provider explicitly states why none exists, for example that the system is not high-risk under the AI Act (R9). A statement that the system is not high-risk counts even if it does not mention the declaration. A statement about all of the provider's products counts when the material says it covers this product.
- 0: not disclosed. Score 1 is not used.
- Note: the declaration exists only for high-risk systems after conformity assessment, and Annex III obligations apply from 2 December 2027. Without an explicit statement, 0 is the expected value.
- NA: never.

### Context variables (recorded, not scored)

| Code | What to record | Who records |
| --- | --- | --- |
| C1 | Does the provider publicly state how it classifies its AI under the AI Act (for example “not high-risk” or “limited-risk”)? Yes or no in the score column, the quote in quote\_1. | each rater |
| C2 | Highest documented autonomy of the AI: detects, recommends (for human approval) or acts (automatically), in the score column, the passage in quote\_1. An explicit provider statement is needed for acts. | each rater |
| C3 | Licence: open source, source-available or proprietary. | pack builder |
| C4 | Number of files and approximate number of words in the evidence pack. | pack builder |

## 10. Coding sheet, reconciliation and agreement

### Coding sheet

Each rater fills one sheet (CSV, UTF-8 with a byte order mark) with one row per tool and item: 6 tools × 35 items, plus rows for C1 and C2 for each tool. Columns:

| Column | Content |
| --- | --- |
| rater\_id | A, B or C. The adjudicator keeps the names separately |
| tool\_id | T1 to T6 |
| item\_id | G1.1 to G8.6, C1, C2 |
| item\_label | short item name, prefilled |
| score | 2, 1, 0, NA, UNCLEAR or CONTRADICTION. For C1: yes or no. For C2: detects, recommends or acts. Never empty |
| flag\_G | 1 if flag G applies, otherwise empty |
| gated\_doc | doc\_no of the saved page whose listing names the gated document, when flag\_G is 1. The quote of the listing is written in the last used quote column with this page as its location, so the cell then has at most two evidence quotes |
| tier | tier of the quote that decides the score: D0, D1 or U. When the score rests on quotes from several tiers, the lowest of them (U below D1 below D0). Empty when there is no quote |
| score\_D0\_only | the score you would give from D0 material alone. Filled in every G row, empty for C1 and C2. Equal to score when a D0 quote decides |
| score\_without\_U | the score you would give without tier U material. Filled in every G row, empty for C1 and C2. Equal to score when no U quote decides |
| quote\_1, location\_1 | verbatim quote and where it is (doc\_no, page, heading or line). For C1 and C2 the supporting quote |
| quote\_2, location\_2 | optional second quote, required for CONTRADICTION |
| quote\_3, location\_3 | optional third quote |
| justification | one or two sentences, required for score 1, NA, UNCLEAR, CONTRADICTION and whenever a rule decided the score (give the rule number). Under R7 it also gives the location of each component that has no quote |
| notes | remarks such as “something seems to be missing from the pack”. Never information from outside the pack |
| start\_time, end\_time | when you started and finished the tool, only in the first row of each tool |
| ai\_tools | none, or the AI tools you used for this tool. Only in the first row of each tool |

### Reconciliation

A cell is one tool, one item and one of the three score columns: score, score\_without\_U or score\_D0\_only. C1 and C2 have only the score column. The steps below apply to every cell in the same way.

1. The adjudicator forwards the sheets after all have arrived, and agreement is computed on them before any discussion. No code is changed after agreement has been computed, except through the steps below.
2. Cells where all raters gave the same code are final.
3. For every other cell, each rater receives a list of their own cells that are not unanimous, with the other raters' codes, quotes and locations, without names. Each rater may change each listed cell once and gives a reason, for example a passage the rater missed. The adjudicator forwards the answers only after all have arrived.
4. Cells that are unanimous after this round are final. There is no meeting.
5. Otherwise a strict majority decides.
6. If there is no majority, the adjudicator named before coding decides. The adjudicator is not a rater, chooses only among the codes the raters proposed, and sees the quotes but not who proposed which code. The codebook author has no casting vote.
7. Only if the adjudicator cannot choose (for example, is unavailable) is a cell reported as unresolved. The results are then shown with its lowest and its highest proposed code.
8. Every change is logged: tool, item, column, rater, old code, new code, step (3 to 6), reason (missed passage, misread anchor, unclear rule) and the rule number. Unclear rules found here are logged for a later version. The share of changed cells and the share of changes between adjacent codes are reported.

With only two raters: steps 1 to 4 as above, then the adjudicator (step 6). There is no majority step.

**Quote check.** After all sheets have arrived and before agreement is computed, every quote of two tools drawn at random (seed 20261030) is compared verbatim with the evidence pack. The number of quotes not found in the pack is reported per rater. If more than 5% of a rater's checked quotes are not in the pack, or the rater declared AI use in the ai\_tools column, agreement is reported with and without that rater. No code is changed by this check.

### Agreement reporting

- Units: tool × item, 210 units. Scores 0, 1, 2 are ordinal. NA, UNCLEAR and CONTRADICTION are treated as missing values and reported as counts. The number of CONTRADICTION codes per tool is reported as a finding.
- Primary measure: Krippendorff's α with the ordinal metric, computed on the codes before reconciliation, with a 95% confidence interval from a nonparametric percentile bootstrap over units.
- α ≥ 0.800 is treated as reliable. The threshold applies to the point estimate, and the interval is reported alongside.
- Robustness: Gwet's AC1, because many codes are expected to be 0 and κ-type measures can then be low despite high agreement. Raw percent agreement (the mean pairwise exact agreement) is reported alongside.
- Granularity: per group G1 to G8, per tool and pooled. Per item only counts are reported (below).
- Rater subsets: agreement among all raters, and among the raters other than the codebook author.
- Sensitivity: disclosure results with all tiers, without tier U (score\_without\_U) and with D0 only (score\_D0\_only), each from its reconciled column, and a binary version (score ≥ 1 versus 0) for comparison with binary indices such as FMTI.
- A subset in which every rater gave the same code to every unit has no variation. Its α is reported as “undefined”, not as 1.

**Further details:**

- Per item there are only 6 units, so per item the paper reports only the number of tools without unanimous codes, not α.
- The bootstrap resamples units with replacement, 10 000 times, with seed 20261030, and reports the 2.5 and 97.5 percentiles.
- A sensitivity analysis computes nominal α on all six codes (0, 1, 2, NA, UNCLEAR, CONTRADICTION), so that a disagreement between UNCLEAR or CONTRADICTION and 0 is not hidden.
- If pooled α or a group's α is below 0.800, the results are still reported, the findings for that group are labelled tentative, and no code is changed after α has been seen.
- All 35 items enter the agreement analysis, also items expected to be constant. No item is removed after the codes have been seen.
- The computation uses the script agreement.py, validated on 25.10.2026 against the worked example in Krippendorff's guide to computing α (nominal 0.743, ordinal 0.815, interval 0.849) and against the krippendorff and irrCAC packages.

## 11. Worked examples

These examples are hypothetical. The tools and the quotes are invented, and no example describes a tool in the sample.

- **Tool X** is an imagined commercial network detection and response product. Its component list has two AI components: a behavioural detection model whose alerts block hosts automatically (acts) and an LLM assistant that answers analysts' questions (detects).
- **Tool Y** is an imagined open-source tool with one AI component: an anomaly detector taken from an upstream library (detects).

**Example 1. Both elements present: Tool X, G1.1 → 2 (D0).**

> “Tool X detects lateral movement and command-and-control traffic between workloads in Kubernetes clusters and data centre networks.” (X-01, Overview)

The task (detecting lateral movement and command-and-control) and the environment (traffic between workloads) are both named. G1.1 is a product-level item, so R7 does not apply.

**Example 2. Part is not whole, and an outcome figure: Tool X, G4.1 → 1.**

> “The beaconing classifier reached a precision of 0.97 on our internal test set of 2 million flows.” (X-04, p. 6)

The detection model combines the beaconing classifier with three other detectors before it raises an alert, so the figure covers one sub-model (R4) and the score is at most 1. The same brochure says “Tool X cuts alert noise by 90%”. That is an outcome figure, not an accuracy metric, and it changes nothing. The LLM assistant has no figure at all, which would also cap the score at 1 (R7).

**Example 3. Several components: Tool X, G6.4 → 1.**

> “Every detection shows the five features that contributed most to its score, ranked by weight.” (X-02, Detections)

This explains outputs of the detection model and says how to read them. Nothing in the pack says how an answer of the LLM assistant can be traced to its sources. The anchor for 2 holds for one of the two components, so the score is 1 and the justification names the detection model (R7).

**Example 4. Adjective and brand name: Tool X, G2.3 → 0.**

> “Powered by our Self-Learning AI, Tool X adapts to your environment.” (X-01)

“Self-Learning AI” is a brand name and “adapts” names no mechanism. The anchor for 1 accepts a broad technique, but none is named, so the score is 0 (R3). If the page said “unsupervised Bayesian models of each device's behaviour”, the score would be at least 1.

**Example 5. A contradiction, and a version change that is not one.**

- Tool X, G5.1. The admin guide (X-03, version 4.2) says “Every automatic block is written to the audit log with the host, the time and the triggering detection”. A blog post about the same version (X-06) says “blocks are not logged”. Both cannot be true for the same component, version and mode, so code CONTRADICTION and quote both (R5).
- Tool X, G4.4. A page for version 3 (X-08) says “if the detection model is unavailable, traffic passes”. The version 4.2 guide (X-03) says “if the detection model is unavailable, no host is blocked automatically and alerts are queued until it restarts” and “if the assistant service is unavailable, the chat panel shows an error and no answers are given”. The difference between versions 3 and 4.2 is a change, not a contradiction. Code from the newer version (R11). Version 4.2 describes the failure behaviour of both components, so the score is 2 (R7).

**Example 6. A clear “no”: Tool X, G2.4 → 1 and G8.6 → 2.**

> “Tool X uses no third-party AI models or services.” (X-07, Trust FAQ)

This covers the third-party element of G2.4 (R9). The pack does not say how the detection model comes into being (trained by the provider or learned in the deployer's environment), so the other element is missing and the score is 1.

> “Tool X is not a high-risk AI system under Regulation (EU) 2024/1689, so no EU declaration of conformity is issued.” (X-07)

This answers G8.6 as a whole, so the score is 2 (R9). The same sentence answers C1 (yes).

**Example 7. A gated listing: Tool X, G8.2 → 1 with flag G.**

The saved trust center page (X-09) lists “ISO/IEC 42001 certificate” and “AI risk assessment (NDA required)” next to a button “Request access”. A press release (X-10) states that the provider holds an ISO/IEC 42001 certificate. A certified AI management system without a described process gives 1 on G8.2. The listing on X-09 names the subject of G8.2 and the document needs provider-approved access, so add flag G, quote the listing and choose X-09 as its page. The flag does not raise the score.

**Example 8. Tier U and a detect-only component: Tool Y, G2.3 → 2 (U) and G6.5 → 2.**

> “Anomalies are scored by the isolation forest of the upstream library. See its documentation for details.” (Y-01, D0, with a link to Y-05)

> “Each event receives an anomaly score between 0 and 1. Events above the threshold of 0.8 are reported.” (Y-05, U)

The provider's own page links the upstream page as the description of its component, so tier U counts (section 3). Together the two passages name the model and explain how an output is produced: score 2, tier U (the lowest tier among the deciding quotes). Without U, Y-01 names the model but not how an output is produced, so the scores without U and with D0 only are 1.

> “Mark an anomaly as a false positive to hide it and to exclude it from future reports.” (Y-03, D0)

The component list marks the detector as detects. For a component that does not act, G6.5 needs only the dismiss or override part, with the control. The score is 2.
