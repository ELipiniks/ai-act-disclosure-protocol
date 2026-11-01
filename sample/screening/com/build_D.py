import csv

OUT = "<sample>/screening/com/D_fw_siem_xdr_prior.csv"
COLS = ["id", "frame", "tool", "component", "vendor", "oss", "licence", "main_url", "what_it_does",
        "ai_function", "ai_input", "ai_output_action", "human_role", "docs_access", "I1", "I2", "I3", "I4",
        "I5", "excl_code", "level", "level_quote", "level_url", "ai_quote", "ai_url", "interservice_quote",
        "interservice_url", "pop_measure", "pop_value", "pop_market", "pop_rank_in_market", "pop_url",
        "date_checked", "notes"]
D = "2026-10-25"

U_MSEG = "https://www.gartner.com/reviews/market/microsegmentation"
U_NDR = "https://www.gartner.com/reviews/market/network-detection-and-response"
U_SIEM = "https://www.gartner.com/reviews/market/security-information-event-management"
U_FW = "https://www.gartner.com/reviews/market/network-firewalls"
U_XDR = "https://www.gartner.com/reviews/market/extended-detection-and-response"
U_IDPS = "https://www.gartner.com/reviews/market/intrusion-prevention-systems"

VD_ATP = "https://vmware.com/docs/vmw-vdefend-advanced-threat-prevention-ds"
VD_IA = "https://blogs.vmware.com/security/2024/11/intelligent-assist-for-vdefend.html"
VD_FW = "https://vmware.com/content/dam/digitalmarketing/vmware/en/pdf/docs/vmw-vdefend-firewall.pdf"
HS = "https://www.cisco.com/site/us/en/products/security/hypershield/index.html"
HS_SO = "https://www.cisco.com/c/en/us/products/collateral/security/hypershield-so.html"
SW_DS = "https://www.cisco.com/c/en/us/products/collateral/data-center-analytics/tetration-analytics/datasheet-c78-740328.html"
SW_DOC = "https://securitydocs.cisco.com/docs/csw/3-10/user/92313.dita"
IL_DOC = "https://product-docs-repo.illumio.com/Tech-Docs/UC_In_App_Help/Onboarding/Free_Trial_Get_Started/out/en/illumio-insights-agent/about-insights-agent.html"
IL_GA = "https://www.illumio.com/news/illumio-insights-ga"
IL_AG = "https://www.illumio.com/news/illumio-launches-ai-agent-for-fast-radically-simplified-threat-detection-and-containment"
IL_24 = "https://www.illumio.com/news/illumio-simplifies-cyber-resilience"
EL_RULE = "https://www.elastic.co/docs/reference/security/prebuilt-rules/rules/ml/ml_high_count_network_events"
EL_819 = "https://www.elastic.co/guide/en/security/8.19/prebuilt-ml-jobs.html"
SO_AI = "https://docs.securityonion.net/en/3/main/onion-ai/"
SO_DET = "https://docs.securityonion.net/en/3/main/detections/"

rows = []

def row(**kw):
    r = {c: "" for c in COLS}
    r["date_checked"] = D
    r.update(kw)
    rows.append(r)

