import os,re,json
AI=re.compile(r"\b(machine[- ]learning|deep[- ]learning|neural[- ]network|artificial intelligence|AI|ML|LLMs?|large language model|GPT|generative AI|autoencoder|random forest|xgboost|LSTM|isolation forest|reinforcement learning|graph neural|GNN|anomaly detection|unsupervised|supervised)\b")
AIi=re.compile(r"\b(machine[- ]learning|deep[- ]learning|neural[- ]network|artificial intelligence|large language model|generative ai|autoencoder|random forest|xgboost|lstm|isolation forest|reinforcement learning|graph neural|anomaly detection|unsupervised|supervised)\b",re.I)
NET=re.compile(r"(network traffic|east[- ]west|lateral|pcap|packet|netflow|\bflows?\b|zeek|suricata|service[- ]to[- ]service|inter[- ]service|microservice|kubernetes|pod|internal traffic|connection|block|isolat|quarantin|firewall|iptables|approv|human)",re.I)
out={}
for full in open("repo_list.txt").read().split():
    d="clones/"+full.replace("/","__")
    hits=[];nfiles=0
    for root,dirs,files in os.walk(d):
        if ".git" in root: continue
        for f in files:
            p=os.path.join(root,f)
            try:
                if os.path.getsize(p)>2_000_000: continue
                nfiles+=1
                for i,line in enumerate(open(p,encoding="utf-8",errors="ignore")):
                    if AI.search(line) or AIi.search(line):
                        s=line.strip()
                        if len(s)<15: continue
                        hits.append((2 if NET.search(s) else 1, os.path.relpath(p,d), i+1, s[:300]))
            except Exception: pass
    hits.sort(key=lambda x:(-x[0]))
    out[full]={"doc_files":nfiles,"ai_lines_total":len(hits),"ai_files":len(set(h[1] for h in hits)),"top":[h[1:] for h in hits[:15]]}
json.dump(out,open("docs_ai_hits.json","w"),indent=0,ensure_ascii=False)
print(sum(1 for v in out.values() if v["ai_lines_total"]>0),"repos with AI-term lines of",len(out))
