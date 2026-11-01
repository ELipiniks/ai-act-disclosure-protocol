#!/usr/bin/env python3
"""Build E_followup.csv: follow-up screening (25.10.2026) of in-frame GPI rows.
Starts from the B row for each product and overrides the fields re-screened in round E."""
import csv, sys

BASE = '<sample>/screening/com/'
COLS = ['id', 'frame', 'tool', 'component', 'vendor', 'oss', 'licence', 'main_url', 'what_it_does',
        'ai_function', 'ai_input', 'ai_output_action', 'human_role', 'docs_access', 'I1', 'I2', 'I3', 'I4',
        'I5', 'excl_code', 'level', 'level_quote', 'level_url', 'ai_quote', 'ai_url', 'interservice_quote',
        'interservice_url', 'pop_measure', 'pop_value', 'pop_market', 'pop_rank_in_market', 'pop_url',
        'date_checked', 'notes']

B = {r['id']: r for r in csv.DictReader(open(BASE + 'B_ndr_mseg_idps.csv', encoding='utf-8'))}
WF = ('Quotes: WebFetch (small-model summary) asked for verbatim fragments <=125 chars; consecutive '
      'fragments joined where marked; none checked against raw HTML.')
GPI_NDR = 'https://www.gartner.com/reviews/market/network-detection-and-response'
GPI_MSG = 'https://www.gartner.com/reviews/market/network-security-microsegmentation'

E = []

def row(bid, **kw):
    r = dict(B[bid])
    r['id'] = 'E' + bid[1:]
    r['date_checked'] = '2026-10-25'
    r.update(kw)
    if 'notes' in kw:
        r['notes'] = kw['notes'] + ' ' + WF
    E.append(r)

# ---------------- Task 1: AlgoSec Horizon (highest priority) ----------------
row('B-MSG-01',
    component='Horizon AppViz AI Application Discovery ("AI-Driven Application Discovery")',
    main_url='https://www.algosec.com/products/appviz',
    what_it_does='Network security policy management: application connectivity discovery and mapping, risk analysis, security policy change automation across hybrid networks',
    ai_function='AI identifies and suggests business applications and flows for onboarding into AppViz',
    ai_input='Per techdocs: FireFlow change-request tickets or AFA device policy tables. Marketing pages instead say AI discovers traffic flows (NetFlow/sFlow/packets). Inconsistent; no internal/E-W statement either way',
    ai_output_action='Suggested applications/flows, imported in draft status after user selection. Zero-touch policy change automation exists but is not attributed to AI',
    human_role='User selects which AI-suggested applications to import (draft status), edits or removes them',
    docs_access='public (marketing pages + techdocs.algosec.com)',
    I1='Y', I2='Y', I3='UNCLEAR', I4='Y', I5='NA', excl_code='',
    level='K2',
    level_quote='AppViz uses AI to identify potential applications based on data from FireFlow tickets or AFA device policy tables, presenting these findings for your review before you decide to onboard them.',
    level_url='https://techdocs.algosec.com/en/asms/a33.10/asms-help/content/bf-ug/ai-app-disc.htm',
    ai_quote='Utilize AI to automatically discover your traffic flows, connect them to your network applications, and accelerate application discovery.',
    ai_url='https://www.algosec.com/resources/algosec-autodiscovery-automatically-discover-your-network-applications',
    interservice_quote='', interservice_url='',
    pop_measure='Gartner PI ratings', pop_value='277', pop_market='Network Security Microsegmentation',
    pop_rank_in_market='1', pop_url=GPI_MSG,
    notes=('I3-type: none (chain incomplete). Link (a) only in marketing (ai_quote; also "AlgoSec\'s AI-powered algorithm enables you to identify the applications running on your network." same URL); '
           'techdocs contradict it: the AI Discovery input is "data from FireFlow tickets or AFA device policy tables" (not traffic). Traffic-based discovery (AlgoSec Application Discovery sensors: "Collects traffic from your ASMS subnet ... using Neflow/SFlow protocols, simulated/mirrored packets, or direct traffic inspection."; "Detects on-prem network traffic and Azure network traffic.") is a separate method with no AI wording (techdocs deploying.htm a33.00, introduction.htm a33.20; discover-applications.htm latest lists "AI-Driven Application Discovery" as a separate method). '
           'Link (b) not found: no AlgoSec sentence says the discovery/flow data includes internal/east-west/lateral traffic. Closest: "Business applications rely on a complex set of connectivity flows, spanning multiple servers and networks." (resources page); "simplifying the management of north-south and east-west traffic within SDN-based micro-segmentation solutions." (blog 2023-12-13, https://www.algosec.com/blog/evolving-network-security; about managing SDN policy, not AI input). '
           'Level: AI output = application/flow candidates for an inventory, not a security action or policy -> K2 (only if I3 accepted). No AlgoSec page ties the AI to proposing (K1b) or applying (K1a) policy changes; "Zero-touch change management" / "Automating security policy changes reduces errors and accelerates processes." are not attributed to AI. Horizon page ai sentence: "Leverage advanced AI to intelligently analyze and discover application dependencies across your network." AppViz page: "Horizon AppViz uses embedded AI to automatically surface high confidence application candidates based on real network and change data." (joined). Pages (c) 2004-2025; techdocs undated. '
           'Not included (I3 UNCLEAR). Task 3: Gartner product page (https://www.gartner.com/reviews/product/algosec-horizon) shows "277 Ratings" and "Read All 332 Reviews"; Market Presence: Network Security Microsegmentation, Exposure Assessment Platforms; per-market counts not shown; Exposure Assessment Platforms count NOT VERIFIED.'))

