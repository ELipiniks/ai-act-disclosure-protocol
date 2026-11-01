import json,sys,os
base='<sample>/screening/oss/'
d=json.load(open(base+'stage2_batch1.json'))
st=json.load(open(base+'data/readme_status.json'))
mode=sys.argv[2] if len(sys.argv)>2 else 'all'
maxl=int(sys.argv[3]) if len(sys.argv)>3 else 400
for i in [int(x) for x in sys.argv[1].split(',')]:
    r=d[i]
    print('='*30,i,r['full_name'],r['stargazers_count'],r['pushed_at'],'arch',r['archived'],r['license'],'readme:',st.get(r['full_name']))
    print('desc:',r['description']); print('topics:',r['topics']); print('homepage:',r.get('homepage'),'sha',r['head_sha'])
    h=r['doc_ai_hits']
    print('docfiles',h['doc_files'],'ai_lines',h['ai_lines_total'],'ai_files',h['ai_files'])
    if mode in('all','hits'):
        for t in h['top']: print('  HIT',t[0],t[1],':',t[2][:400])
    if mode in('all','readme'):
        L=open(base+r['readme_file'],encoding='utf-8',errors='replace').read().split('\n')
        print('--- README lines',len(L))
        for n,l in enumerate(L[:maxl],1):
            if l.strip(): print(f'{n}: {l[:300]}')
