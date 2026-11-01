# E: follow-up screening of the in-frame Gartner PI markets (25.10.2026)

Data: `<sample>/screening/com/E_followup.csv` (24 rows, protocol section 8 columns). Build script: `<sample>/screening/com/scripts/build_E.py`. Each E row starts from the matching B row (`E-xxx-nn` = `B-xxx-nn`). Fields that were not re-checked keep their B values.

**Source caveat (same as B and D).** Every page was read through WebFetch, which returns a small-model summary with a quote limit of about 125 characters. Long sentences were collected as consecutive fragments and joined. None of the quotes has been checked against raw HTML. Check the quotes for the tools that will be cited (one per level) in a browser before they go into the paper. About 86 tool calls were used.

I3 rule used (clarified 25.10): **single** = one provider sentence ties the AI/ML to internal, east-west, lateral or workload-to-workload traffic. **chain** = at most two quoted statements from the same provider: (a) the AI analyses the product's traffic or flow data, and (b) that data includes internal, east-west or lateral traffic. Each row's notes give the I3-type.

## 1. AlgoSec Horizon (Microseg #1, 277): I3 UNCLEAR, level K2 if I3 is accepted; not included

- **The marketing pages say the AI works on traffic.** "Utilize AI to automatically discover your traffic flows, connect them to your network applications, and accelerate application discovery." (resources page). The AppViz page says "embedded AI to automatically surface high confidence application candidates based on real network and change data."
- **The technical docs say otherwise.** The AI input is "data from FireFlow tickets or AFA device policy tables" (techdocs a33.10, *AI Application Discovery in AppViz*). Traffic-based discovery (AlgoSec Application Discovery: NetFlow/sFlow, mirrored packets, Azure flow logs) is listed as a separate method, and none of the documentation describing it uses AI wording.
- **Chain link (b) was not found.** No AlgoSec sentence says the discovery data includes internal, east-west or lateral traffic. The only east-west sentence is in a 2023 blog post, and it is about managing SDN microsegmentation policy, not about what the AI takes as input.
- **Level.** The AI outputs application and flow candidates. The user selects them, and they are imported "in draft status". This is inventory or mapping, not a security action, so it is **K2**. No AlgoSec page ties the AI to proposing policy changes (K1b) or applying them (K1a). Zero-touch change automation exists, but it is not attributed to AI.
- **Verdict:** I3 UNCLEAR, leaning N, because the documented AI does not analyse communication at all. The tool is not included. If a person sets I3 = Y, AlgoSec becomes K2 at Microseg #1 and replaces ExtraHop (NDR #3) as the K2 leader. So this decision changes the K2 selection.
- **Gartner (Task 3).** The product page shows "277 Ratings" and "Read All 332 Reviews". Market Presence lists Network Security Microsegmentation and Exposure Assessment Platforms. The Exposure Assessment Platforms count is NOT VERIFIED.

## 2. Task 2: single-sentence I3 for the current leaders

