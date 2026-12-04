import json,re,sys
sys.path.insert(0,'/workspace/handover/lts_reexport/_work')
import chainscan_lib as C
def concl_sig(sig):
    d=0; pos=-1
    for i,ch in enumerate(sig):
        if ch in '([{⦃⟨': d+=1
        elif ch in ')]}⦄⟩': d-=1
        elif ch==':' and d==0 and sig[i+1:i+2] not in ('=',): pos=i
        if ch==':' and d==0: pass
    # first top-level colon (binders end)
    d=0
    for i,ch in enumerate(sig):
        if ch in '([{⦃⟨': d+=1
        elif ch in ')]}⦄⟩': d-=1
        elif ch==':' and d==0 and sig[i+1:i+2]!='=': return sig[i+1:]
    return None
def concl_H(h):
    # strip leading ∀ binders and implications? only ∀ ... ,
    s=h.strip()
    while s.startswith('∀'):
        d=0
        for i,ch in enumerate(s):
            if ch in '([{⦃': d+=1
            elif ch in ')]}⦄': d-=1
            elif ch==',' and d==0: s=s[i+1:].strip(); break
        else: break
    # strip leading hypotheses A → B → C : take last top-level →
    d=0; last=-1
    for i,ch in enumerate(s):
        if ch in '([{⦃⟨': d+=1
        elif ch in ')]}⦄⟩': d-=1
        elif ch=='→' and d==0: last=i
    return s[last+1:].strip() if last>=0 else s
def norm(s):
    s=re.sub(r"(?<![\w.'])[A-Za-z][A-Za-z0-9]?'?(?![\w.'])",'x',s or '')
    return re.sub(r'\s','',s)
lens={l.split('\t')[2]:int(l.split('\t')[0]) for l in open('step_lens.tsv')}
STEP=re.compile(r'proofs/(.+)\.R(\d+)\.H(\d)\.lean$')
out=open('hmatch2.jsonl','w')
for path,L in lens.items():
    if L<300: continue
    m=STEP.match(path); rid=f'{m.group(1)}.R{m.group(2)}'; k=int(m.group(3)); rp=f'reductions/{rid}.lean'
    if rp not in C.red: continue
    ch=C.chain(rp); H=ch[0]['hs'].get(k,'')
    if not H: continue
    hc=norm(concl_H(H)); hf=norm(H)
    if len(hc)<12: continue
    hits=[]
    for c in ch:
        for d in c['decls']:
            cs=concl_sig(d['sig'])
            if cs is None: continue
            cn=norm(cs)
            if cn==hc or cn==hf or norm(d['sig'])==':'+hf:
                hits.append((c['file'],d['name'],d['sig'][:300]))
    if hits: out.write(json.dumps(dict(path=path,L=L,H=H[:400],hits=hits[:5]),ensure_ascii=False)+'\n')
out.close()
