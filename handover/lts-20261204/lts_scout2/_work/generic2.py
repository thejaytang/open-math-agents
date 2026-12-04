import json,re,collections,os,subprocess
REPO='/opt/lefttosolve/open-math-agents'; FC='/opt/lefttosolve/cache/fc-slot2'
names=set()
for l in open('mathlib_names.txt'):
    for c in l.strip().split('.'): names.add(c)
texts=json.load(open('red_texts.json'))
steps=json.load(open('open_steps.json'))
live=[x for x in steps if not x['anc_solved']]
cat={p['id']:p for p in json.load(open('catalog.json'))['problems']}
stmt_cache={}
DEF=re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable |scoped )*(?:def|abbrev|structure|inductive|class|notation|opaque|irreducible_def)\s+([^\s(:\[{]+)',re.M)
def stmt_text(root):
    if root in stmt_cache: return stmt_cache[root]
    t=''
    if root in cat:
        f=os.path.join(FC,cat[root]['file'])
        if os.path.exists(f): t=open(f).read()
    else:
        r=subprocess.run(['git','-C',REPO,'show',f'upstream/main:statements/{root}.lean'],capture_output=True,text=True)
        t=r.stdout
    stmt_cache[root]=t; return t
def local_names(x):
    s=set()
    n=x['red']
    chain=[]
    while True:
        chain.append(n)
        m=re.match(r'^(.*\.R\d+)\.H\d+\.R\d+$',n)
        if not m: break
        n=m.group(1)
    for r in chain:
        for d in DEF.findall(texts.get(r,'')): s.add(d.split('.')[-1])
    rt=stmt_text(x['root'])
    if not rt:
        # FC root missing from catalog: try module from top reduction import
        imp=re.findall(r'^import\s+(\S+)',texts.get(chain[-1],''),re.M)
        for i in imp:
            if i.startswith('FormalConjectures'):
                p=os.path.join(FC,i.replace('.','/').replace('«','').replace('»','')+'.lean')
                if os.path.exists(p): rt+=open(p).read()
    for d in DEF.findall(rt): s.add(d.split('.')[-1])
    s-= {'H1','H2','H3','H4','H5'}
    return s
ident=re.compile(r"(\.?)([A-Za-z_\u0370-\u03ff\u1d00-\u1dbf\U0001d400-\U0001d7ff][A-Za-z0-9_'\u0370-\u03ff\u2080-\u209f\u1d00-\u1dbf!?.]*)")
KW=set('fun let in if then else Prop Type Sort by have show from with match at'.split())
def analyze(h,loc):
    body=h.split(':=',1)[1] if ':=' in h else h
    bound=set()
    for m in re.finditer(r'(∀|∃!?|fun|λ|let|∑|∏|⋃|⋂|\{|\()\s*([^,|⇒=∈]*?)(,|=>|↦|\||:=|∈|:)',body):
        for _,t in ident.findall(m.group(2)): bound.add(t)
    bad=[]
    for dot,t in ident.findall(body):
        t=t.rstrip('.'); parts=[p for p in t.split('.') if p]
        if not parts: continue
        if t in KW or t in bound: continue
        if any(p in loc for p in parts): bad.append(t); continue
        if parts[0] in bound and all(p in names for p in parts[1:]): continue
        if dot and all(p in names for p in parts): continue
        if len(parts)==1 and len(parts[0])<=2: bad.append(t); continue
        if all(p in names for p in parts): continue
        bad.append(t)
    return bad
out=[]
for i,x in enumerate(live):
    loc=local_names(x)
    x['bad']=analyze(x['h'],loc)
    if not x['bad']: out.append(x)
print(len(live),len(out))
json.dump(out,open('generic_steps.json','w'))
c=collections.defaultdict(list)
for x in out: c[re.sub(r'\s+',' ',x['h'].split(':=',1)[-1]).strip()].append(x['id'])
items=sorted(c.items(),key=lambda kv:len(kv[0]))
with open('generic_h2.txt','w') as f:
    for h,xs in items: f.write(f"{len(xs)}\t{len(h)}\t{xs[0]}\t{h[:500]}\n")
print(len(items))
