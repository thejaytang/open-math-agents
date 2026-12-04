import subprocess, re, sys, json, os
sys.path.insert(0,'/workspace/handover/lts_reexport/_work')
from plen_fast import strip, length
import chainscan_lib as C
repo=C.repo
proofs=C.ls('proofs')
DSTART=re.compile(r'^(@\[[^\]]*\]\s*)?((?:(?:private|protected|noncomputable|nonrec)\s+)*)(theorem|lemma|def|abbrev|instance)\b\s*([^\s:({\[⦃]*)')
PREFIX=re.compile(r'^(set_option\s+\S+\s+\S+\s+in\s*$|@\[[^\]]*\]\s*$)')
TERM=re.compile(r'^(end|namespace|section|open|variable|universe|noncomputable\s+section|set_option|import|@\[)\b|^@\[')
IDENT=re.compile(r"[A-Za-z_\u0370-\u03ff\u1d00-\u1dbf][A-Za-z0-9_'!?\u0370-\u03ff\u2080-\u209f\u1d00-\u1dbf.]*")
def parse(code):
    """line-based decl blocks with namespace tracking. returns list of dict(start,end,ns,name,attrs,mods,kind,body)"""
    lines=code.split('\n'); res=[]; stack=[]; i=0; n=len(lines)
    pend=None
    while i<n:
        l=lines[i]
        m=re.match(r'^namespace\s+(\S+)',l)
        if m: stack.append(('ns',m.group(1))); pend=None; i+=1; continue
        m=re.match(r'^(noncomputable\s+)?section\b\s*(\S*)',l)
        if m: stack.append(('sec',m.group(2))); pend=None; i+=1; continue
        if re.match(r'^end\b',l):
            if stack: stack.pop()
            pend=None; i+=1; continue
        if PREFIX.match(l):
            if pend is None: pend=i
            i+=1; continue
        m=DSTART.match(l)
        if m:
            st=pend if pend is not None else i
            j=i+1
            while j<n and (lines[j]=='' or lines[j][0] in ' \t' or lines[j].startswith(('|','termination_by','decreasing_by','where'))):
                j+=1
            # trim trailing blank lines
            e=j
            ns='.'.join(x for t,x in stack if t=='ns')
            block='\n'.join(lines[st:e])
            attrs=' '.join(re.findall(r'@\[[^\]]*\]',block.split(m.group(3),1)[0]))
            core='\n'.join(lines[i:e])
            core=core[m.start(3):] if False else core[len(m.group(1) or '')+len(m.group(2) or ''):]
            name=m.group(4)
            res.append(dict(start=st,end=e,ns=ns,name=name,attrs=attrs,mods=m.group(2).strip(),kind=m.group(3),body=strip(core),full=(name[7:] if name.startswith('_root_.') else ((ns+'.'+name) if ns else name))))
            pend=None; i=e; continue
        pend=None; i+=1
    return lines,res
chcache={}
def chaindecls(rp):
    out=[]
    for info in C.chain(rp):
        f=info['file']
        if f not in chcache:
            code=C.nocomm(C.blob(C.red[f]))
            _,ds=parse(code)
            # line numbers in original file: map via name search later
            chcache[f]=[d for d in ds if 'private' not in d['mods'] and not re.fullmatch(r'H[1-9]',d['name'])]
        for d in chcache[f]: out.append((f,d))
    return out
