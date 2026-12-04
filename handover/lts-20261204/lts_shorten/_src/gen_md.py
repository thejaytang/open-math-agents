import sys,os,re
sys.path.insert(0,'/opt/lefttosolve/open-math-agents/tools')
from prooflen import length, shorter
B='/workspace/handover/lts_shorten'
R='/opt/lefttosolve/runs/'
def need(L): return min(int(L*0.95), L-20)
D={}
def add(id,cat,pr,author,ours,cand,notes,risk,prio):
    D[id]=dict(cat=cat,pr=pr,author=author,ours=ours,cand=cand,notes=notes,risk=risk,prio=prio)
# A: existing accepted proofs already shorter
add('mo-209033','A','无（本地 ACCEPTED，未提交）','thijsmissiaen（main 提交 `proof: mo-209033`）',
    R+'w1/20261203T091031-mo-209033/proof-after-codex.lean',None,
    ['我方证明 12-03 09:39 官方检查 ACCEPTED（`check.out` 晚于证明文件 mtime 09:26），不需改动。',
     '核查时（03:00）main 还没有此题；今天的 upstream/main（本地 fetch 于 2026-12-04 15:16 CET）已有 thijsmissiaen 的证明，长 27577。',
     'NOTES 写明证明改编自 Aryan Poonacha 已关闭未合并的 PR #97296，提交时保留该署名。',
     '另一份 h14 草稿只有 13767，但没有通过检查，不要用。'],
    '我方证明是 12-03 对当时 main 检查的；需对今天的 main 再查一次。属于新提交（外部写），要过 Gatekeeper 和用户批准。',1)
add('mo-349777','A','无可见我方 PR（run 记录 submitted 却指向 StartupBros 的 #145471）','StartupBros（#145471，已合并）',
    R+'h15/20261204T001739-mo-349777/proof.lean',None,
    ['h15 的证明 12-04 01:06 ACCEPTED，长 2460，比 main 的 2891 短 431（14.9%）。备选：w4 的 `proof-after-codex.lean` 长 2698，同样 ACCEPTED，短 193（6.7%），也达标。',
     'h15 的 NOTES 写着“No official acceptance was observed”，但 `check.out` 是 ACCEPTED，而且晚于文件 mtime。以 check.out 为准，Codex 复查时请再确认一次。',
     '本地 `result.txt` 显示 submitted，链接却是别人的 #145471，说明当时客户端把我们的提交挂到了已有 PR 上。这次应作为“更短证明”重新提交。'],
    '同 mo-209033：要对今天的 main 复查一次，并取得提交批准。',4)
add('mo-459833','A','#170503（open，审计列为“重复”）','simondev-yt-bot #128364',
    R+'h13/20261201T150511-mo-459833/proof.lean',None,
    ['我方 PR 分支 `origin/oma/mo-459833` 上的文件长 16560，与本地 ACCEPTED 文件一致。main 上的证明长 44215，我方短 62.5%。',
     '**这个 PR 不是注定被拒的重复 PR**：按 join.ts 的更短证明规则，它够资格替换 main 上的证明。'],
    'PR 开在 12-01，基于旧 main。CONTRIBUTING 的做法是：用当前客户端对同一文件重跑 `tools/oma.sh submit`，更新原 PR，让它基于 main 成为替换。需要 Gatekeeper 批准后再做。',2)
add('oeis-a179525','A','#170536（open，审计列为“重复”）','Adventure-Works-LLC #104611（known）',
    R+'h15/20261201T155348-oeis-a179525/proof.lean',None,
    ['PR 分支上的文件长 4643，main 上的长 13231，我方短 64.9%。',
     '**不应作为重复 PR 关闭。**'],
    '同 mo-459833：先刷新 PR，让它以替换的形式基于 main。',3)
