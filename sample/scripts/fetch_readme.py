import json,glob,urllib.request,concurrent.futures,os
seen={}
for f in sorted(glob.glob("raw_Q*_p*.json")):
    for it in json.load(open(f)).get("items",[]):
        seen[it["full_name"]]=it
names=["README.md","readme.md","Readme.md","README.MD","README.rst","README","README.txt","README.markdown","docs/README.md"]
def get(full):
    fn="readme/"+full.replace("/","__")+".txt"
    if os.path.exists(fn): return full,"cached"
    for n in names:
        url=f"https://raw.githubusercontent.com/{full}/HEAD/{n}"
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"enase-population-study"}),timeout=20) as r:
                b=r.read()
                open(fn,"wb").write(b); return full,n
        except Exception as e:
            continue
    return full,"NONE"
res={}
with concurrent.futures.ThreadPoolExecutor(12) as ex:
    for full,n in ex.map(get,list(seen)):
        res[full]=n
json.dump(res,open("readme_status.json","w"),indent=0)
print(sum(1 for v in res.values() if v!="NONE"),"of",len(res))
print([k for k,v in res.items() if v=="NONE"])
