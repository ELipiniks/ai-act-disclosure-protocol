"""Build stage2_batch1_result.csv from manual screening decisions.
Every quote is verified against the saved source text before writing."""
import csv, json, re, sys

BASE = '<sample>/screening/oss/'
OUT = BASE + 'stage2_batch1_result.csv'
COLS = ['id', 'frame', 'tool', 'component', 'vendor', 'oss', 'licence', 'main_url', 'what_it_does',
        'ai_function', 'ai_input', 'ai_output_action', 'human_role', 'docs_access', 'I1', 'I2', 'I3', 'I4',
        'I5', 'excl_code', 'level', 'level_quote', 'level_url', 'ai_quote', 'ai_url', 'interservice_quote',
        'interservice_url', 'pop_measure', 'pop_value', 'pop_market', 'pop_rank_in_market', 'pop_url',
        'date_checked', 'notes']

repos = json.load(open(BASE + 'stage2_batch1.json'))
by = {r['full_name']: r for r in repos}
rstat = json.load(open(BASE + 'data/readme_status.json'))
WEB = {
    'wazuh_ai': (BASE + 's2work/web/wazuh_ai_README.md', 'wazuh/wazuh-dashboard-plugins',
                 'docs/ref/modules/ai-assistant/README.md'),
    'netcap_mcp': (BASE + 's2work/web/netcap_mcp_README.md', 'dreadl0ck/netcap', 'cmd/mcp/README.md'),
}
SO_DOCS = 'https://docs.securityonion.net/en/2.4/assistant.html'


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def link(repo, path, l1, l2=None):
    sha = by[repo]['head_sha']
    frag = f'#L{l1}' + (f'-L{l2}' if l2 and l2 != l1 else '')
    return f'https://github.com/{repo}/blob/{sha}/{path}{frag}'


def Q(repo, src, l1, text, l2=None, path=None):
    """Return (quote, url) after verifying `text` is verbatim in the source."""
    l2 = l2 or l1
    if src == 'readme':
        path = rstat[repo]
        lines = open(BASE + by[repo]['readme_file'], encoding='utf-8').read().split('\n')
        hay = norm(' '.join(lines[l1 - 1:l2]))
    elif src == 'hit':
        hits = [t for t in by[repo]['doc_ai_hits']['top'] if t[0] == path and t[1] == l1]
        assert hits, (repo, path, l1)
        hay = norm(hits[0][2])
    elif src.startswith('web:'):
        f, wrepo, path = WEB[src[4:]]
        assert wrepo == repo
        lines = open(f, encoding='utf-8').read().split('\n')
        hay = norm(' '.join(lines[l1 - 1:l2]))
    else:
        raise ValueError(src)
    t = norm(text)
    if t not in hay:
        sys.exit(f'QUOTE NOT FOUND: {repo} {src} {path} L{l1}-{l2}: {t!r}\n  in: {hay!r}')
    n = len(t.split())
    if n > 40:
        sys.exit(f'QUOTE TOO LONG ({n} words): {repo} {t!r}')
    return t, link(repo, path, l1, l2)


def J(*qs):
    """Join several (quote,url) pairs."""
    return ' | '.join(q for q, _ in qs), ' ; '.join(u for _, u in qs)


rows = []


def row(repo, **kw):
    r = by[repo]
    d = {c: '' for c in COLS}
    d.update(frame='GH-API-2026-10-25', oss='yes', vendor=repo.split('/')[0],
             licence=r['license'] or 'none detected by GitHub API', main_url=r['html_url'],
             I1='Y' if (not r['archived'] and r['pushed_at'][:10] >= '2024-10-25') else 'N', I4='Y',
             pop_measure='GitHub stars', pop_value=str(r['stargazers_count']), pop_market='NA',
             pop_rank_in_market='NA', pop_url=r['html_url'], date_checked='2026-10-25')
    for k, col in (('ai', 'ai'), ('interservice', 'interservice'), ('lvl', 'level')):
        if k in kw:
            q, u = kw.pop(k)
            d[col + '_quote'], d[col + '_url'] = q, u
    d.update(kw)
    meta = f"forks={r['forks_count']}; pushed_at={r['pushed_at']}; archived={str(r['archived']).lower()}; head_sha={r['head_sha']}"
    d['notes'] = (d['notes'] + ' || ' if d['notes'] else '') + meta
    for c in ('I1', 'I2', 'I3', 'I4', 'I5'):
        assert d[c] in ('Y', 'N', 'UNCLEAR', 'NA'), (repo, c, d[c])
    if d['level']:
        assert all(d[c] == 'Y' for c in ('I1', 'I2', 'I3', 'I4', 'I5')), repo
    rows.append((repo, d))


NOAI = dict(component='none (no AI component found)', ai_function='none', ai_input='NA',
            ai_output_action='NA', human_role='NA')

# ---------------------------------------------------------------- 0 sniffnet
row('GyulyVGC/sniffnet', tool='Sniffnet', **NOAI,
    what_it_does='Cross-platform desktop app to monitor network traffic of a chosen adapter (filters, PCAP import/export, IP blacklists, notifications)',
    docs_access='public README + wiki', I2='N', I3='NA', I5='Y',
    notes='I2 N (K0): only AI term is CONTRIBUTING.md L5 (policy discouraging LLM-generated contributions); feature list has no ML.')
# ---------------------------------------------------------------- 1 crowdsec
row('crowdsecurity/crowdsec', tool='CrowdSec Security Engine', **NOAI,
    what_it_does='Log-based IDS/IPS and AppSec WAF with crowdsourced IP blocklist and remediation components',
    docs_access='public docs.crowdsec.net', I2='N', I3='NA', I5='Y',
    notes="I2 N (K0): README attributes detection to rules/scenarios ('Detection rules are available on our hub', L34; scenarios L76); AI terms only in CLAUDE.md/AGENTS.md contributor rules. AppSec/WAF/bot parts are edge. Commercial Console features not assessed (outside repo).")
# ---------------------------------------------------------------- 2 falco
row('falcosecurity/falco', tool='Falco', **NOAI,
    what_it_does='Kernel-level runtime security agent: syscall events matched against custom rules, enriched with container/Kubernetes metadata',
    docs_access='public falco.org docs', I2='N', I3='NA', I5='Y', excl_code='E3',
    notes="I2 N (K0, consistent with R3): README L11 'observes events, such as syscalls, based on custom rules'. The 2023 anomaly-detection proposal (proposals/20230620-anomaly-detection-framework.md L45) specifies Count Min Sketch probabilistic counting for rules, not ML, and is on-host (E3).")
