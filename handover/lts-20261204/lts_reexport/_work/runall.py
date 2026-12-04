import json,sys
sys.path.insert(0,'/workspace/handover/lts_reexport/_work')
import transform as T
rows=json.load(open('exactdups.json'))
out=open('transform_all.jsonl','w')
for r in rows:
    pid=r[3]
    try: info=T.transform(pid)
    except Exception as e: info=dict(pid=pid,error=repr(e))
    if info: out.write(json.dumps(info,ensure_ascii=False)+'\n')