# ---------------- prior-round tools ----------------
row(id="P01", frame="prior-round", tool="VMware vDefend Advanced Threat Prevention",
    component="Network Traffic Analysis (NTA), ML behaviour baseline", vendor="Broadcom (VMware)", oss="no",
    licence="proprietary (vDefend ATP edition)", main_url=VD_ATP,
    what_it_does="East-west threat prevention for vSphere/NSX workloads: distributed IDS/IPS, NTA, malware analysis, NDR campaign correlation, NDR sensor for non-virtualised hosts",
    ai_function="ML + statistics build a baseline of normal behaviour across protocols, hosts and applications; deviations become detections",
    ai_input="network flows (north-south and east-west)",
    ai_output_action="detections correlated with other alerts into an intrusion campaign view",
    human_role="incident response / SOC team scopes and prioritises response",
    docs_access="public (datasheet)", I1="Y", I2="Y", I3="Y", I4="Y", I5="NA", excl_code="", level="K2",
    level_quote="ATP combines multiple related alerts across many different assets and hops into a single intrusion campaign view. | This view enables the incident response team to quickly understand the scope of the threat and prioritize its response.",
    level_url=VD_ATP,
    ai_quote="By continuously monitoring network flows and employing machine learning algorithms alongside advanced statistical tech-niques, NTA establishes a baseline for normal behavior across diverse protocols, hosts, and applications.",
    ai_url=VD_ATP,
    interservice_quote="ATP has complete visibility into north-south and eastwest traffic. | to provide clear visibility into ransomware and lateral movement across east–west traffic",
    interservice_url=VD_ATP, pop_measure="gartner_pi_ratings", pop_value="91",
    pop_market="Network Security Microsegmentation", pop_rank_in_market="6", pop_url="https://www.gartner.com/reviews/product/vmware-vdefend-firewall?marketSeoName=network-security-microsegmentation",
    notes="Datasheet (c) 2025, item code 10/25. ai_quote assembled from 3 consecutive WebFetch fragments (hyphen in 'tech-niques' is in the source). Interservice quotes describe ATP as a whole; NTA link is 'monitoring network flows'. Gartner entry is 'VMware vDefend Firewall' (only market on its product page); ATP/NTA has no own entry -> count is for a different component. vDefend not in NDR top 20 (cut-off 14). I1 support: vDefend SPD dated 2026-08-13 still defines the 'NDR Sensor'.")

row(id="P02", frame="prior-round", tool="VMware vDefend Advanced Threat Prevention",
    component="Intelligent Assist (GenAI/LLM chatbot)", vendor="Broadcom (VMware)", oss="no",
    licence="proprietary (ATP option; SaaS listing)", main_url=VD_IA,
    what_it_does="LLM chatbot in the vDefend UI for investigating detected attack campaigns and drafting response policies",
    ai_function="LLM explains campaigns, recommends a response strategy and creates a firewall policy",
    ai_input="vDefend detections / IDS events and campaigns (blog example: IDS-signature detections, related events, IoCs)",
    ai_output_action="recommended firewall policy (example: block all outbound DNS from the impacted workload); not enforced until a human activates it",
    human_role="security expert reviews and activates the generated policy",
    docs_access="public (vendor blog, datasheet)", I1="UNCLEAR", I2="Y", I3="Y", I4="Y", I5="NA", excl_code="", level="K1b",
    level_quote="Whenever Intelligent Assist identifies an attack campaign, it recommends an appropriate response strategy. | it's not enforced until reviewed and activated by a security expert.",
    level_url=VD_IA,
    ai_quote="Intelligent Assist for VMware vDefend, powered by GenAI, offers a conversational chatbot interface to investigate and remediate threats efficiently.",
    ai_url=VD_ATP,
    interservice_quote="the recommended policy blocks all outbound DNS communication from the impacted workload. | Broader in scope, this 'hammer' approach is more likely to prevent lateral threat movement",
    interservice_url=VD_IA, pop_measure="gartner_pi_ratings", pop_value="91",
    pop_market="Network Security Microsegmentation", pop_rank_in_market="6", pop_url="https://www.gartner.com/reviews/product/vmware-vdefend-firewall?marketSeoName=network-security-microsegmentation",
    notes="Blog dated 2024-11-05 (author Prashant Gandhi); blog says it is delivered as a downloadable (Chrome) extension. I1 UNCLEAR: datasheet 10/25 still lists 'ATP with Intelligent Assist'; vDefend SPD 2026-08-13 names an 'AI Assistant for VMware Avi Load Balancer and VMware vDefend SaaS Listing' but not 'Intelligent Assist' - same component not confirmed. Blog also mentions 'taking automatic, immediate remediation actions while you continue gathering information' as a strategy option, but states enforcement needs expert activation -> K1b. Gartner count is for vDefend Firewall.")

