import subprocess,re,json
REPO='/opt/lefttosolve/open-math-agents'
rows=[l.rstrip('\n').split('\t') for l in open('red_blobs.tsv')]
p=subprocess.Popen(['git','-C',REPO,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
out,_=p.communicate(''.join(b+'\n' for b,_ in rows).encode())
i=0;texts={}
for b,path in rows:
    nl=out.index(b'\n',i); size=int(out[i:nl].split()[2])
    texts[path[11:-5]]=out[nl+1:nl+1+size].decode('utf8','replace'); i=nl+1+size+1
steps=json.load(open('open_steps.json'))
H={}
for s in steps:
    t=texts[s['red']]; k=s['id'].rsplit('.H',1)[1]
    m=re.search(r'^\s*(?:noncomputable\s+)?def\s+H'+k+r'\b(.*?)(?=^\s*(?:/--|--|noncomputable|def |lemma |theorem |private |@\[|end |open |section|namespace|abbrev )|\Z)',t,re.M|re.S)
    H[s['id']]=' '.join(m.group(1).split()) if m else '?'
    s['h']=H[s['id']]; s['redlen']=len(t)
    s['imports']=re.findall(r'^import\s+(\S+)',t,re.M)
json.dump(steps,open('open_steps.json','w'))
json.dump(texts,open('red_texts.json','w'))
print(sum(1 for v in H.values() if v=='?'))