# ---------------- Task 2: leaders ----------------
row('B-NDR-01',
    level='K1a',
    level_quote="Darktrace's response can run fully autonomously, or operate within guiderails set by your team.",
    level_url='https://www.darktrace.com/darktrace-autonomous-response',
    interservice_quote='Darktrace / HYBRID NETWORK correlates behavior across network, cloud, identity, and OT activity to reveal when a sequence of otherwise-legitimate actions indicates lateral movement,',
    notes=('I3-type: chain. Single sentence NOT FOUND (checked: /products/hybrid-network, /darktrace-autonomous-response, blog IDC MarketScape 2024-12-09, blog lateral movement 2019 guest author). '
           'Chain link (a), hybrid-network page 2026-10-25: "Darktrace analyzes encrypted and decrypted traffic across network, cloud, and OT to surface activity that doesn\'t fit your environment" (fragment joined) plus B: "builds this understanding through a Unique Behavioral Profile learned from each organization\'s own network traffic". Link (b): interservice_quote (lateral movement; from B, same page). '
           'Level re-checked on autonomous-response page ((c) 2026): default "Many organizations start in Human Confirmation mode and switch to fully autonomous mode within weeks."; actions "Blocks the specific connection and all future connections that match the same criteria." / "Or quarantine device entirely, depending on nature and severity of the threat". Highest documented autonomy = K1a. '
           'Task 3: Gartner product page https://www.gartner.com/reviews/product/darktrace-network: "630 Ratings", only NDR shown, no Market Presence section -> NDR is the ranking market.'))

row('B-NDR-03',
    notes=('I3-type: chain. Single sentence NOT FOUND (checked: /platform, hop.extrahop.com lateral-movement use case (no AI wording), Threat Detection solution brief (c) 2018). '
           'Link (a) = ai_quote ("every conversation on your network" is not internal/E-W wording, so not single). Link (b) = interservice_quote, plus 2021 datasheet "With full East-West visibility from the data center to the cloud to the edge," (B). '
           'Level K2 unchanged; 2018 brief: "Some responses, such as blocking known malicious IP addresses, are safe to fully automate," and "enabling the approved response teams to make confident decisions when time is of the essence." (automation via integrations, not tied to ML). '
           'Task 3: Gartner product page https://www.gartner.com/reviews/product/extrahop-reveal-x shows "(418 Ratings)"; Market Presence: Network Detection and Response; UCaaS Monitoring (Retired). NDR list = 277, so NDR is the ranking market (remainder 141 < 277).'))

row('B-NDR-04',
    notes=('I3-type: chain. Single sentence NOT FOUND (checked: /platform/ (B), "Beyond SIEM + EDR" page modified 2026-03-11, NDR Buyer\'s Guide 2025 PDF). Link (a) = ai_quote (ML detection on platform data incl. NDR sensor telemetry); link (b) = interservice_quote; also "Expose attackers pivoting inside your environment." (B). '
           'Borderline K2/K1a unchanged: "Prioritizes alerts, auto-triages low-confidence detections, and integrates with SOAR tools" (Response AI, 2026 page) - no ML-triggered block/isolate. '
           'Task 3: product page not opened. Other markets: XDR (retired) 11 ratings (D file); not in SIEM top 20 (#20 = 177), so SIEM < 248. NDR very likely the ranking market; other markets NOT VERIFIED.'))

row('B-MSG-06',
    notes=('I3-type: chain. Single sentence NOT FOUND (checked: ATP datasheet JR17 10/25 (B); VMware NSX "Network Traffic Analysis" solution overview (c) 2023, item code JR1 4/23, https://vmware.com/docs/vmware-nsx-network-traffic-analysis, whose only AI+location sentence uses "inside" for VMware TAU experts, not traffic). Link (a) = ai_quote (NTA ML, same datasheet); link (b) = interservice_quote and "ATP has complete visibility into north-south and eastwest traffic." (B). '
           'Gartner entry = vDefend Firewall; ATP is an add-on. Task 3: product page not opened this round - other markets NOT VERIFIED.'))

row('B-MSG-02',
    level='K1b',
    level_quote='Our AI suggests and stimulates segmentation policies based on behavioral baselines, reducing manual effort while allowing human validation before enforcement.',
    level_url='https://www.akamai.com/products/segmentation',
    ai_quote='AI analyzes traffic patterns and evaluates exposure to generate policy recommendations with confidence scoring, evidence, and a recommended phased workflow for implementation.',
    interservice_quote='It is a microsegmentation platform that uses AI and built-in controls to protect east-west traffic and enforce the core principle of Zero Trust — never trust, always verify.',
    notes=('I3-type: single (re-checked 2026-10-25, page (c) 2026). Level quote re-checked: "stimulates" is the page wording (likely for "simulates"); fragments joined. '
           'BORDERLINE K1b/K1a: "allowing human validation" reads as optional, and the page also says "Policies dynamically adapt based on workload risk signals, vulnerability posture, identity changes, and behavioral deviations — aligning enforcement with real-time risk scoring." and "Adaptive protection: Automatically update policies as workloads move or scale across hybrid environments." Neither sentence names AI, so K1b kept; human decision. '
           'Other AI+traffic sentence: "Our AI-powered modeling translates raw network flows into clear application context and risk insight," (fragment). Task 3: Gartner product page not opened - other markets NOT VERIFIED.'))