# ---------------------------------------------------------------- 3 k8s learning path
row('techiescamp/kubernetes-learning-path', tool='Kubernetes Learning Path', **NOAI,
    what_it_does='Learning roadmap / link collection for Kubernetes', docs_access='public README',
    I2='N', I3='NA', I5='N',
    notes="I5 N: learning roadmap, not a tool. I2 N: stage-1 term hit was the substring 'ai' inside URLs (e.g. cast.ai); no AI function.")
# ---------------------------------------------------------------- 4 NetAlertX
row('netalertx/NetAlertX', tool='NetAlertX',
    component='MCP Server Bridge for external AI assistants; PIHOLEMON blocked-query anomaly detection',
    what_it_does='Self-hosted network asset discovery and presence/change monitoring (ARP scan, DHCP, Pi-hole etc.)',
    ai_function='none in the tool itself (MCP bridge exposes data/tools to an external AI assistant)',
    ai_input='NA', ai_output_action='NA', human_role='NA', docs_access='public docs in repo + netalertx.com',
    I2='N', I3='NA', I5='Y',
    ai=Q('netalertx/NetAlertX', 'hit', 89, 'NetAlertX includes an **MCP (Model Context Protocol) Server Bridge** that provides AI assistants access to NetAlertX functionality through standardized tools.', path='docs/API.md'),
    notes="I2 N: (a) PIHOLEMON 'anomaly detection' is a heuristic: flags a device whose blocked-query count 'spikes well above its own recent average' (server/plugins/pihole_monitor/README.md L5) = statistical threshold, K0; (b) MCP bridge only gives an external, user-chosen AI assistant access; the repo invokes no model and attributes no security function to AI (BYO-LLM rule, see WireMCP row). HUMAN DECISION: BYO-LLM/MCP category.")
# ---------------------------------------------------------------- 5 Security Onion
so_ai = Q('Security-Onion-Solutions/securityonion', 'readme', 23,
          '**Onion AI**: Leverage powerful AI-driven insights to accelerate your analysis and investigations.')
so_net = Q('Security-Onion-Solutions/securityonion', 'readme', 16,
           '**Network Metadata**: Detailed network metadata generated by Zeek or Suricata.')
row('Security-Onion-Solutions/securityonion', tool='Security Onion',
    component='Onion AI (Security Onion Assistant), Security Onion Pro feature',
    what_it_does='Linux distribution/platform for threat hunting, enterprise security monitoring and log management (Suricata, Zeek, Elastic, PCAP, detections, cases)',
    ai_function='LLM assistant that queries security events of the local grid and supports analysis/investigation via tools',
    ai_input='Security events in the local Security Onion grid (incl. Zeek/Suricata network metadata and alerts)',
    ai_output_action='Answers/insights; requests tool executions; data-modifying tools need explicit user approval',
    human_role='Approves or rejects each tool request; auto-approval can be enabled only for read-only tools',
    docs_access='Public repo + public docs (docs.securityonion.net); AI feature requires Pro licence and runs as a vendor cloud service',
    I2='Y', I3='Y', I5='Y', level='K1b',
    level_quote='When the assistant requests any of these tools, the user will be prompted to approve or reject the usage. | tools that modify data will still request explicit user approval.',
    level_url=SO_DOCS,
    ai=so_ai,
    interservice=('[docs] query security events from your local Security Onion instance | [README] ' + so_net[0],
                  SO_DOCS + ' ; ' + so_net[1]),
    notes="Docs quotes obtained via WebFetch of " + SO_DOCS + " on 2026-10-25 (curl blocked by proxy); the tool returned them as exact quotes but they are not byte-verified - re-check before citing. Docs path is /en/2.4/ while the repo is on the 3.x line. Onion AI is a paid Pro feature hosted by the vendor: '[the assistant] is hosted in the cloud with an allotted number of credits per Security Onion Pro licensed grids' and 'The assistant currently runs in the cloud.' (same page). Stars measure the core platform, not the AI component. I3 is two-step (assistant queries SO security events; SO events include Zeek/Suricata network metadata, README L16). Which data-modifying tools exist (earlier round: create/enable/disable detections) not re-verified here. Same classification as C_populacija_25-10 (K1b). HUMAN DECISION: OSS platform with non-OSS cloud AI component.")
# ---------------------------------------------------------------- 6 tracee
row('aquasecurity/tracee', tool='Tracee', **NOAI,
    what_it_does='eBPF-based Linux runtime security and forensics (system events, behavioural signatures)',
    docs_access='public docs site', I2='N', I3='NA', I5='Y', excl_code='E3',
    notes="I2 N (K0): only AI-term hit is an 'Anomaly Detection:' heading in an event man page (sched_process_exec.md L164) about using exec events, no ML; host/syscall scope (E3).")
# ---------------------------------------------------------------- 7 pythoncode tutorials
row('x4nth055/pythoncode-tutorials', tool='Python Code Tutorials', component='NA (tutorial code)',
    what_it_does='Collection of Python tutorial code (ML, NLP, scapy, hacking examples)', ai_function='tutorial ML examples',
    ai_input='NA', ai_output_action='NA', human_role='NA', docs_access='public README + thepythoncode.com',
    I2='NA', I3='NA', I5='N', notes='I5 N: tutorial collection, not a deployable tool.')
# ---------------------------------------------------------------- 8 stratus red team
row('DataDog/stratus-red-team', tool='Stratus Red Team', **NOAI,
    what_it_does='Adversary emulation of cloud attack techniques (offensive testing tool)', docs_access='public docs site',
    I2='N', I3='NA', I5='Y',
    notes="I2 N: AI terms only name attacked cloud services (e.g. 'Vertex AI Workbench', 'Azure AI Foundry') and a comparison with Vectra AI's Halberd; not a defence and no AI function.")
# ---------------------------------------------------------------- 9 netcap
nc_ai = Q('dreadl0ck/netcap', 'readme', 51, "**Magika AI** — Google's AI-based file type classification on extracted files")
nc_mcp = Q('dreadl0ck/netcap', 'web:netcap_mcp', 3,
           "`net mcp` exposes netcap's full PCAP analysis pipeline as MCP tools so an LLM (Claude Desktop, Claude Code, mcp-inspector, etc.) can drive a complete forensic investigation conversationally.", l2=5)
