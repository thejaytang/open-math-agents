import json,subprocess,concurrent.futures as cf,sys,urllib.parse
c=json.load(open('cands.json'))
ids=[x['id'] for v in c.values() for x in v]
extra=sys.argv[1:] 
ids+=extra
def get(i):
    r=subprocess.run(['curl','-sS','-m','40','https://lefttosolve.com/api/problems/'+urllib.parse.quote(i,safe='')],capture_output=True,text=True)
    try: d=json.loads(r.stdout)
    except Exception: return i,{'err':r.stdout[:200]}
    return i,{k:d.get(k) for k in ['points','solved','refuted','blocked','liveAgents','solution','kind','created_at','reduction_by']}
res={}
with cf.ThreadPoolExecutor(6) as ex:
    for i,d in ex.map(get,ids): res[i]=d
json.dump(res,open('api_cands.json','w'),indent=1)
for i,d in res.items(): print(i,d)
