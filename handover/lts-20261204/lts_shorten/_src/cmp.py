import sys,glob,os,hashlib
sys.path.insert(0,'/opt/lefttosolve/open-math-agents/tools')
from prooflen import strip, shorter
R='/opt/lefttosolve/runs'
for m in sorted(glob.glob('main/*.lean')):
    id=os.path.basename(m)[:-5]
    ms=strip(open(m).read()); ml=len(ms)
    best=None
    for d in glob.glob(f'{R}/*/*-{id}'):
        if not d.endswith('-'+id): continue
        co=os.path.join(d,'check.out')
        if not (os.path.exists(co) and 'ACCEPTED' in open(co,errors='replace').read()): continue
        for f in ['proof.lean','proof-after-codex.lean']:
            p=os.path.join(d,f)
            if os.path.exists(p):
                s=strip(open(p,errors='replace').read())
                if best is None or len(s)<best[0]: best=(len(s),p.replace(R+'/',''),s==ms)
    if best:
        need=min(int(ml*0.95), ml-20)
        print(f"{id[:60]:60} main={ml:7} ours={best[0]:7} same={best[2]!s:5} {'SHORTER' if shorter(ml,best[0]) else 'no'} need<={need} {best[1]}")
    else: print(f"{id[:60]:60} main={ml:7} ours=NONE")
