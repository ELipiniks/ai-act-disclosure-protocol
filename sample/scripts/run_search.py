import json, time, urllib.request, urllib.parse, sys, datetime, os
FILT = " stars:>=50 archived:false fork:false pushed:>=2024-10-25"
lo, hi = sys.argv[1], sys.argv[2]
log = open("search_log.tsv","a")
for line in open("queries.txt"):
    qid, q = line.rstrip("\n").split("\t")
    if not (lo <= qid <= hi): continue
    if os.path.exists(f"raw_{qid}_p1.json"): continue
    full = q + FILT
    for page in (1,2,3):
        url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode({"q":full,"sort":"stars","order":"desc","per_page":100,"page":page})
        req = urllib.request.Request(url, headers={"Accept":"application/vnd.github+json","User-Agent":"enase-population-study"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.load(r)
        except Exception as e:
            sys.stderr.write(f"{qid} p{page} err {e}\n"); print("STOP at", qid); log.close(); sys.exit(1)
        ts = datetime.datetime.utcnow().isoformat()
        json.dump(data, open(f"raw_{qid}_p{page}.json","w"))
        log.write(f"{qid}\t{full}\t{data.get('total_count')}\t{data.get('incomplete_results')}\t{page}\t{len(data.get('items',[]))}\t{ts}\n"); log.flush()
        time.sleep(6.5)
        if data.get("total_count",0) <= page*100: break
log.close(); print("ok", lo, hi)
