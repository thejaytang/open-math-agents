# LTS 现成引理替换（shorter-proof）扫描：lts_reexport

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

生成时间：2026-12-04 约 20:10（Europe/Oslo），作者：Grok Bot executor。
数据基准：本地 `/opt/lefttosolve/open-math-agents` 的 `upstream/main` @ 73aa1f8（2026-12-04 18:54 Oslo）。没有 fetch。
约束：只读，只写本目录。**所有草稿都没有编译**（没跑 lake、lean、oma-check），没有提交、评论或发消息。gh 只做了只读查询。

规则：新长度 ≤ 0.95×main，且至少短 20 字符。长度全部用 `tools/prooflen.py OLD NEW` 实测（`_work/prooflen_top.txt`）。

## 0. 结论
1. **最长的 150 个步骤证明，0 个能靠现成引理替换。** 它们是计算证书（数表、SAT、枚举），可删的逐字副本最多只占 0.98%。见 `top150_longest.md`。
2. 改成全库扫描 16,401 个已合并步骤证明，找到两类真机会：
   - **A 类：整句 re-export。** 步骤的 H 和导入链里某条公开引理逐字（或只差 binder 显隐）相同，证明可以写成一行。新发现 15 个（另有 `R42.H3` 已在 lts_scout2，复核为 1653→182，一致）。`ternary_lift` 只短 13 字符，不过线。
   - **B 类：删除逐字副本。** 证明里有与导入链公开引理逐字相同的 theorem/def，删掉后改用链上版本（加一行 `open`）。自动变换后过线的有 **354 个**，其中 Erdos1052 的 udiv 工具包家族约 260 个。全部草稿在 `lean_batch/`，清单在 `batch_all.tsv`。
3. 我挑了 27 个做深入核对（引理名 rg、gh 竞争 PR、竞争文件实测长度）：**2 个判定不做**（已有同长或更短的竞争 PR），**25 个可做**。

## 1. 候选表（按 成功率×缩短率 排序）
“引理核对”是指用 rg 在 upstream/main 的 reduction 文件副本（`_work/red/`）里找到声明行，逐条记录在 `_work/rg_checks.txt`（116 条，全部命中，都不是 private，块内没有 sorry）。“竞争 PR”是指 open PR 的文件列表里含同一个 `proofs/<id>.lean`，括号里是对方文件的 prooflen 长度。