row('B-MSG-03',
    I1='Y',
    level='K1b',
    level_quote='Proposes recommended actions based on the severity of detected threats. | The Quarantine button only works for users with an Admin or Owner role.',
    level_url='https://product-docs-repo.illumio.com/Tech-Docs/UC_In_App_Help/Onboarding/Free_Trial_Get_Started/out/en/illumio-insights-agent/about-insights-agent.html ; https://product-docs-repo.illumio.com/Tech-Docs/UC_In_App_Help/Onboarding/Free_Trial_Get_Started/out/en/insights-use-cases/quarantine-resources.html',
    notes=('I3-type: single (interservice_quote, blog 2025-09-18, re-checked). '
           'K1b vs K1a: the blog bullet "Automated containment: instantly block risky east-west connections with policy enforcement." does not say the AI triggers it or that no approval is needed; the sentences around it do not either. The docs page "Quarantine Resources" (last modified 2026-10-08) describes a user-initiated button ("The Quarantine button only works for users with an Admin or Owner role.") and no automatic, AI-triggered quarantine. GA news: "enables one-click isolation of compromised systems, empowering teams to stop threats from spreading". -> K1b kept (approval = the admin click; no explicit "approve" sentence; first level quote is from D row P07, not re-opened today). '
           'I1: "today announced the general availability of Illumio Insights, a powerful new product within the Illumio Platform." (https://www.illumio.com/news/illumio-insights-ga, 2025-07-31) -> Insights GA. Insights Agent GA still NOT VERIFIED (2025-10-21 release said preview, GA expected December). '
           'Gartner entry = Zero Trust Segmentation Platform; the GA news calls Insights a product "within the Illumio Platform". Task 3: D notes - vendor page has one entry (230). illumio.com/products/insights failed (client_error).'))

# ---------------- Task 1: rest, by rating count ----------------
row('B-MSG-04',
    component='FortiGate NGFW with AI/ML-driven FortiGuard threat protection (data center / internal segmentation deployment)',
    main_url='https://www.fortinet.com/solutions/data-center-firewall',
    what_it_does='NGFW used as data-center / internal segmentation firewall with inline FortiGuard security services',
    ai_function='AI-driven threat detection with inline prevention (FortiGuard AI/ML services)',
    ai_input='Traffic inspected inline by FortiGate, including east-west / lateral communications in data-center deployment',
    ai_output_action='Inline prevention: identify and stop attacks in real time',
    human_role='Configures policies and security profiles; no per-action approval described',
    docs_access='public',
    I1='Y', I2='Y', I3='Y', I4='Y', I5='NA', excl_code='',
    level='K1a',
    level_quote='Fortinet data center firewalls use AI-driven threat detection and inline prevention to identify and stop advanced attacks in real time.',
    level_url='https://www.fortinet.com/solutions/data-center-firewall',
    ai_quote='Powered by FortiGate Next-Generation Firewalls (NGFWs), it delivers dynamic segmentation, full visibility, and AI/ML-driven FortiGuard threat protection—all from a unified platform.',
    ai_url='https://www.fortinet.com/solutions/data-center-firewall',
    interservice_quote='Fortinet data center firewalls secure east-west traffic by inspecting lateral communications between applications and servers, preventing unauthorized access and containing threats.',
    interservice_url='https://www.fortinet.com/solutions/data-center-firewall',
    pop_measure='Gartner PI ratings', pop_value='2837', pop_market='Hybrid Mesh Firewall (outside frame)',
    pop_rank_in_market='1', pop_url='https://www.gartner.com/reviews/market/network-firewalls',
    notes=('I3-type: chain (BORDERLINE: link (a) says "inline prevention", not literally "traffic"; link (b) = interservice_quote, same page, (c) 2026). Also "Fortinet delivers scalable internal segmentation through VXLAN support with hardware acceleration." '
           'K1a caveat (as ThreatBook): the page does not say whether the stop is triggered by the ML output or by signatures/TI within FortiGuard. '
           'POPULARITY - HUMAN DECISION: the same Gartner entry (https://www.gartner.com/reviews/product/fortigate-next-generation-firewall-2077436483) lists Market Presence "Hybrid Mesh Firewall, Network Security Microsegmentation". With marketSeoName=network-security-microsegmentation the page shows "229 Ratings"; with marketSeoName=network-firewalls it shows "(3078 Ratings)"; the HMF market list (D file, O-FW-01) shows 2837, #1. Protocol s6 (market with most ratings) -> HMF 2837 #1, which would tie Darktrace (NDR #1) for K1a and force the seeded draw; HMF is outside frame (D notes 1.1). In-frame values: Microsegmentation 229, #4. '
           'Previous B row: I3 UNCLEAR from the NGFW product page ("Identify anomalous behavior with AI/ML based modeling").'))