| Product | Single sentence found? | Pages checked | I3 after update |
|---|---|---|---|
| Darktrace / NETWORK (K1a, NDR #1) | NO | hybrid-network, autonomous-response, IDC blog 2024-12-09, 2019 guest blog | Y (chain) |
| ExtraHop RevealX (K2, NDR #3) | NO ("every conversation on your network" is not internal or east-west wording) | /platform, lateral-movement use case, 2018 solution brief | Y (chain) |
| Stellar Cyber Open XDR (K2, NDR #4) | NO | Beyond SIEM+EDR page (2026-03-11), NDR Buyer's Guide 2025 | Y (chain) |
| VMware vDefend NTA/ATP (K2, Microseg #6) | NO | NSX NTA solution overview (2023); ATP datasheet (B) | Y (chain) |
| Akamai Guardicore (K1b, Microseg #2) | YES: "It is a microsegmentation platform that uses AI and built-in controls to protect east-west traffic ..." | /products/segmentation (c) 2026 | Y (single) |
| Illumio ZTS/Insights (K1b, Microseg #3) | YES: "By leveraging the AI security graph, Insights allows you to see, understand, prioritize, and contain lateral movement attacks ..." | blog 2025-09-18 | Y (single) |

**Level re-checks**
- **Darktrace: K1a, confirmed.** The quote is "Darktrace's response can run fully autonomously, or operate within guiderails set by your team." The default is noted: "Many organizations start in Human Confirmation mode and switch to fully autonomous mode within weeks."
- **Akamai: K1b, confirmed but borderline.** The page reads "Our AI suggests and stimulates segmentation policies based on behavioral baselines, reducing manual effort while allowing human validation before enforcement." "stimulates" is the page's own wording.
  - "Allowing" makes human validation sound optional.
  - "Policies dynamically adapt based on ... behavioral deviations" describes automatic adaptation, but that sentence does not name AI.
  - Human decision: K1b or K1a.
- **Illumio: K1b kept, not K1a.**
  - The "Automated containment: instantly block risky east-west connections with policy enforcement." bullet does not say the AI triggers the block or that there is no approval. The sentences around it do not say so either.
  - The docs page "Quarantine Resources" (modified 2026-10-08) describes a user button only: "The Quarantine button only works for users with an Admin or Owner role."
  - The docs say nothing about AI-triggered automatic quarantine.
  - **Availability:** Illumio Insights has been generally available since 2025-07-31 ("today announced the general availability of Illumio Insights, a powerful new product within the Illumio Platform."). GA of the Insights *Agent* is still NOT VERIFIED.

## 3. Task 1: changes against B

| Row | Before (B) | After (E) | Why |
|---|---|---|---|
| FortiGate NGFW (Microseg #4) | I3 UNCLEAR | **I3 Y (chain, borderline), K1a, included** | Data-center firewall page: "AI-driven threat detection and inline prevention to identify and stop advanced attacks in real time" + "secure east-west traffic by inspecting lateral communications between applications and servers". Link (a) says "inline", not literally "traffic". |
| TrendAI Vision One (NDR #5) | I2 UNCLEAR | **I2 Y, I3 Y (chain), K2, included** | NDR datasheet (2026): "AI-driven anomaly detection" on encrypted traffic + "monitoring all physical, virtual, north-south, and east-west traffic". |
| Sangfor Athena NDR (NDR #12) | I3 UNCLEAR | **I3 Y (single), K1a, included** | Vendor blog 2025-07-31: one sentence with AI, ML and "lateral movement", plus "Full network traffic analysis (north-south and east-west)". The K1a caveat is the same as for ThreatBook: the IOC block is not explicitly triggered by ML. |
| Tufin (Microseg #5) | all UNCLEAR | I2 Y, I3 UNCLEAR, level UNCLEAR (K1b/K1a) | TufinAI works on the "Dynamic Network Connectivity Graph" (a policy and connectivity model), not on traffic. |
| Azure (Microseg #7) | all UNCLEAR | **K0 (I2 N)** | The Gartner entry is the whole Azure platform and names no segmentation feature; reviewers mention NSG and VNet. No ML component was found. The adaptive network hardening URL now lands on a retirement page (NOT VERIFIED). |
| GCP (Microseg #12) | all UNCLEAR | **K0 (I2 N)** | The Gartner description lists AI/ML only as services the platform offers. No segmentation feature is named. |
| AWS VPC (Microseg #13) | all UNCLEAR | **K0 (I2 N)** | The description covers IP ranges, subnets, route tables and gateways, with no AI. |
| LinkShadow (NDR #10) | I2 UNCLEAR | I2 Y (weak), I3 UNCLEAR, K3 | The ML sentence reads like a category definition. There is no east-west or internal wording. |
| Symantec SA (NDR #13) | all UNCLEAR | **K0 (I2 N), I1 UNCLEAR** | The only source is a 2017 datasheet describing statistical baselining with no ML wording. Provisional. |
| Lumu (NDR #14) | I2 UNCLEAR | I2 Y, I3 UNCLEAR, K1a (borderline) | AI detection plus an autonomous Autopilot, but no internal or east-west wording. |
| NetWitness (NDR #16) | all UNCLEAR | I2 Y (weak), I3 UNCLEAR, K3 | "AI-driven analytics" with no stated function. Chain link (a) is missing. |
| Plixer Scrutinizer (NDR #17) | all UNCLEAR | I1 UNCLEAR, I2 Y, I3 UNCLEAR, K2 | The Scrutinizer URL redirects to Plixer One. Link (a) exists; link (b) does not. |
| QAX SkyEye (NDR #19) | all UNCLEAR | still all UNCLEAR | Only the Gartner page was read. Its description has no AI wording. |
| Exeon (NDR #20) | K3, I3 UNCLEAR | **K2**, I3 UNCLEAR | The AI output is alerts. There is no internal or east-west sentence ("lateral movement" appears only in a video topic list). |
| Zscaler (Microseg #14) | all UNCLEAR | I2 Y, I3 UNCLEAR, K3 | Zscaler Microsegmentation offers "AI-powered group recommendations" and "AI-assisted rule suggestions". The I3 link would need three statements. |
| Cisco Hypershield (Microseg #19) | I2 UNCLEAR, K3 | **I2 Y, I1 UNCLEAR, level K1a (claimed)** | The 2024-04-18 release: "With AI-native security, customers can autonomously segment their networks". The current 2026 pages show no AI function, so whether the AI function is available is NOT VERIFIED. |
| Cisco Multicloud Defense (Microseg #20) | all UNCLEAR | **K0 (I2 N)** | The only AI text on the page is the chat-widget disclaimer. |

**Not re-screened (budget), still UNCLEAR as in B:** Cisco ACI (Microseg #10), Opinnate (#16), FireMon Policy Manager (#17) and AlgoSec Firewall Analyzer (#18). Their B-round Gartner descriptions (SUMMARY-NOT-VERIFIED) mention no AI. Expect K0, but this is unverified.

## 4. Included products per level after this update (I1 to I4 = Y, no exclusion)

| Level | NDR | Microsegmentation |
|---|---|---|
| K1a | Darktrace (#1, chain); Vectra (#2, single); ThreatBook (#6); **Sangfor Athena NDR (#12, single)** | **FortiGate (#4 in Microseg; see popularity issue)** |
| K1b | none | Akamai (#2, single); Illumio (#3, single); Cisco Secure Workload (#11); Elisity (#15) |
| K2 | ExtraHop (#3, chain); Stellar Cyber (#4, chain); **TrendAI Vision One (#5, chain)**; Gatewatcher (#7); Corelight (#8); Cisco SNA (#9); Hillstone (#11); FortiNDR (#15); Sophos NDR (#18) | vDefend (#6, chain) |
| K3 (counted, not coded) | none | Zero Networks (#8); ColorTokens (#9) |

Selection candidates (lowest position):
- **K1a:** Darktrace (NDR #1). FortiGate ties at #1 if its ranking market is Hybrid Mesh Firewall; see below.
- **K1b:** Akamai (Microseg #2).
- **K2:** ExtraHop (NDR #3).

Under a single-sentence-only rule:
- **K1a:** Vectra (#2) and Sangfor (#12).
- **K1b:** Akamai, Illumio and Cisco Secure Workload.
- **K2:** still empty. No K2 leader has a single sentence.

## 5. Task 3: other Gartner markets

| Product | Gartner product page | Consequence |
|---|---|---|
| Darktrace / NETWORK | 630, NDR only | NDR is the ranking market |
| RevealX | "(418 Ratings)"; NDR + UCaaS Monitoring (Retired) | NDR (277) is the largest |
| **FortiGate NGFW** | Same entry in Hybrid Mesh Firewall and Microseg. The page shows "229 Ratings" with the microseg parameter and "(3078 Ratings)" with the network-firewalls parameter. The HMF list (D) shows 2837, #1. | **Under protocol section 6, the ranking market is HMF (outside the frame), #1** |
| **TrendAI Vision One** | "(674 Ratings)"; EPP, NDR, "+5 More Markets" | Per-market counts NOT VERIFIED. Another market may exceed NDR's 184. |
| AlgoSec Horizon | "277 Ratings"; Microseg + Exposure Assessment Platforms | EAP count NOT VERIFIED |
| Microsoft Azure | Strategic Cloud Platform Services, Microseg, +2 more | K0, so it does not matter |
| Google Cloud Platform | Strategic Cloud Platform Services, Microseg, +4 more | K0, so it does not matter |
| Amazon VPC | Microseg only | K0 |
| QAX SkyEye | "4.9 (15 Ratings)", no Market Presence list | — |
| Stellar Cyber | not opened; XDR has 11 (D), and the SIEM count is below 177 (not in the top 20) | NDR (248) very likely the largest |
| Others (Akamai, Illumio, vDefend, Tufin, Sangfor, LinkShadow, Lumu, NetWitness, Plixer, Exeon, Zscaler, Hypershield, Multicloud Defense) | not opened | NOT VERIFIED |

Product-page counts depend on the `marketSeoName` parameter. The FortiGate case shows this: the same entry shows 229 or 3078. Per-market counts should therefore be read from the market list pages, not from the product pages.

## 6. Decisions needed from a person

1. **FortiGate popularity.** The product enters the frame through Microsegmentation (229, #4), but its largest market is Hybrid Mesh Firewall (2837, #1), which is outside the frame. Under the literal protocol section 6, it ties Darktrace at #1 for K1a and triggers the seeded draw. Choose one: (a) apply section 6 literally, (b) rank only within in-frame markets, or (c) exclude products whose largest market is outside the frame. FortiGate's I3 is also a borderline chain ("inline prevention").
2. **AlgoSec I3.** Should the marketing claim (AI on traffic flows) win over the techdocs (AI on tickets and policy tables)? And is "application dependencies across your network" enough without internal or east-west wording? My reading: UNCLEAR, leaning N.
3. **Policy managers** (AlgoSec, Tufin, FireMon, Opinnate). Does an AI that changes firewall or segmentation policy "act on communication" for I3, even when its input is configuration rather than traffic?
4. **Akamai K1b or K1a** ("allowing human validation"; policies "dynamically adapt").
5. **Sangfor I3 single.** The AI sentence names "lateral movement" as a detected threat, not "lateral traffic". The chain backup exists either way.
6. **Hypershield.** Should 2024 launch claims count when the current product pages describe no AI function?
7. **TrendAI Vision One** is a platform entry with 674 ratings across 7 markets. Its NDR position (#5) may not be its ranking market.
