import json,time,sys,os
sys.path.insert(0,'/workspace/handover/lts_reexport/_work')
from complen import comp
g=json.load(open('gh_top25.json'))
out=json.load(open('complen.json')) if os.path.exists('complen.json') else {}
for pid,v in g.items():
    for h in v.get('same_file_open_prs',[]):
        k=f"{pid}#{h['n']}"
        if k in out and 'len' in out[k]: continue
        for a in range(3):
            r=comp(h['n'],pid)
            if 'len' in r: break
            time.sleep(5)
        out[k]=r; print(k,r.get('len'),r.get('err','')[:60],flush=True)
        json.dump(out,open('complen.json','w'),indent=1,ensure_ascii=False)
