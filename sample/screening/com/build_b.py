import csv
OUT = "<sample>/screening/com/B_ndr_mseg_idps.csv"
COLS = ["id","frame","tool","component","vendor","oss","licence","main_url","what_it_does","ai_function","ai_input","ai_output_action","human_role","docs_access","I1","I2","I3","I4","I5","excl_code","level","level_quote","level_url","ai_quote","ai_url","interservice_quote","interservice_url","pop_measure","pop_value","pop_market","pop_rank_in_market","pop_url","date_checked","notes"]
D = "2026-10-25"
NDR = ("GPI:Network Detection and Response", "Network Detection and Response", "https://www.gartner.com/reviews/market/network-detection-and-response")
MSG = ("GPI:Network Security Microsegmentation", "Network Security Microsegmentation", "https://www.gartner.com/reviews/market/network-security-microsegmentation")
IDP = ("GPI:Intrusion Detection and Prevention Systems (Retired)", "Intrusion Detection and Prevention Systems (Retired)", "https://www.gartner.com/reviews/market/intrusion-prevention-systems")
WF = " Quotes: WebFetch asked for verbatim text (raw HTML not reachable: gartner/vendor via proxy blocked); not checked against raw HTML."
rows = []
def add(mk, rank, ratings, tool, vendor, **kw):
    frame, mname, murl = mk
    prefix = {"GPI:Network Detection and Response":"B-NDR","GPI:Network Security Microsegmentation":"B-MSG"}.get(frame, "B-IDP")
    r = {c: "" for c in COLS}
    r.update(dict(id=f"{prefix}-{rank:02d}", frame=frame, tool=tool, vendor=vendor, oss="no", licence="proprietary",
                  pop_measure="Gartner PI ratings", pop_value=str(ratings), pop_market=mname, pop_rank_in_market=str(rank),
                  pop_url=murl, date_checked=D, I5="NA"))
    r.update(kw)
    rows.append(r)

NS = dict(I1="UNCLEAR", I2="UNCLEAR", I3="UNCLEAR", I4="UNCLEAR", level="UNCLEAR",
          what_it_does="NOT VERIFIED (vendor page not opened)", ai_function="NOT VERIFIED", ai_input="NOT VERIFIED",
          ai_output_action="NOT VERIFIED", human_role="NOT VERIFIED", docs_access="NOT VERIFIED")

# ---------------- NDR ----------------
add(NDR,1,630,"Darktrace / NETWORK","Darktrace",
    component="Darktrace / HYBRID NETWORK Adaptive AI + Autonomous Response",
    main_url="https://www.darktrace.com/products/hybrid-network",
    what_it_does="NDR across on-prem/virtual networks, multi-cloud, OT; detects behavioural deviations and contains threats",
    ai_function="Adaptive AI learns a per-organisation behavioural profile from network traffic; flags deviations; correlates lateral movement",
    ai_input="Encrypted and decrypted network traffic from on-prem and virtual networks, multi-cloud, OT, plus identity/endpoint context",
    ai_output_action="Autonomous containment natively or via firewalls/EDR/SOAR/ITSM",
    human_role="Configures response policies; optional Human Confirmation mode (per earlier round)",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K1a",
    level_quote="and stop them automatically before they spread across your hybrid network.",
    level_url="https://www.darktrace.com/products/hybrid-network",
    ai_quote="Darktrace / HYBRID NETWORK's Adaptive AI learns each organization's network from scratch, and its approach",
    ai_url="https://www.darktrace.com/products/hybrid-network",
    interservice_quote="Darktrace / HYBRID NETWORK correlates behavior across network, cloud, identity, and OT activity to reveal when a sequence of otherwise-legitimate actions indicates lateral movement,",
    interservice_url="https://www.darktrace.com/products/hybrid-network",
    notes="Fetched /products/network, final URL /products/hybrid-network. (c) 2026. I3 basis COMPOSITE (AI sentence + lateral-movement sentence, same page); also 'builds this understanding through a Unique Behavioral Profile learned from each organization's own network traffic'. Default autonomy: Human Confirmation mode exists per C_populacija row ('Many organizations start in Human Confirmation mode...', https://www.darktrace.com/darktrace-autonomous-response) - NOT re-opened 25.10; not found on hybrid-network page. Interservice quote = two consecutive segments joined."+WF)
add(NDR,2,472,"Vectra AI Platform","Vectra AI",
    component="AI Detections for Network + Host/Account Lockdown (automated mode)",
    main_url="https://www.vectra.ai/platform",
    what_it_does="NDR/XDR platform: AI detections across network, identity, cloud; triage, prioritisation, response",
    ai_function="AI detections of attacker behaviour; AI triage/stitching/prioritisation",
    ai_input="Network traffic (east-west and north-south), identity and cloud telemetry",
    ai_output_action="Prioritised detections; automated Lockdown when score thresholds are passed (via EDR/AD integration)",
    human_role="Chooses automated vs manual lockdown mode; can pivot to third-party playbooks",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K1a",
    level_quote="In automated mode, action is taken once privilege, threat and certainty score thresholds have been passed.",
    level_url="https://docs.vectra.ai/configuration/response/lockdown/host-lockdown-edr",
    ai_quote="Instant AI Detections find any attack, known or unknown, based on real-world behaviors",
    ai_url="https://www.vectra.ai/platform",
    interservice_quote="AI Detections for Network surface attackers moving laterally — both east-west traffic and north-south traffic",
    interservice_url="https://www.vectra.ai/platform",
    notes="Fetched /products/ndr, final URL /platform. (c) 2026. I3 basis SINGLE (AI + east-west in one sentence). Level quote reused from C_populacija (docs page not re-opened 25.10); lockdown doc itself does not name AI, scores come from AI detections; action executed through EDR integration; manual mode available. Page also: 'Enforced containment across identity, devices, and network traffic with 360 Response.'"+WF)