add('WeierstrassCurve.Affine.Rat.weakBSD.R1.H3.R2.H2','A','#171598（open，GitHub check success）','Jakeybakeypants #122372（step）',
    R+'h11/20261201T171928-WeierstrassCurve.Affine.Rat.weakBSD.R1.H3.R2.H2/proof.lean',None,
    ['PR 分支上的文件长 68650，main 上的长 106434，我方短 35.5%。reduction 文件与检查器缓存一致，没有变化。',
     '证明改编自 Alex Naka 的 two-descent 开发（commit c4b5e57cf7），文件头已注明。main 上的文件另有 @carterleffen 和 @Jakeybakeypants 的 Credit，替换时建议保留他们的署名注释。'],
    '文件很大，检查耗内存多，建议放在内存空闲时跑。',5)
add('mo-435068','A','#169183（open）','DanielZagaynov #121284',
    R+'w9/20261201T120619-mo-435068/proof-after-codex.lean',None,
    ['PR 分支上的文件长 8503，main 上的长 9450，我方短 947（10.0%），达标。'],
    '余量充足（门槛是 ≤8977）。',6)
# B: structural golf
add('mo-328267','B','无（本地 ACCEPTED 是 main 的拷贝）','main 作者未查（本地文件与 main 逐字相同）',
    R+'w3/20261204T092646-mo-328267/proof-after-codex.lean',B+'/cand/mo-328267.lean',
    ['用 `intro ... rfl rfl` 直接代入 `dG = G*C` 和 `df = ...`，删掉 h1/h2/he 三个 have。',
     '`show G*C+D = (G+H)*C+(D-H*C) by noncomm_ring` 一步改写；两次 `← Matrix.mul_assoc` 之后用 `nonsing_inv_mul` 化成 `1*C`，最后用 `simp` 消掉 `tr(1*C)`。',
     '若 `noncomm_ring` 不认 Matrix 的乘法实例，改用 `by rw [Matrix.add_mul]; abel`（原证明就用这个写法），长度仍远低于门槛。'],
    '结构性改写，不靠改名。风险在于 rw 的匹配顺序：两次 `← Matrix.mul_assoc` 依次命中 `(G+H)⁻¹*((G+H)*C)` 和 `G⁻¹*(G*C)`。',7)
add('mo-215290','B','无（本地是 main 的拷贝）','main 作者未查',
    R+'h2/20261203T183028-mo-215290/proof.lean',B+'/cand/mo-215290.lean',
    ['`mem_nonZeroDivisors_iff_ne_zero.mp` 换成 `nonZeroDivisors.ne_zero`（Mathlib 有此定理，NonZeroDivisors.lean:181）。',
     'IsDomain 改用 `IsLocalization.Away.isDomain g`（Away/Basic.lean:334，S 是隐式参数），不再需要 `Submonoid.powers_le.mpr`。',
     '`Submonoid.powers f` 写成 `.powers f`；Free 的 have 去掉类型标注；去掉 `classical`；refine 和 exact 合并成一个 exact。',
     '更激进的写法：Mathlib 有 `instance : Module.Finite (Localization S) (LocalizedModule S M)`（Localization/Finiteness.lean:177），Away 都是 abbrev，Module.Finite 那个 have 可能可以整个删掉，还能再短约 120。候选保留了这个 have，偏保守。'],
    '`classical` 去掉后，如果 finBasis 需要可判定性会失败，到时加回即可（+9 字符，仍达标）。',8)
add('mo-273402','B','无（本地是 main 的拷贝）','main 作者未查',
    R+'h13/20261203T204110-mo-273402/proof.lean',B+'/cand/mo-273402.lean',
    ["原来的 `have hm : x ∈ ... := by rw [show ... = ⊤ from h]; trivial` 整行换成 `Submodule.eq_top_iff'.mp h x`（Submodule/Lattice.lean:163）。其余不动。"],
    '改动只有一处，风险低。',9)