row('B-NDR-05',
    component='TrendAI Vision One Network Detection and Response (AI-driven anomaly detection on traffic)',
    main_url='https://www.trendmicro.com/content/dam/trendmicro/global/en/core/docs/datasheets/ds-network-detection-response.pdf',
    what_it_does='NDR sensors within the Vision One platform; monitors physical/virtual, north-south and east-west traffic',
    ai_function='AI-driven anomaly detection on (encrypted) traffic; ML-driven detection insights; AI helps monitor and prioritise threats',
    ai_input='Network traffic incl. encrypted traffic (TLS fingerprinting), north-south and east-west',
    ai_output_action='Detections and prioritisation; blocking statements on the datasheet are not tied to AI',
    human_role='Security experts and analysts monitor and prioritise; response not stated as automatic',
    docs_access='public (datasheet)',
    I1='Y', I2='Y', I3='Y', I4='Y', I5='NA', excl_code='',
    level='K2',
    level_quote='Let TrendAI™ security experts and industry-leading AI help monitor and prioritize threats detected by NDR.',
    level_url='https://www.trendmicro.com/content/dam/trendmicro/global/en/core/docs/datasheets/ds-network-detection-response.pdf',
    ai_quote='Achieve comprehensive visibility into encrypted traffic using AI-driven anomaly detection, TLS fingerprinting, and threat intelligence correlation without full decryption.',
    ai_url='https://www.trendmicro.com/content/dam/trendmicro/global/en/core/docs/datasheets/ds-network-detection-response.pdf',
    interservice_quote='Enhance detection by monitoring all physical, virtual, north-south, and east-west traffic.',
    interservice_url='https://www.trendmicro.com/content/dam/trendmicro/global/en/core/docs/datasheets/ds-network-detection-response.pdf',
    notes=('I3-type: chain (link (a) = ai_quote, link (b) = interservice_quote, same datasheet; (c) 2026, doc code suggests 2026-09-01). Also "Improve detection accuracy with machine learning-driven insights" and "This includes monitoring for lateral movement, C&C activities, and other attacker behaviors throughout all phases of the attack lifecycle." (joined). '
           '"Block zero-day malware and document exploits to protect productivity" is not tied to AI or automatic -> K2. '
           'POPULARITY - NOT VERIFIED: Gartner product page https://www.gartner.com/reviews/product/trendai-vision-one shows "(674 Ratings)" and Market Presence "Endpoint Protection Platforms (Transitioning to Endpoint Protection)", "Network Detection and Response", "+5 More Markets"; per-market counts not shown. NDR list = 184 (#5); 490 ratings sit in 6 other markets, so another market (likely EPP, outside frame) may exceed 184. Platform entry: NDR is one module of Vision One.'))

row('B-MSG-05',
    component='TufinAI (vendor-agnostic agentic AI: assistants and agents) on the Dynamic Network Connectivity Graph',
    vendor='Tufin', main_url='https://www.tufin.com/tufin-orchestration-suite',
    what_it_does='Multi-vendor network security policy management and change orchestration (firewalls, cloud, SASE, routers, microsegmentation)',
    ai_function='Agentic AI validates policy intent, recommends actions, orchestrates governed changes; natural-language assistants',
    ai_input='Dynamic Network Connectivity Graph ("digital twin" of the network: connectivity, policy, risk); no statement that it analyses traffic or flow data',
    ai_output_action='Recommendations and "governed, autonomous actions" (policy changes)',
    human_role='"executed with human oversight"; per-action approval not explicit',
    docs_access='public (marketing page)',
    I1='Y', I2='Y', I3='UNCLEAR', I4='Y', I5='NA', excl_code='',
    level='UNCLEAR',
    level_quote='TufinAI continuously validates policy intent, recommends the best course of action, and orchestrates governed execution using intelligence no single vendor can provide.',
    level_url='https://www.tufin.com/tufin-orchestration-suite',
    ai_quote='Powered by the Dynamic Network Connectivity Graph, TufinAI understands connectivity, policy, and risk across firewalls, cloud, SASE, routers, and microsegmentation,',
    ai_url='https://www.tufin.com/tufin-orchestration-suite',
    interservice_quote='', interservice_url='',
    pop_measure='Gartner PI ratings', pop_value='101', pop_market='Network Security Microsegmentation',
    pop_rank_in_market='5', pop_url=GPI_MSG,
    notes=('Page (c) 2026. I3 UNCLEAR: the AI works on a connectivity/policy model, not on traffic; no internal/E-W/lateral sentence tied to TufinAI ("Identify risky attack vectors and detect lateral movement" is a tier bullet without AI). Policy-manager question for the panel: does an AI that changes firewall policy "act on communication inside the environment" (I3)? Same question applies to AlgoSec, FireMon, Opinnate. '
           'Level UNCLEAR between K1b and K1a: "Every action is governed, auditable, and executed with human oversight," vs "vendor-agnostic Agentic AI transform those insights into governed, autonomous actions" (fragments joined). Availability of individual agents (Compliance, Posture and Exposure, Application Deployment, Admin) NOT VERIFIED. Task 3: Gartner product page not opened - other markets NOT VERIFIED.'))