add(NDR,3,277,"RevealX","ExtraHop",
    component="RevealX ML detections",
    main_url="https://www.extrahop.com/platform",
    what_it_does="Packet-level NDR with decryption and forensics",
    ai_function="Cloud-scale ML threat detection over L2-L7 wire data",
    ai_input="Network packets/wire data incl. decrypted traffic",
    ai_output_action="Detections/prioritised alerts; response via integrations (SOAR/firewall partners)",
    human_role="Investigates; response through partner integrations/playbooks",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K2",
    level_quote="Reveal(x) handles detection and investigation while powerful integrations with solutions like Phantom and Palo Alto enable augmented and automated response workflows.",
    level_url="https://assets.extrahop.com/datasheets/revealx-product-datasheet.pdf",
    ai_quote="Harness the power of unified decryption, packet-level network forensics, and cloud-scale machine learning to see every packet and every application in every conversation on your network.",
    ai_url="https://www.extrahop.com/platform",
    interservice_quote="Detect encrypted threats moving laterally across your network.",
    interservice_url="https://www.extrahop.com/platform",
    notes="Fetched /platform/revealx, final URL /platform. (c) 2026. I3 basis COMPOSITE (no sentence ties ML to east-west; datasheet (c) 2021: 'With full East-West visibility from the data center to the cloud to the edge,'). Response = partner/user-built automation -> K2. Level quote from 2021 datasheet (two consecutive segments joined). R3 noted human initiates isolation (docs 9.9) - not re-opened."+WF)
add(NDR,4,248,"Open XDR Platform","Stellar Cyber",
    component="Stellar Cyber NDR sensors + ML detection",
    main_url="https://stellarcyber.ai/platform/",
    what_it_does="Open XDR/SecOps platform with NDR sensors, SIEM, automated response",
    ai_function="Supervised and unsupervised ML plus rules for threat detection; 'AI-driven decisioning'",
    ai_input="Network telemetry (NDR sensors) and other security data",
    ai_output_action="Detections/cases; response 'automatically or manually' (mechanism not tied to ML on page)",
    human_role="'human oversight'; manual or automated response",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K2",
    level_quote="Respond to threats automatically or manually directly from the platform.",
    level_url="https://stellarcyber.ai/platform/",
    ai_quote="Combines static rules, supervised and unsupervised machine learning, and automated threat hunting",
    ai_url="https://stellarcyber.ai/platform/",
    interservice_quote="Deep network telemetry & lateral movement visibility.",
    interservice_url="https://stellarcyber.ai/platform/",
    notes="/platform/ndr/ failed; /platform/ used. Modified 2026-10-23, (c) 2026. I3 basis COMPOSITE (also 'Expose attackers pivoting inside your environment.'). BORDERLINE K2/K1a: page says automatic response exists but does not say ML output triggers it; also 'AI-driven decisioning with human oversight for modern SOC teams.' Platform entry (Open XDR); may have more ratings in SIEM/XDR markets - NOT VERIFIED."+WF)
add(NDR,5,184,"TrendAI Vision One","TrendAI (Trend Micro)",
    component="Vision One Network Detection and Response (Deep Discovery Inspector)",
    main_url="https://www.trendmicro.com/en/business/products/network/advanced-threat-protection/inspector.html",
    what_it_does="NDR appliance monitoring east-west and north-south traffic, part of Vision One platform",
    ai_function="NOT FOUND on NDR page (AI only in branding)",
    ai_input="Network traffic (east-west, north-south)",
    ai_output_action="Detections; correlation in Vision One; blocking NOT FOUND",
    human_role="'prioritize your response' (human)",
    docs_access="public",I1="Y",I2="UNCLEAR",I3="Y",I4="Y",level="UNCLEAR",
    interservice_quote="A single Network Detection and Response appliance monitors east-west traffic (or lateral movement) and north-south traffic.",
    interservice_url="https://www.trendmicro.com/en/business/products/network/advanced-threat-protection/inspector.html",
    notes="I2 NOT VERIFIED: page attributes no function to AI/ML ('TrendAI' is brand). Datasheet https://www.trendmicro.com/content/dam/trendmicro/global/en/core/docs/datasheets/ds-network-detection-response.pdf NOT read (budget). Gartner entry is the whole Vision One platform; likely more ratings in XDR/endpoint markets - NOT VERIFIED. (c) 2026."+WF)
add(NDR,6,150,"ThreatBook TDP NDR","ThreatBook",
    component="TDP AI engine (200+ AI models, BookAI) + automated TCP-reset blocking",
    main_url="https://threatbook.io/product/threatbook-tdp",
    what_it_does="NDR / threat detection platform with TI fusion and inline TCP-reset blocking, firewall linkage",
    ai_function="200+ AI models + ML anomaly detection on traffic, fused with threat intelligence",
    ai_input="Network traffic incl. internal host and internal device-to-agent traffic",
    ai_output_action="Automated TCP reset blocking; firewall blocking via linkage; alerts to SOC/SIEM",
    human_role="Analysts handle confirmed intrusions; page says 'No manual intervention required at any stage.'",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K1a",
    level_quote="Automated TCP reset blocking (99% rate) stops attacks in-flight.",
    level_url="https://threatbook.io/product/threatbook-tdp",
    ai_quote="200+ AI models fused with live ThreatBook threat intelligence analyze traffic continuously.",
    ai_url="https://threatbook.io/product/threatbook-tdp",
    interservice_quote="TCP session mechanism sends reset packets to attacking IP and internal host simultaneously",
    interservice_url="https://threatbook.io/product/threatbook-tdp",
    notes="(c) 2026. Also: '200+ AI models including ThreatBook BookAI to shut down threats across every phase of an intrusion.' and 'detecting sensitive behaviors including external access to internal agent services, internal device-to-agent traffic,'. BORDERLINE: I3 wording is weak (no 'east-west'; internal host / internal device-to-agent traffic); K1a depends on reading that blocking is driven by AI models rather than TI/rules. /tdp URL failed; product URL found via search."+WF)
add(NDR,7,135,"Gatewatcher NDR Platform","Gatewatcher",
    component="Trackwatch detection engines (incl. Machine Learning)",
    main_url="https://www.gatewatcher.com/en/product/threat-detection-system/",
    what_it_does="NDR probe/detection system with multiple engines; E/W and N/S coverage",
    ai_function="Machine-learning detection engine among static and heuristic engines",
    ai_input="Network traffic captured by probes",
    ai_output_action="Prioritised alerts; 'Automatic or SOC-controlled orchestration' via existing defences (not tied to ML)",
    human_role="SOC qualification and remediation",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K2",
    level_quote="This approach allows for rapid qualification and remediation by SOC experts",
    level_url="https://www.gatewatcher.com/en/product/threat-detection-system/",
    ai_quote="Trackwatch® enables the detection of concealed threats through their analysis using a combination of detection engines (static, heuristic, Machine Learning)",
    ai_url="https://www.gatewatcher.com/en/product/threat-detection-system/",
    interservice_quote="By providing comprehensive coverage of East/West and North/South traffic, NDR correlates weak signals",
    interservice_url="https://www.gatewatcher.com/en/use-case/correlate-internal-and-external-alert-signals-e-w-n-s/",
    notes="Fetched /our-solutions/trackwatch/, final URL /product/threat-detection-system/ (modified 2026-10-23). I3 basis COMPOSITE ACROSS TWO PAGES (use-case page has no ML wording; product page has no E/W wording) - human decision. BORDERLINE K2/K1a: use case lists 'Automatic or SOC-controlled orchestration'."+WF)