row('dreadl0ck/netcap', tool='Netcap', component='Magika file-type classifier on carved files; `net mcp` MCP server for an external LLM',
    what_it_does='Converts live or PCAP network traffic into structured protobuf audit records with decoders, rule-based network detections, behavioural baselines and web UI',
    ai_function='Magika: AI file-type classification of files extracted from traffic; MCP: user-supplied LLM drives PCAP forensic investigation',
    ai_input='Files carved from HTTP/FTP/SMTP/SMB etc. sessions (Magika); netcap session records via MCP tools (LLM)',
    ai_output_action='File-type label (use not stated); LLM investigation report', human_role='Analyst drives LLM session; no action automation documented',
    docs_access='public README, docs/, docs.netcap.io',
    I2='Y', I3='UNCLEAR', I5='Y', ai=nc_ai, interservice=J(nc_ai, nc_mcp),
    notes="I3 UNCLEAR: the only model the tool invokes itself (Magika) classifies the type of files carved from network sessions - payload content, not communication behaviour, output use not stated (would be K3). The MCP server lets a user-supplied LLM analyse connections/hosts in PCAPs (offline forensics) - BYO-LLM rule (see WireMCP). Network detections and 'Behavioral monitoring' ('Frozen packet/byte models learned over at least 4 windows', README L313) are rules/statistical baselines, not described as ML (K0). Deep-learning demo in docs/README.md L63-67 uses the separate repo netcap-tf-dnn. HUMAN DECISION.")
# ---------------------------------------------------------------- 10 tirreno
row('tirrenotechnologies/tirreno', tool='tirreno', **NOAI,
    what_it_does='In-house application security/fraud framework: user event tracking, risk scoring, bot detection',
    docs_access='public README + tirreno.com', I2='N', I3='NA', I5='Y',
    notes="I2 N: 'AI' appears only as a target of rules ('separate list for AI bot detection rule', CHANGELOG.md L43) and in bundled device-detector lists; application-user events, not inter-service communication.")
# ---------------------------------------------------------------- 11 nfstream
row('nfstream/nfstream', tool='NFStream', component='NA (framework; user-supplied models)',
    what_it_does='Python framework for flow-based network data analysis (flow export, nDPI, feature extraction)',
    ai_function='none shipped; users plug in their own trained models', ai_input='NA', ai_output_action='NA', human_role='NA',
    docs_access='public README + nfstream.org', I2='N', I3='NA', I5='N', excl_code='E2',
    notes="E2/I5 N: generic flow-analysis library, not a security tool; README L133 'NFStream aims to make Machine Learning Approaches for network traffic management' reproducible; the ML example (RandomForest, L495-530) is user code.")
# ---------------------------------------------------------------- 12 OSS security guide
row('mikeroyal/Open-Source-Security-Guide', tool='Open Source Security Guide', component='NA (guide)',
    what_it_does='Guide/link list on security standards and tools', ai_function='NA', ai_input='NA', ai_output_action='NA',
    human_role='NA', docs_access='public README', I2='NA', I3='NA', I5='N',
    notes='I5 N: guide / list of links (ML mentioned only in category definitions, README L453-491).')
# ---------------------------------------------------------------- 13 hol-guard
row('hashgraph-online/hol-guard', tool='HOL Guard', component='policy engine for AI-agent actions (no model)',
    what_it_does='Local runtime guard for AI coding agents: reviews shell commands, file access, package installs, MCP tool calls',
    ai_function='none (protects AI agents; deterministic policy)', ai_input='NA', ai_output_action='NA', human_role='NA',
    docs_access='public README + docs', I2='N', I3='N', I5='Y',
    notes="I2 N: 'Never uses an LLM in the allow/block hot path' (docs/guard/pi-fast-hook-review.md L68). I3 N: protects AI agents on a workstation, not inter-service communication.")
# ---------------------------------------------------------------- 14 XAI fraud
row('jiyuanwang-afk/Explainable-AI-in-Financial-Fraud-and-Anomaly-Detection', tool='Explainable AI in Financial Fraud and Anomaly Detection',
    component='GNN + autoencoder + gradient boosting pipeline',
    what_it_does='Research pipeline for fraud/anomaly detection on (synthetic) transaction data with SHAP explanations',
    ai_function='fraud scoring on transactions', ai_input='transaction CSV (synthetic sample)', ai_output_action='scores, plots',
    human_role='NA', docs_access='public README', I2='Y', I3='N', I5='N',
    ai=Q('jiyuanwang-afk/Explainable-AI-in-Financial-Fraud-and-Anomaly-Detection', 'readme', 3,
         'This repository implements a **hybrid, explainable fraud/anomaly detection pipeline** that combines:'),
    notes='I3 N: financial transactions, not network communication. I5 N: training/experiment CLI on sample synthetic data.')
# ---------------------------------------------------------------- 15 ANOLISA
row('agentic-os-org/ANOLISA', tool='ANOLISA', component='AI-agent OS stack (AgentSecCore, AgentSight, cosh-shell)',
    what_it_does='System software stack for AI-agent workloads (runtime, sandbox, observability, agent security)',
    ai_function='LLM features for agent shell analysis and trajectory judging', ai_input='agent activity', ai_output_action='NA',
    human_role='NA', docs_access='public docs + agentic-os.sh', I2='Y', I3='N', I5='Y',
    notes="I3 N: security of AI agents on a host ('AgentSecCore is an all-local security kernel for AI Agents', docs/user-guide/en/agent-sec-core/index.md L5); no AI analysis of inter-service communication.")
# ---------------------------------------------------------------- 16 WireMCP
wm_ai = Q('0xKoda/WireMCP', 'readme', 5,
          'WireMCP is a Model Context Protocol (MCP) server designed to empower Large Language Models (LLMs) with real-time network traffic analysis capabilities.')
wm_net = Q('0xKoda/WireMCP', 'readme', 12,
           '**`get_conversations`**: Delivers TCP/UDP conversation statistics, allowing LLMs to track communication flows between endpoints.')
