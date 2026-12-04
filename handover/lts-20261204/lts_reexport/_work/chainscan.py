import subprocess, re, sys, json, collections
sys.path.insert(0,'.')
from plen_fast import strip
repo='/opt/lefttosolve/open-math-agents'
def ls(d):
    out=subprocess.run(['git','-C',repo,'ls-tree','-r','upstream/main',d],capture_output=True,text=True).stdout.splitlines()
    r={}
    for l in out:
        meta,path=l.split('\t',1); r[path]=meta.split()[2]
    return r
red=ls('reductions')
ssan=lambda s: re.sub(r'[^A-Za-z0-9]','_',s)
mod2red={ 'OMAReductions.R_'+ssan(p[len('reductions/'):-5]): p for p in red}
cat=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
cache={}
def blob(sha):
    cat.stdin.write((sha+'\n').encode()); cat.stdin.flush()
    hdr=cat.stdout.readline(); sz=int(hdr.split()[2]); d=cat.stdout.read(sz); cat.stdout.read(1)
    return d.decode('utf-8','replace')
def nocomm(src):
    # remove comments keep whitespace-ish: reuse strip logic but keep newlines: simple approach
    out=[];i=0;n=len(src);depth=0
    while i<n:
        if src.startswith('/-',i): depth+=1;i+=2;continue
        if depth:
            j1=src.find('-/',i); j2=src.find('/-',i)
            if j1<0: break
            if 0<=j2<j1: depth+=1;i=j2+2
            else: depth-=1;i=j1+2
            continue
        j=src.find('--',i); k=src.find('/-',i)
        cands=[x for x in (j,k) if x>=0]
        if not cands: out.append(src[i:]);break
        m=min(cands); out.append(src[i:m]); i=m
        if m==j and (k<0 or j<k):
            e=src.find('\n',i); i=n if e<0 else e
    return ''.join(out)
DECL=re.compile(r'^[ \t]*((?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|nonrec|unsafe)\s+)*)(theorem|lemma|def|abbrev|instance)\s+([^\s:({\[⦃]+)?',re.M)
def decls(code):
    ms=list(DECL.finditer(code)); res=[]
    for i,m in enumerate(ms):
        end=ms[i+1].start() if i+1<len(ms) else len(code)
        block=code[m.start():end]
        # cut trailing end/namespace lines
        block=re.split(r'^(?:end\b|namespace\b|section\b|open\b)',block,flags=re.M)[0]
        sig=block[m.end()-m.start():]
        # signature up to top-level := or | or where
        j=sig.find(':=')
        core=code[m.start()+len(m.group(1)):end]
        core=re.split(r'^(?:end\b|namespace\b|section\b|open\b)',core,flags=re.M)[0]
        res.append(dict(mods=m.group(1).strip(),kind=m.group(2),name=(m.group(3) or ''),sig=re.sub(r'\s+',' ',sig[:j] if j>=0 else sig).strip(),len=len(strip(block)),body=strip(core)))
    return res
def redinfo(path):
    if path in cache: return cache[path]
    code=nocomm(blob(red[path]))
    imp=re.findall(r'^import\s+(\S+)',code,re.M)
    ns=re.findall(r'^namespace\s+(\S+)',code,re.M)
    hs={}
    for m in re.finditer(r"^def\s+H([1-9])\s*:\s*Prop\s*:=\s*(.*?)(?=^\s*(?:def|theorem|lemma|end|namespace|open|section|variable|@\[)\b|\Z)",code,re.S|re.M):
        hs[int(m.group(1))]=re.sub(r'\s+',' ',m.group(2)).strip()
    ds=[d for d in decls(code) if 'private' not in d['mods'] and not re.fullmatch(r'H[1-9]',d['name'])]
    cache[path]=dict(imp=imp,ns=ns,hs=hs,decls=ds,file=path)
    return cache[path]
def chain(path):
    out=[];seen=set()
    while path and path not in seen:
        seen.add(path); info=redinfo(path); out.append(info)
        nxt=None
        for im in info['imp']:
            if im in mod2red: nxt=mod2red[im]
        path=nxt
    return out
STEP=re.compile(r'proofs/(.+)\.R(\d+)\.H(\d)\.lean$')
rows=[l.rstrip('\n').split('\t') for l in open('step_lens.tsv')]
N=int(sys.argv[1]) if len(sys.argv)>1 else len(rows)
out=open('chainscan.jsonl','w')
for L,size,path,sha in rows[:N]:
    m=STEP.match(path); rid=f'{m.group(1)}.R{m.group(2)}'; k=int(m.group(3))
    rp=f'reductions/{rid}.lean'
    if rp not in red: continue
    ch=chain(rp)
    H=ch[0]['hs'].get(k,'')
    pcode=nocomm(blob(sha))
    pd=decls(pcode) if pcode else []
    chainnames={}
    for c in ch:
        for d in c['decls']:
            chainnames.setdefault(d['name'].split('.')[-1],[]).append((c['file'],d['sig']))
    chainbodies={d['body'] for c in ch for d in c['decls']}
    chainsigs={re.sub(r'\s','',d['sig']):(c['file'],d['name']) for c in ch for d in c['decls']}
    dups=[]
    for d in pd:
        nm=d['name'].split('.')[-1]
        s=re.sub(r'\s','',d['sig'])
        exact=d['body'] in chainbodies
        if exact or s in chainsigs:
            dups.append(dict(name=d['name'],len=d['len'],exact=exact,bysig=s in chainsigs,match=chainsigs.get(s),kind=d['kind']))
    # H-body vs chain decl conclusions
    Hn=re.sub(r'\s','',H)
    hmatch=[]
    for c in ch:
        for d in c['decls']:
            s=re.sub(r'\s','',d['sig'])
            if not s: continue
            concl=s.split(':')[-1] if False else s
            # crude: H conclusion after last top-level comma
            if Hn and (Hn==s.lstrip(':') or Hn.endswith(s[s.rfind(':')+1:]) and len(s[s.rfind(':')+1:])>15):
                hmatch.append((c['file'],d['name'],d['sig'][:200]))
    out.write(json.dumps(dict(L=int(L),path=path,H=H[:600],chain=[c['file'] for c in ch],nchaindecls=sum(len(c['decls']) for c in ch),proofdecls=[(d['name'],d['len']) for d in pd],dups=dups,hmatch=hmatch[:10]),ensure_ascii=False)+'\n')
out.close()