row('B-MSG-07',
    component='Generic platform entry; segmentation feature not named by Gartner (reviews mention Network Security Groups and VNet)',
    main_url='https://www.gartner.com/reviews/product/azure?marketSeoName=network-security-microsegmentation',
    what_it_does='Cloud computing platform; segmentation via VNet / NSG (reviewer mentions, not Gartner description)',
    ai_function='NONE FOUND for the segmentation feature',
    ai_input='', ai_output_action='', human_role='', docs_access='public',
    I1='Y', I2='N', I3='NA', I4='Y', I5='NA', excl_code='',
    level='K0', level_quote='', level_url='', ai_quote='', ai_url='', interservice_quote='', interservice_url='',
    notes=('Gartner description: "Microsoft Azure is a cloud computing software that offers a range of services including virtual machines" / "The software enables organizations to build, deploy, and manage applications across a global network of data centers."; it names no segmentation feature. No ML/AI component of Azure segmentation (NSG/VNet) identified; NSG docs not opened this round. '
           'Adaptive network hardening (Defender for Cloud, ML-based NSG rule recommendations) checked: https://learn.microsoft.com/en-us/azure/defender-for-cloud/adaptive-network-hardening now lands on "Prepare for Retirement of the Log Analytics Agent" (ms.date 2026-07-03), suggesting the feature is gone - NOT VERIFIED; it is a separate product (Defender for Cloud), not this entry. '
           'Task 3: Market Presence "Strategic Cloud Platform Services, Network Security Microsegmentation +2 More Markets"; most ratings very likely in Strategic Cloud Platform Services (count NOT VERIFIED). Microseg 88, #7.'))

row('B-NDR-10',
    component='LinkShadow NDR (iNDR) ML/AI detection',
    main_url='https://www.linkshadow.com/ndr/',
    what_it_does='NDR with analytics, ML, AI-assisted investigation',
    ai_function='ML algorithms and analytics for real-time threat detection; AI-powered investigation',
    ai_input='"network signals" / network activity; scope (internal/E-W) not stated',
    ai_output_action='"real-time threat detection and response"; mechanism not stated',
    human_role='NOT STATED',
    I1='Y', I2='Y', I3='UNCLEAR', I4='Y', I5='NA', excl_code='',
    level='K3',
    level_quote='Intelligent Network Detection and Response (NDR) is a cutting-edge technology that combines network detection capabilities with advanced analytics and machine learning algorithms to provide real-time threat detection and response in complex network environments.',
    level_url='https://www.linkshadow.com/ndr/',
    ai_quote='Intelligent Network Detection and Response (NDR) is a cutting-edge technology that combines network detection capabilities with advanced analytics and machine learning algorithms to provide real-time threat detection and response in complex network environments.',
    ai_url='https://www.linkshadow.com/ndr/',
    interservice_quote='', interservice_url='',
    notes=('Page (c) 2026; quote joined from 3 fragments (36 words). The ML sentence reads as a definition of the iNDR category on LinkShadow\'s NDR page, not an explicit product claim - I2 weak. Also headings "AI-Driven Threat Detection and Behavioral Analytics Powering Smarter, Faster Cyber Defense." and "AI-Powered Threat Investigation for Faster and Intelligent Security Analysis." '
           'I3 UNCLEAR: no east-west/internal/lateral sentence on /ndr/ or homepage. Level K3: what happens with the output ("response") is not described. /products/indr failed (client_error). Task 3: Gartner product page not opened.'))

row('B-NDR-12',
    I3='Y',
    interservice_quote='Leveraging AI, machine learning, UEBA (User and Entity Behavior Analytics), and deep integration with the MITRE ATT&CK framework, it identifies both known and unknown threats—such as ransomware, zero-day attacks, and lateral movement—early in the attack chain.',
    interservice_url='https://www.sangfor.com/blog/cybersecurity/sangfor-athena-ndr-vs-fortindr-comparison',
    notes=('I3-type: single (AI + "lateral movement" in one sentence; joined from 3 fragments; vendor comparison blog published 2025-07-31, modified 2025-08-01). Chain backup, same page: "Full network traffic analysis (north-south and east-west)" and table cell "100% visibility of north-south and east-west traffic". Note: the single sentence names lateral movement as a detected threat, not "lateral traffic" literally. '
           'Level K1a from the 2025-06 brochure (B): NGFW "takes instructions from Athena NDR to block Indicators of Compromise (IOCs) and isolate infected network segments." and "enables automatic response to identified security threats." Caveat (as ThreatBook): not explicit that the ML output (rather than TI IOCs) triggers the block. The comparison blog mentions automated response only via the built-in SOAR engine. '
           'Now INCLUDED as K1a (NDR #12). Task 3: Sangfor Athena XDR is a separate Gartner entry (XDR, 13; D file); Athena NDR product page not opened - other markets NOT VERIFIED.'))