row(id="P03", frame="prior-round", tool="VMware vDefend Firewall",
    component="Distributed Firewall + Security Intelligence (flow visualisation, policy recommendations)", vendor="Broadcom (VMware)", oss="no",
    licence="proprietary", main_url=VD_FW,
    what_it_does="Distributed stateful L4-L7 firewall at each workload vNIC; Security Intelligence visualises flows and recommends segmentation policy",
    ai_function="none attributed to ML/AI on provider pages opened",
    ai_input="workload traffic flows (for Security Intelligence recommendations)",
    ai_output_action="policy recommendations (not ML-attributed)", human_role="not stated",
    docs_access="public (datasheet)", I1="Y", I2="N", I3="Y", I4="Y", I5="NA", excl_code="", level="K0",
    level_quote="Automatically generate policy recommendations based on an intrinsic understanding of application topology.",
    level_url=VD_FW, ai_quote="", ai_url="",
    interservice_quote="provides visibility into and control over a much greater percentage of east-west traffic",
    interservice_url=VD_FW, pop_measure="gartner_pi_ratings", pop_value="91",
    pop_market="Network Security Microsegmentation", pop_rank_in_market="6", pop_url="https://www.gartner.com/reviews/product/vmware-vdefend-firewall?marketSeoName=network-security-microsegmentation",
    notes="Fails I2: vDefend Firewall datasheet (March 2024, item 4/24) has no ML/AI attribution (only 'Gen AI' as attacker tooling); ATP datasheet: ML applies to NTA and malware analysis, not DFW. Security Intelligence ML status NOT VERIFIED in techdocs (budget).")

row(id="P04", frame="prior-round", tool="Cisco Hypershield", component="Hypershield (AI component not described)",
    vendor="Cisco", oss="no", licence="proprietary", main_url=HS,
    what_it_does="Stateful L3/L4 segmentation enforced in Cisco N9300 Series Smart Switches (top of rack / data center fabric), policy via Cisco Cloud Control",
    ai_function="NOT VERIFIED: no sentence on provider pages attributes any function to AI/ML",
    ai_input="UNCLEAR", ai_output_action="UNCLEAR", human_role="UNCLEAR",
    docs_access="public (product page, datasheet)", I1="Y", I2="UNCLEAR", I3="UNCLEAR", I4="Y", I5="NA", excl_code="", level="K3",
    level_quote="AI-native [icon alt text only; no sentence]", level_url=HS,
    ai_quote="AI-native [icon alt text only]", ai_url=HS,
    interservice_quote="By applying segmentation at the top of rack, organizations can secure high-volume east-west traffic at scale",
    interservice_url=HS_SO, pop_measure="gartner_pi_ratings", pop_value="8",
    pop_market="Network Security Microsegmentation", pop_rank_in_market="19 (tie 19-20)",
    pop_url="https://www.gartner.com/reviews/product/cisco-hypershield?marketSeoName=network-security-microsegmentation",
    notes="Datasheet, solution overview, at-a-glance and product page all returned the same current content (meta-date 2026-10-12); none contains ML/AI wording beyond the 'AI-native' alt text and the site chat-widget disclaimer. I1: 'Cisco Hypershield is available TODAY on Cisco N9300 Series Smart switches'. I3 is Y for the product but cannot be tied to an AI component -> UNCLEAR. Human decision: K3 (claim-only) vs exclude as K0/I2 not met. Other Gartner markets not checked (not in Hybrid Mesh Firewall top 20).")

row(id="P05", frame="prior-round", tool="Cisco Secure Workload", component="Automatic policy discovery (AI/ML policy lifecycle automation)",
    vendor="Cisco", oss="no", licence="proprietary", main_url=SW_DS,
    what_it_does="Workload microsegmentation: flow visibility, automatic policy discovery, simulation, enforcement via host agents or agentless enforcement points",
    ai_function="AI/ML-driven generation of microsegmentation policies from application communication patterns (clustering of workloads by behaviour)",
    ai_input="traffic flows: agent telemetry, NetFlow/ERSPAN/IPFIX via ingest appliances, cloud VPC flow logs, K8s/OpenShift container traffic",
    ai_output_action="discovered (recommended) policies, analysed then enforced by agents/enforcement points",
    human_role="user reviews and analyses discovered policies before enforcing them",
    docs_access="public (datasheet, user guide)", I1="Y", I2="Y", I3="Y", I4="Y", I5="NA", excl_code="", level="K1b",
    level_quote="After you discover policies, you will review and analyze them before enforcing them.",
    level_url=SW_DOC,
    ai_quote="powerful AI/ML driven policy lifecycle automation | Secure Workload utilizes AI/ML technology to analyze and baseline the workload behaviors",
    ai_url=SW_DS,
    interservice_quote="Automatically generated microsegmentation policies through comprehensive analysis of application communication patterns",
    interservice_url=SW_DS, pop_measure="gartner_pi_ratings", pop_value="45",
    pop_market="Network Security Microsegmentation", pop_rank_in_market="11",
    pop_url="https://www.gartner.com/reviews/product/cisco-secure-workload?marketSeoName=network-security-microsegmentation",
    notes="Datasheet 'Updated:June 4, 2026'. User-guide page (v3.10 path, undated) has no ML wording itself ('Group workloads into clusters based on similarity of their computing behavior'); ML attribution comes from the datasheet. Product page (meta-date 2026-06-04) has no AI/ML wording. Gartner product page shows '(38 Ratings)' while the market list shows 45; market-list value used. Product page lists markets: Network Security Microsegmentation, Hybrid Mesh Firewall (not in HMF top 20).")

