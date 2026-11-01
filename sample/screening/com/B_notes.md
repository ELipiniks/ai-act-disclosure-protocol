# B: Gartner PI screening for NDR, Network Security Microsegmentation and IDPS (25.10.2026)

Data: `B_ndr_mseg_idps.csv` (60 rows: 20 per market). Date checked for every row: 2026-10-25.

**How the quotes were obtained.** Direct HTTP to gartner.com was refused by the egress proxy (CONNECT 403), so every page was read with WebFetch. WebFetch returns text from a small summarising model, not the raw HTML. I asked it for exact quotes under 120 characters. Longer sentences came back in consecutive segments, which I joined (noted per row). None of the quotes has been checked against raw HTML. Spot-check the quotes that pick a tool for the paper (one per level) in a browser before they are cited.

## 1. Market definitions and frame verdicts

None of the three market pages had a "Gartner defines ..." paragraph that WebFetch could find. Each page has a "What are the features of ...?" section, and I used that text as the definition. **Human decision:** does this feature list count as the "market definition" that protocol section 2 refers to?

### Network Detection and Response: frame IN
- URL: https://www.gartner.com/reviews/market/network-detection-and-response
- Section "What are the features of Network Detection and Response?", label "Mandatory Features:" (updated May 2026)
- Sensors bullet, verbatim from three joined segments: "Deliver physical or virtual sensors in form factors compatible with on-premises and cloud networks to analyze raw network packet traffic or traffic flows, and monitor both north-south (perimeter) and east-west (lateral) traffic."
- ML bullet: "Provide detection based on behavioral techniques (non-signature-based detection), including machine learning (ML) and advanced analytics, to detect network anomalies."
- Response bullet: "Automate responses, such as host containment or traffic blocking, either directly or through integration with other cybersecurity products."
- Products shown: "Products 1 - 20 of 64" ("View More Products (44)").

### Network Security Microsegmentation: frame IN
- URL: https://www.gartner.com/reviews/market/network-security-microsegmentation. Title "Best Network Security Microsegmentation Reviews 2026"; H1 "Network Security Microsegmentation Reviews and Ratings".
- Earlier rounds used `/reviews/market/microsegmentation`. The rating counts there are the same for the products that overlap (Akamai 270, Illumio 230, vDefend 91, CSW 45, Hypershield 8), so it looks like the same market. I did not check whether that URL redirects.
- "Mandatory Features:" (updated August 2025):
  - "Workload isolation, which is isolation from other workloads based on security policy"
  - "Flow mapping, which is the ability to gather and show north-south and east-west traffic flows and use them in the policy definition (it can present this data in a visual manner)"
- Products shown: "Products 1 - 20 of 38".

