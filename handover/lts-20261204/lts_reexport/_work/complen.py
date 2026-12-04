import json,subprocess,sys,base64
sys.path.insert(0,'/workspace/handover/lts_reexport/_work')
from plen_fast import length
def comp(n,pid):
    s=subprocess.run(["gh","api",f"repos/lefttosolve2/open-math-agents/pulls/{n}"],capture_output=True,text=True).stdout
    if not s.strip(): return dict(n=n,err="pr fetch failed")
    pr=json.loads(s)
    repo=pr['head']['repo']['full_name'] if pr['head']['repo'] else None; sha=pr['head']['sha']
    r=subprocess.run(['gh','api',f'repos/{repo}/contents/proofs/{pid}.lean?ref={sha}','--jq','.content'],capture_output=True,text=True)
    if r.returncode!=0: return dict(n=n,err=r.stderr[:100])
    src=base64.b64decode(r.stdout).decode('utf-8','replace')
    return dict(n=n,user=pr['user']['login'],title=pr['title'][:80],created=pr['created_at'],len=length(src),mergeable_state=pr.get('mergeable_state'),labels=[l['name'] for l in pr['labels']],body=(pr.get('body') or '')[:300])
if __name__=='__main__':
    print(json.dumps(comp(int(sys.argv[1]),sys.argv[2]),ensure_ascii=False,indent=1))