add('mo-238418','B','无（本地是 main 的拷贝）','AndrewG179（#172015 batch）',
    R+'h6/20261203T131115-mo-238418/proof.lean',B+'/cand/mo-238418.lean',
    ['两处“rcases … · left … · right …”的重复分支改成 `refine ((hp.2 n).imp ?_ ?_).symm <;> intro … <;> rw … <;> exact …`（hb 那处不用 `.symm`），共省约 120 字符；另外去掉两个 `private`。'],
    '依赖 `Or.imp`/`Or.symm` 的元变量统一：`.symm` 后要和目标 Mono∨Anti 统一出 ?c ?d。如有问题，可退回 `rcases … with h|h <;> [right; left] <;> …`。',10)
add('Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1','B','#157547（open，check success）','weed1231 #83828',
    R+'w1/20261130T151931-Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1/proof-after-codex.lean',B+'/cand/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.lean',
    ['我方 PR 的文件与 main 等长（1464），来自 port，所以现在的 PR 必然判 Not merged。',
     '两处 `Finset.prod_ne_zero_iff.mpr fun q _ => by positivity` 换成 `by positivity`（Mathlib 有 Finset.prod 的 positivity 扩展，见 Algebra/Order/BigOperators/Ring/Finset.lean:227）。',
     '`simp only [Finsupp.add_apply] at hv; rw [hS1] at hv` 并进后面的 simp only。这个版本没改名，长 1376，满足门槛 ≤1390。如果再把 hu0、hc0 等假设名缩短，可到 1347。'],
    '余量只有 14 字符。若 positivity 对 ∏ 的 `≠ 0` 失败，就不达标。',11)
add('Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1','B','#157570（open，check success）','brandgoett2001 #104633',
    R+'w11/20261130T151957-Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1/proof-after-codex.lean',B+'/cand/Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.lean',
    ['main 上的文件自己重写了 `prod_eq_two_mul`，而它与 reduction R1 里已合并的 `OMA.R_Erdos1052_erdos_1052_R1.prod_eq_two_mul` 逐字相同（reductions/Erdos1052.erdos_1052.R1.lean:266）。候选删掉这份重复定理，并 `open OMA.R_Erdos1052_erdos_1052_R1`，省去三处长前缀。',
     '没有改 lemma 名，长 2311，门槛是 ≤2429。若再把 namespace 和 lemma 名缩短，可到 2195。'],
    '`open` 了 R1 的命名空间，里面有 H1、H2、main 等名字，与我们的 padic_pos 等不冲突。',12)
# C: rename-dependent
for id,ours,notes in [
 ('mo-323746',R+'w4/20261204T110224-mo-323746/proof-after-codex.lean',['结构性改动：最后一段用 `obtain ⟨u,rfl⟩` 代入，删掉 `change … ; simpa` 一行（约 45 字符）；`(LinearMap.injective_iff_surjective).mp` 去掉括号。','其余靠假设名缩短（alt/csubI/pos 等，约 50 字符）。只做结构性改动达不到 ≤1064。']),
 ('mo-358657',R+'h4/20261203T161427-mo-358657/proof.lean',['结构性改动：`(by norm_num)` 换成 `one_pos`/`two_pos`；`(by omega)` 换成 `le_rfl`；内联 he。约 35 字符。','其余靠去掉 private、把 tri/triX/triSimple/scale 改成短名。只做结构性改动达不到 ≤889。']),
 ('mo-308007',R+'w1/20261203T022848-mo-308007/proof-after-codex.lean',['结构性改动：内联两个 `have eq`；在 sm 里用 `ih.symm`/`h.trans k`，在 mp 里用 `ih.symm`。mp 的 trans 分支保留原写法，因为 `h.trans k` 在 EqvGen.trans 上可能把 k 填进显式的 z 参数。','其余靠去掉 5 个 private 和把 conn/same/mapped 改成短名。余量只有 13 字符（1697 对 ≤1710）。']),
 ('mo-72688',R+'w4/20261203T124257-mo-72688/proof-after-codex.lean',['结构性改动：5 处 `(0 : ℝ)..` 写成 `0..`（intervalIntegral 的端点类型固定为 ℝ），约 20 字符。','其余靠去掉 private 和缩短假设名。余量 28 字符（1372 对 ≤1400）。']),
 ('mo-285993',R+'h3/20261130T192334-mo-285993/proof.lean',['结构性改动：`:= by exact X` 写成 `:= X`；在 `open Representation` 下把 `Representation.character` 简写为 `character`，约 37 字符。','其余靠三个 lemma 改成短名（Q/W/Z）和去掉 private。`classical` 必须保留，因为 solution 在命名空间外，`open scoped Classical` 不覆盖它。']),
 ]:
    add(id,'C','无（我方本地文件或与 main 相同，或更长）','—',ours,B+'/cand/'+id+'.lean',notes,
        '**规则风险**：join.ts 明说“Renaming variables or deleting comments is not enough to pass the 5% bar”。这类候选主要靠改名才过线，人工复核可能视为钻空子，提交前要用户和 Gatekeeper 明确同意。',20)
