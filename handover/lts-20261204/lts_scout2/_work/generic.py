import json,re,collections
names=set()
for l in open('mathlib_names.txt'):
    l=l.strip()
    for c in l.split('.'): names.add(c)
    names.add(l)
KW=set('fun let in if then else Prop Type Sort by have show from with match at Set Finset List Real Nat Int Rat Complex ZMod Fin Bool true false ℕ ℤ ℚ ℝ ℂ Icc Ico Ioo Ioc Ici Iic Ioi Iio range filter card sum prod max min'.split())
steps=json.load(open('open_steps.json'))
live=[x for x in steps if not x['anc_solved']]
ident=re.compile(r"[A-Za-z_\u0370-\u03ff\u1d00-\u1dbf][A-Za-z0-9_'\u0370-\u03ff\u2080-\u209f\u1d00-\u1dbf!?.]*")
def analyze(h):
    body=h.split(':=',1)[1] if ':=' in h else h
    body=re.sub(r'\(\s*\d+\s*:\s*[ℕℤℚℝℂ]\s*\)',' ',body)
    bound=set()
    # binder segments
    for m in re.finditer(r'(∀|∃!?|fun|λ|let|∑|∏|⋃|⋂|\{)\s*([^,|⇒=]*?)(,|=>|↦|\||:=|∈)',body):
        for t in ident.findall(m.group(2)):
            bound.add(t)
    # also bracket binders like (x : T) and [Fact x]
    toks=ident.findall(body)
    bad=[]
    for t in toks:
        t=t.rstrip('.')
        if t in bound or t in KW: continue
        parts=[p for p in t.split('.') if p]
        if all(p in names or p in KW for p in parts): continue
        # dotted field access like n.factorization: first part bound
        if parts and parts[0] in bound and all(p in names for p in parts[1:]): continue
        bad.append(t)
    return bad
out=[]
for x in live:
    bad=analyze(x['h'])
    x['nonmathlib']=bad
    if not bad: out.append(x)
print(len(live),len(out))
json.dump(live,open('open_steps_g.json','w'))
c=collections.defaultdict(list)
for x in out: c[re.sub(r'\s+',' ',x['h'].split(':=',1)[-1]).strip()].append(x)
items=sorted(c.items(),key=lambda kv:len(kv[0]))
with open('generic_h.txt','w') as f:
    for h,xs in items: f.write(f"{len(xs)}\t{len(h)}\t{xs[0]['id']}\t{h[:400]}\n")
print(len(items))