add(NDR,8,130,"Corelight Open NDR Platform","Corelight",
    component="Open NDR ML detections (+ AI triage/summaries)",
    main_url="https://corelight.com/platform/",
    what_it_does="Zeek-based open NDR: network evidence, ML/behavioural/signature detections, cloud sensors",
    ai_function="ML + behavioural analytics + signatures + TI produce prioritised alerts; AI summaries and agentic triage",
    ai_input="Network traffic (hybrid and east-west), cloud sensors AWS/Azure/GCP",
    ai_output_action="Prioritised aggregated alerts; guided responses; no block action found",
    human_role="Analyst triage and response",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K2",
    level_quote="fuses machine learning, behavioral analytics, curated signatures, and threat intelligence to deliver prioritized, aggregated alerts based on risk, with expert-tuned detections that reduce alert fatigue.",
    level_url="https://corelight.com/platform/",
    ai_quote="Passive AI/ML intelligent monitors for any architecture",
    ai_url="https://corelight.com/platform/",
    interservice_quote="Unified Visibility (hybrid and \"east-west\" traffic)",
    interservice_url="https://corelight.com/platform/",
    notes="Fetched /products/open-ndr, final URL /platform/. (c) 2025 + 2026 award. I3 basis COMPOSITE. Level quote = two segments joined (consecutive per extraction). Also listed in IDPS (Retired) with 9 ratings -> this NDR row (130) is the ranking row. Built on open-source Zeek (K0)."+WF)
add(NDR,9,85,"Cisco Secure Network Analytics","Cisco Systems",
    component="SNA behavioural modelling + multilayered ML",
    main_url="https://www.cisco.com/site/us/en/products/security/security-analytics/secure-network-analytics/index.html",
    what_it_does="Flow-based network analytics (ex-Stealthwatch): behavioural modelling, ML, encrypted traffic analytics",
    ai_function="Behavioural modelling and multilayered ML on flow telemetry",
    ai_input="Flow records across network segments; encrypted traffic metadata",
    ai_output_action="Alarms (e.g. lateral movement, exfiltration); automation mentioned without detail",
    human_role="Investigates alarms, forensics",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K2",
    level_quote="Get alarmed on data hoarding, data exfiltration, and suspicious lateral movements.",
    level_url="https://www.cisco.com/c/en/us/products/collateral/security/stealthwatch/datasheet-c78-739398.html",
    ai_quote="non–signature-based advanced analytics that include behavioral modeling and machine learning algorithms",
    ai_url="https://www.cisco.com/c/en/us/products/collateral/security/stealthwatch/datasheet-c78-739398.html",
    interservice_quote="Monitors flow traffic across hundreds of network segments simultaneously so that you can spot suspicious network behavior.",
    interservice_url="https://www.cisco.com/c/en/us/products/collateral/security/stealthwatch/datasheet-c78-739398.html",
    notes="Datasheet 'Updated:January 10, 2024'; product page meta-date 2026-07-15 (I1). Product page: 'industry-leading machine learning and behavioral modeling' but no internal/E-W wording. I3 basis COMPOSITE (same datasheet; no 'east-west' word). Product page mentions 'automated response actions' without detail."+WF)
add(NDR,10,82,"LinkShadow iNDR","LinkShadow",
    component="LinkShadow NDR (platform AI)",
    main_url="https://www.linkshadow.com/",
    what_it_does="NDR platform (homepage only)",
    ai_function="Platform-level 'AI-driven intelligence'; NDR AI function not described",
    ai_input="NOT FOUND", ai_output_action="NOT FOUND", human_role="NOT FOUND",
    docs_access="public (homepage only)",I1="Y",I2="UNCLEAR",I3="UNCLEAR",I4="Y",level="K3",
    level_quote="Discover how LinkShadow combines AI-driven intelligence, visibility, and response to secure modern digital environments",
    level_url="https://www.linkshadow.com/",
    ai_quote="Discover how LinkShadow combines AI-driven intelligence, visibility, and response to secure modern digital environments",
    ai_url="https://www.linkshadow.com/",
    notes="Homepage never names 'iNDR'; product page not opened (budget). (c) 2026. Not included: I3 UNCLEAR."+WF)
add(NDR,11,69,"Hillstone Breach Detection System","Hillstone Networks",
    component="Hillstone NDR (BDS) ML behaviour analysis",
    main_url="https://www.hillstonenet.com/wp-content/uploads/Hillstone_NDR-6.1_EN.pdf",
    what_it_does="NDR protecting critical intranet servers; signature + ML detection; firewall/XDR integration",
    ai_function="ML analyses user behaviour to uncover hidden threats",
    ai_input="Intranet traffic to/from critical servers, C&C connections",
    ai_output_action="Threat alerts; blocking via Hillstone/third-party firewalls after admin validation",
    human_role="Admin validates alerts and adds IPs/threats to blacklist or policies",
    docs_access="public (datasheet PDF)",I1="Y",I2="Y",I3="Y",I4="Y",level="K2",
    level_quote="After the security admin or network operators analyze and validate threat alerts, they can add threat elements such as IP addresses, type of threats etc., to the blacklist or security policies,",
    level_url="https://www.hillstonenet.com/wp-content/uploads/Hillstone_NDR-6.1_EN.pdf",
    ai_quote="combines proven methods, such as signature- based detection with advanced machine learning to analyze user behavior and uncover hidden threats.",
    ai_url="https://www.hillstonenet.com/wp-content/uploads/Hillstone_NDR-6.1_EN.pdf",
    interservice_quote="Hillstone NDR focuses on protecting critical servers within the intranet, detecting unknown and 0-day threat attacks",
    interservice_url="https://www.hillstonenet.com/wp-content/uploads/Hillstone_NDR-6.1_EN.pdf",
    notes="Product page /products/breach-detection-system-bds/ failed; datasheet found via search. Datasheet: 'Hillstone NDR, with its product, the Breach Detection System (BDS)'; (c) 2026; version code EX-08.01-BDS-V6.1-0326-EN-01. I3 basis COMPOSITE (intranet, no 'east-west'). BORDERLINE: datasheet also says 'to automatically mitigate threats and ensure' in XDR context (not tied to ML)."+WF)