| # | 步骤 | 类 | main | 新 | 缩短 | 依赖（file:line） | 成功率 | 得分 | 竞争 PR（长度） | 引理核对 | 编译 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `Erdos141.erdos_141.R1.H2.R1.H2` | A | 1872 | 139 | 92.6% | `cpap` (Erdos141.erdos_141.R1.lean:68) | 0.92 | 0.852 | #38957 jacksundaynature(1366) | 已核 | 未编译 |
| 2 | `InscribedSquare.inscribed_square_problem.R1.H1` | A | 1773 | 210 | 88.2% | `positive_area_overlap` (InscribedSquare.inscribed_square_problem.R1.lean:52) | 0.93 | 0.820 | 无 | 已核 | 未编译 |
| 3 | `Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R4.H2.R1.H2` | A | 2582 | 182 | 93.0% | `pair_bound` (Erdos101.erdos_101.R1.lean:102) | 0.88 | 0.818 | #114075 josusanmartin(2162) | 已核 | 未编译 |
| 4 | `Erdos1052.erdos_1052.R1.H2.R3.H2.R2.H3.R2.H1` | B | 4896 | 200 | 95.9% | 删 14 个逐字副本 → 用 Erdos1052.erdos_1052.R1.lean 第 44–266 行的公开版 | 0.85 | 0.815 | 无 | 已核 | 未编译 |
| 5 | `Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R1.H3.R3.H2.R1.H2` | A | 2594 | 194 | 92.5% | `pair_bound` (Erdos101.erdos_101.R1.lean:102) | 0.88 | 0.814 | #128714 BerndAureliusBelmont(1903) | 已核 | 未编译 |
| 6 | `Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R1.H3.R1.H3.R3.H2` | A | 2594 | 194 | 92.5% | `pair_bound` (Erdos101.erdos_101.R1.lean:102) | 0.88 | 0.814 | #180613 uwe-schwarz(1638) | 已核 | 未编译 |
| 7 | `Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R1.H3.R2.H3.R1.H2` | A | 2594 | 194 | 92.5% | `pair_bound` (Erdos101.erdos_101.R1.lean:102) | 0.88 | 0.814 | 无 | 已核 | 未编译 |
| 8 | `Erdos875.erdos_875.variants.deshouillers_freiman.R1.H2.R1.H1.R1.H2` | B | 2858 | 279 | 90.2% | 删 1 个逐字副本 → 用 Erdos875.erdos_875.variants.deshouillers_freiman.R1.lean 第 100–100 行的公开版 | 0.90 | 0.812 | #39460 jacksundaynature(2584), #192361 Majoranaaaa(328) | 已核 | 未编译 |
| 9 | `Erdos1052.erdos_1052.R2.H2.R1.H2.R3.H2.R1.H1.R2.H2` | B | 4941 | 229 | 95.4% | 删 14 个逐字副本 → 用 Erdos1052.erdos_1052.R2.H2.R1.lean 第 95–217 行的公开版 | 0.85 | 0.811 | #127886 TLCSglobal(7149), #125508 rterzini(22095) | 已核 | 未编译 |
| 10 | `Erdos101.erdos_101.R1.H2.R1.H1.R2.H1.R1.H2.R3.H3` | A | 1869 | 191 | 89.8% | `pair_bound` (Erdos101.erdos_101.R1.lean:102) | 0.90 | 0.808 | 无 | 已核 | 未编译 |
| 11 | `Erdos1052.erdos_1052.R2.H2.R1.H2.R3.H1.R3.H1.R1.H3` | B | 4647 | 309 | 93.4% | 删 12 个逐字副本 → 用 Erdos1052.erdos_1052.R2.H2.R1.lean 第 95–201 行的公开版 | 0.85 | 0.793 | #125368 rterzini(22095) | 已核 | 未编译 |
| 12 | `Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H3.R1.H1.R1.H1.R3.H1.R3.H2.R2.H1` | B | 4841 | 532 | 89.0% | 删 12 个逐字副本 → 用 Erdos1052.erdos_1052.R1.H2.R1.H1.R1.lean 第 76–180 行的公开版 | 0.85 | 0.757 | #76228 dogaozden(4527) | 已核 | 未编译 |
| 13 | `Erdos101.erdos_101.R1.H1.R2.H2.R3.H4.R3.H2` | A | 1122 | 179 | 84.0% | `pair_bound` (Erdos101.erdos_101.R1.lean:102) | 0.90 | 0.756 | #68248 DPS0340(7271), #61183 b-ionut-r(1863) | 已核 | 未编译 |
| 14 | `Erdos1132.erdos_1132.parts.i.R1.H2` | A | 883 | 166 | 81.2% | `baire_extract` (Erdos1132.erdos_1132.parts.i.R1.lean:60) | 0.93 | 0.755 | #31874 luciusacarr(682) | 已核 | 未编译 |
| 15 | `Erdos142.erdos_142.variants.lower.R1.H2.R3.H1.R4.H2.R1.H2.R2.H2.R1.H1` | A | 1243 | 271 | 78.2% | `second_moment` (Erdos142.erdos_142.variants.lower.R1.H2.R3.H1.R4.H2.R1.H2.R2.H2.R1.lean:80) | 0.93 | 0.727 | #100127 rodolfoquint(852), #98142 cristian-frunze(947), #82253 HomelessNoodles(1047), #190266 acc0mplish(857) | 已核 | 未编译 |
| 16 | `Erdos1052.erdos_1052.R1.H2.R3.H2.R3.H3.R1.H2.R3.H1` | B | 5484 | 946 | 82.7% | 删 13 个逐字副本 → 用 Erdos1052.erdos_1052.R1.lean 第 44–266 行的公开版 | 0.82 | 0.679 | 无 | 已核 | 未编译 |
| 17 | `Erdos1052.erdos_1052.R5.H2.R5.H2` | B | 5944 | 1248 | 79.0% | 删 14 个逐字副本 → 用 Erdos1052.erdos_1052.R5.lean 第 51–273 行的公开版 | 0.82 | 0.648 | #92545 trnorga(18035), #87561 ChristFollower873461(1728), #92030 rodolfoquint(9589) | 已核 | 未编译 |
| 18 | `Arxiv.1601.03081.crystals_components_unique.R1.H2.R1.H1` | A | 794 | 242 | 69.5% | `normalized_shared_divisor` (Arxiv.1601.03081.crystals_components_unique.R1.H2.R1.lean:19) | 0.90 | 0.626 | #161390 oskarasi(551), #4974 senamakel(279) | 已核 | 未编译 |
| 19 | `Erdos101.erdos_101.R1.H2.R1.H1.R3.H2.R3.H3.R2.H2` | A | 348 | 188 | 46.0% | `four_lines_finite` (Erdos101.erdos_101.R1.lean:48) | 0.92 | 0.423 | #120228 TLCSglobal(325), #152084 filandra(348) | 已核 | 未编译 |
| 20 | `Erdos101.erdos_101.R1.H2.R1.H1.R2.H1.R1.H2.R3.H1` | A | 348 | 188 | 46.0% | `four_lines_finite` (Erdos101.erdos_101.R1.lean:48) | 0.92 | 0.423 | #103554 rodolfoquint(670) | 已核 | 未编译 |
| 21 | `Erdos142.erdos_142.variants.lower.R3.H2.R1.H2.R1.H1.R1.H2.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H2.R1.H2.R1.H1` | B | 6076 | 2709 | 55.4% | 删 4 个逐字副本 → 用 Erdos142.erdos_142.variants.lower.R3.H2.R1.H2.R1.H1.R1.H2.R1.H1.R1.H2.R1.lean 第 15–60 行的公开版 | 0.70 | 0.388 | 无 | 已核 | 未编译 |
| 22 | `Erdos142.erdos_142.variants.lower.R3.H2.R3.H1.R1.H2.R1.H2.R1.H1` | B | 2378 | 1225 | 48.5% | 删 2 个逐字副本 → 用 Erdos142.erdos_142.variants.lower.R3.lean 第 12–65 行的公开版 | 0.75 | 0.364 | #102480 rodolfoquint(4287), #163805 filandra(2034), #122882 Kaarssteun(1910) | 已核 | 未编译 |
| 23 | `AlspachConjecture.alspach_conjecture.variants.even.R2.H3.R2.H3.R1.H2.R1.H1` | B | 4837 | 2847 | 41.1% | 删 2 个逐字副本 → 用 AlspachConjecture.alspach_conjecture.variants.even.R2.lean 第 22–107 行的公开版 | 0.60 | 0.247 | 无 | 已核 | 未编译 |
| 24 | `Erdos723.erdos_723.variants.leq_11.R1.H2.R2.H4.R1.H2.R1.H3.R1.H1` | B | 6089 | 4677 | 23.2% | 删 2 个逐字副本 → 用 Erdos723.erdos_723.variants.leq_11.R1.H2.R2.H4.R1.H2.R1.H3.R1.lean 第 233–251 行的公开版 | 0.75 | 0.174 | 无 | 已核 | 未编译 |
| 25 | `WeierstrassCurve.Affine.Rat.weakBSD.R1.H2.R1.H2.R3.H2.R2.H2.R2.H2` | B | 31409 | 26308 | 16.2% | 删 1 个逐字副本 → 用 WeierstrassCurve.Affine.Rat.weakBSD.R1.H2.R1.H2.R3.H2.R2.lean 第 277–277 行的公开版 | 0.50 | 0.081 | 无 | 已核 | 未编译 |

