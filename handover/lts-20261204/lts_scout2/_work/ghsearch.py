import json,subprocess,sys,time,os
ids=[l.strip() for l in open(sys.argv[1]) if l.strip()]
out=sys.argv[2]
res=json.load(open(out)) if os.path.exists(out) else {}
for i in ids:
    if i in res and 'err' not in res[i]: continue
    q=f'repo:lefttosolve2/open-math-agents is:pr "{i}"'
    for attempt in range(4):
        r=subprocess.run(['gh','api','-X','GET','search/issues','-f',f'q={q}','-F','per_page=50'],capture_output=True,text=True)
        if r.returncode==0: break
        if 'rate limit' in (r.stderr+r.stdout).lower():
            time.sleep(30*(attempt+1)); continue
        break
    if r.returncode!=0:
        res[i]={'err':(r.stderr or r.stdout)[:200]}; print(i,'ERR',r.stderr[:100],flush=True); continue
    d=json.loads(r.stdout)
    items=[dict(n=it['number'],state=it['state'],merged=bool(it.get('pull_request',{}).get('merged_at')),user=it['user']['login'],title=it['title'][:140],created=it['created_at']) for it in d['items']]
    res[i]={'total':d['total_count'],'incomplete':d['incomplete_results'],'items':items}
    print(i,d['total_count'],[(x['n'],x['state'][0],'M' if x['merged'] else '',x['user']) for x in items][:8],flush=True)
    json.dump(res,open(out,'w'),indent=1)
    time.sleep(2.2)
json.dump(res,open(out,'w'),indent=1)
