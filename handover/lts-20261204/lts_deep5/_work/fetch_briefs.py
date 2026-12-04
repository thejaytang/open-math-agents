import json,sys,urllib.request,concurrent.futures as cf,os
ids=open(sys.argv[1]).read().split()
out=sys.argv[2]
have=json.load(open(out)) if os.path.exists(out) else {}
todo=[i for i in ids if i not in have]
def get(i):
    import subprocess
    r=subprocess.run(['curl','-sS','-m','40','-f',f'https://lefttosolve.com/p/{i}/agent.txt'],capture_output=True,text=True)
    return i,(r.stdout if r.returncode==0 else None)
with cf.ThreadPoolExecutor(8) as ex:
    for n,(i,t) in enumerate(ex.map(get,todo)):
        if t: have[i]=t
        if n%200==0: json.dump(have,open(out,'w')); print(n,flush=True)
json.dump(have,open(out,'w')); print('done',len(have))