### Intrusion Detection and Prevention Systems: RETIRED, frame OUT
- `/reviews/market/intrusion-detection-and-prevention-systems` redirects to the category index (https://www.gartner.com/reviews/markets).
- The real market URL is https://www.gartner.com/reviews/market/intrusion-prevention-systems (canonical).
- Evidence that it is retired: the H1 reads "Intrusion Detection and Prevention Systems (Retired) Reviews and Ratings", and "(Retired)" also appears in the breadcrumb and in the features heading. There is no separate retirement notice.
- The features section is "Updated December 2020" and is labelled "Optional Features:". The page has no "Mandatory Features" label and no definition sentence.
- No text on the page covers internal, east-west or lateral traffic. The bullets are TI reputation, virtual patching, ATD/sandbox ("for malware detection, anomaly detection"), signatures, threat management and dashboards.
- Verdict: fails the protocol section 2 frame rule. Products here are "outside frame" unless they are also in an in-frame market. Products shown: "Products 1 - 20 of 53".

## 2. Sort order
On all three pages the sort menu lists "Number of Ratings, High to Low" first. The page does not mark which option is active, but the displayed order is strictly descending by "(N Ratings)". Position = order on the page, so 1 = most ratings. Ties (for example Hypershield and Multicloud Defense, both 8) keep the page order.

## 3. Results (in-frame markets; I1–I4 = Y, no exclusion)
| Level | NDR | Microsegmentation |
|---|---|---|
| K1a | Darktrace / NETWORK (630, #1); Vectra AI Platform (472, #2); ThreatBook TDP NDR (150, #6) | none |
| K1b | none | Akamai Guardicore (270, #2); Illumio ZTS/Insights (230, #3); Cisco Secure Workload (45, #11); Elisity (26, #15) |
| K2 | ExtraHop RevealX (277, #3); Stellar Cyber (248, #4); Gatewatcher (135, #7); Corelight (130, #8); Cisco SNA (85, #9); Hillstone BDS (69, #11); FortiNDR (35, #15); Sophos NDR (16, #18) | VMware vDefend Firewall/ATP (91, #6) |
| K3 (counted, not coded) | none included (LinkShadow and Exeon have I3 = UNCLEAR) | Zero Networks (67, #8); ColorTokens Xshield (63, #9); Cisco Hypershield (8, #19, I2 = UNCLEAR) |

Lowest position per level, across these markets: K1a Darktrace (NDR #1), K1b Akamai Guardicore (Microseg #2), K2 ExtraHop RevealX (NDR #3).

**I3 sensitivity.** Most I3 = Y rows are COMPOSITE: the AI sentence and the east-west or lateral sentence are separate sentences on the same page, or in one case on two pages. Only four rows have one sentence that ties the AI to internal traffic: Vectra, Akamai, Illumio and Cisco Secure Workload. If the panel accepts only those single-sentence rows:
- K1a: Vectra (#2)
- K1b: Akamai, Illumio, CSW
- K2: nothing included in either market

That would make ExtraHop, vDefend and every other K2 row borderline. Decide this before the selection draw.

## 4. Blocked or not verified
- Vendor pages that failed (client_error):
  - Stellar Cyber /platform/ndr/ (I used /platform/ instead)
  - ThreatBook /tdp (I used /product/threatbook-tdp)
  - Trend NDR en_us page (I used the /en/ inspector page)
  - Hillstone BDS product page (I used the NDR 6.1 datasheet)
  - Broadcom Symantec Security Analytics
  - Sangfor product page (I used the 2025-06 brochure)
  - Zero Networks /segment
  - ColorTokens product page (I used a vendor press release on drj.com)
  - broadcom.com vDefend page (I used the vmware.com datasheet)
  - Zscaler segmentation page
  - TippingPoint page
- Not screened at all because the call budget ran out (I1–I4 = UNCLEAR, level = UNCLEAR):
  - NDR: Symantec SA, Plixer Scrutinizer, QAX SkyEye. Lumu, NetWitness and LinkShadow were checked only at homepage or blog level.
  - Microsegmentation: Tufin, Azure, Cisco ACI, GCP, AWS VPC, Zscaler, Opinnate, FireMon, AlgoSec Firewall Analyzer, Cisco Multicloud Defense. Most look like policy managers or generic cloud platforms, with no AI in their Gartner descriptions (SUMMARY-NOT-VERBATIM).
  - IDPS: 16 of 20, which matters less because the frame fails.
- Quotes reused from C_populacija without re-opening the page:
  - Vectra K1a (docs.vectra.ai host lockdown)
  - Illumio K1b ("one-click containment", news 2025-04-14)
  - Cisco Secure Workload K1b (docs 3.10)
  - Darktrace Human Confirmation mode (notes only)
- Cross-market ratings (task item d):
  - The only case I could see is Corelight: 130 in NDR against 9 in IDPS. The NDR row is the ranking row.
  - FortiGate, Cisco Secure Firewall, TrendAI Vision One, Stellar Cyber, Zscaler, Azure, GCP and AWS probably have more ratings in other markets (Network Firewalls, XDR, SSE, cloud). NOT VERIFIED; the product pages were not opened.
- Small discrepancies:
  - FortiNDR now has 35 ratings (the C file had 34).
  - The Trend NDR page attributes no function to AI. Its datasheet was not read.

## 5. Borderline cases needing a human decision
1. **Definition source:** is the "Mandatory Features" text a valid market definition for the frame rule?
2. **COMPOSITE I3** (see section 3). Gatewatcher is the weakest: its ML wording is on the product page and its E/W wording is on a use-case page.
3. **ThreatBook TDP: K1a.**
   - Blocking quotes: "Automated TCP reset blocking ... stops attacks in-flight" and "No manual intervention required at any stage."
   - It is not explicit that the AI models trigger the reset rather than threat intelligence or rules.
   - The I3 wording ("internal host", "internal device-to-agent traffic") is weak.
4. **Sangfor Athena NDR.** The brochure documents K1a: NDR instructs the NGFW to block IOCs and isolate segments. I3 is UNCLEAR because no internal or E/W wording was found. One more Sangfor page could change it to included K1a.
5. **Cisco Secure Firewall (SnortML) and PAN Advanced Threat Prevention** are clear K1a, but I3 is UNCLEAR and they sit in the retired IDPS market. They are relevant only if they are found in an in-frame market.
6. **Illumio: K1b or K1a.**
   - The 2025 launch news says "one-click containment".
   - A 2025-09 blog bullet says "Automated containment: instantly block risky east-west connections".
   - Also, the Gartner entry is the ZTS Platform, while Insights is a separate product.
7. **Sophos NDR: K2 or K1a.** The analyst pushes the threat feed, then the firewall's Active Threat Response isolates and blocks automatically.
8. **Stellar Cyber, Gatewatcher, Trellix: K2 or K1a.** Each mentions automatic response or orchestration, but none ties it to the ML output.
9. **Zero Networks: K3 or K1a.** Its site says "automatically learning network connections" and labels "AI Segmentation" without describing it. The ML wording ("utilizes machine learning") is only in Gartner's vendor description.
10. **ColorTokens: K3.** The AI agent generates policies, but whether they are applied automatically or after approval is not stated. The only source is a press release on a third-party site, so I4 is borderline.
11. **Elisity: K1b,** with explicit administrator review. I3 is COMPOSITE: the AI output governs internal communication, but the AI input is not stated as traffic. Its focus is campus, OT and IoT.
12. **AlgoSec Horizon:**
    - The AI discovers application dependencies "across your network", and the AlgoSec row in the CSV is K2.
    - I3 is UNCLEAR because no internal or E/W wording was found. With I3 = Y it would be the #1 microsegmentation product.
13. **Platform entries** where the AI component is only part of the rated product: Vectra, Stellar Cyber, TrendAI Vision One, vDefend Firewall (ATP add-on), Illumio ZTS (Insights), Azure, GCP and Zscaler.
14. **Trellix:** mapping the Gartner entries "Trellix Network Security" and "Trellix IPS" to the Trellix NDR page is my assumption, and the two entries may be one engine (E4).
15. **Aramis (aizoOn), IDPS #20:** the WebFetch summary said its Gartner description is about supply-chain analytics. NOT VERIFIED; this may be a summarisation error.