row(id="P06", frame="prior-round", tool="Cisco Secure Workload", component="Workload behaviour baseline / anomaly detection (AI/ML)",
    vendor="Cisco", oss="no", licence="proprietary", main_url=SW_DS,
    what_it_does="see P05",
    ai_function="AI/ML baseline of workload behaviour; identifies behaviour anomalies",
    ai_input="workload behaviour (network vs process data not specified)",
    ai_output_action="NOT DOCUMENTED on pages opened", human_role="NOT DOCUMENTED",
    docs_access="public (datasheet)", I1="Y", I2="Y", I3="UNCLEAR", I4="Y", I5="NA", excl_code="", level="K3",
    level_quote="identifies workload behavior anomalies", level_url=SW_DS,
    ai_quote="Secure Workload utilizes AI/ML technology to analyze and baseline the workload behaviors", ai_url=SW_DS,
    interservice_quote="ability to detect anomalous behavior protects workloads from such malicious lateral movement",
    interservice_url=SW_DS, pop_measure="gartner_pi_ratings", pop_value="45",
    pop_market="Network Security Microsegmentation", pop_rank_in_market="11",
    pop_url="https://www.gartner.com/reviews/product/cisco-secure-workload?marketSeoName=network-security-microsegmentation",
    notes="Second AI component of the same product. Mentions lateral movement, but 'behavior' is not stated to be network behaviour -> I3 UNCLEAR. What happens with anomalies not stated (product page: 'Near real-time alerts, automated policies, and forensics with an auditable record', not tied to this component) -> K3; would be K2 if alert-only is documented.")

row(id="P07", frame="prior-round", tool="Illumio Insights", component="AI security graph detection + Insights Agent (AI agent)",
    vendor="Illumio", oss="no", licence="proprietary (SaaS; free trial)", main_url=IL_DOC,
    what_it_does="Cloud-scale detection of risky east-west traffic and lateral movement from flow data; Insights Agent gives severity-ranked findings and recommended actions; one-click quarantine/containment via Illumio Segmentation",
    ai_function="AI monitors network activity, surfaces anomalies (lateral movement, exfiltration), ranks findings and proposes remediation actions",
    ai_input="network flow and resource/workload data ('flow and workload communication')",
    ai_output_action="findings by severity, recommended actions, one-click remediation/isolation, optional ServiceNow tickets, automatic daily reports",
    human_role="user triggers one-click containment/isolation (approval wording not explicit)",
    docs_access="public docs + free trial self-registration", I1="Y", I2="Y", I3="Y", I4="Y", I5="NA", excl_code="", level="K1b",
    level_quote="Proposes recommended actions based on the severity of detected threats. | instant one-click remediation recommendations",
    level_url=IL_DOC + " ; " + IL_AG,
    ai_quote="Leverages AI to continuously monitor real-time network activity | Illumio now combines AI-powered detection, real-time risk insights, and one-click containment",
    ai_url=IL_DOC + " ; " + IL_GA,
    interservice_quote="surface anomalous activities such as lateral movement and data exfiltration threats | By revealing east-west traffic patterns and lateral movement risks at cloud scale",
    interservice_url=IL_DOC + " ; " + IL_GA, pop_measure="gartner_pi_ratings", pop_value="230",
    pop_market="Network Security Microsegmentation", pop_rank_in_market="3",
    pop_url="https://www.gartner.com/reviews/product/zero-trust-segmentation-platform?marketSeoName=network-security-microsegmentation",
    notes="Insights GA 2025-07-31; Insights Agent press release 2025-10-21 said 'available in public preview' with 'general availability expected in December' (GA itself NOT VERIFIED); agent docs 'Last modified: March 20, 2026', no preview wording. Borderline K1b/K2: no explicit 'human approves' sentence; 'one-click' implies a human click. Gartner: Illumio vendor page has one entry only, 'Zero Trust Segmentation Platform' (vendor page shows '230 Reviews'); no Insights entry -> count is for the parent platform.")