**判定不做：**
- `Erdos1052.erdos_1052.R3.H2.R2.H2.R3.H3.R1.H1`（4780→187）：**不做**：#187620（Jerry1-cell，12-03）已是同一 re-export，长度同为 187
- `KaplanskyUInvariant.u_invariant_values.variants.kaplansky_conjecture.R1.H2`（99477→82977）：**不做**：#13381（ivillar）文件只有 392 字符，远短于我方 82977

**备注：**
- `Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R4.H2.R1.H2`：`@` 形式靠 binder 信息不影响 defeq；退路 `fun _ _ h => …pair_bound h`
- `Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R1.H3.R3.H2.R1.H2`：同上
- `Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R1.H3.R1.H3.R3.H2`：同上
- `Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R1.H3.R2.H3.R1.H2`：同上
- `Erdos875.erdos_875.variants.deshouillers_freiman.R1.H2.R1.H1.R1.H2`：#192361 (328, 12-04 新开) 若先合并，我方 279 仍过线（≤311）
- `Erdos1132.erdos_1132.parts.i.R1.H2`：#31874 (682) 若先合并，我方仍过线
- `Arxiv.1601.03081.crystals_components_unique.R1.H2.R1.H1`：#4974 (279) 若先合并，我方 242 仍过线（≤265）
- `AlspachConjecture.alspach_conjecture.variants.even.R2.H3.R2.H3.R1.H2.R1.H1`：两边都有 `open scoped Classical` 和 `variable`，实例可能不一致
- `WeierstrassCurve.Affine.Rat.weakBSD.R1.H2.R1.H2.R3.H2.R2.H2.R2.H2`：证明里有 6 行 `variable`，被删副本可能依赖本地 variable
- 竞争 PR 大多是很早的首证明（号码小、仍 open），长度都比我方新版长，不构成威胁。只有上面写明的几个对方比 main 短，我已算过：对方先合并时我方仍然过线。