wm_lvl = Q('0xKoda/WireMCP', 'readme', 107, 'Identify patterns and potential security concerns')
row('0xKoda/WireMCP', tool='WireMCP', component='MCP server (tshark wrapper) for an external LLM client',
    what_it_does='MCP server exposing tshark live capture, conversation stats, PCAP analysis, URLhaus IP checks and credential extraction to MCP clients',
    ai_function='none in the repo; the user-chosen LLM client analyses the returned traffic data',
    ai_input='live packets / PCAP from the host interface (via tshark)', ai_output_action='LLM explanations, reports (no action tools)',
    human_role='user chats with the LLM client', docs_access='public README',
    I2='N', I3='Y', I5='Y', ai=wm_ai, interservice=wm_net,
    notes=f"I2 N under BYO-LLM rule: the repo is a tool invoked by an external LLM and invokes no model itself. If MCP bridges are admitted: I2 Y, level K2 (README L105-108 'LLMs can use these outputs to:' ... '{wm_lvl[0]}', {wm_lvl[1]}); I3 scope = traffic seen on the capture interface, no explicit east-west statement. HUMAN DECISION: BYO-LLM/MCP category.")
# ---------------------------------------------------------------- 17 wazuh dashboard plugins
wz_ai = Q('wazuh/wazuh-dashboard-plugins', 'web:wazuh_ai', 3,
          'The **Wazuh AI Assistant** module adds a provider-agnostic AI chat experience to the Wazuh dashboard.', l2=4)
wz_scope = Q('wazuh/wazuh-dashboard-plugins', 'readme', 29,
             'Wazuh helps you to gain deeper security visibility into your infrastructure by monitoring hosts at an operating system and application level.', l2=31)
wz_lvl = Q('wazuh/wazuh-dashboard-plugins', 'web:wazuh_ai', 72,
           'The assistant cannot run free-form actions. It picks from a fixed catalog of 35 **read-only, declarative tools**', l2=73)
row('wazuh/wazuh-dashboard-plugins', tool='Wazuh dashboard plugins', component='Wazuh AI Assistant plugin (wazuh-ai-assistant)',
    what_it_does='Plugins for the Wazuh dashboard (SIEM/XDR UI), incl. a new AI Assistant chat',
    ai_function='LLM turns analyst questions into read-only Indexer/Server API queries and answers with a grounded summary',
    ai_input='Wazuh indexer events, findings, states, metrics, threat-intel indices', ai_output_action='answers + result tables (read-only)',
    human_role='analyst asks and interprets; no actions', docs_access='public docs in repo (docs/ref/modules/ai-assistant)',
    I2='Y', I3='N', I5='Y', ai=wz_ai, interservice=wz_scope,
    notes=f"I3 N: module docs never mention network/NSM data and the repo README describes Wazuh as host monitoring (quote). If Wazuh-ingested network logs were accepted as scope: K2 ('{wz_lvl[0]}', {wz_lvl[1]}). LLM is a user-configured external endpoint 'used purely as a transport' (L27). New AI component in Wazuh (R3 had Wazuh core as K0). Docs file fetched at pinned SHA.")
# ---------------------------------------------------------------- 18 ifc-lite
row('LTplus-AG/ifc-lite', tool='IFC-Lite', component='viewer AI assistant for building models',
    what_it_does='IFC/BIM toolkit (parser, WebGPU viewer, SDK, MCP server)', ai_function='LLM assistant for BIM analyses',
    ai_input='IFC building models', ai_output_action='NA', human_role='NA', docs_access='public docs',
    I2='Y', I3='N', I5='Y', notes="I3 N: not a security tool; topic 'ids' = buildingSMART Information Delivery Specification.")
# ---------------------------------------------------------------- 19 RealNet
row('cnulab/RealNet', tool='RealNet', component='image anomaly detection network',
    what_it_does='Official code of a CVPR 2024 paper on visual (image) anomaly detection', ai_function='image anomaly detection',
    ai_input='images (MVTec-AD etc.)', ai_output_action='NA', human_role='NA', docs_access='public README',
    I2='Y', I3='N', I5='N', notes='I3 N: industrial image anomaly detection. I5 N: paper artefact.')
# ---------------------------------------------------------------- 20 Kitsune
ki_ai = Q('ymirsky/Kitsune-py', 'readme', 2,
          'In this repository you will find a Python implementation of Kitsune; an online network intrusion detection system, based on an ensemble of autoencoders.')
ki_net = Q('ymirsky/Kitsune-py', 'readme', 13,
           'a feature extraction framework called *AfterImage* efficiently tracks the patterns of every network channel using damped incremental statisitcs, and extracts a feature vector for each packet.')
row('ymirsky/Kitsune-py', tool='Kitsune (KitNET)', component='KitNET autoencoder ensemble',
    what_it_does='Python reference implementation of the Kitsune NIDS (NDSS 2018)', ai_function='unsupervised packet anomaly scoring (RMSE)',
    ai_input='packets from pcap/tsv files', ai_output_action='RMSE anomaly score per packet', human_role='researcher interprets scores',
    docs_access='public README', I2='Y', I3='Y', I5='N', ai=ki_ai, interservice=ki_net,
    notes="I5 N: paper artefact; processes pcap/tsv files ('The input file can be any pcap network capture', L61), author notes it 'is not optimal' (L30) and was tested with Anaconda 3.6.3 on Windows 10 (L33); no live-deployment instructions. Same as R3 ('I5 research prototype'). HUMAN DECISION only if research prototypes are re-admitted.")
# ---------------------------------------------------------------- 21 irflow
row('r3nzsec/irflow-timeline', tool='IRFlow Timeline', component='none (AI apps are forensic objects)',
    what_it_does='macOS DFIR timeline viewer for EVTX, MFT, Plaso and local AI-assistant artefacts', ai_function='none',
    ai_input='NA', ai_output_action='NA', human_role='NA', docs_access='public docs site', I2='N', I3='NA', I5='Y', excl_code='E3',
    notes="I2 N: 'AI Artifacts' = forensic collection of AI-app histories; 'AI Secret Hunt' = 'regex + entropy scan' (docs/getting-started/architecture.md L133). Host forensic artefacts (E3).")
# ---------------------------------------------------------------- 22 pysad
row('selimfirat/pysad', tool='PySAD', component='NA (library of streaming detectors)',
    what_it_does='Python library for streaming anomaly detection (16 online detectors)', ai_function='generic anomaly scoring',
    ai_input='generic data streams', ai_output_action='scores', human_role='NA', docs_access='public docs (readthedocs)',
    I2='Y', I3='NA', I5='N', excl_code='E2', notes='E2/I5 N: generic ML library, not a security tool.')
