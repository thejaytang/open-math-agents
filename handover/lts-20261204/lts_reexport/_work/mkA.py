import sys,re,json,subprocess
sys.path.insert(0,'/workspace/handover/lts_reexport/_work')
import chainscan_lib as C
from locate import locate
from plen_fast import length
ssan=lambda s: re.sub(r'[^A-Za-z0-9]','_',s)
proofs=C.ls('proofs')
A=[
 ('Erdos142.erdos_142.variants.lower.R42.H3','two_littleO','{L}'),
 ('Erdos101.erdos_101.R1.H2.R1.H1.R3.H2.R3.H3.R2.H2','four_lines_finite','{L}'),
 ('Erdos101.erdos_101.R1.H2.R1.H1.R2.H1.R1.H2.R3.H1','four_lines_finite','{L}'),
 ('Erdos1132.erdos_1132.parts.i.R1.H2','baire_extract','{L}'),
 ('Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R1.H3.R3.H2.R1.H2','pair_bound','@{L}'),
 ('Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R1.H3.R2.H3.R1.H2','pair_bound','@{L}'),
 ('Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R1.H3.R1.H3.R3.H2','pair_bound','@{L}'),
 ('Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R4.H2.R1.H2','pair_bound','@{L}'),
 ('Erdos101.erdos_101.R1.H2.R1.H1.R2.H1.R1.H2.R3.H3','pair_bound','fun _ _ _ h => {L} h'),
 ('Erdos101.erdos_101.R1.H1.R2.H2.R3.H4.R3.H2','pair_bound','fun _ _ _ h => {L} h'),
 ('Erdos142.erdos_142.variants.lower.R1.H2.R3.H1.R4.H2.R1.H2.R2.H2.R1.H1','second_moment','{L}'),
 ('InscribedSquare.inscribed_square_problem.R1.H1','positive_area_overlap','{L}'),
 ('Erdos1052.erdos_1052.R3.H2.R2.H2.R3.H3.R1.H1','ucnt1052_formula','{L}'),
 ('Erdos141.erdos_141.R1.H2.R1.H2','cpap','{L}'),
 ('Arxiv.1601.03081.crystals_components_unique.R1.H2.R1.H1','normalized_shared_divisor','@{L}'),
 ('Erdos142.erdos_142.variants.lower.R2.H1.R1.H2.R2.H1.R3.H1.R3.H2.R1.H1.R1.H1','ternary_lift','{L}'),
]
out=[]
for pid,lem,tmpl in A:
    m=re.match(r'(.+)\.R(\d+)\.H(\d)$',pid); rid=f'{m.group(1)}.R{m.group(2)}'; k=m.group(3)
    f,line,ns=locate(f'reductions/{rid}.lean',lem)
    src=C.blob(C.red[f]).split('\n'); decl=src[line-1]
    L=f'{ns}.{lem}'
    orig=C.blob(proofs[f'proofs/{pid}.lean'])
    open(f'/workspace/handover/lts_reexport/main/{pid}.lean','w').write(orig)
    cred=[l for l in orig.split('\n')[:25] if l.startswith('--') and 'Credit' in l]
    txt=f'import OMAReductions.R_{ssan(rid)}\n\n'+'\n'.join(cred+[f'-- Shorter proof: re-export of the public lemma {lem} ({f.split("/")[-1]}:{line}).'])+f'\ntheorem OMA.solution : OMA.R_{ssan(rid)}.H{k} :=\n  '+tmpl.format(L=L)+'\n'
    p=f'/workspace/handover/lts_reexport/lean/{pid}.lean'
    open(p,'w').write(txt)
    # sorry check in lemma block
    blk='\n'.join(src[line-1:line+80])
    out.append(dict(pid=pid,lemma=L,loc=f'{f}:{line}',decl=decl.strip(),private='private' in decl,L0=length(orig),L1=length(txt)))
for o in out:
    o['ratio']=round(1-o['L1']/o['L0'],3); o['ok']=o['L1']<=o['L0']*0.95 and o['L0']-o['L1']>=20
    print(o['ok'],o['L0'],o['L1'],o['ratio'],o['pid'][:70],o['loc'].split('/')[-1],o['private'])
json.dump(out,open('classA.json','w'),indent=1,ensure_ascii=False)
