import re
_OUT = re.compile(r'/-|--|"')
_IN = re.compile(r'/-|-/')
_WS = re.compile(r'\s+')
def strip(src):
    out=[]; i=0; n=len(src); depth=0
    while i<n:
        if depth:
            m=_IN.search(src,i)
            if not m: break
            if m.group()=='/-': depth+=1
            else: depth-=1
            i=m.end(); continue
        m=_OUT.search(src,i)
        if not m: out.append(src[i:]); break
        out.append(src[i:m.start()]); t=m.group(); i=m.start()
        if t=='/-': depth+=1; i+=2
        elif t=='--':
            j=src.find('\n',i); i=n if j<0 else j
        else:
            j=i+1
            while j<n and src[j]!='"': j+= 2 if src[j]=='\\' else 1
            out.append(src[i:j+1]); i=j+1
    return _WS.sub('',''.join(out))
def length(s): return len(strip(s))
