import json,sys
sys.path.insert(0,'/workspace/handover/lts_reexport/_work')
import transform as T
rows=json.load(open('exactdups.json'))
out=open('transform_all.jsonl','w')
for r in rows:
    pid=r[3]
    info=T.transform(pid)
    if info and info['ok']:
        info=T.transform(pid,write=f'/workspace/handover/lts_reexport/lean_batch/{pid}.lean')
    if info: out.write(json.dumps(info,ensure_ascii=False)+'\n')
