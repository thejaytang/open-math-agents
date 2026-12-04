import re,sys,collections
sys.path.insert(0,'/opt/lefttosolve/open-math-agents/tools')
from prooflen import strip
for f in sys.argv[1:]:
    src=open(f).read(); L=len(strip(src)); need=L-min(int(L*0.95),L-20)
    s=strip(src)  # stripped: no whitespace
    priv=src.count('private ')*len('private')
    decls=re.findall(r'^\s*(?:private\s+|protected\s+|noncomputable\s+)*(?:theorem|lemma|def|abbrev)\s+([^\s:({\[]+)',src,re.M)
    sav=0; det=[]
    for d in decls:
        if d.startswith('OMA.'): continue
        base=d.split('.')[-1]
        n=len(re.findall(r'(?<![\w.])'+re.escape(d)+r'(?![\w])',src))
        sav+=(len(d)-2)*n; det.append((d,n,(len(d)-2)*n))
    # hypothesis-like long identifiers
    ids=collections.Counter(re.findall(r'(?<![\w.])(h[A-Za-z0-9_\']{2,})(?![\w])',src))
    hs=sum((len(k)-2)*v for k,v in ids.items())
    print(f"{f[5:60]:55} len={L} need_cut={need} private={priv} declrename~{sav} hyprename~{hs} ndecl={len(decls)}")
    for d in sorted(det,key=lambda x:-x[2])[:6]: print('    ',d)