row(id="P08", frame="prior-round", tool="Illumio Zero Trust Segmentation Platform (Illumio Segmentation)",
    component="AI-powered labelling + ML policy recommendations", vendor="Illumio", oss="no", licence="proprietary",
    main_url=IL_24,
    what_it_does="Microsegmentation platform; AI labelling of workloads; ML recommends initial security policies for critical workloads",
    ai_function="AI labels workloads; ML recommends 'day one' security policies",
    ai_input="network traffic, flow logs and workload metadata (labelling)",
    ai_output_action="labels applied automatically; policy recommendations (handling not documented)",
    human_role="NOT DOCUMENTED",
    docs_access="public (press release)", I1="UNCLEAR", I2="Y", I3="Y", I4="Y", I5="NA", excl_code="", level="K3",
    level_quote="Through machine learning, Illumio can now recommend day one security policies for critical workloads",
    level_url=IL_24,
    ai_quote="Through machine learning, Illumio can now recommend day one security policies for critical workloads",
    ai_url=IL_24,
    interservice_quote="by analyzing network traffic, flow logs and workload metadata",
    interservice_url=IL_24, pop_measure="gartner_pi_ratings", pop_value="230",
    pop_market="Network Security Microsegmentation", pop_rank_in_market="3",
    pop_url="https://www.gartner.com/reviews/product/zero-trust-segmentation-platform?marketSeoName=network-security-microsegmentation",
    notes="Only source is press release dated 2024-04-18 -> I1 UNCLEAR (2026 availability of these AI features not verified). Approval of recommended policies not stated -> K3 (K1b if 'recommend' is accepted as implying human provisioning). Labelling is not a defensive action. Same Gartner entry as P07: count each entry once.")

row(id="P09", frame="prior-round", tool="Elastic Security", component="Prebuilt ML anomaly detection jobs - network families (Security: Network, Security: Packetbeat, v3_*_anomalous_network_activity) + ML detection rules",
    vendor="Elastic", oss="source-available", licence="source-available Elastic stack; ML anomaly-detection alerting only on Platinum/Enterprise (stack source licence not re-checked)",
    main_url=EL_819,
    what_it_does="SIEM; prebuilt anomaly-detection jobs model network/host logs; machine_learning rule type turns anomalies into detection alerts",
    ai_function="unsupervised anomaly detection on network logs: traffic spikes, denied traffic, rare destination country, DNS tunnelling, rare domains/URLs/user agents, unusual processes using the network",
    ai_input="ECS-compatible network logs; Packetbeat / Network Packet Capture data; Elastic Defend host network events",
    ai_output_action="anomaly -> detection alert (rule type machine_learning, e.g. severity low, risk score 21)",
    human_role="analyst triages; investigation guide tells the analyst to isolate systems",
    docs_access="public", I1="Y", I2="Y", I3="Y", I4="Y", I5="NA", excl_code="", level="K2",
    level_quote="These anomaly detection jobs automatically detect file system and network anomalies on your hosts. | Immediately isolate affected systems from the network",
    level_url=EL_819 + " ; " + EL_RULE,
    ai_quote="A machine learning job detected an unusually large spike in network traffic.",
    ai_url=EL_RULE,
    interservice_quote="Looks for unusual processes using the network which could indicate command-and-control, lateral movement, [truncated by fetch tool]",
    interservice_url=EL_819, pop_measure="gartner_pi_ratings", pop_value="426",
    pop_market="Security Information and Event Management", pop_rank_in_market="7", pop_url=U_SIEM,
    notes="Yes, a network-traffic ML job family exists: 'Security: Network' (high_count_by_destination_country, high_count_network_denies, high_count_network_events, rare_destination_country) and 'Security: Packetbeat' (packetbeat_dns_tunneling, packetbeat_rare_dns_question, packetbeat_rare_server_domain, packetbeat_rare_urls, packetbeat_rare_user_agent); plus v3_linux/v3_windows_anomalous_network_activity and v3_linux_anomalous_network_port_activity. Only the v3_*_anomalous_network_activity descriptions mention lateral movement; the Security: Network descriptions alone would be UNCLEAR for I3 (no internal/east-west wording). 8.19 page carries 'This documentation is no longer updated'; current docs/reference/security/prebuilt-jobs failed to load (client_error); the current rule page (rule version 110, tags 'Domain: Network', 'Data Source: Network Packet Capture') confirms I1. Licence: subscriptions page footnote 'Alerting rules based on anomaly detection or SLOs are only available on Platinum and Enterprise tiers.' Gartner: SIEM market is OUTSIDE frame; Elastic Security product page shows 458 ratings across 3 markets (SIEM, Endpoint Protection Platforms, +1), so SIEM (426) is the max market.")