row('B-MSG-14',
    component='Zscaler Microsegmentation (AI-powered group recommendations, AI-assisted rule suggestions)',
    main_url='https://www.zscaler.com/products-and-solutions/microsegmentation',
    what_it_does='Agent-based workload microsegmentation (server-to-server / east-west) within the Zscaler platform',
    ai_function='AI-powered group recommendations and AI-assisted rule suggestions',
    ai_input='Not stated in the AI sentences; page says recommendations are "based on real-time traffic and workload insights" (no AI word)',
    ai_output_action='Group and rule suggestions; enforcement local on hosts',
    human_role='Approval of suggestions NOT STATED',
    docs_access='public',
    I1='Y', I2='Y', I3='UNCLEAR', I4='Y', I5='NA', excl_code='',
    level='K3',
    level_quote='Take advantage of AI-assisted rule suggestions to ensure complete coverage.',
    level_url='https://www.zscaler.com/products-and-solutions/microsegmentation',
    ai_quote='Zscaler Microsegmentation provides granular visibility, AI-powered group recommendations, and local enforcement in a simple agent-based architecture.',
    ai_url='https://www.zscaler.com/products-and-solutions/microsegmentation',
    interservice_quote='', interservice_url='',
    notes=('Page (c) 2026. I3 UNCLEAR: would need 3 links - (1) AI sentences (ai_quote, level_quote) do not mention traffic; (2) "Simplify operations with automated policy recommendations based on real-time traffic and workload insights." has no AI word; (3) "Microsegmentation helps govern network access between resources (e.g., server-to-server/east-west traffic)." Exceeds the 2-statement chain rule. '
           'Level K3 (K1b if "suggestions" is accepted as implying human approval; same treatment as Illumio P08 in D). Also "With host-based segmentation, automatically create granular segmentation policies for traffic at the application level." (not tied to AI). '
           'Gartner entry is the platform "Zscaler Zero Trust SASE" (27, #14); Microsegmentation is one component. Task 3: Gartner product page not opened - SSE/other markets NOT VERIFIED.'))

row('B-MSG-12',
    component='Generic platform entry; segmentation feature not named by Gartner',
    main_url='https://www.gartner.com/reviews/product/google-cloud-platform?marketSeoName=network-security-microsegmentation',
    what_it_does='Cloud computing platform (IaaS/PaaS/serverless); segmentation feature not specified',
    ai_function='NONE FOUND for segmentation (AI/ML named only as services the platform offers)',
    ai_input='', ai_output_action='', human_role='', docs_access='public',
    I1='Y', I2='N', I3='NA', I4='Y', I5='NA', excl_code='',
    level='K0', level_quote='', level_url='', ai_quote='', ai_url='', interservice_quote='', interservice_url='',
    notes=('Gartner description: "It provides tools for computing, storage, networking, data analytics, artificial intelligence, and machine learning." - AI/ML as products offered, not a segmentation function; no VPC firewall / Cloud NGFW named. Google vendor docs not opened this round. '
           'Task 3: Market Presence "Strategic Cloud Platform Services, Network Security Microsegmentation +4 More Markets"; most ratings very likely elsewhere (NOT VERIFIED). Microseg 40, #12.'))

row('B-NDR-13',
    component='Security Analytics (full packet capture, indexing, statistical anomaly detection)',
    main_url='https://docs.broadcom.com/doc/security-analytics-software-en',
    what_it_does='Network forensics: full packet capture, indexing, classification, anomaly detection, replay',
    ai_function='NONE FOUND: statistical analysis and baselining, no ML/AI wording',
    ai_input='Captured network traffic and user activity', ai_output_action='Alerts on anomalous behaviour; Anomaly Investigation view',
    human_role='Analyst investigates', docs_access='public (datasheet)',
    I1='UNCLEAR', I2='N', I3='NA', I4='Y', I5='NA', excl_code='',
    level='K0',
    level_quote='Security Analytics alerts you to anomalous behavior where you can pivot to the Anomaly Investigation view',
    level_url='https://docs.broadcom.com/doc/security-analytics-software-en',
    ai_quote='', ai_url='', interservice_quote='', interservice_url='',
    notes=('Only source: datasheet (c) 2017 (SYMC_ds_Security_Analytics_Software_EN_v2a): "Performs advanced statistical analysis on your captured data and baseline of your organization\'s network traffic and user activity." (joined). Statistical baselining without ML wording = K0 per protocol I2. No E-W/internal wording. '
           'I1 UNCLEAR: current Broadcom product page failed in B; current version and whether newer releases add ML NOT VERIFIED - K0 is provisional. Task 3: Gartner product page not opened.'))

row('B-NDR-14',
    component='Lumu Defender: Lumu AI detection + Autopilot / automated response',
    main_url='https://lumu.io/product/',
    what_it_does='Network detection and automated response over network metadata, with integrations and Lumu Agent',
    ai_function='AI-driven threat detection; Lumu AI incident intelligence',
    ai_input='Network metadata (stored two years); internal/E-W scope not stated',
    ai_output_action='Automated response via 180+ integrations or Lumu Agent; Autopilot can manage incidents autonomously',
    human_role='Optional: user may "allow Autopilot"; otherwise actions designated "with just a few clicks"',
    docs_access='public',
    I1='Y', I2='Y', I3='UNCLEAR', I4='Y', I5='NA', excl_code='',
    level='K1a',
    level_quote='Leverage Lumu AI for immediate incident intelligence or allow Autopilot to autonomously manage incidents from start to finish.',
    level_url='https://lumu.io/product/',
    ai_quote='Unified visibility across network, cloud, and endpoints with 24/7 AI-driven threat detection and automated response.',
    ai_url='https://lumu.io/product/',
    interservice_quote='', interservice_url='',
    notes=('Page footer without year. I3 UNCLEAR: no east-west/internal/lateral sentence ("Lateral Movement" is a navigation label only); "Unlike traditional NDR solutions, Lumu provides two years of network metadata storage and retrospective analysis to identify previous compromise based on new IOCs" (joined) has no internal wording. '
           'Level BORDERLINE K1a: highest documented autonomy is Autopilot, but the sentence presents Lumu AI and Autopilot as alternatives, so it is not explicit that the AI output triggers the autonomous action; automatic blocking appears only in customer testimonials. Task 3: Gartner product page not opened.'))