IDX=set(l.strip() for l in open('/workspace/handover/lts_shorten2/work/index.txt'))
STEP=re.compile(r'(.+)\.R(\d+)\.H(\d)$')
def transform(pid,write=None):
    m=STEP.match(pid); rid=f'{m.group(1)}.R{m.group(2)}'; rp=f'reductions/{rid}.lean'
    orig=C.blob(proofs[f'proofs/{pid}.lean'])
    code=C.nocomm(orig)
    lines,ds=parse(code)
    ch=chaindecls(rp)
    bybody={}
    for f,d in ch: bybody.setdefault(d['body'],[]).append((f,d))
    localnames={d['name'].split('.')[-1] for d in ds}
    cand={}
    for idx,d in enumerate(ds):
        if d['body'] in bybody and d['name'] and not d['name'].startswith('OMA.solution'):
            f,cd=bybody[d['body']][0]
            if d['attrs'] and d['attrs']!=cd['attrs']: continue
            if 'protected' in cd['mods']: continue
            cand[idx]=(f,cd)
    # fixpoint on local dependencies
    changed=True
    while changed:
        changed=False
        dn={ds[i]['name'].split('.')[-1] for i in cand}
        for i in list(cand):
            toks={t.split('.')[-1] for t in IDENT.findall(ds[i]['body'])}|set(IDENT.findall(ds[i]['body']))
            bad=[t for t in toks if t in localnames and t not in dn]
            if bad: del cand[i]; changed=True
    if not cand: return None
    dele=set()
    for i in cand: dele.update(range(ds[i]['start'],ds[i]['end']))
    newlines=[l for k,l in enumerate(lines) if k not in dele]
    txt='\n'.join(newlines)
    # rewrite qualified refs
    for i in cand:
        d=ds[i]; short=d['name'].split('.')[-1]
        if d['ns']:
            parts=d['ns'].split('.')
            for k in range(len(parts)):
                q='.'.join(parts[k:])+'.'+d['name']
                txt=re.sub(r'(?<![\w.])'+re.escape(q)+r'(?![\w\'])',d['name'],txt)
    # remove empty namespace blocks
    for _ in range(3):
        txt=re.sub(r'(?m)^namespace\s+(\S+)\s*\n(?:[ \t]*(?:open\b[^\n]*)?\n)*end\s+\1[ \t]*\n?','',txt)
    chns=sorted({cd['ns'] for f,cd in cand.values()})
    # insert open after imports
    tl=txt.split('\n'); k=0
    while k<len(tl) and (tl[k].startswith('import') or tl[k].strip()==''): k+=1
    tl.insert(k,'open '+' '.join(chns))
    txt='\n'.join(tl)
    txt=re.sub(r'\n{3,}','\n\n',txt)
    hdr=[l for l in orig.split('\n')[:15] if l.startswith('--') and 'Credit' in l]
    tl=txt.split('\n'); k=tl.index('open '+' '.join(chns))
    tl[k:k]=hdr+['-- Shorter proof: helper copies removed; the identical public lemmas of the reduction chain are used instead.']
    txt='\n'.join(tl).strip()+'\n'
    L0=length(orig); L1=length(txt)
    # risks
    risks=[]
    remaining={d['name'].split('.')[-1]:d for k2,d in enumerate(ds) if k2 not in cand}
    chshort={}
    for f,cd in ch: chshort.setdefault(cd['name'].split('.')[-1],set()).add(cd['ns'])
    for nm,d in remaining.items():
        if nm in chshort and any(ns in chns for ns in chshort[nm]) and not d['ns']:
            risks.append(f'top-level local {nm} clashes with opened chain name')
    opens=[o for line in re.findall(r'(?m)^open\s+(?:scoped\s+)?(.*)$',code) for o in line.split() if not o.startswith('(')]
    for i in cand:
        short=ds[i]['name'].split('.')[-1]
        for o in ['']+opens:
            q=(o+'.'+short) if o else short
            if q in IDX: risks.append(f'ambiguity: {q} exists in Mathlib/core')
    cf=set()
    for f,cd in cand.values(): cf.add(f)
    for f in cf:
        co=set(re.findall(r'(?m)^open\s+(.*)$',C.nocomm(C.blob(C.red[f]))))
        if co: risks.append(f'chain file {f.split("/")[-1]} has opens {sorted(co)[:3]} (statement elaborated there)')
    info=dict(pid=pid,L0=L0,L1=L1,ratio=round(1-L1/L0,4),ok=(L1<=L0*0.95 and L0-L1>=20),deleted=[(ds[i]['name'],ds[i]['ns'],cand[i][0],cand[i][1]['full']) for i in sorted(cand)],opens=chns,risks=risks,
              opens_in_proof=re.findall(r'(?m)^open\s+(.*)$',code))
    if write:
        open(write,'w').write(txt)
    return info
if __name__=='__main__':
    print(json.dumps(transform(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None),ensure_ascii=False,indent=1)[:3000])