row(id="P10", frame="prior-round", tool="Security Onion", component="Onion AI Assistant (LLM agent with tool calls)",
    vendor="Security Onion Solutions", oss="source-available", licence="core: Elastic License 2.0 (ELv2) (LICENSE file, HEAD); Onion AI is a Security Onion Pro (paid) feature",
    main_url=SO_AI,
    what_it_does="LLM assistant inside Security Onion Console (NSM/SOC platform): queries events, cases, detections; acknowledges/escalates alerts; creates, tunes, enables/disables detections",
    ai_function="LLM (Security Onion hosted gateway 'SOAI', Google Gemini with own key, or local OpenAI-compatible model) with tool calling",
    ai_input="security events, alerts, cases and detections of the local Security Onion instance (detections include NIDS rules loaded into Suricata)",
    ai_output_action="tool calls: ack_alerts, escalate_alerts, create_detection, add_overrides, toggle_detections, update_detection_content, update_overrides",
    human_role="approves or rejects each tool request; read-only tools can be set to auto-approve, modifying tools always ask",
    docs_access="public docs", I1="Y", I2="Y", I3="Y", I4="Y", I5="Y", excl_code="", level="K1b",
    level_quote="When the assistant requests any of these tools, the user will be prompted to approve or reject the usage. | tools that modify data will still request explicit user approval.",
    level_url=SO_AI,
    ai_quote="The Onion AI Assistant is your personal AI helper designed to assist you with a variety of tasks | Security Onion now supports local models through any OpenAI-compatible endpoint.",
    ai_url=SO_AI,
    interservice_quote="The assistant will use this tool to create new detections in your local Security Onion instance. | NIDS rules that get loaded into Suricata",
    interservice_url=SO_AI + " ; " + SO_DET, pop_measure="gartner_pi_ratings", pop_value="42",
    pop_market="Intrusion Detection and Prevention Systems (Retired)", pop_rank_in_market="6",
    pop_url="https://www.gartner.com/reviews/product/security-onion",
    notes="I3 is a CHAINED quote (two provider pages): the Onion AI page itself never mentions network data, Zeek or Suricata; network link comes from the Detections page. Human decision whether chained evidence suffices. Version: Security Onion 3.2.0 released 2026-07-29 ('Initial implementation of agentic AI framework'; 'Onion AI Assistant' in Pro list); blog: 'Security Onion 2.4 will reach End Of Life (EOL) on October 1, 2026' -> v3 docs used, the 2.4 assistant page used in round C is for an EOL version. Popularity: Gartner entry 'Security Onion' is the whole platform, in a RETIRED market (53 products); GitHub repo page shows 4.9k stars / 676 forks (web page, not API; API blocked in this session) - do not mix measures. I5 = core is deployable; Assistant needs paid Pro licence and (by default) cloud LLM credits. LICENSE file fetched from raw.githubusercontent.com HEAD.")