add(NDR,12,67,"Sangfor Athena NDR","Sangfor Technologies",
    component="Athena NDR AI/ML detection + automatic response via Athena NGFW/EPP",
    main_url="https://www.sangfor.com/sites/default/files/2025-06/sangfor-br-p-athena-ndr-brochure-20250612.pdf",
    what_it_does="NDR with AI/ML/UEBA detection and coordinated response through Sangfor NGFW and EPP",
    ai_function="AI algorithms and ML for real-time anomaly detection; UEBA baselines",
    ai_input="Network-wide traffic (internal/east-west NOT stated)",
    ai_output_action="Automatic response: NGFW blocks IOCs, isolates infected segments; EPP isolates hosts",
    human_role="NOT FOUND (approval not stated)",
    docs_access="public (brochure PDF)",I1="Y",I2="Y",I3="UNCLEAR",I4="Y",level="K1a",
    level_quote="takes instructions from Athena NDR to block Indicators of Compromise (IOCs) and isolate infected network segments.",
    level_url="https://www.sangfor.com/sites/default/files/2025-06/sangfor-br-p-athena-ndr-brochure-20250612.pdf",
    ai_quote="Athena NDR leverages advanced AI algorithms and machine learning techniques to",
    ai_url="https://www.sangfor.com/sites/default/files/2025-06/sangfor-br-p-athena-ndr-brochure-20250612.pdf",
    notes="Brochure 2025-06-12, (c) 2025. Product page /cybersecurity/products/cyber-command-ndr failed. I3 UNCLEAR: no internal/E-W/lateral wording (only diagram labels 'Internal Server Zone A/B'). If a Sangfor page states E-W analysis -> include as K1a candidate. Also 'enables automatic response to identified security threats.' Datasheet https://www.sangfor.com/downloads/athena_ndr_datasheet not read."+WF)
add(NDR,13,42,"Symantec Security Analytics","Broadcom", notes="Vendor page https://www.broadcom.com/products/cybersecurity/network/network-forensics-security-analytics failed (client_error); not screened (budget).", **NS)
add(NDR,14,40,"Lumu Defender","Lumu",
    **{**NS, "I1":"Y", "I4":"Y", "docs_access":"public (homepage)", "what_it_does":"Continuous Compromise Assessment from network metadata (homepage only)"},
    main_url="https://lumu.io/",
    notes="Homepage: no AI/ML attribution found, no E-W wording; only customer quotes on automated blocking. Product page lumu.io/product/ not opened (budget). Page modified 2026-09-23. I2 UNCLEAR.")
add(NDR,15,35,"FortiNDR","Fortinet",
    component="FortiNDR AI-based detections (+ FortiAI-Assist)",
    main_url="https://www.fortinet.com/products/network-detection-and-response",
    what_it_does="NDR for hybrid, air-gapped, containerized and cloud networks",
    ai_function="AI-based detections of attacker behaviour; FortiAI-Assist for investigation",
    ai_input="Network traffic",
    ai_output_action="Detections; IP banning on FortiGate described as analyst action; automation via connectors",
    human_role="Analyst bans IPs / investigates",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K2",
    level_quote="allowing security analysts to ban impacted IP addresses.",
    level_url="https://www.fortinet.com/products/network-detection-and-response",
    ai_quote="With AI-based detections and expert analysis, security teams can spot the evidence of attacker behavior early,",
    ai_url="https://www.fortinet.com/products/network-detection-and-response",
    interservice_quote="We explore how FortiNDR Cloud detects lateral movement once an attacker has bypassed your perimeter security.",
    interservice_url="https://www.fortinet.com/products/network-detection-and-response",
    notes="(c) 2026. Ratings now 35 (C file: 34). I3 basis COMPOSITE (lateral-movement sentence is a resource teaser about FortiNDR Cloud; also 'throughout complex hybrid networks, air-gapped, containerized, and cloud environments.')."+WF)
add(NDR,16,29,"NetWitness Platform","NetWitness",
    **{**NS, "I1":"Y", "docs_access":"public (blog)"},
    main_url="https://www.netwitness.com/?p=16135",
    notes="Only a vendor blog (2026-06-15) opened: generic NDR wording on east-west; no AI/ML claim for NetWitness ('When integrated with UEBA, it adds another layer of context'). Product page not opened (budget).")
add(NDR,17,17,"Scrutinizer","Plixer", notes="Not screened (budget).", **NS)
add(NDR,18,16,"Sophos NDR","Sophos",
    component="Sophos NDR AI/deep-learning detection engines",
    main_url="https://www.sophos.com/en-us/products/network-detection-and-response",
    what_it_does="NDR monitoring traffic inside the network; feeds Sophos Firewall / MDR",
    ai_function="AI threat detection of malicious traffic patterns; deep learning model for encrypted traffic",
    ai_input="Network traffic inside the network (east-west), encrypted traffic metadata",
    ai_output_action="Detections; analysts push threat feed to Sophos Firewall which can isolate/block automatically",
    human_role="Analyst pushes threat feed / investigates and acts",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K2",
    level_quote="analysts can immediately push a threat feed to Sophos Firewall that can coordinate an Active Threat Response to isolate and block malicious activity automatically",
    level_url="https://www.sophos.com/en-us/products/network-detection-and-response",
    ai_quote="Sophos NDR provides AI threat detection of malicious traffic patterns",
    ai_url="https://www.sophos.com/en-us/products/network-detection-and-response",
    interservice_quote="NDR reveals what is happening inside your network (east-west traffic)",
    interservice_url="https://www.sophos.com/en-us/products/network-detection-and-response",
    notes="(c) 2026. I3 basis COMPOSITE (same page). BORDERLINE K2/K1a: page also says 'automatically isolating a compromised host and blocking related malicious communications' (context not extracted). Level quote = two segments joined."+WF)
add(NDR,19,15,"QAX SkyEye","QAX", notes="Not screened (budget).", **NS)
add(NDR,20,14,"Exeon.NDR","Exeon",
    component="Exeon.NDR AI analytics",
    main_url="https://exeon.com/",
    what_it_does="NDR (and UEBA) with AI-based analysis",
    ai_function="'AI specially developed for advanced security analysis'; ML algorithms (function not specified)",
    ai_input="Network traffic (scope not explicit)", ai_output_action="NOT FOUND (alerts per testimonial)", human_role="NOT FOUND",
    docs_access="public (homepage)",I1="Y",I2="Y",I3="UNCLEAR",I4="Y",level="K3",
    level_quote="Our Network Detection & Response solution (Exeon.NDR) uses AI specially developed for advanced security analysis,",
    level_url="https://exeon.com/",
    ai_quote="Our Network Detection & Response solution (Exeon.NDR) uses AI specially developed for advanced security analysis,",
    ai_url="https://exeon.com/",
    notes="(c) 2026. I3 UNCLEAR: closest 'Superior network visibility, not restricted to core switch traffic only'. Not included."+WF)