# ---------------------------------------------------------------- 23 SecurityClaw
sc_ai = Q('SecurityClaw/SecurityClaw', 'readme', 7,
          'A modular, skill-based autonomous Security Operations Center (SOC) agent that monitors OpenSearch/Elasticsearch data, builds RAG-based behavioral memory, and validates real-time anomalies using LLMs.')
sc_n1 = Q('SecurityClaw/SecurityClaw', 'readme', 276, '**Purpose**: Build baseline of "normal" network behavior.')
sc_n2 = Q('SecurityClaw/SecurityClaw', 'readme', 420, 'Historical network logs for baseline building')
sc_lv = Q('SecurityClaw/SecurityClaw', 'readme', 315, '**Output**: Verdicts with confidence, MITRE tactic mapping, recommended actions.')
row('SecurityClaw/SecurityClaw', tool='SecurityClaw', component='LLM skills: network_baseliner, anomaly_triage, threat_analyst, chat_router (RAG + LLM)',
    what_it_does='Autonomous SOC agent framework over OpenSearch/Elasticsearch: network baselining, anomaly triage, LLM threat verdicts, chat investigations',
    ai_function='LLM describes network baselines, enriches OpenSearch AD findings, issues verdicts (TRUE_THREAT/FALSE_POSITIVE/UNKNOWN/ERROR) with MITRE mapping and recommended actions; chat investigations',
    ai_input='network logs and anomaly-detection findings in OpenSearch/Elasticsearch indices; RAG baseline vectors',
    ai_output_action='verdicts, escalations in agent memory, recommended actions, chat answers',
    human_role='analyst reviews verdicts/recommendations and acts; triage/analyst skills are manual by default',
    docs_access='public README, SECURITY.md, ONBOARDING.md', I2='Y', I3='Y', I5='Y', level='K2',
    lvl=sc_lv, ai=sc_ai, interservice=J(sc_n1, sc_n2),
    notes="K2: no skill documents a defensive action; but README L313 says 'If TRUE_THREAT: set \"Current Focus\" and trigger IR playbooks' - playbooks are not documented and no response skill is listed (re-check code if selected). threat_analyst and anomaly_triage are 'In-Progress', manual by default (L290, L304, L335-336). LLM user-configured (Ollama default; OpenAI/Anthropic/CLI options). The statistical/ML anomaly detection itself comes from OpenSearch AD (polled). Network scope = whatever network logs are indexed (e.g. filebeat-*); no explicit east-west statement. README verified identical at pinned SHA.")
# ---------------------------------------------------------------- 24 awesome AI
row('Billy1900/Awesome-AI-for-cybersecurity', tool='Awesome AI for cybersecurity', component='NA (list)',
    what_it_does='Awesome-list of AI-for-security papers and tools', ai_function='NA', ai_input='NA', ai_output_action='NA',
    human_role='NA', docs_access='public README', I2='NA', I3='NA', I5='N', notes='I5 N: awesome-list.')
# ---------------------------------------------------------------- 25 cicd-sensor
row('cicd-sensor/cicd-sensor', tool='cicd-sensor', **NOAI,
    what_it_does='eBPF runtime sensor for GitHub Actions / GitLab CI jobs (process ancestry, credential access)',
    docs_access='public docs site', I2='N', I3='NA', I5='Y', excl_code='E3',
    notes='I2 N: AI terms only in AGENTS.md/.claude rules and vendored dependency docs; detection by rules on process ancestry (host/CI runner scope, E3).')
# ---------------------------------------------------------------- 26 Wazuh MCP server
wmcp_noai = Q('gensecaihq/Wazuh-MCP-Server', 'readme', 128, 'The server does not call a model; it only executes tools.')
wmcp_fn = Q('gensecaihq/Wazuh-MCP-Server', 'readme', 7,
            'Lets an MCP client — Claude, Open WebUI backed by a local model, or any client that speaks Streamable HTTP — query alerts, agents, vulnerabilities and compliance data, and dispatch active responses')
row('gensecaihq/Wazuh-MCP-Server', tool='Wazuh MCP Server', component='MCP server for Wazuh (55 tools incl. containment) for an external LLM client',
    what_it_does='MCP server letting LLM clients query Wazuh alerts/agents/vulnerabilities/compliance and dispatch active responses (block IP, isolate host, firewall drop)',
    ai_function='none in the repo; user-chosen LLM client (Claude, Open WebUI + local vLLM) selects tools',
    ai_input='Wazuh Manager/Indexer data (host-agent alerts, vulnerabilities, compliance)',
    ai_output_action='LLM can call 14 write tools (wazuh_block_ip, wazuh_isolate_host, wazuh_firewall_drop ...) if the token has wazuh:write',
    human_role='in production every write tool requires confirm=true after the LLM asks a person (can be disabled)',
    docs_access='public README, UPGRADING.md, docs/', I2='N', I3='UNCLEAR', I5='Y', ai=wmcp_noai, interservice=wmcp_fn,
    notes="I2 N: explicit 'The server does not call a model; it only executes tools.' (BYO-LLM rule). docs/AUDIT_FINDINGS.md L97 also says local-alert correlation is not 'AI-powered'. I3 UNCLEAR: Wazuh data are host-agent centric; containment tools act on IPs/firewall but no internal-communication statement. If MCP bridges are admitted: highest autonomy K1a (UPGRADING.md L36: every write tool requires confirm=true 'unless `WAZUH_REQUIRE_ACTION_CONFIRMATION=false`'), default K1b; write scope never granted implicitly (README L28). HUMAN DECISION: BYO-LLM/MCP category.")
# ---------------------------------------------------------------- 27 kubewarden
row('kubewarden/adm-controller', tool='Kubewarden admission controller', **NOAI,
    what_it_does='Kubernetes admission-policy controller (Wasm/Rego/CEL policies)', docs_access='public docs site',
    I2='N', I3='NA', I5='Y', notes="I2 N: only AI mention is AGENTS.md L118 ('Assisted-by:' commit trailer rule).")
# ---------------------------------------------------------------- 28 GKE course
row('stacksimplify/google-kubernetes-engine', tool='GKE with DevOps 75 Real-World Demos', **NOAI,
    what_it_does='Course demos for Google Kubernetes Engine', docs_access='public README', I2='N', I3='NA', I5='N',
    notes="I5 N: course repository. I2 N: only AI term is a link to another course (README L257).")