for pid, name, vendor, n, pos in [("P11", "Corelight Open NDR Platform", "Corelight", "130", "8"),
                                   ("P12", "FortiNDR", "Fortinet", "35", "15"),
                                   ("P13", "TrendAI Vision One (Trend Micro Vision One NDR)", "TrendAI", "184", "5"),
                                   ("P14", "Cisco Secure Network Analytics", "Cisco Systems", "85", "9")]:
    row(id=pid, frame="prior-round", tool=name, component="covered by NDR market", vendor=vendor, oss="no",
        I1="NA", I2="NA", I3="NA", I4="NA", I5="NA", level="",
        pop_measure="gartner_pi_ratings", pop_value=n, pop_market="Network Detection and Response",
        pop_rank_in_market=pos, pop_url=U_NDR,
        notes="Covered by NDR market (GPI:Network Detection and Response, 64 products, sort 'Number of Ratings, High to Low'); not screened in this file (NA = not screened here). " +
              ("Gartner entry name is 'TrendAI Vision One' (vendor 'TrendAI'); page text describes XDR across endpoints, servers, cloud, email - NDR-specificity of the entry is UNCLEAR; Trend Micro -> TrendAI rename NOT VERIFIED on vendor site." if pid == "P13" else "") +
              (" Round C had 34 ratings; 35 on this fetch." if pid == "P12" else ""))

# ---------------- outside-frame market lists ----------------
FW = [("FortiGate: Next Generation Firewall (NGFW)", "Fortinet", 4.6, 2837), ("Check Point Quantum", "Check Point Software Technologies", 4.5, 1808),
      ("Sophos Firewall", "Sophos", 4.8, 1343), ("PA-Series", "Palo Alto Networks", 4.6, 1167), ("Cisco Secure Firewall", "Cisco Systems", 4.8, 1109),
      ("Unified Security Gateway (USG)", "Huawei", 4.9, 312), ("Firebox", "WatchGuard", 4.5, 295), ("SRX Series", "Hewlett Packard Enterprise (HPE)", 4.7, 233),
      ("Barracuda CloudGen Firewall", "Barracuda", 4.5, 230), ("Azure Firewall", "Microsoft", 4.3, 226), ("SonicWall TZ Series", "SonicWall", 4.7, 206),
      ("VM Series", "Palo Alto Networks", 4.6, 198), ("Check Point Cloud Firewall", "Check Point Software Technologies", 4.6, 188),
      ("Sophos SG UTM (Legacy)", "Sophos", 4.5, 144), ("Hillstone E-Series Next-Generation Firewalls", "Hillstone Networks", 4.7, 131),
      ("Check Point SASE", "Check Point Software Technologies", 4.6, 120), ("F5 BIG-IP Advanced Firewall Manager", "F5", 4.4, 97),
      ("XTM (Legacy)", "WatchGuard", 4.5, 79), ("Versa SASE", "Versa Networks", 4.7, 76), ("Hillstone A-Series Next Generation Firewall", "Hillstone Networks", 4.7, 69)]
SIEM = [("Splunk Enterprise", "Cisco Systems (Splunk)", 4.5, 1100), ("LogRhythm SIEM", "Exabeam", 4.3, 722), ("IBM Security QRadar SIEM", "IBM", 4.4, 676),
        ("Splunk Enterprise Security", "Cisco Systems (Splunk)", 4.5, 587), ("Falcon Next-Gen SIEM", "CrowdStrike", 4.7, 492),
        ("Trellix Enterprise Security Manager", "Trellix", 4.4, 465), ("Elastic Security", "Elastic", 4.5, 426), ("Securonix Unified Defense SIEM", "Securonix", 4.7, 425),
        ("Splunk Cloud Platform", "Cisco Systems (Splunk)", 4.3, 401), ("Guardsix SIEM", "Guardsix", 3.9, 380), ("InsightIDR", "Rapid7", 4.4, 374),
        ("SolarWinds Security Event Manager (SEM)", "SolarWinds", 4.2, 334), ("FortiSIEM", "Fortinet", 4.8, 317), ("ManageEngine ADAudit Plus", "ManageEngine", 4.5, 300),
        ("Graylog", "Graylog", 4.4, 286), ("Exabeam New-Scale Fusion", "Exabeam", 4.4, 258), ("OpenText Enterprise Security Manager", "OpenText", 4.3, 255),
        ("Microsoft Sentinel", "Microsoft", 4.5, 247), ("ManageEngine EventLog Analyzer", "ManageEngine", 4.3, 185),
        ("Sumo Logic Intelligent Operations Platform", "Sumo Logic", 4.3, 177)]