# ---------------- Microsegmentation ----------------
add(MSG,1,277,"AlgoSec Horizon","AlgoSec",
    component="AI application discovery (AppViz)",
    main_url="https://www.algosec.com/products/algosec-horizon",
    what_it_does="Network security policy management: app connectivity mapping, risk analysis, automated policy change",
    ai_function="AI identifies business applications and discovers application dependencies/connectivity",
    ai_input="Network connectivity / application dependencies (traffic scope not explicit)",
    ai_output_action="Application discovery and mapping; policy change automation not tied to AI",
    human_role="Approval of policy changes NOT FOUND",
    docs_access="public",I1="Y",I2="Y",I3="UNCLEAR",I4="Y",level="K2",
    level_quote="Leverage advanced AI to intelligently analyze and discover application dependencies across your network.",
    level_url="https://www.algosec.com/products/algosec-horizon",
    ai_quote="Leverage advanced AI to identify your business applications and their network connectivity accurately",
    ai_url="https://www.algosec.com/products/algosec-horizon",
    notes="(c) 2004-2025. I3 UNCLEAR: no east-west/internal/lateral wording; 'application dependencies across your network' could be read as internal - human decision. Not included."+WF)
add(MSG,2,270,"Akamai Guardicore Segmentation","Akamai",
    component="AI policy recommendations / AI labelling",
    main_url="https://www.akamai.com/products/segmentation",
    what_it_does="Microsegmentation of east-west traffic across data centre, cloud, hybrid",
    ai_function="AI analyses traffic patterns, maps dependencies, auto-labels assets, generates segmentation policy recommendations with confidence scoring",
    ai_input="Network- and process-level traffic/flow data",
    ai_output_action="Policy recommendations; enforcement after human validation",
    human_role="Validates AI-suggested policies before enforcement",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K1b",
    level_quote="Our AI suggests and stimulates segmentation policies based on behavioral baselines, reducing manual effort while allowing human validation before enforcement.",
    level_url="https://www.akamai.com/products/segmentation",
    ai_quote="AI analyzes traffic patterns and evaluates exposure to generate policy recommendations with confidence scoring,",
    ai_url="https://www.akamai.com/products/segmentation",
    interservice_quote="It is a microsegmentation platform that uses AI and built-in controls to protect east-west traffic",
    interservice_url="https://www.akamai.com/products/segmentation",
    notes="(c) 2026. I3 basis SINGLE. Level quote = two consecutive segments joined. Page also: 'Automatically update policies as workloads move or scale across hybrid environments.' (not tied to AI)."+WF)
add(MSG,3,230,"Zero Trust Segmentation Platform","Illumio",
    component="Illumio Insights / AI security graph (detection + containment)",
    main_url="https://www.illumio.com/blog/detect-and-contain-lateral-movement-in-the-cloud-with-illumio-insights",
    what_it_does="Microsegmentation platform; Insights adds AI detection of lateral movement and containment",
    ai_function="AI security graph maps workloads/communications; AI highlights anomalies and lateral moves",
    ai_input="Logs, flows, telemetry of workloads and communications",
    ai_output_action="Detections; containment (one-click per launch news; 'Automated containment' bullet on blog)",
    human_role="One-click containment (per 2025 launch news); approval otherwise not stated",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K1b",
    level_quote="Immediately neutralizes potential risks and reduces the mean time to respond (MTTR) with one-click containment.",
    level_url="https://www.illumio.com/news/introducing-illumio-insights",
    ai_quote="It connects every workload, user, and communication, then uses AI to highlight unusual patterns.",
    ai_url="https://www.illumio.com/blog/detect-and-contain-lateral-movement-in-the-cloud-with-illumio-insights",
    interservice_quote="By leveraging the AI security graph, Insights allows you to see, understand, prioritize, and contain lateral movement attacks before they spread through your network.",
    interservice_url="https://www.illumio.com/blog/detect-and-contain-lateral-movement-in-the-cloud-with-illumio-insights",
    notes="Blog dated 2025-09-18. I3 basis SINGLE. Level quote reused from C_populacija (news page 2025-04-14, NOT re-opened 25.10). BORDERLINE K1b/K1a: blog says 'Automated containment: instantly block risky east-west connections with policy enforcement.' - not stated that AI triggers it without approval. Gartner entry = ZTS Platform (description mentions 'Illumio AI Security Graph'); Insights is a separate product."+WF)
add(MSG,4,229,"FortiGate Next-Generation Firewall","Fortinet",
    component="FortiGuard AI-powered security services / AI-ML anomaly modelling",
    main_url="https://www.fortinet.com/products/next-generation-firewall",
    what_it_does="NGFW (firewall, IPS, app control, VPN)",
    ai_function="AI/ML-based anomaly modelling; AI-based inline malware prevention; AI threat intel",
    ai_input="NOT FOUND (traffic scope not stated)", ai_output_action="Blocking by AI NOT FOUND explicitly", human_role="NOT FOUND",
    docs_access="public",I1="Y",I2="Y",I3="UNCLEAR",I4="Y",level="UNCLEAR",
    ai_quote="Identify anomalous behavior with AI/ML based modeling",
    ai_url="https://www.fortinet.com/products/next-generation-firewall",
    notes="No internal-segmentation/E-W wording found (page truncated at 100000 of 102325 chars). Likely more ratings in Network Firewalls market - NOT VERIFIED. Not included."+WF)
