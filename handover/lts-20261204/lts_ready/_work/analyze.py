import json,os,re,subprocess,hashlib,datetime
import importlib.util
spec=importlib.util.spec_from_file_location('pl','prooflen.py'); pl=importlib.util.module_from_spec(spec); spec.loader.exec_module(pl)
REPO='/opt/lefttosolve/open-math-agents'; R='/opt/lefttosolve/runs'
cat=json.load(open('catalog.json')); ids=[l.strip() for l in open('ids.txt') if l.strip()]
probs=json.load(open('problems_now.json')); earliest=json.load(open('earliest_now.json'))['earliest']
def git(*a):
    r=subprocess.run(['git','-C',REPO]+list(a),capture_output=True,text=True); return r.returncode,r.stdout
FORBID=[r'\bsorry\b',r'\badmit\b',r'^\s*(private\s+|noncomputable\s+)*axiom\b',r'\bnative_decide\b',r'decide\s*:=\s*true',r'\bunsafe\b',r'\bpartial\s+def\b',r'\bimplemented_by\b',r'@\[\s*extern',r'^\s*macro\b',r'^\s*syntax\b',r'^\s*elab\b',r'^\s*notation\b',r'^\s*initialize\b',r'\brun_cmd\b',r'^\s*#\w+',r'^\s*attribute\b',r'^\s*opaque\b',r'\bofReduceBool\b',r'\btrustCompiler\b','"']
SRC=[r'lean-pool',r'Vilin97',r'Credit',r'Apache',r'https?://',r'copied',r'adapted',r'github\.com']
res={}
for i in ids:
    rc,main=git('show',f'upstream/main:proofs/{i}.lean')
    mainlen=len(pl.strip(main)) if rc==0 else None
    rcS,stmt=git('show',f'upstream/main:statements/{i}.lean')
    slog=''
    plog=''
    loc=[]
    for x in cat:
        if x['id']!=i or not x['proof']: continue
        p=f"{R}/{x['dir']}/{x['proof']}"; s=open(p,encoding='utf-8',errors='replace').read()
        code=pl.strip(s,keep_whitespace=True)
        hits=[f for f in FORBID if re.search(f,code,re.M)]
        srch=[f for f in SRC if re.search(f,s,re.I)]
        thm=re.findall(r'theorem\s+(OMA\.(?:solution|disproof))',code)
        chk=f"{R}/{x['dir']}/check.out"
        ctime=datetime.datetime.fromtimestamp(os.path.getmtime(chk)).isoformat(timespec='seconds') if os.path.exists(chk) else None
        L=len(pl.strip(s))
        loc.append(dict(dir=x['dir'],file=x['proof'],result=x['result'],sha=hashlib.sha256(s.encode()).hexdigest()[:12],bytes=len(s.encode()),plen=L,
            same_as_main=(rc==0 and pl.strip(s)==pl.strip(main)),shorter=(pl.shorter(mainlen,L) if mainlen else None),
            forbidden=hits,src_hits=srch,thm=thm,check_mtime=ctime,proof_mtime=datetime.datetime.fromtimestamp(os.path.getmtime(p)).isoformat(timespec='seconds')))
    res[i]=dict(main=rc==0,mainlen=mainlen,stmt_on_main=rcS==0,stmt_last=slog.strip(),proof_log=plog.strip().splitlines(),
        earliest=earliest.get(f'proofs/{i}.lean'),solution=probs[i].get('solution'),points=probs[i].get('points'),license=probs[i].get('license'),
        steps=[s['id']+(':solved' if s.get('solved') else ':open') for s in (probs[i].get('steps') or [])],local=loc)
json.dump(res,open('analysis.json','w'),indent=1,ensure_ascii=False)
for i,v in res.items():
    best=min(v['local'],key=lambda y:y['plen']) if v['local'] else None
    print(f"{i:14} main={v['mainlen']} best={best['plen'] if best else None}({best['dir'].split('/')[0] if best else ''}) same={[y['same_as_main'] for y in v['local']]} shorter={best['shorter'] if best else None} forb={sorted(set(sum([y['forbidden'] for y in v['local']],[])))} src={sorted(set(sum([y['src_hits'] for y in v['local']],[])))} earliest={(v['earliest'] or {}).get('pr')} stmt={v['stmt_on_main']} {v['stmt_last'][:19]}")