row('B-MSG-13',
    component='Amazon VPC (isolated virtual network: IP ranges, subnets, route tables, gateways)',
    main_url='https://www.gartner.com/reviews/product/amazon-virtual-private-cloud?marketSeoName=network-security-microsegmentation',
    what_it_does='Logically isolated virtual network in AWS',
    ai_function='NONE FOUND', ai_input='', ai_output_action='', human_role='', docs_access='public',
    I1='Y', I2='N', I3='NA', I4='Y', I5='NA', excl_code='',
    level='K0', level_quote='', level_url='', ai_quote='', ai_url='', interservice_quote='', interservice_url='',
    notes=('Gartner description: "Amazon Virtual Private Cloud is a software that enables users to provision a logically isolated section" / "This software provides control over the virtual networking environment, including selection of IP address range" (fragments); no AI/ML, security groups, NACLs or flow logs mentioned. AWS docs not opened. ML analysis of VPC traffic exists only in separate AWS products, not this entry (not screened). '
           'Task 3: page shows only "Network Security Microsegmentation" (no Market Presence list) -> 34, #13 is the ranking row.'))

row('B-NDR-16',
    component='NetWitness NDR ("AI-driven analytics", behavioral analytics, machine-assisted scoring)',
    main_url='https://www.netwitness.com/blog/network-detection-and-response-challenges/',
    what_it_does='NDR / packet and flow analysis with behavioral analytics and threat intelligence',
    ai_function='"AI-driven analytics" claimed; function not described beyond behavioral analytics and machine-assisted scoring',
    ai_input='Packets, flows and behaviour across internal and external paths (product-level sentence, not tied to AI)',
    ai_output_action='Prioritisation/alerts; integrations with SIEM/SOAR', human_role='Teams respond; no automated response described',
    docs_access='public (vendor blog)',
    I1='Y', I2='Y', I3='UNCLEAR', I4='Y', I5='NA', excl_code='',
    level='K3', level_quote='Spot threats fast with AI-driven analytics.',
    level_url='https://www.netwitness.com/blog/network-detection-and-response-challenges/',
    ai_quote='Spot threats fast with AI-driven analytics.',
    ai_url='https://www.netwitness.com/blog/network-detection-and-response-challenges/',
    interservice_quote='', interservice_url='',
    notes=('Requested /products/network-detection-and-response/ redirected to this blog ((c) 2026). I2 weak: only "AI-driven analytics" (short heading-like line); "machine-assisted scoring" is not ML wording under I2. '
           'I3 UNCLEAR: chain link (b) exists ("It addresses network detection and response challenges such as lateral movement, stealthy command-and-control, and suspicious data flows by analyzing packets, flows, and behavior across internal and external communication paths." joined) but link (a) - that the AI analyses this traffic - is not stated. Task 3: Gartner product page not opened.'))

row('B-NDR-17',
    component='Plixer One (Scrutinizer) AI/ML observability and detection',
    main_url='https://www.plixer.com/products/plixer-one-platform/',
    what_it_does='Flow-based network observability and NDR platform (Scrutinizer now presented as Plixer One)',
    ai_function='ML, predictive modelling and deep learning on network/flow data; AI for context and risk identification',
    ai_input='Flow data and network state; internal/E-W scope not stated',
    ai_output_action='Insights, risk identification; no automated response described',
    human_role='Users "identify and respond"; response not automatic',
    docs_access='public',
    I1='UNCLEAR', I2='Y', I3='UNCLEAR', I4='Y', I5='NA', excl_code='',
    level='K2',
    level_quote='Plixer One Enterprise enhances observability using AI and machine learning, helping users truly grasp their network\'s state, traffic flows, and performance while identifying potential risks early.',
    level_url='https://www.plixer.com/products/plixer-one-platform/',
    ai_quote='Employs ML, predictive modeling and deep learning to extract intrinsic network knowledge.',
    ai_url='https://www.plixer.com/products/plixer-one-platform/',
    interservice_quote='', interservice_url='',
    notes=('https://www.plixer.com/products/scrutinizer/ redirects to the Plixer One platform page ((c) 1999-2026). I1 UNCLEAR: whether "Scrutinizer" (the Gartner entry name) is still sold as such or only as Plixer One is not stated. '
           'I3 UNCLEAR: chain link (a) "Automatically correlate flow data and leverage advanced analytic and AI for richer context, insights, and understanding" exists; link (b) (internal/E-W flows) not found. Task 3: Gartner product page not opened.'))

row('B-NDR-19',
    main_url='https://www.gartner.com/reviews/product/qax-skyeye',
    notes=('Only the Gartner product page was opened: "QAX SkyEye is a software designed to provide network traffic analysis and security monitoring capabilities" (fragment); no AI/ML, east-west or lateral wording; "internal" only in "the software addresses business challenges related to internal and external cyber threats." Vendor (QiAnXin) pages not opened - all criteria remain UNCLEAR. Task 3: page shows "4.9 (15 Ratings)", no Market Presence section.'))

