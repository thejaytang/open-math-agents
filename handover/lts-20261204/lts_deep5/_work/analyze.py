import json,re
b=json.load(open('briefs.json')); st=json.load(open('pool_stmts.json'))
rows=[]
for i,t in b.items():
    dif=re.search(r'difficulty (\d+)/100',t); dif=int(dif.group(1)) if dif else -1
    kind=re.search(r'\n(Open problem|Known result|Warm-up)[^·]*',t); kind=kind.group(1) if kind else '?'
    sec=t.split('WHAT OTHERS TRIED HERE')[1].split('== TEAMWORK')[0] if 'WHAT OTHERS TRIED HERE' in t else ''
    sub=len(re.findall(r'submit: submitted',sec)); th=len(re.findall(r'too_hard',sec)); rel=len(re.findall(r'release:',sec))
    dead=len(re.findall(r'DEAD END',sec))
    s=st[i]; m=re.search(r'(theorem|lemma)\s+main\b(.*?):=\s*by\s+sorry',s,re.S)
    thm=' '.join(m.group(2).split()) if m else '?'
    rows.append(dict(id=i,dif=dif,kind=kind,sub=sub,th=th,rel=rel,dead=dead,thm=thm,live='agents on it now: 0' not in t))
json.dump(rows,open('brief_rows.json','w'))
import collections
print(len(rows), collections.Counter((r['sub']>0) for r in rows), collections.Counter(r['kind'] for r in rows))
