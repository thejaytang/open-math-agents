import json,subprocess,sys,time,os,pickle
ids=[l.strip() for l in open(sys.argv[1]) if l.strip()]
out=sys.argv[2]
res=json.load(open(out)) if os.path.exists(out) else {}
def api(args):
    for attempt in range(5):
        r=subprocess.run(['gh','api']+args,capture_output=True,text=True)
        if r.returncode==0: return r.stdout
        print('ERR',args[:3],(r.stderr or r.stdout)[:200],flush=True)
        if 'rate limit' in (r.stderr+r.stdout).lower(): time.sleep(20*(attempt+1)); continue
        return None
    return None
filecache=pickle.load(open('filecache.pkl','rb')) if os.path.exists('filecache.pkl') else {}
for i in ids:
    if i in res: continue
    q=f'repo:lefttosolve2/open-math-agents is:pr is:open "{i}"'
    s=api(['-X','GET','search/issues','-f',f'q={q}','-F','per_page=100'])
    time.sleep(2.2)
    if s is None: res[i]={'err':1}; continue
    d=json.loads(s); hits=[]
    for it in d['items'][:100]:
        n=it['number']
        t=it['title']
        if not (i in t or 'batch' in t.lower() or 'short' in t.lower()): continue
        if n not in filecache:
            fs=api(['--paginate',f'repos/lefttosolve2/open-math-agents/pulls/{n}/files?per_page=100','--jq','.[].filename'])
            filecache[n]=(fs or '').split('\n')
            time.sleep(0.7)
        if f'proofs/{i}.lean' in filecache[n]:
            hits.append(dict(n=n,user=it['user']['login'],title=it['title'][:120],created=it['created_at']))
    res[i]=dict(total_open_mentions=d['total_count'],same_file_open_prs=hits)
    print(i,d['total_count'],[(h['n'],h['user']) for h in hits],flush=True)
    json.dump(res,open(out,'w'),indent=1)
    pickle.dump(filecache,open('filecache.pkl','wb'))
json.dump(res,open(out,'w'),indent=1)
