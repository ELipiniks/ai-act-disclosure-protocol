# Commercial screening: CNAPP, CWPP, API Protection (Gartner Peer Insights), 2026-10-25

CSV: `C_cnapp_cwpp_api.csv` (40 rows = 20 CNAPP + 20 API Protection; Orca appears in both, the API row is marked as a duplicate).
All pages were fetched with WebFetch on 2026-10-25. WebFetch caps quotes at 125 characters, so many quotes are **verbatim fragments** of longer sentences. They were not checked against raw HTML: curl to gartner.com is blocked by the egress proxy, and curl was not tried on vendor sites. Text the tool returned without quotation marks is marked SUMMARY-NOT-VERBATIM.

## 1. Market definitions and frame verdicts

**Cloud-Native Application Protection Platforms (CNAPP)**: https://www.gartner.com/reviews/market/cloud-native-application-protection-platforms
- The page has no "Market Definition" paragraph. The only market-level text is "What are the features of Cloud-Native Application Protection Platforms?", which lists four mandatory features. Verbatim fragments of those features:
  - "Integration via API with hyperscale cloud platforms"
  - "Visibility into runtime states of workloads"
  - "Development operation workflows that provide risk analysis"
  - "rather than a loosely coupled portfolio of products"
- Feature 2 (SUMMARY-NOT-VERBATIM): runtime state used to find vulnerabilities, exposed secrets and anomalous behaviour in VMs, containers and serverless functions.
- None of "east-west", "internal", "lateral", "workload-to-workload" or "network traffic" appears in the market text.
- **Frame verdict: NOT MET.** The products were still screened at product level.

**API Protection**: https://www.gartner.com/reviews/market/api-protection (features section "Updated September 2026")
- Four mandatory features, all verbatim fragments:
  - "Provide manual/automated API security testing using techniques such as static and dynamic API security testing."
  - "Provide API posture management by assessing API security posture and highlighting vulnerabilities"
  - "Offer runtime threat detection and protection, identifying runtime threats and malicious or anomalous API behavior," and "alerting on or blocking such behavior."
  - "Perform continuous API discovery and inventorying, identifying different types of APIs, including shadow and rogue APIs."
- None of "east-west", "internal", "lateral", "service-to-service" or even "traffic" appears in the market text.
- **Frame verdict: NOT MET.** The products were still screened.

**Cloud Workload Protection Platforms (CWPP)**: **no market page found.**
- https://www.gartner.com/reviews/market/cloud-workload-protection-platforms and the singular slug `.../cloud-workload-protection-platform` both resolve to the generic index https://www.gartner.com/reviews/markets ("Explore Enterprise Software Categories").
- The former CWPP product "Symantec Cloud Workload Protection" (https://www.gartner.com/reviews/product/symantec-cloud-workload-protection) is now listed only under CNAPP (8 ratings).
- No Gartner retirement or merger notice was found, so "retired/merged into CNAPP" is an inference: NOT VERIFIED as an official statement.

## 2. Sort order

- Neither market page marks an active sort option.
- The options offered are "Number of Ratings, High to Low", "Number of Ratings, Low to High", "Average Rating, High to Low", "Average Rating, Low to High", "Alphabetically (A-Z)" and "Alphabetically (Z-A)".
- The default listing is in descending order of ratings count, which is consistent with "Number of Ratings, High to Low". Record it as "default view, observed descending by ratings".
- CNAPP shows "Products 1 - 20 of 53". API Protection shows "Products 1 - 20 of 43". Only the first 20 are visible.
- The pages show "(N Ratings)", not reviews.
- Ties are kept in page order: CNAPP 14/15 (48), 16/17 (33); API 11/12 (24), 19/20 (7).

## 3. Result (I1 to I3 all Y)

| Market | Level | Product | Ratings | Pos |
|---|---|---|---|---|
| CNAPP | K1a | Cortex Cloud (Prisma Cloud Compute runtime ML models) | 255 | 5 |
| CNAPP | K2 | FortiCNAPP (Polygraph) | 169 | 8 |
| CNAPP | K2 | Upwind (Security Baselines) | 88 | 13 |
| API | K1a | Imperva API Security | 97 | 2 |
| API | K2 | Akamai API Security | 145 | 1 |
| API | K2 | Traceable / Harness | 28 | 9 |

No product was included at K1b or K3.

## 4. Borderline cases needing a human decision

1. **Cortex Cloud.** The ML model covers container networking, but the network quote and the ML quote are separate sentences. The K1a block quote is process-specific, and the default is Alert. It could be K2 if a network-specific automatic block is required.
2. **Imperva API Security.** "east-west" is a product-level fragment, not tied to the ML BOLA component. Enforcement goes through Cloud WAF / WAF Gateway.
3. **Traceable.** The internal APIs come from traffic-based discovery. The AI is a GenAI explainer over the issues found, so the link between the two is inferred. Auto-blocking is tied to threat scores, not to AI (K2, not K1a).
4. **FortiCNAPP.** "network activity" is generic, not literally east-west. The ML quote on the product page is not explicitly tied to Polygraph.
5. **I3 = UNCLEAR, would be K1a if accepted:**
   - SentinelOne (380, pos 2): "lateral movement" appears in an FAQ detection list.
   - Salt (56): VPC traffic mirroring; the source is a 2021 blog.
   - Wallarm (55): no internal-traffic wording.
   - Cequence (44): "network level"; the old product URL now redirects to Bot Management.
6. **I3 = UNCLEAR, level open:**
   - Orca (243): lateral movement is not AI-attributed.
   - AccuKnox (48): pod-to-pod policy generation is not AI-attributed.
   - F5 DC API Security (24): mesh integration covers ingress/egress only.
   - Levo.ai (9): eBPF "machine-to-machine traffic", but the ML attribution was only paraphrased.

## 5. Blocked or unverified

- **Fetch failed or page unusable:**
  - Symantec Data Center Security (broadcom.com client_error)
  - AppTrana (indusface.com client_error)
  - Aqua (product URL resolved to an academy article)
  - Apigee abuse-detection docs (body missing)
  - AppSentinels (thin content)
  - upwind.io and orca.security/platform/cloud-detection-and-response (client_error)
- **Not screened (budget):**
  - Synopsys API Scanner (Legacy)
  - Wiz Blue Agent docs
  - Sysdig Sage Threat Detection subpage
  - Microsoft Defender for Containers
  - CrowdStrike Charlotte AI
- **Microsoft adaptive network hardening:** the URL now serves the Log Analytics agent retirement page. An explicit statement that ANH itself is retired is NOT VERIFIED.
- **Other-market counts (d):** checked only for Orca (CNAPP 243 > API 11). The following values come from the earlier round and were not re-checked:
  - Wallarm: Cloud WAAP 51 < API 55
  - AppTrana: Cloud WAAP 260 > API 51
  - Imperva / Cloudflare / F5: the larger Cloud WAAP counts belong to different product entries
- **Apigee:** probably has more ratings in "API Management" (https://www.gartner.com/reviews/market/api-management). NOT CHECKED.