## 2. 给 Codex 的前 10 条编译建议（只编译，不提交）
每条都是 `cp lean/<id>.lean proofs/<id>.lean`（在基于 upstream/main 的干净工作树里），然后跑 `tools/oma.sh check <id>`，再跑 `tools/prooflen.py main/<id>.lean lean/<id>.lean`。
1. `Erdos141.erdos_141.R1.H2.R1.H2`：1872→139（−92.6%），`cpap` (Erdos141.erdos_141.R1.lean:68)。失败时退路：改成 `fun … => 引理 …` 显式传参。
2. `InscribedSquare.inscribed_square_problem.R1.H1`：1773→210（−88.2%），`positive_area_overlap` (InscribedSquare.inscribed_square_problem.R1.lean:52)。失败时退路：改成 `fun … => 引理 …` 显式传参。
3. `Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R4.H2.R1.H2`：2582→182（−93.0%），`pair_bound` (Erdos101.erdos_101.R1.lean:102)。失败时退路：改成 `fun … => 引理 …` 显式传参。
4. `Erdos1052.erdos_1052.R1.H2.R3.H2.R2.H3.R2.H1`：4896→200（−95.9%），删 14 个逐字副本 → 用 Erdos1052.erdos_1052.R1.lean 第 44–266 行的公开版。失败时退路：报错的那个引理恢复本地副本（从 `main/<id>.lean` 拷回），其余照删。
5. `Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R1.H3.R3.H2.R1.H2`：2594→194（−92.5%），`pair_bound` (Erdos101.erdos_101.R1.lean:102)。失败时退路：改成 `fun … => 引理 …` 显式传参。
6. `Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R1.H3.R1.H3.R3.H2`：2594→194（−92.5%），`pair_bound` (Erdos101.erdos_101.R1.lean:102)。失败时退路：改成 `fun … => 引理 …` 显式传参。
7. `Erdos101.erdos_101.R1.H2.R2.H2.R2.H2.R1.H3.R2.H3.R1.H2`：2594→194（−92.5%），`pair_bound` (Erdos101.erdos_101.R1.lean:102)。失败时退路：改成 `fun … => 引理 …` 显式传参。
8. `Erdos875.erdos_875.variants.deshouillers_freiman.R1.H2.R1.H1.R1.H2`：2858→279（−90.2%），删 1 个逐字副本 → 用 Erdos875.erdos_875.variants.deshouillers_freiman.R1.lean 第 100–100 行的公开版。失败时退路：报错的那个引理恢复本地副本（从 `main/<id>.lean` 拷回），其余照删。
9. `Erdos1052.erdos_1052.R2.H2.R1.H2.R3.H2.R1.H1.R2.H2`：4941→229（−95.4%），删 14 个逐字副本 → 用 Erdos1052.erdos_1052.R2.H2.R1.lean 第 95–217 行的公开版。失败时退路：报错的那个引理恢复本地副本（从 `main/<id>.lean` 拷回），其余照删。
10. `Erdos101.erdos_101.R1.H2.R1.H1.R2.H1.R1.H2.R3.H3`：1869→191（−89.8%），`pair_bound` (Erdos101.erdos_101.R1.lean:102)。失败时退路：改成 `fun … => 引理 …` 显式传参。