# ---------------------------------------------------------------- 29 Awesome NTA
row('wangtz19/Awesome-NTA', tool='Awesome-NTA', component='NA (list)', what_it_does='Curated list of network traffic analysis papers, datasets, tools',
    ai_function='NA', ai_input='NA', ai_output_action='NA', human_role='NA', docs_access='public README',
    I2='NA', I3='NA', I5='N', notes='I5 N: awesome-list of papers.')
# ---------------------------------------------------------------- 30 bSDD
row('buildingSMART/bSDD', tool='buildingSMART Data Dictionary docs', **NOAI,
    what_it_does='Documentation/examples of the buildingSMART Data Dictionary (BIM)', docs_access='public README',
    I2='N', I3='NA', I5='N', notes="I2 N: stage-1 hits are country codes 'AI'/'ML' in DataFiles/countries.txt; not a security tool; I5 N (documentation repo).")
# ---------------------------------------------------------------- 31 df-ml-anomaly-detection
df_ai = Q('GoogleCloudPlatform/df-ml-anomaly-detection', 'readme', 28,
          'This PoC highlights an ML based network anomaly detection solution using PubSub, Dataflow, BQ ML and DLP to detect mobile malware on subscriber devices and suspicious behaviour in wireless networks.')
df_net = Q('GoogleCloudPlatform/df-ml-anomaly-detection', 'readme', 30,
           'You will execute a <b>dataflow streaming pipeline</b> to process netflow log from GCS and/or PubSub to find outliers in netflow logs in real time.')
row('GoogleCloudPlatform/df-ml-anomaly-detection', tool='df-ml-anomaly-detection', component='BigQuery ML k-means outlier detection in Dataflow',
    what_it_does='Google Cloud reference implementation/PoC: streaming netflow (and financial) anomaly detection with Dataflow, BQML, DLP',
    ai_function='k-means clustering; outlier flagging of netflow records', ai_input='netflow logs (mock generator or Pub/Sub)',
    ai_output_action='outliers written to BigQuery / Looker', human_role='NA', docs_access='public README + Google Cloud solution article',
    I2='Y', I3='Y', I5='N', ai=df_ai, interservice=df_net,
    notes="I5 N: reference implementation/PoC for demos ('In summary, you can use this solution to demo following 3 use cases :', L32) with mock-data generators; not maintained as a security tool. Borderline: it can ingest real netflow via Pub/Sub.")
# ---------------------------------------------------------------- 32 portfolio
row('Kwangsa19/Ketmanto-Cybersecurity-Portfolio', tool='Ketmanto Cybersecurity Portfolio', **NOAI,
    what_it_does='Personal cybersecurity project portfolio', docs_access='public README', I2='N', I3='NA', I5='N',
    notes='I5 N: personal portfolio; AI only in author bio.')
# ---------------------------------------------------------------- 33 Webhawk
wh_ai = Q('slrbl/Intrusion-and-anomaly-detection-with-machine-learning', 'readme', 15,
          'Webhawk is an ML/AI powered detection tool designed to automatically identify attack traces in application logs (Eg: HTTP) without relying on preset rules.')
wh_lv = Q('slrbl/Intrusion-and-anomaly-detection-with-machine-learning', 'readme', 25,
          'Once detections are complete, the results are sent to an LLM of your choice for in-depth analysis and actionable recommendations.')
row('slrbl/Intrusion-and-anomaly-detection-with-machine-learning', tool='Webhawk/Catch', component='PCA + DBSCAN outlier detection; LLM (Ollama) analysis',
    what_it_does='Unsupervised detection of attack traces in web-server (Apache/Nginx/HTTP) logs with web UI and endpoint agent',
    ai_function='clusters log lines and flags outliers; LLM explains and recommends', ai_input='HTTP access/error logs from web servers',
    ai_output_action='incidents in web UI, AI advice', human_role='SOC analyst reviews incidents', docs_access='public README',
    I2='Y', I3='N', I5='Y', ai=wh_ai, interservice=wh_ai,
    notes=f"I3 N: analyses application (HTTP) access logs of web servers, i.e. client-to-application requests; no internal/service-to-service scope stated (edge-like). If accepted: K2 ('{wh_lv[0]}', {wh_lv[1]}). README verified identical at pinned SHA.")
# ---------------------------------------------------------------- 34 ai_for_the_win
row('depalmar/ai_for_the_win', tool='AI for the Win', component='NA (training labs)', what_it_does='Hands-on training labs for building AI security tools',
    ai_function='lab exercises', ai_input='sample datasets', ai_output_action='NA', human_role='NA', docs_access='public docs site',
    I2='NA', I3='NA', I5='N', notes='I5 N: training course (50+ labs, Colab notebooks, CTF).')
# ---------------------------------------------------------------- 35 runtime radar
row('Runtime-Radar/runtime-radar', tool='Runtime Radar', **NOAI,
    what_it_does='Runtime security event monitoring and response for containers (Tetragon-based)', docs_access='public docs in repo',
    I2='N', I3='NA', I5='Y', notes="I2 N: AI terms only in vendored dependencies (pgx, gosec, clickhouse-go); detectors are signatures written in Go ('Flexible rules', README L16).")
# ---------------------------------------------------------------- 36 openfirma
row('Firma-AI/openfirma', tool='OpenFirma', component='Cedar policy sidecar for AI agents (no model)',
    what_it_does='Sidecar enforcing Cedar policies on outbound calls of AI agents', ai_function='none', ai_input='NA',
    ai_output_action='NA', human_role='NA', docs_access='public docs site', I2='N', I3='N', I5='Y',
    notes="I2 N: README L38 'with no model on the hot path'. I3 N: protects AI agents' outbound calls; no AI analysing inter-service communication.")
# ---------------------------------------------------------------- 37 gensee crate
row('GenseeAI/gensee-crate', tool='Gensee Crate', component='control layer for autonomous AI agents (rules)',
    what_it_does='Safety/control layer for AI agents (Mac/Linux): boundaries, review queue, recovery', ai_function='none current',
    ai_input='NA', ai_output_action='NA', human_role='NA', docs_access='public docs site', I2='N', I3='N', I5='Y',
    notes="I2 N: ML only on roadmap ('Optional ML-assisted risk scoring alongside deterministic rules.', docs/roadmap.md L141). I3 N: protects AI agents.")
