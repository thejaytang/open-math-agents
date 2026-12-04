"""Mechanical golf: drop `private`, rename file-local top-level decls to short names.
Skips decl names containing '.', names used after a '.', and files with namespace-qualified refs."""
import re,sys
sys.path.insert(0,'/opt/lefttosolve/open-math-agents/tools')
from prooflen import strip, shorter
src_path,out_path=sys.argv[1],sys.argv[2]
src=open(src_path).read()
s=re.sub(r'\bprivate\s+','',src)
decls=re.findall(r'^\s*(?:protected\s+|noncomputable\s+)*(?:theorem|lemma|def|abbrev)\s+([^\s:({\[]+)',s,re.M)
ns=re.findall(r'^\s*namespace\s+(\S+)',s,re.M)
existing=set(re.findall(r'[\w\']+',s))
import itertools
def gen():
    for k in itertools.count():
        for c in 'abcdefghijklmnopqrstuvwxyz':
            n=f'g{c}{k}' if k else f'g{c}'
            if n not in existing: yield n
g=gen(); done=[]
for d in sorted(set(decls),key=len,reverse=True):
    if d.startswith('OMA') or '.' in d or len(d)<=3: continue
    if re.search(r'\.'+re.escape(d)+r'(?![\w\'])',s): continue
    if any(re.search(re.escape(n)+r'\.'+re.escape(d)+r'(?![\w\'])',s) for n in ns): continue
    new=next(g)
    s2=re.sub(r'(?<![\w.\'])'+re.escape(d)+r'(?![\w\'])',new,s)
    done.append((d,new)); s=s2
open(out_path,'w').write(s)
o,n=len(strip(src)),len(strip(s))
print(('shorter' if shorter(o,n) else 'not_shorter'),n,o,'renamed',len(done),'namespaces',ns)