add(MSG,5,101,"Tufin Orchestration Suite","Tufin", notes="Not screened on vendor page (budget). Gartner description (SUMMARY-NOT-VERBATIM): policy/rule-change automation, no AI mention.", **NS)
add(MSG,6,91,"VMware vDefend Firewall","Broadcom (VMware)",
    component="vDefend Advanced Threat Prevention: NTA ML (+ Intelligent Assist GenAI)",
    main_url="https://vmware.com/docs/vmw-vdefend-advanced-threat-prevention-ds",
    what_it_does="Distributed firewall with ATP add-on (IDS/IPS, NTA, NDR, sandboxing, GenAI assistant)",
    ai_function="NTA: ML + statistical techniques for anomaly detection; Intelligent Assist: GenAI chatbot for investigation",
    ai_input="North-south and east-west traffic within NSX environment",
    ai_output_action="Detections/campaigns for SOC; blocking of known threats (signature-based) not tied to ML",
    human_role="SOC scopes and prioritises remediation",
    docs_access="public (datasheet)",I1="Y",I2="Y",I3="Y",I4="Y",level="K2",
    level_quote="enabling your SOC teams to quickly scope the threat and prioritize its remediation.",
    level_url="https://vmware.com/docs/vmw-vdefend-advanced-threat-prevention-ds",
    ai_quote="employing machine learning algorithms alongside advanced statistical tech-niques",
    ai_url="https://vmware.com/docs/vmw-vdefend-advanced-threat-prevention-ds",
    interservice_quote="to provide clear visibility into ransomware and lateral movement across east–west traffic",
    interservice_url="https://vmware.com/docs/vmw-vdefend-advanced-threat-prevention-ds",
    notes="Datasheet (c) 2025, item code JR17 10/25. broadcom.com product page failed. I3 basis COMPOSITE (same datasheet; also 'ATP has complete visibility into north-south and eastwest traffic.'). Gartner entry = vDefend Firewall; ATP is an add-on. Intelligent Assist approval not stated."+WF)
add(MSG,7,88,"Microsoft Azure","Microsoft", notes="Generic cloud platform entry; segmentation component not screened (budget). Gartner description (SUMMARY-NOT-VERBATIM) mentions AI only generically. Likely more ratings in other markets - NOT VERIFIED.", **NS)
add(MSG,8,67,"Zero Networks Segment","Zero Networks",
    component="'AI Segmentation' / automatic learning of connections",
    main_url="https://zeronetworks.com/platform/network-segmentation",
    what_it_does="Automated microsegmentation with learning period and MFA-based just-in-time access",
    ai_function="'AI Segmentation' listed without description; learns network connections over 30 days to create rules",
    ai_input="Network connections (north-south and east-west)",
    ai_output_action="Automatically created and enforced segmentation rules (relation to AI not stated)",
    human_role="Human review before enforcement NOT FOUND; MFA just-in-time verification",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K3",
    level_quote="Zero segments every asset by automatically learning network connections",
    level_url="https://zeronetworks.com/platform/network-segmentation",
    ai_quote="SUMMARY-NOT-VERBATIM: page lists 'AI Segmentation' as a capability without description",
    ai_url="https://zeronetworks.com/platform/network-segmentation",
    interservice_quote="North-South and East-West traffic protection",
    interservice_url="https://zeronetworks.com/platform/network-segmentation",
    notes="Modified 2026-08-06, (c) 2026. /segment failed. K3: AI only as label. Gartner description says 'utilizes machine learning' (vendor-supplied text on Gartner, not vendor site). BORDERLINE: if 'automatically learning' counts as ML -> K1a (rules auto-created and enforced). I2 weak."+WF)
add(MSG,9,63,"Xshield Enterprise Microsegmentation Platform","ColorTokens",
    component="Xshield AI Agent (AI policy automation)",
    main_url="https://drj.com/industry_news/colortokens-introduces-xshield-ai-agent-to-eliminate-microsegmentation-complexity-and-accelerate-breach-readiness/",
    what_it_does="Microsegmentation of workloads, OT/IoT devices, users",
    ai_function="AI agent generates and continuously refines segmentation policies; natural-language queries",
    ai_input="Live telemetry of traffic between workloads, devices, users",
    ai_output_action="Generated policies; whether applied automatically or after approval NOT stated ('built-in guardrails')",
    human_role="NOT FOUND",
    docs_access="public (press release on third-party site)",I1="Y",I2="Y",I3="Y",I4="Y",level="K3",
    level_quote="Xshield AI Agent continuously refines segmentation policies using live telemetry",
    level_url="https://drj.com/industry_news/colortokens-introduces-xshield-ai-agent-to-eliminate-microsegmentation-complexity-and-accelerate-breach-readiness/",
    ai_quote="an AI-driven policy automation engine designed to eliminate the complexity of microsegmentation deployment.",
    ai_url="https://drj.com/industry_news/colortokens-introduces-xshield-ai-agent-to-eliminate-microsegmentation-complexity-and-accelerate-breach-readiness/",
    interservice_quote="visualizes traffic between workloads, OT/IoT/IoMT devices, and users, enforcing adaptive micro-perimeters",
    interservice_url="https://drj.com/industry_news/colortokens-introduces-xshield-ai-agent-to-eliminate-microsegmentation-complexity-and-accelerate-breach-readiness/",
    notes="Press release dated 2026-03-10 ('today introduced'), hosted on drj.com - vendor product page failed. I4 borderline (vendor text but third-party host). K3 because output handling (auto vs approved) not stated; candidate K1a/K1b after vendor docs check."+WF)
add(MSG,10,50,"Cisco ACI","Cisco Systems", notes="Not screened (budget). Gartner description (SUMMARY-NOT-VERBATIM): data-centre networking/policy automation, no AI mention.", **NS)
add(MSG,11,45,"Cisco Secure Workload","Cisco Systems",
    component="ML-based application dependency mapping / automatic policy discovery",
    main_url="https://www.cisco.com/site/us/en/products/security/secure-workload/index.html",
    what_it_does="Workload microsegmentation with flow visibility and policy generation",
    ai_function="ML models analyse application communication patterns and dependencies; generate allow-list policies",
    ai_input="Workload communication/flow records",
    ai_output_action="Generated microsegmentation policies; enforced after user review",
    human_role="Reviews, tests and refines discovered policies before enforcement",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K1b",
    level_quote="After you discover policies, you will review and analyze them before enforcing them.",
    level_url="https://securitydocs.cisco.com/docs/csw/3-10/user/92313.dita",
    ai_quote="analysis of application communication patterns and dependencies using machine learning models",
    ai_url="https://bxin.cisco.com/c/en/us/products/collateral/data-center-analytics/tetration-analytics/datasheet-c78-740328.html",
    interservice_quote="analysis of application communication patterns and dependencies using machine learning models",
    interservice_url="https://bxin.cisco.com/c/en/us/products/collateral/data-center-analytics/tetration-analytics/datasheet-c78-740328.html",
    notes="Datasheet 'Updated:August 15, 2023' (bxin.cisco.com mirror found via search); product page meta-date 2026-06-04 (I1) but product page attributes no ML. Datasheet also: 'automatically generate highly specific microsegmentation policies' and 'empowers the user to review, test, and refine the policy'. Level quote reused from C_populacija (docs 3.10, NOT re-opened 25.10). I3 basis SINGLE (application communication = workload-to-workload; no 'east-west' word)."+WF)
