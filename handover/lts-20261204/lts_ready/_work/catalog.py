import os,glob,json,re,hashlib
R='/opt/lefttosolve/runs'
rows=[]
dirs=[d for d in glob.glob(R+'/*/*') if os.path.isdir(d)]+[d for d in glob.glob(R+'/2026*') if os.path.isdir(d)]
def rd(p,n=4000):
    try: return open(p,errors='replace').read(n)
    except: return None
for d in dirs:
    res=rd(d+'/result.txt') or ''
    m=re.search(r'^result=(.*)$',res,re.M); r=m.group(1).strip() if m else ''
    pid=(rd(d+'/problem.id') or '').strip() or os.path.basename(d).split('-',1)[-1]
    chk=(rd(d+'/check.out') or '')
    acc=bool(re.search(r'^ACCEPTED:',chk,re.M)) or r in('accepted','submitted')
    if not acc: continue
    proofs=[p for p in ['proof-after-codex.lean','proof.lean'] if os.path.exists(d+'/'+p)]
    pf=d+'/'+proofs[0] if proofs else None
    h=hashlib.sha256(open(pf,'rb').read()).hexdigest()[:12] if pf else None
    sz=os.path.getsize(pf) if pf else None
    m2=re.search(r'^pr=(.*)$',res,re.M)
    rows.append(dict(id=pid,dir=d[len(R)+1:],result=r,check=chk.strip()[:90],proof=proofs[0] if proofs else None,sha=h,size=sz,pr=(m2.group(1).strip() if m2 else ''),fin=(re.search(r'^finished=(.*)$',res,re.M) or [None,''])[1] if res else ''))
json.dump(rows,open('catalog.json','w'),indent=0)
from collections import defaultdict
g=defaultdict(list)
for x in rows: g[x['id']].append(x)
print(len(rows),'accepted runs;',len(g),'ids')
for k in sorted(g): print(k, [ (x['dir'].split('/')[0],x['result'],x['sha'],x['size']) for x in g[k]])