XDR = [("Sophos Endpoint", "Sophos", 4.8, 355), ("SentinelOne Singularity Endpoint", "SentinelOne", 4.7, 234), ("CrowdStrike Falcon", "CrowdStrike", 4.7, 166),
       ("Microsoft Defender Suite", "Microsoft", 4.4, 124), ("TrendAI Vision One - Endpoint Security", "TrendAI", 4.6, 110), ("Cynet", "Cynet", 4.7, 81),
       ("Cortex XDR", "Palo Alto Networks", 4.5, 73), ("Cisco XDR", "Cisco Systems", 4.5, 51), ("Trellix XDR Platform", "Trellix", 4.5, 19),
       ("FortiEDR", "Fortinet", 4.6, 13), ("Sangfor Athena XDR", "Sangfor Technologies", 5, 13), ("METRAS", "SITE", 5, 11),
       ("Open XDR Platform", "Stellar Cyber", 4.5, 11), ("Barracuda Managed XDR", "Barracuda", 4.7, 9), ("ThreatBook OneSEC EDR", "ThreatBook", 5, 9),
       ("Adlumin", "N-able", 4.4, 8), ("ESET PROTECT Platform", "ESET", 4.3, 6), ("Secureworks Taegis", "Sophos (as listed)", 4.7, 6),
       ("TrendAI Vision One - XDR", "TrendAI", 4.2, 6), ("COGNNA Nexus", "COGNNA", 4.6, 5)]

def ranks(lst):
    # competition ranking by ratings (ties share the lowest position), page order kept
    out = []
    for i, (_, _, _, n) in enumerate(lst):
        first = next(j for j, x in enumerate(lst) if x[3] == n) + 1
        last = max(j for j, x in enumerate(lst) if x[3] == n) + 1
        out.append(str(first) if first == last else f"{first} (tie {first}-{last})")
    return out

for code, mname, url, lst, total, extra in [
        ("FW", "Hybrid Mesh Firewall (requested URL network-firewalls)", U_FW, FW, 67, "Sort control present, selected value not shown; list is in descending order of ratings."),
        ("SIEM", "Security Information and Event Management (SIEM)", U_SIEM, SIEM, 115, "First sort option 'Number of Ratings, High to Low' (selection not clearly indicated); list is in descending order of ratings."),
        ("XDR", "Extended Detection and Response (XDR) (Retired)", U_XDR, XDR, 39, "Market marked '(Retired)'. First sort option 'Number of Ratings, High to Low'.")]:
    rk = ranks(lst)
    for i, (p, v, star, n) in enumerate(lst):
        note = f"Outside frame: market definition/features do not mention internal network traffic. Products 1-20 of {total}. Star rating {star}. {extra} Not screened."
        if p == "Elastic Security":
            note += " Screened separately as prior-round row P09."
        if p == "Open XDR Platform":
            note += " Same entry also in NDR market (248 ratings, position 4)."
        row(id=f"O-{code}-{i+1:02d}", frame="outside-frame", tool=p, vendor=v, oss="no",
            I1="NA", I2="NA", I3="NA", I4="NA", I5="NA",
            pop_measure="gartner_pi_ratings", pop_value=str(n), pop_market=mname,
            pop_rank_in_market=rk[i], pop_url=url, notes=note)

with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLS, quoting=csv.QUOTE_ALL)
    w.writeheader()
    w.writerows(rows)

# word-count check on quotes (each quote part <= 40 words)
for r in rows:
    for c in ("level_quote", "ai_quote", "interservice_quote"):
        for part in r[c].split(" | "):
            if len(part.split()) > 40:
                print("TOO LONG", r["id"], c, len(part.split()))
print(len(rows), "rows written")