add(MSG,12,40,"Google Cloud Platform","Google", notes="Generic cloud platform entry; not screened (budget). Likely more ratings in other markets - NOT VERIFIED.", **NS)
add(MSG,13,34,"Amazon Virtual Private Cloud","Amazon Web Services (AWS)", notes="Not screened (budget). Gartner description (SUMMARY-NOT-VERBATIM): isolated virtual networks, no AI mention.", **NS)
add(MSG,14,27,"Zscaler Zero Trust SASE","Zscaler", notes="Vendor page https://www.zscaler.com/products-and-solutions/zero-trust-segmentation failed (client_error); not screened. Platform entry; likely more ratings in SSE/other markets - NOT VERIFIED.", **NS)
add(MSG,15,26,"Elisity Identity-based Microsegmentation","Elisity",
    component="Elisity Intelligence (AI classification and policy suggestions)",
    main_url="https://www.elisity.com/",
    what_it_does="Identity-based microsegmentation for users, devices, workloads, OT/IoT",
    ai_function="Proposes device classifications, policy groups and policies",
    ai_input="Asset/identity context and observed traffic (input of the AI not explicitly stated)",
    ai_output_action="Policy suggestions; take effect after administrator review",
    human_role="Administrators review AI-generated suggestions before they take effect",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K1b",
    level_quote="Administrators review AI-generated classifications and policy suggestions before they take effect.",
    level_url="https://www.elisity.com/",
    ai_quote="Elisity Intelligence proposes device classifications, Policy Groups and policies.",
    ai_url="https://www.elisity.com/",
    interservice_quote="By limiting each asset to the communication it needs, Elisity helps contain lateral movement.",
    interservice_url="https://www.elisity.com/",
    notes="(c) 2026. I3 basis COMPOSITE: AI output = policies governing internal communication; AI input not stated as traffic ('Simulate policies against observed traffic' refers to simulation). Focus is campus/OT/IoT; workloads mentioned. Human decision."+WF)
add(MSG,16,24,"Opinnate Network Security Policy Manager","Opinnate", notes="Not screened (budget). Gartner description (SUMMARY-NOT-VERBATIM): firewall rule analysis/optimisation, no AI mention.", **NS)
add(MSG,17,18,"FireMon Policy Manager","FireMon", notes="Not screened (budget). Gartner description (SUMMARY-NOT-VERBATIM): firewall policy management, no AI mention.", **NS)
add(MSG,18,13,"Firewall Analyzer","AlgoSec", notes="Not screened (budget). Gartner description (SUMMARY-NOT-VERBATIM): firewall config analysis, no AI mention. Same vendor as AlgoSec Horizon.", **NS)
add(MSG,19,8,"Cisco Hypershield","Cisco Systems",
    component="Hypershield ('AI-native' label)",
    main_url="https://www.cisco.com/c/en/us/products/collateral/security/hypershield/hypershield-ds.html",
    what_it_does="Distributed stateful segmentation for workloads/containers in the fabric",
    ai_function="NOT described (label 'AI-native' only)",
    ai_input="NOT FOUND", ai_output_action="NOT FOUND", human_role="Defines segmentation intent centrally",
    docs_access="public (datasheet)",I1="Y",I2="UNCLEAR",I3="Y",I4="Y",level="K3",
    level_quote="AI-native",
    level_url="https://www.cisco.com/c/en/us/products/collateral/security/hypershield/hypershield-ds.html",
    ai_quote="AI-native",
    ai_url="https://www.cisco.com/c/en/us/products/collateral/security/hypershield/hypershield-ds.html",
    interservice_quote="organizations can secure high-volume east-west traffic at scale",
    interservice_url="https://www.cisco.com/c/en/us/products/collateral/security/hypershield/hypershield-ds.html",
    notes="Page meta-date 2026-10-12. 'AI-native' is an image label above 'Security where traffic flows'; no AI function described. I3 sentence is product-level, not AI. K3 (counted, not coded)."+WF)
add(MSG,20,8,"Cisco Multicloud Defense","Cisco Systems", notes="Not screened (budget).", **NS)

# ---------------- IDPS (Retired) ----------------
add(IDP,1,176,"TrendAI TippingPoint Threat Protection System","TrendAI (Trend Micro)", notes="Vendor page https://www.trendmicro.com/en_us/business/products/network/intrusion-prevention/tippingpoint-threat-protection-system.html failed (client_error); not screened. Gartner description mentions 'lateral movement of threats' (exact per WebFetch), no AI. Market frame fails.", **NS)
add(IDP,2,89,"ANY.RUN Sandbox","ANY.RUN", notes="Not screened (budget). Gartner description (SUMMARY-NOT-VERBATIM): interactive malware/phishing sandbox - likely fails I3 (sample analysis, not in-environment communication). Market frame fails.", **NS)
add(IDP,3,79,"Cisco Secure Firewall","Cisco Systems",
    component="SnortML detection engine",
    main_url="https://www.cisco.com/site/us/en/products/security/firewalls/index.html",
    what_it_does="NGFW/IPS (Snort 3) incl. hybrid mesh firewall for data centre segmentation",
    ai_function="SnortML ML engine detects/blocks zero-day exploit patterns; EVE for encrypted traffic",
    ai_input="Traffic inspected by the firewall (internal/E-W scope not stated)",
    ai_output_action="Automatic blocking",
    human_role="NOT FOUND",
    docs_access="public",I1="Y",I2="Y",I3="UNCLEAR",I4="Y",level="K1a",
    level_quote="Training on this data, the SnortML detection engine automatically blocks patterns associated with zero-day attacks.",
    level_url="https://www.cisco.com/site/us/en/products/security/firewalls/index.html",
    ai_quote="Training on this data, the SnortML detection engine automatically blocks patterns associated with zero-day attacks.",
    ai_url="https://www.cisco.com/site/us/en/products/security/firewalls/index.html",
    notes="Meta-date 2026-10-08. I3 UNCLEAR: only 'optimized for zero-trust segmentation and application protection in data center, cloud, campus, and IoT environments.' (not tied to SnortML). Likely more ratings in Network Firewalls - NOT VERIFIED. Market frame fails."+WF)
