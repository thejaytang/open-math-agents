import os,glob,sys,hashlib
sys.path.insert(0,'/opt/lefttosolve/open-math-agents/tools')
from prooflen import strip
ids=sys.argv[1:]
R='/opt/lefttosolve/runs'
for id in ids:
    rows=[]
    for d in glob.glob(f'{R}/*/*-{id}'):
        if not d.endswith('-'+id): continue
        co=os.path.join(d,'check.out')
        acc=os.path.exists(co) and 'ACCEPTED' in open(co,errors='replace').read()
        for f in ['proof.lean','proof-after-codex.lean']:
            p=os.path.join(d,f)
            if os.path.exists(p):
                s=strip(open(p,errors='replace').read())
                rows.append((len(s),acc,p.replace(R+'/',''),hashlib.md5(s.encode()).hexdigest()[:8]))
    rows.sort()
    print('==',id)
    for r in rows: print('  ',r)
