import subprocess,re,json,collections,os
REPO='/opt/lefttosolve/open-math-agents'
rows=[l.rstrip('\n').split('\t') for l in open('red_blobs.tsv')]
p=subprocess.Popen(['git','-C',REPO,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
inp=''.join(b+'\n' for b,_ in rows).encode()
out,_=p.communicate(inp)
i=0;texts={}
for b,path in rows:
    nl=out.index(b'\n',i); hdr=out[i:nl].split(); size=int(hdr[2])
    texts[path]=out[nl+1:nl+1+size].decode('utf8','replace'); i=nl+1+size+1
red={}
for path,t in texts.items():
    stem=path[len('reductions/'):-len('.lean')]
    hs=sorted(set(int(x) for x in re.findall(r'^\s*(?:noncomputable\s+)?def\s+H(\d+)\b',t,re.M)))
    red[stem]=hs
proofs=set(l.strip()[len('proofs/'):-len('.lean')] for l in open('proofs.txt') if l.strip().endswith('.lean'))
json.dump({'red':red},open('red.json','w'))
# children reductions of a node
kids=collections.defaultdict(list)
for stem in red:
    m=re.match(r'^(.*)\.R(\d+)$',stem)
    kids[m.group(1)].append(stem)
import functools,sys
sys.setrecursionlimit(100000)
@functools.lru_cache(None)
def solved(n):
    if n in proofs: return True
    for r in kids.get(n,[]):
        if red[r] and all(solved(f'{r}.H{k}') for k in red[r]): return True
    return False
steps=[]
for r,hs in red.items():
    parent=re.match(r'^(.*)\.R\d+$',r).group(1)
    for k in hs:
        s=f'{r}.H{k}'
        if solved(s): continue
        steps.append((s,r,parent))
# root of a node: strip .Rn.Hk pairs
def root(n):
    while True:
        m=re.match(r'^(.*)\.R\d+\.H\d+$',n)
        if not m: return n
        n=m.group(1)
def path_block(s):
    # number of other unsolved siblings along path, and whether some ancestor already solved
    n=s; blockers=[]; anc_solved=False
    while True:
        m=re.match(r'^(.*\.R\d+)\.H(\d+)$',n)
        if not m: break
        r=m.group(1); parent=re.match(r'^(.*)\.R\d+$',r).group(1)
        for k in red[r]:
            sib=f'{r}.H{k}'
            if sib!=n and not solved(sib): blockers.append(sib)
        if solved(parent): anc_solved=True
        n=parent
    return blockers,anc_solved
res=[]
for s,r,parent in steps:
    b,a=path_block(s)
    has_red=bool(kids.get(s))
    res.append(dict(id=s,red=r,root=root(s),blockers=b,anc_solved=a,has_sub_reduction=has_red,depth=s.count('.R')))
json.dump(res,open('open_steps.json','w'))
print('reductions',len(red),'proofs',len(proofs),'open steps',len(res))
print('anc_solved',sum(x['anc_solved'] for x in res))
live=[x for x in res if not x['anc_solved']]
print('live',len(live), collections.Counter(min(len(x['blockers']),5) for x in live))
print('roots with live steps',len(set(x['root'] for x in live)))