add(IDP,4,76,"Trellix Intrusion Prevention System","Trellix", notes="Not separately screened. Trellix NDR page (see B-IDP-05) has meta 'Next-generation IPS for on-prem and virtual networks' - mapping of this Gartner entry to the NDR page AI claims is uncertain; possible E4 with Trellix Network Security. Market frame fails.", **NS)
add(IDP,5,71,"Trellix Network Security","Trellix",
    component="Trellix NDR AI-driven detection",
    main_url="https://www.trellix.com/products/network-detection-and-response/",
    what_it_does="NDR/IPS: detects lateral movement via network telemetry; hyperautomation response",
    ai_function="AI-driven detection",
    ai_input="Network-level telemetry incl. remote RPC calls and service configuration traffic",
    ai_output_action="Detections; blocking/quarantine via user-built hyperautomation playbooks",
    human_role="SecOps builds response playbooks",
    docs_access="public",I1="Y",I2="Y",I3="Y",I4="Y",level="K2",
    level_quote="SecOps teams can build and execute comprehensive response playbooks without writing any code",
    level_url="https://www.trellix.com/products/network-detection-and-response/",
    ai_quote="Trellix Network Detection and Response (NDR) proactively neutralizes evasive threats by combining AI-driven detection",
    ai_url="https://www.trellix.com/products/network-detection-and-response/",
    interservice_quote="Trellix NDR detects lateral movement and fileless lateral movement attempts that evade endpoint controls by analyzing network-level telemetry, such as remote RPC calls and service configuration traffic",
    interservice_url="https://www.trellix.com/products/network-detection-and-response/",
    notes="Meta-lastmodified 2026-07-09. Mapping Gartner 'Trellix Network Security' -> Trellix NDR page is an assumption (human check). I3 basis COMPOSITE. BORDERLINE K2/K1a: AI sentence continues 'automated, surgical responses'. Trellix NDR may also appear in the NDR market beyond top-20 - NOT VERIFIED. Market frame fails, so not in F-COM population via this market."+WF)
add(IDP,6,42,"Security Onion","Security Onion Solutions",
    **{**NS, "oss":"source-available", "licence":"ELv2 (core); Assistant needs Pro"},
    main_url="https://docs.securityonion.net/en/2.4/assistant.html",
    notes="Covered in F-OSS frame (stars) - do not mix with ratings. C_populacija: Security Onion Assistant K1b ('When the assistant requests any of these tools, the user will be prompted to approve or reject the usage.') - not re-opened 25.10; I3 under the stricter rule not re-verified. Market frame fails.")
add(IDP,7,31,"Hillstone S-Series Intrusion Prevention System","Hillstone Networks", notes="Not screened (budget). Gartner description (SUMMARY-NOT-VERBATIM): signature + behaviour-based IPS.", **NS)
add(IDP,8,22,"Fidelis Network","Fidelis Security", notes="Not screened (budget).", **NS)
add(IDP,9,16,"Secureworks Managed iSensor Network Intrusion Prevention System","Sophos (Secureworks)", notes="Not screened (budget). Gartner description says perimeter focus ('at the perimeter level', per WebFetch) - likely fails I3. Managed service.", **NS)
add(IDP,10,14,"Palo Alto Networks Threat Prevention","Palo Alto Networks",
    component="Advanced Threat Prevention (inline deep learning / Precision AI)",
    main_url="https://www.paloaltonetworks.com/network-security/advanced-threat-prevention",
    what_it_does="NGFW-delivered IPS service blocking exploits, malware, C2 inline",
    ai_function="Inline deep learning / ML models detect unknown exploits and C2",
    ai_input="Network traffic through the firewall (internal scope not stated)",
    ai_output_action="Inline blocking",
    human_role="NOT FOUND",
    docs_access="public",I1="Y",I2="Y",I3="UNCLEAR",I4="Y",level="K1a",
    level_quote="It uses Precision AI to analyze traffic inline, blocking unknown exploits",
    level_url="https://www.paloaltonetworks.com/network-security/advanced-threat-prevention",
    ai_quote="Detect and block unknown exploits and malicious activity directly within network traffic using purpose-built, inline deep learning models trained on billions of real-world threat samples.",
    ai_url="https://www.paloaltonetworks.com/network-security/advanced-threat-prevention",
    notes="(c) 2026. Gartner entry 'Threat Prevention'; page is 'Advanced Threat Prevention' - mapping/I1 of the plain entry not verified. I3 UNCLEAR (no internal/E-W wording). Market frame fails."+WF)
add(IDP,11,10,"Weagle","Weagle", notes="Not screened. Gartner description (SUMMARY-NOT-VERBATIM): browser security/search with GenAI DLP - likely miscategorised; likely fails I3.", **NS)
add(IDP,12,9,"Corelight Open NDR Platform","Corelight",
    **{**NS, "I1":"Y","I2":"Y","I3":"Y","I4":"Y","level":"K2", "what_it_does":"see B-NDR-08", "docs_access":"public"},
    main_url="https://corelight.com/platform/",
    notes="Duplicate listing. Product has more ratings in Network Detection and Response (130, position 8): ranking row is B-NDR-08 (protocol 6). Screening values copied from B-NDR-08.")
add(IDP,13,9,"SecBlade IPS","H3C", notes="Not screened (budget).", **NS)
add(IDP,14,9,"Virtual Next-Generation IPS (NGIPSv) for VMware","Cisco Systems", notes="Not screened; I1 (availability) not verified - possible end-of-sale, NOT VERIFIED.", **NS)
add(IDP,15,8,"NSFOCUS IPS","NSFOCUS", notes="Not screened (budget).", **NS)
add(IDP,16,8,"Venusense Intrusion Prevention and Management System (IPS)","Venustech", notes="Not screened (budget).", **NS)
add(IDP,17,5,"SecurityBridge Platform","SecurityBridge", notes="Not screened. Gartner description (SUMMARY-NOT-VERBATIM): SAP security platform - likely fails I3.", **NS)
add(IDP,18,4,"Maltiverse","Lumu", notes="Not screened. Gartner description (SUMMARY-NOT-VERBATIM): threat-intelligence aggregation - likely fails I3.", **NS)
add(IDP,19,4,"Rakeen IPS","SITE", notes="Not screened (budget).", **NS)
add(IDP,20,3,"Aramis","aizoOn", notes="Not screened. WebFetch summary said the Gartner description is about supply-chain analytics - NOT VERIFIED, may be a summarisation error.", **NS)

# frame-in flag for idps rows: add to notes
for r in rows:
    if r["frame"].startswith("GPI:Intrusion"):
        if "Market frame fails" not in r["notes"]:
            r["notes"] += " Market frame fails (IDPS retired; no internal-traffic definition)."

with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLS, quoting=csv.QUOTE_ALL)
    w.writeheader()
    for r in rows:
        w.writerow(r)
# quote length check
for r in rows:
    for c in ["level_quote","ai_quote","interservice_quote"]:
        n = len(r[c].split())
        if n > 40: print("LONG", r["id"], c, n)
print(len(rows), "rows")