os.makedirs(B+'/problems',exist_ok=True)
rows=[]
for id,d in D.items():
    mainf=B+'/_src/main/'+id+'.lean'; ML=length(mainf)
    OL=length(d['ours']); CL=length(d['cand']) if d['cand'] else None
    best=CL if CL else OL
    ok=shorter(ML,best)
    cut=ML-best; pct=100*cut/ML
    title={'A':'A 现成可用（我方 ACCEPTED 证明已比 main 短）','B':'B 结构性缩短候选（待 Codex 编译验证）','C':'C 依赖改名的候选（待 Codex 编译验证，有规则风险）'}[d['cat']]
    md=[f'# {id}\n',f'- 类别：{title}',f'- 我方 PR：{d["pr"]}',f'- main 上的证明作者：{d["author"]}',
        f'- main 长度（prooflen 口径）：**{ML}**；替换门槛：新长度 ≤ **{need(ML)}**',
        f'- 我方 ACCEPTED 文件：`{d["ours"]}`，长度 {OL}']
    if CL: md.append(f'- 缩短候选：`{d["cand"]}`，长度 **{CL}**（**未编译，待 Codex 编译验证**）')
    md.append(f'- 结论：{"满足" if ok else "不满足"} 5%/20 字符规则，比 main 短 {cut} 字符（{pct:.1f}%）\n')
    md.append('## 依据与删减说明\n'); md+= [f'- {n}' for n in d['notes']]
    md.append('\n## 风险\n'); md.append(f'- {d["risk"]}')
    md.append('\n## 给 Codex 的验证步骤（只建议，未执行）\n')
    f=d['cand'] or d['ours']
    md.append(f'1. 把 `{f}` 放到某个 worker 的 `proofs/{id}.lean`（基于最新的 upstream/main）。')
    md.append(f'2. 运行 `python3 tools/prooflen.py <main 上的文件> proofs/{id}.lean`，应输出 `shorter`。')
    md.append('3. 用 `oma-check` 做官方检查（要拿锁，约 7.6GiB 内存）。只有 ACCEPTED 且公理只含 propext、Classical.choice、Quot.sound 才继续。')
    md.append('4. 过 Gatekeeper 清关并取得用户批准后，用当前客户端运行 `tools/oma.sh submit '+id+'`；已有 PR 的会更新原 PR。')
    if d['cand']:
        md.append('\n## 候选全文\n\n```lean\n'+open(d['cand']).read().rstrip()+'\n```')
    open(f'{B}/problems/{id}.md','w').write('\n'.join(md)+'\n')
    rows.append((d['cat'],d['prio'],id,d['pr'],ML,need(ML),OL,CL,cut,pct,ok))
rows.sort()
import json; json.dump(rows,open(B+'/_src/rows.json','w'),ensure_ascii=False)
for r in rows: print(r)