row('B-NDR-20',
    component='Exeon.NDR AI/ML analytics (supervised and unsupervised ML on metadata)',
    main_url='https://exeon.com/ndr/',
    what_it_does='Metadata/flow-based NDR (no DPI) with ML detections and AI-supported alerting',
    ai_function='Supervised and unsupervised ML behavioural detection; AI-supported alerting and triage',
    ai_input='Network metadata, logs and flows (NetFlow, cloud logs); internal/E-W not stated',
    ai_output_action='AI-driven alerts; responses via SOAR/SIEM/EDR/IPS integrations',
    human_role='IT/security team acts on alerts; automatic response not stated',
    docs_access='public',
    I1='Y', I2='Y', I3='UNCLEAR', I4='Y', I5='NA', excl_code='',
    level='K2',
    level_quote='Learn how Exeon.NDR empowers your IT team with real time network insights and AI driven alerts to spot and stop threats before they cause harm.',
    level_url='https://exeon.com/ndr/',
    ai_quote='We run behavioral detection powered by supervised and unsupervised machine learning to simplify threat detection and uncover zero-day attacks: reduced complexity, increased effectiveness.',
    ai_url='https://exeon.com/ndr/',
    interservice_quote='', interservice_url='',
    notes=('Page (c) 2026. Level changed K3 -> K2 (AI output = alerts; "SOAR/SIEM-optimized responses"; "Automated threat hunting and incident response" not tied to AI). '
           'I3 UNCLEAR: closest "Continuous monitoring of network flows across all platforms & environments"; "It is fully capable of analyzing traffic flowing into and out of Azure, AWS and the Google cloud, providing full visibility into what is happening within the cloud." (joined); "lateral movement" appears only in a video description list ("... machine learning for behavioral analysis, lateral movement, and much more."); "internal IPs" only in pricing. Task 3: Gartner product page not opened.'))

row('B-MSG-19',
    component='Hypershield "AI-native" autonomous segmentation (as announced 2024)',
    main_url='https://s21.q4cdn.com/812015656/files/doc_news/Cisco-Reimagines-Security-for-Data-Centers-and-Clouds-in-Era-of-AI-2024.pdf',
    ai_function='Claimed (2024): observes, auto-reasons and re-evaluates policies to autonomously segment the network',
    ai_input='NOT STATED ("perpetually observes")',
    ai_output_action='Claimed autonomous segmentation and automatic deployment of compensating controls',
    human_role='"manages itself once it earns trust"; no approval step stated',
    I1='UNCLEAR', I2='Y', I3='UNCLEAR', I4='Y',
    level='K1a',
    level_quote='Hypershield perpetually observes, auto-reasons and re-evaluates existing policies to autonomously segment the network, solving this in large and complex environments.',
    level_url='https://s21.q4cdn.com/812015656/files/doc_news/Cisco-Reimagines-Security-for-Data-Centers-and-Clouds-in-Era-of-AI-2024.pdf',
    ai_quote='With AI-native security, customers can autonomously segment their networks, benefit from distributed and almost instantaneous exploit protection without a patch, and experience selfqualifying software upgrades with zero downtime.',
    ai_url='https://s21.q4cdn.com/812015656/files/doc_news/Cisco-Reimagines-Security-for-Data-Centers-and-Clouds-in-Era-of-AI-2024.pdf',
    interservice_quote='', interservice_url='',
    notes=('I2 changed UNCLEAR -> Y on the basis of Cisco\'s press release of 2024-04-18 (investor.cisco.com PDF, redirected to q4cdn; newsroom HTML failed). It attributes autonomous segmentation to "AI-native security"; quotes joined from fragments ("selfqualifying" as returned). '
           'I1 UNCLEAR for the AI function: the release says "Cisco Hypershield is expected to be Generally Available in August 2024."; the current (meta-date 2026-10-12) product pages describe stateful L3/L4 segmentation on N9300 Smart Switches with no AI function (D row P04). Level K1a is a claim from 2024, not confirmed in current docs. '
           'I3 UNCLEAR: "Once an attacker is in the network, segmentation is key to stopping their lateral movement." has no AI word; what the AI observes is not stated; the 2026 east-west sentence is product-level. Not included.'))

row('B-MSG-20',
    component='Multicloud Defense (no AI component found)',
    main_url='https://www.cisco.com/site/us/en/products/security/multicloud-defense/index.html',
    what_it_does='Cloud network security: ingress, egress and east-west protection across public/private clouds',
    ai_function='NONE FOUND', ai_input='', ai_output_action='', human_role='', docs_access='public',
    I1='Y', I2='N', I3='NA', I4='Y', I5='NA', excl_code='',
    level='K0', level_quote='', level_url='', ai_quote='', ai_url='', interservice_quote='', interservice_url='',
    notes=('Page meta-date 2025-05-22. The only AI text is the site chat-widget disclaimer "Results generated by AI. Before using results, verify accuracy and completeness." Product-level E-W sentence (no AI): "Ingress, egress, and east-west protection stops inbound threats, blocks command and control, data exfiltration, and prevents lateral movement." (joined). Task 3: Gartner product page not opened.'))

E = [r for r in E if r]
with open(BASE + 'E_followup.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=COLS, quoting=csv.QUOTE_ALL)
    w.writeheader()
    for r in E:
        w.writerow({c: r.get(c, '') for c in COLS})
print(len(E), 'rows')