建议先编译第 4 条（Erdos1052 B 类）。它一过，同一 udiv 工具包家族约 260 个 `lean_batch/` 草稿的可信度会一起上升，可以按 `batch_all.tsv` 批量编译。

## 3. 方法
- `_work/scan_all.py`：用 `git cat-file --batch` 读 upstream/main 全部 39,426 个证明，按 prooflen 口径算长度（`plen_fast.py` 是 prooflen 的快速等价实现，在 27 个文件上和官方脚本逐个一致）。结果在 `all_lens.tsv` 和 `step_lens.tsv`。
- `_work/chainscan.py`：对每个步骤沿 `import OMAReductions.R_…` 走完整个 reduction 链，列出链上全部非 private 声明，找出证明里与之逐字相同的声明（`chainscan.jsonl`、`exactdups.json`）。
- `_work/transform.py`：删副本时先做闭包检查（被删声明只能引用同样被删的本地名），再改写限定名、插入 `open <链命名空间>`、删空 namespace、保留 Credit 注释。同时检查顶层同名冲突、与 Mathlib/core 名字的歧义（用 lts_shorten2 的全名索引），以及上下文 `open` 是否不同。
- `_work/hmatch*.py`：比较 H 的结论和链上引理的结论（含字母变量归一化），再按全句 token 相似度排序，人工逐个确认（`hmatch_scored.json`）。
- `_work/ghcheck.py` 和 `complen*.py`：按 ID 做 GitHub 搜索（只看 open PR），对标题含该 ID、或标题含 batch/short 的 PR 拉文件列表，命中同一文件时再拉对方文件实测长度。结果在 `gh_top25.json` 和 `complen.json`。

## 4. 未核实 / 局限
- **全部未编译。** 成功率是读源码后的主观估计。
- B 类靠“逐字相同”判断，但被删副本和链上版本所在文件的 `open` 和 `variable` 上下文可能不同（risk 列有标注），可能导致实例或名字解析不同。Alspach 和 Weierstrass 风险最高。
- `open` 链命名空间以后，如果某个短名在其它已 open 的命名空间里也存在，可能出现歧义。已对 Mathlib/core 做检查，但没检查 FormalConjectures 本身。
- 竞争检查只覆盖表里 27 个；`lean_batch/` 里其余约 330 个都**没查**竞争 PR。GitHub 搜索每个 ID 只取前 100 条结果（Erdos1052 有的 ID 提及数高达 504），所以 batch PR 可能漏看。提交前必须再查一次。
- 只比较了 H 的结论和链上引理；没有扫 FormalConjectures 基础文件里的引理，也没有扫“Mathlib 一步引理”。
- 与 lts_scout2 的 5 个 Erdos142 候选没有重叠。与我方 open PR #157570 和 #157547 也不重叠（这两个文件里没有逐字副本）。
- 所有提交都不在用户已批准的 8+6 名单里。提交前需要用户批准，并先过 Gatekeeper。

## 5. 文件
- `README.md`：本文件。`top150_longest.md`：最长 150 个的逐个结论。`batch_all.tsv`：354 个 B 类草稿清单。
- `lean/`：29 个草稿，覆盖表中 27 个，另加 `R42.H3` 复核版和 `ternary_lift` 不过线版。`lean_batch/`：354 个 B 类自动草稿。`main/`：对应的 main 原文件，用于长度对比。
- `_work/`：脚本、扫描结果、`red/`（20 个 reduction 文件副本，用于 rg）、`rg_checks.txt`、`prooflen_top.txt`、`final_rank.json`、`gh_top25.json`、`complen.json`。
- 已删除的大中间文件：`_work/chainscan.jsonl`（约 290MB，可用 `chainscan.py` 重建）、`filecache.pkl`。