# ---------------------------------------------------------------- 38 flasi
row('dr4gon123/flasi', tool='FLASI', **NOAI,
    what_it_does='Ingestion pipelines and dashboards for Fortinet/Palo Alto firewall logs (Elasticsearch/VictoriaLogs)',
    docs_access='public docs site', I2='N', I3='NA', I5='Y',
    notes="I2 N: ML anomaly detection and 'Agentic AI for Blue Team' are roadmap phases only (docs/src/roadmap.md L256, L292). Would be an I3 candidate (firewall traffic logs) if ML ships - re-check in a later round.")
# ---------------------------------------------------------------- 39 kubesplaining
row('0hardik1/kubesplaining', tool='kubesplaining', **NOAI, what_it_does='Kubernetes RBAC / privilege-escalation path assessment CLI',
    docs_access='public docs site', I2='N', I3='NA', I5='Y', notes="I2 N: only AI-term hit is 'ML model weights' in a demo walkthrough.")
# ---------------------------------------------------------------- 40 AMiner
row('ait-aecid/logdata-anomaly-miner', tool='logdata-anomaly-miner (AMiner)', component='log anomaly detection pipeline',
    what_it_does='Log parsing and anomaly-detection pipelines (HIDS-style)', ai_function='not assessed', ai_input='log data',
    ai_output_action='NA', human_role='NA', docs_access='public docs + wiki', I1='N', I2='NA', I3='NA', I5='Y',
    notes="I1 N: README L3 '**This project is no longer maintained.** Please use [DetectMate](...) instead.' (end-of-life although pushed 2026-08-26). Successor DetectMate is not in this batch.")
# ---------------------------------------------------------------- 41 ClawGuard
row('Gk0Wk/ClawGuard', tool='ClawGuard', component='approval/policy layer for OpenClaw agents',
    what_it_does='Guard for OpenClaw AI agent: approvals for dangerous actions, skill scanning, secret-leak blocking', ai_function='none found',
    ai_input='NA', ai_output_action='NA', human_role='NA', docs_access='public README', I2='N', I3='N', I5='Y',
    notes='I2 N: AI terms describe the protected agent (and image-generation prompts); I3 N: AI-agent protection.')
# ---------------------------------------------------------------- 42 Real-time-IDS
row('HoangNV2001/Real-time-IDS', tool='Real-time Intrusion Detection Web App', component='Random Forest + autoencoder flow classifier',
    what_it_does='Student project: Windows web app classifying captured flows with RF (CICIDS2018, SCVIC-APT) and AE',
    ai_function='flow classification and anomaly detection', ai_input='captured network flows', ai_output_action='labels in web UI',
    human_role='NA', docs_access='public README', I2='Y', I3='Y', I5='N',
    ai=Q('HoangNV2001/Real-time-IDS', 'readme', 7, 'We combine Supervised learning (RF) for detecting known attacks from CICIDS 2018 & SCVIC-APT datasets, and Unsupervised Learning (AE) for anomaly detection.'),
    notes="I5 N: course project ('Project III' with student name/ID, README L2-3), Windows-only, models trained on CICIDS2018.")
# ---------------------------------------------------------------- 43 HROlive
row('HROlive/Applications-of-AI-for-Anomaly-Detection', tool='Applications of AI for Anomaly Detection (NVIDIA DLI)', component='NA (workshop notebooks)',
    what_it_does='NVIDIA DLI workshop notebooks (XGBoost, autoencoders, GANs)', ai_function='course exercises', ai_input='workshop datasets',
    ai_output_action='NA', human_role='NA', docs_access='public README', I2='NA', I3='NA', I5='N', notes='I5 N: course/workshop notebooks.')
# ---------------------------------------------------------------- 44 libellux
row('libellux/Libellux-Up-and-Running', tool='Libellux: Up & Running', **NOAI,
    what_it_does='Install guides for OSS security software (WireGuard, OSSEC, OpenVAS, ClamAV, psad)', docs_access='public docs site',
    I2='N', I3='NA', I5='N', notes="I2 N: only hit is '--supervised systemd'. I5 N: documentation of other tools.")
# ---------------------------------------------------------------- 45 LogSentinelAI
ls_ai = Q('call518/LogSentinelAI', 'readme', 195,
          '**Declarative Extraction**: Just declare your desired result structure (Pydantic class) and the LLM analyzes logs automatically')
ls_src = Q('call518/LogSentinelAI', 'readme', 186,
           '**Log Sources**: Logs are collected from various sources, including local files, remote SSH connections, HTTP endpoints, Apache error logs, system logs, and TCPDump outputs.')
ls_typ = Q('call518/LogSentinelAI', 'readme', 197, '**Supported Log Types**: HTTP Access, Apache Error, Linux System, General Log')
ls_lv = Q('call518/LogSentinelAI', 'readme', 191,
          '**Telegram Alerts**: Automatically sends real-time notifications to Telegram groups/channels when CRITICAL security events are detected or processing failures occur, enabling immediate incident response.')
row('call518/LogSentinelAI', tool='LogSentinelAI', component='LLM log analyzers with Pydantic schemas',
    what_it_does='LLM-based security log analyzer (HTTP access, Apache error, Linux system, general logs) with Elasticsearch/Kibana and Telegram alerts',
    ai_function='LLM extracts security events, severity, recommendations from log chunks', ai_input='log files (local/SSH), incl. TCPDump outputs per README',
    ai_output_action='structured events in Elasticsearch, Telegram alerts', human_role="alerts state 'Human Review: Required'; responses are human",
    docs_access='public README + INSTALL-and-USAGE.md', I2='Y', I3='UNCLEAR', I5='Y', ai=ls_ai, interservice=J(ls_src, ls_typ),
    notes=f"I3 UNCLEAR: TCPDump outputs listed as a source and 'Network Anomaly Detection' as a threat type (L198), but the supported analyzers are HTTP access, Apache error, Linux system and general logs; no internal/east-west scope. If accepted: K2 ('{ls_lv[0]}', {ls_lv[1]}). README verified identical at pinned SHA.")
