import sys,re,subprocess
sys.path.insert(0,'/workspace/handover/lts_reexport/_work')
import chainscan_lib as C
def locate(rp,name):
    """return (file, line, namespace) of decl `name` in chain of rp"""
    for info in C.chain(rp):
        f=info['file']; src=C.blob(C.red[f]).split('\n')
        stack=[]
        for i,l in enumerate(src,1):
            m=re.match(r'^namespace\s+(\S+)',l)
            if m: stack.append(m.group(1))
            elif re.match(r'^end\s+\S+',l) and stack: stack.pop()
            if re.match(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*(?:theorem|lemma|def|abbrev)\s+'+re.escape(name)+r'(?![\w\'])',l):
                return f,i,'.'.join(stack)
    return None
if __name__=='__main__':
    print(locate(sys.argv[1],sys.argv[2]))
