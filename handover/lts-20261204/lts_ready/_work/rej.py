import json,subprocess,sys,time
targets={'marcusbuffett':{124253,128212,126038},'yhay81':{136337,131815,106475},'xor2k':{119955,145681},'dogaozden':{95553}}
out={}
for h,want in targets.items():
    url=f'/api/pending?handle={h}&view=open-rejections'; pages=0
    while url and want-set(out.get(h,{}).keys()) and pages<40:
        r=subprocess.run(['curl','-sS','-m','40','https://lefttosolve.com'+url],capture_output=True,text=True)
        try: d=json.loads(r.stdout)
        except: print(h,'bad',r.stdout[:100]); break
        for s in d.get('submissions',[]):
            if s.get('pr') in want: out.setdefault(h,{})[s['pr']]={k:s.get(k) for k in ('id','state','reason','at')}
        url=d.get('next'); pages+=1; time.sleep(0.5)
    print(h,'pages',pages,'found',out.get(h),'missing',want-set(out.get(h,{}).keys()))
json.dump({h:{str(k):v for k,v in x.items()} for h,x in out.items()},open('rejections.json','w'),indent=1)