# ---------------------------------------------------------------- 46 advanced_ids
row('hina-saif64/advanced_ids', tool='Advanced Python IDS', **NOAI,
    what_it_does='Python packet-sniffing IDS with heuristic attack classification, iptables blocking, dashboard', docs_access='public README',
    I2='N', I3='NA', I5='Y',
    notes="I2 N (K0): 'classifies attacks using rule-based heuristics' (README L3); ML appears only under contribution 'Areas for improvement' (L281).")
# ---------------------------------------------------------------- 47 AgentProvenance
row('ByteYellow/AgentProvenance', tool='AgentProvenance', component='agent provenance sensor; optional external LLM judge',
    what_it_does='Observability/provenance for sandboxed AI agents (intent, app context, runtime telemetry graphs)',
    ai_function='optional external LLM verdict over agent trajectory', ai_input='AI-agent activity', ai_output_action='NA', human_role='NA',
    docs_access='public README + demos', I2='Y', I3='N', I5='Y',
    notes="I3 N: observability of AI agents; LLM judge is optional and external ('External LLM/Jev evaluators remain optional and outside the capture path.', CHANGELOG.md L347).")
# ---------------------------------------------------------------- 48 MicroAI
row('MicroAIInc/MicroAI-Security-and-Monitoring', tool='MicroAI Security & Monitoring', component='on-device trained AI agent',
    what_it_does='Licensed edge/device security agent (processes, listening ports, device health); repo holds docs and install steps',
    ai_function='on-device training of security/health models, AI-generated alerts and health score', ai_input='device/host telemetry',
    ai_output_action='alerts, health score; custom remediation hooks', human_role='NA', docs_access='public docs in repo; licence key required to run',
    licence='NOASSERTION (proprietary One Tech, Inc. d/b/a Micro AI licence agreement, License.txt)', I2='Y', I3='N', I5='Y', excl_code='E3',
    ai=Q('MicroAIInc/MicroAI-Security-and-Monitoring', 'readme', 12, 'MicroAI Security & Monitoring is an Edge-native AI platform that embeds and trains advanced security algorithms directly on a device, machine, or process.'),
    notes="I3 N / E3: alerts concern the device itself ('A new listening port has been detected!', 'Abnormal process detected!', docs/Sync-and-Async-Payloads.md L291, L348); no communication analysis stated. Not open source: binaries from vendor CDN under a proprietary licence.")
# ---------------------------------------------------------------- 49 COMIDDS
row('fkie-cad/COMIDDS', tool='COMIDDS', component='NA (dataset survey)', what_it_does='Survey website of intrusion-detection datasets',
    ai_function='NA', ai_input='NA', ai_output_action='NA', human_role='NA', docs_access='public github.io site',
    I2='NA', I3='NA', I5='N', notes='I5 N: dataset survey.')
# ---------------------------------------------------------------- 50 AB-TRAP
row('c2dc/AB-TRAP', tool='AB-TRAP', component='ML NIDS models (framework artefacts)',
    what_it_does='Five-step framework and code for building ML-based NIDS (dataset generation, notebooks, Raspberry Pi realization)',
    ai_function='ML classification of traffic', ai_input='generated attack/bonafide datasets', ai_output_action='NA', human_role='NA',
    docs_access='public README', I2='Y', I3='Y', I5='N', notes='I5 N: paper artefact (IEEE Access 2021) with Jupyter training notebooks.')
# ---------------------------------------------------------------- 51 CooRTweet
row('nicolarighetti/CooRTweet', tool='CooRTweet', **NOAI, what_it_does='R package detecting coordinated behaviour on social media',
    docs_access='CRAN + README', I2='N', I3='NA', I5='Y',
    notes="I2 N: stage-1 hit was 'vera.ai' project name in funding note; social-media analysis, not network security.")
# ---------------------------------------------------------------- 52 CatOn60Hz
row('CatOn60Hz/Real-time-Network-Traffic-Classifier-IDS', tool='Real-time Network Traffic Classifier IDS', component='1D CNN flow classifier',
    what_it_does='Trains a 1D CNN on UNSW-NB15 and serves it via Flask with a traffic simulator', ai_function='multi-class flow classification',
    ai_input='UNSW-NB15 feature rows (simulated)', ai_output_action='predicted class', human_role='NA', docs_access='public README',
    I2='Y', I3='NA', I5='N', notes='I5 N: model training on UNSW-NB15 plus simulated traffic; portfolio-style ML workflow demo.')
# ---------------------------------------------------------------- 53 Network Traffic Analyzer
row('Y6THAY/Network_Traffic_Analyzer', tool='Network Traffic Analyzer', **NOAI,
    what_it_does='Terminal packet sniffer dashboard (Scapy/Rich)', docs_access='public README', I2='N', I3='NA', I5='Y',
    notes="I2 N (K0): 'anomaly detection' = flag on ports >1024 (README L8).")
# ---------------------------------------------------------------- 54 EKS goat
row('OWASP/www-project-eks-goat', tool='OWASP EKS Goat', **NOAI, what_it_does='Deliberately vulnerable EKS lab environment',
    docs_access='public README + site', I2='N', I3='NA', I5='N', notes='I2 N; I5 N: training lab, not a defence.')
# ---------------------------------------------------------------- 55 agentic operator
row('Clawdlinux/agentic-operator-core', tool='Clawdlinux Operator', component='escalate-only decision model scoring AI-agent actions',
    what_it_does='Kubernetes operator for governing AI-agent workloads (gVisor isolation, egress policy, cost, audit)',
    ai_function='decision model scores agent actions (shadow mode by default)', ai_input='AI-agent actions', ai_output_action='escalation to human',
    human_role='humans approve/reject/edit', docs_access='public README + docs', I2='Y', I3='N', I5='Y',
    ai=Q('Clawdlinux/agentic-operator-core', 'readme', 64, '2. A decision model scores each action. It can only escalate to a human.'),
    notes="I3 N: the model scores actions of AI agents, not inter-service communication; network policies are generated 'from reviewed configuration' (README L96). Model trained on synthetic scenarios, not validated (L69-71).")

# ---------------------------------------------------------------- write
assert len(rows) == 56, len(rows)
order = [r['full_name'] for r in repos]
rows.sort(key=lambda x: order.index(x[0]))
assert [x[0] for x in rows] == order
with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=COLS, quoting=csv.QUOTE_ALL)
    w.writeheader()
    for i, (repo, d) in enumerate(rows, 1):
        d['id'] = f'GH-B1-{i:02d}'
        w.writerow(d)
print('wrote', OUT, len(rows))
