import subprocess, sys, json, heapq
sys.path.insert(0,'.')
from plen_fast import length
repo='/opt/lefttosolve/open-math-agents'
ls=subprocess.run(['git','-C',repo,'ls-tree','-r','-l','upstream/main','proofs'],capture_output=True,text=True).stdout.splitlines()
ents=[]
for l in ls:
    meta,path=l.split('\t',1); _,_,sha,size=meta.split()
    ents.append((sha,int(size),path))
p=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
res=[]
for sha,size,path in ents:
    p.stdin.write((sha+'\n').encode()); p.stdin.flush()
    hdr=p.stdout.readline(); sz=int(hdr.split()[2]); data=p.stdout.read(sz); p.stdout.read(1)
    s=data.decode('utf-8','replace')
    res.append((length(s),size,path,sha))
p.stdin.close()
res.sort(reverse=True)
with open('all_lens.tsv','w') as f:
    for L,size,path,sha in res: f.write(f'{L}\t{size}\t{path}\t{sha}\n')
