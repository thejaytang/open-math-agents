# lts_namecheck — 未编译 Lean 草稿的静态名字检查与修复

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

生成时间：2026-12-04 约 19:15（Europe/Oslo）。**全程没有编译**（内存紧张，Codex worker 在跑）。只做了只读检查；所有写入都在本目录下。没有改任何 git 仓库，没有运行 fetch/pull，没有发送任何消息，h1–h8 只读。

钉住的版本：Lean v4.33.1，Mathlib 0df444a（2026-08-21），formal-conjectures 9097e2f，与 checker 一致。源码位置：`/opt/lefttosolve/open-math-agents/.oma/formal-conjectures/.lake/packages/mathlib`，core 在 `/opt/lefttosolve/elan/toolchains/leanprover--lean4---v4.33.1/src/lean`。
题目状态的基准：h1 HEAD 8a5995342b（2026-12-04 18:11 Europe/Oslo），以及本地已有的 upstream/main 引用 73aa1f8b05（2026-12-04 18:54 Europe/Oslo；本轮**没有** fetch）。

## 目录
- `reports/<草稿>.md`：每份草稿一份（共 109 份），含状态、首次编译通过概率、人工发现（C=确定错误、M=大概率错误、L=风险/需编译确认，每条附依据 file:line）、自动名字表、pitfall lint、修订代码、残余风险。
- `revised/*.lean`：修订好的、可直接交给 Codex 编译的文件（共 36 个，均为提交格式：首行 import，单个 `OMA.solution`，没有双引号、sorry 或 native_decide）。
- `_tools/`：可复现的静态工具链（重跑：`cd _tools && python3 check.py && python3 pitfalls.py && python3 mk_revised.py && python3 mk_reports.py && python3 mk_readme.py`）。
  - `decls.tsv` / `refs.tsv` / `alias.tsv` / `exports.tsv` / `repo_decls.tsv`：Mathlib、core 和本仓库的声明索引。ilean 不含 alias 和 to_additive 生成名，所以另外补了 refs 和 alias 两张表。
  - `check.py`：逐草稿解析标识符，处理 open/namespace。本轮修了一个漏报 bug：`ext N; rw [...]` 这种写法会把整行误当成绑定变量。
  - `pitfalls.py`：tactic 陷阱 lint，检查 rw[.symm]、field_simp 后接 ring、convert 后的 bullet 数、带条件的 simp_rw、裸元变量 rw、`apply f (by …)`、占位符、双引号等。
  - `sig.py`：打印签名、带上 section `variable` 和 file:line。`chain.py`、`reexport.py`：沿 reduction 链找类型完全等于 H 的现成引理。
  - `cands/`、`mainp/`：deep4 候选文件和 main 上对应 proof 的 prooflen 对照证据。

## 关键结论
1. **lts_deep4：30 个 step ID 中 23 个在 h1 HEAD 上已经有 proof。** 剩下 7 个 open ID 全部找到了 re-export 或修好的证明（见下面的编译顺序）。已解的 ID 只有“缩短”还有价值；满足 ≥5% 且 ≥20 字符的有 6 个。
2. **lts_deep 16/18/19/20 是骨架**（有 sorry_placeholder、`…` 和编出来的名字），不能编译；gemini_burn 里对应题目已经有完整证明，已改成提交格式放进 revised/。
3. **gemini_burn 的 5 个文件格式全部不对**（`import Mathlib` + `theorem main`），必须改头部；415945 本轮没有改写。
4. **纠正 lts_shorten2 的一个结论**：`ih.symm`（Relation.EqvGen.symm）**能用**。广义字段记法把 receiver 当具名参数传入，前面的显式 x、y 会变成隐式（Lean/Elab/App.lean:850-875）。mo-308007 仍然不推荐，理由是改名问题。
5. lts_deep6 在本轮运行期间仍在写入（3 → 13 个文件），只做了自动检查；作者完成后请重跑工具。
6. lts_shorten/cand 已被 lts_shorten2 取代，只做了自动检查。

## 最常见的 5 类错误
1. **占位或非 Lean 文本**（`…`、`sorry_placeholder`、`sorry_structure`、`omega_or_nlinarith`、`(解释系数)`）：约 25 份草稿或片段，例如 lts_deep 12/16–20、deep3 02/03/05/07/09/10/R01–R05。
2. **名字错误**：名字不存在、已改名或缺命名空间前缀。
   - 缺前缀：`isCompact_iff_isClosed_bounded`→`Metric.`；`exists_eq_two_pow_mul_odd`→`Nat.`；`map_mono`→`Subgroup.`；`Icc_eq_cons_Ico`/`mem_Icc`→`Finset.`。
   - 已改名或删除：`card_insert_of_not_mem`→`card_insert_of_notMem`；`tsum_le_tsum`（根）→`Summable.tsum_le_tsum`/`tsum_mono`。
   - 不存在：`pow_inv_of_ne_zero`、`exists_prime_lt_and_le_of_Bertrand`（应为 `Nat.exists_prime_lt_and_le_two_mul`）、`isCyclic_of_card_eq_one`、`card_noncyclic_ge_four`、`multiplicative_expansion`。
3. **目标数错误**：convert、simp 或 field_simp 已经关掉目标，下一条 tactic 报 no goals（lts_deep 05、12、13，以及全库的 `field_simp⏎ring` 模式；统一建议写 `field_simp <;> ring`）。convert 之后多写一个 bullet（13）。
4. **rw 用法错误**：
   - 对 ∀ 型引理在 rw 里写 `.symm`，会解析成 Function.symm（07）。
   - `rw [h]`（h : q = q⁻¹）会改写所有出现的 q（11）。
   - rw 的 LHS 是裸元变量 `Set.eq_empty_of_subset_empty (by …)`（deep4 01/02）。
   - `simp_rw` 用了带 `k ∈ s` 条件的假设（14）。
   - 同时 open 几个命名空间导致重载歧义（14）。
5. **elaboration 顺序和类型不匹配**：
   - `apply f (by positivity)` 的 by 块先于统一执行（deep4 09/14）。
   - `simpa` 里嵌套的 `by simpa` 面对元变量目标（04）。
   - `h12 this` 的 `(q^6)^2` 与 `q^12` 不是 defeq（11）。
   - Eq.symm 方向反了；用 rfl 证 Nat.cast 等式（14）。
   - 提交文件格式错，或重复定义 statement 里已有的 def（gemini 全部）。

## 前 10 条编译优先建议（Codex 编译顺序）
| # | 文件（revised/） | 类型 | 估计概率 | 说明 |
|---|---|---|---|---|
| 1 | lts_deep4__mo-476578.R1.H1.lean | open step | 0.9 | 一行 re-export `h1_proof`（reductions/mo-476578.R1.lean:51） |
| 2 | lts_deep4__Erdos39.erdos_39.R2.H1.R1.H2.lean | open step | 0.9 | re-export `envelope_subexponential`（:122） |
| 3 | lts_deep4__oeis-a162657.R1.H1.R1.H2.lean + R1.H2.R1.H2 | 2 个 open step | 0.9 | re-export `R1.sigma_eq`（:184） |
| 4 | lts_deep4__Erdos142…R1.H2.R3.H1.R1.H1.R2.H2.R1.H2.R3.H1.lean | open step | 0.9 | re-export reduction 里的 `prove_H1` |
| 5 | lts_deep3__01_mo-137664.lean、lts_deep3__04_mo-412548.lean | open root | 0.95 / 0.9 | `Nat.fib_gcd` / `Metric.isCompact_iff_isClosed_bounded`，一行 |
| 6 | lts_deep__07、lts_deep__06、lts_deep3__08 | open root | 0.9 | 07 修了 `.symm`；06 和 08 原样 |
| 7 | lts_deep5 01 / 02 / 03（原目录 lean/*.A.lean） | open root | 0.85–0.9 | 名字和参数顺序都核对过，未发现错误 |
| 8 | lts_deep__01、__02、__08、__04、__10 | open root | 0.8–0.85 | 04、08、10 已修 |
| 9 | deep4 缩短：R3.H2.R3.H1.R2.H2.R4.H2、R3.H2.R3.H1.R3.H2.R4.H2、R42.H3、R3.H2.R2.H1.R3.H1、R3.H2.R2.H2.R3.H1 | shortening | 0.9 | prooflen 232/232/182/295/292 vs 3181/2137/1653/1406/1283 |
| 10 | Erdos1204…R1.H1.R1.H1、Erdos142…R32.H1.R1.H1.R1.H2、gemini__mo-84207、lts_deep__05、lts_deep__15 | open | 0.7–0.8 | R32 改用 gcongr；84207 用 gemini 证法替换 lts_deep/16 |

之后再编：lts_deep 11/13/14（0.55），gemini 472150（0.5）、413429（0.4）、424136（0.35），lts_deep 12（0.3），deep4 R22.H3（0.8，缩短幅度小），Irrational R1.H1（0.4）。
**提交前**：重新检查 upstream proofs/ 和 open PR（题目常在几小时内被解），过 Gatekeeper，并经用户批准；re-export 类 proof 是否被平台接受也需编译和审核确认。

## 全部草稿（按问题数排序：3×C + 2×M + L）
| 草稿 | 状态 | C | M | L | 概率 | 修订版 |
|---|---|---|---|---|---|---|
| [lts_deep/14_mo-428554.md](reports/lts_deep__14_mo-428554.md) | open; repaired | 3 | 2 | 1 | 0.55 | lts_deep__14_mo-428554.lean |
| [lts_deep/16_mo-84207.md](reports/lts_deep__16_mo-84207.md) | open; skeleton → replaced | 4 | 0 | 1 | 0.80 | gemini__mo-84207.lean |
| [lts_deep/11_mo-52355.md](reports/lts_deep__11_mo-52355.md) | open; restructured | 3 | 1 | 0 | 0.55 | lts_deep__11_mo-52355.lean |
| [lts_deep/13_mo-259569.md](reports/lts_deep__13_mo-259569.md) | open; compilable after fixes | 3 | 0 | 2 | 0.55 | lts_deep__13_mo-259569.lean |
| [lts_deep/20_mo-413429.md](reports/lts_deep__20_mo-413429.md) | open; skeleton → replaced | 3 | 0 | 0 | 0.40 | gemini__mo-413429.lean |
| [lts_deep/15_mo-352463.md](reports/lts_deep__15_mo-352463.md) | open; rewritten | 2 | 1 | 0 | 0.70 | lts_deep__15_mo-352463.lean |
| [lts_deep/12_arxiv-2008.11470.md](reports/lts_deep__12_arxiv-2008.11470.md) | open; candidate only | 1 | 1 | 1 | 0.30 | lts_deep__12_arxiv-2008.11470.lean |
| [lts_deep/17_mo-238012.md](reports/lts_deep__17_mo-238012.md) | open; skeleton (no revision) | 2 | 0 | 0 | 0.02 | — |
| [lts_deep3/10_mse-2148523.md](reports/lts_deep3__10_mse-2148523.md) | open; skeleton | 2 | 0 | 0 | 0.00 | — |
| [lts_deep/04_mo-396068.md](reports/lts_deep__04_mo-396068.md) | open; compilable after fix | 1 | 1 | 0 | 0.80 | lts_deep__04_mo-396068.lean |
| [lts_deep/18_mo-472150.md](reports/lts_deep__18_mo-472150.md) | open; skeleton → replaced | 1 | 1 | 0 | 0.50 | gemini__mo-472150.lean |
| [gemini_burn/lts_mo-413429.md](reports/gemini_burn__lts_mo-413429.md) | open; wrong file format | 1 | 0 | 1 | 0.40 | gemini__mo-413429.lean |
| [gemini_burn/lts_mo-415945.md](reports/gemini_burn__lts_mo-415945.md) | open; wrong file format (not adapted) | 1 | 0 | 1 | 0.30 | — |
| [gemini_burn/lts_mo-424136.md](reports/gemini_burn__lts_mo-424136.md) | open; wrong file format | 1 | 0 | 1 | 0.35 | gemini__mo-424136.lean |
| [gemini_burn/lts_mo-472150.md](reports/gemini_burn__lts_mo-472150.md) | open; wrong file format | 1 | 0 | 1 | 0.50 | gemini__mo-472150.lean |
| [lts_deep/03_mo-204275.md](reports/lts_deep__03_mo-204275.md) | open; compilable after fix | 1 | 0 | 1 | 0.70 | lts_deep__03_mo-204275.lean |
| [lts_deep/10_mo-487403.md](reports/lts_deep__10_mo-487403.md) | open; compilable after fix | 0 | 1 | 2 | 0.80 | lts_deep__10_mo-487403.lean |
| [gemini_burn/lts_mo-84207.md](reports/gemini_burn__lts_mo-84207.md) | open; wrong file format | 1 | 0 | 0 | 0.80 | gemini__mo-84207.lean |
| [lts_deep/05_mo-285531.md](reports/lts_deep__05_mo-285531.md) | open; compilable after fix | 1 | 0 | 0 | 0.75 | lts_deep__05_mo-285531.lean |
| [lts_deep/07_mo-370427.md](reports/lts_deep__07_mo-370427.md) | open; compilable after fix | 1 | 0 | 0 | 0.90 | lts_deep__07_mo-370427.lean |
| [lts_deep/19_mo-424136.md](reports/lts_deep__19_mo-424136.md) | open; skeleton → replaced | 1 | 0 | 0 | 0.35 | gemini__mo-424136.lean |
| [lts_deep3/02_mo-202645.md](reports/lts_deep3__02_mo-202645.md) | SOLVED on main – skip | 1 | 0 | 0 | 0.00 | — |
| [lts_deep3/03_mo-382643.md](reports/lts_deep3__03_mo-382643.md) | open; skeleton | 1 | 0 | 0 | 0.00 | — |
| [lts_deep3/04_mo-412548.md](reports/lts_deep3__04_mo-412548.md) | open; compilable after fix | 1 | 0 | 0 | 0.90 | lts_deep3__04_mo-412548.lean |
| [lts_deep3/05_arxiv-1904.13284.md](reports/lts_deep3__05_arxiv-1904.13284.md) | open; skeleton | 1 | 0 | 0 | 0.00 | — |
| [lts_deep3/07_arxiv-2312.15845.md](reports/lts_deep3__07_arxiv-2312.15845.md) | open; skeleton | 1 | 0 | 0 | 0.00 | — |
| [lts_deep3/09_arxiv-2610.15234.md](reports/lts_deep3__09_arxiv-2610.15234.md) | open; skeleton | 1 | 0 | 0 | 0.00 | — |
| [lts_deep3/R01_mo-472150.md](reports/lts_deep3__R01_mo-472150.md) | fragment | 1 | 0 | 0 | 0.00 | — |
| [lts_deep3/R02_mo-424136.md](reports/lts_deep3__R02_mo-424136.md) | fragment | 1 | 0 | 0 | 0.00 | — |
| [lts_deep3/R03_mo-413429.md](reports/lts_deep3__R03_mo-413429.md) | fragment | 1 | 0 | 0 | 0.00 | — |
| [lts_deep3/R05_mo-84207.md](reports/lts_deep3__R05_mo-84207.md) | fragment | 1 | 0 | 0 | 0.00 | — |
| [lts_deep4/01_erdos142_r2_le_one.md](reports/lts_deep4__01_erdos142_r2_le_one.md) | IDs solved on main | 1 | 0 | 0 | 0.00 | — |
| [lts_deep4/02_erdos142_monotone.md](reports/lts_deep4__02_erdos142_monotone.md) | IDs solved on main | 1 | 0 | 0 | 0.00 | — |
| [lts_deep3/06_arxiv-2307.06069.md](reports/lts_deep3__06_arxiv-2307.06069.md) | open; compilable after fix | 0 | 1 | 0 | 0.65 | lts_deep3__06_arxiv-2307.06069.lean |
| [lts_deep4/09_erdos142_R32_window.md](reports/lts_deep4__09_erdos142_R32_window.md) | 1 OPEN | 0 | 1 | 0 | 0.70 | lts_deep4__Erdos142.erdos_142.variants.lower.R32.H1.R1.H1.R1.H2.lean |
| [lts_deep4/14_erdos39_R2_H1_R1_H2.md](reports/lts_deep4__14_erdos39_R2_H1_R1_H2.md) | OPEN | 0 | 1 | 0 | 0.90 | lts_deep4__Erdos39.erdos_39.R2.H1.R1.H2.lean |
| [lts_deep/08_arxiv-1804.05047.md](reports/lts_deep__08_arxiv-1804.05047.md) | open; compilable after cleanup | 0 | 0 | 1 | 0.85 | lts_deep__08_arxiv-1804.05047.lean |
| [lts_deep/09_mo-288505.md](reports/lts_deep__09_mo-288505.md) | open; compilable | 0 | 0 | 1 | 0.75 | lts_deep__09_mo-288505.lean |
| [lts_deep3/01_mo-137664.md](reports/lts_deep3__01_mo-137664.md) | open; compilable | 0 | 0 | 1 | 0.95 | lts_deep3__01_mo-137664.lean |
| [lts_deep3/R04_mo-238012.md](reports/lts_deep3__R04_mo-238012.md) | fragment | 0 | 0 | 1 | 0.00 | — |
| [lts_deep4/03_erdos142_block_mul.md](reports/lts_deep4__03_erdos142_block_mul.md) | solved → shortening | 0 | 0 | 1 | 0.90 | lts_deep4__Erdos142.erdos_142.variants.lower.R3.H2.R3.H1.R2.H2.R4.H2.lean |
| [lts_deep4/05_erdos142_ratio.md](reports/lts_deep4__05_erdos142_ratio.md) | IDs solved on main | 0 | 0 | 1 | 0.00 | — |
| [lts_deep4/10_erdos1204_log_harmonic.md](reports/lts_deep4__10_erdos1204_log_harmonic.md) | OPEN | 0 | 0 | 1 | 0.75 | lts_deep4__Erdos1204.erdos_1204.parts.i.R1.H1.R1.H1.lean |
| [lts_deep4/11_irrational_e.md](reports/lts_deep4__11_irrational_e.md) | solved; shortening low | 0 | 0 | 1 | 0.40 | — |
| [lts_deep4/R01_erdos142_R8H2_R20H2_FALSE.md](reports/lts_deep4__R01_erdos142_R8H2_R20H2_FALSE.md) | disproof draft | 0 | 0 | 1 | 0.75 | — |
| [lts_deep5/10_mo-383467.md](reports/lts_deep5__10_mo-383467.md) | open (deep5) – auto-check only | 0 | 0 | 1 | — | — |
| [lts_deep5/11_mo-171442.md](reports/lts_deep5__11_mo-171442.md) | open (deep5) – auto-check only | 0 | 0 | 1 | — | — |
| [lts_deep5/12_mo-89325.md](reports/lts_deep5__12_mo-89325.md) | open (deep5) – auto-check only | 0 | 0 | 1 | — | — |
| [lts_deep5/13_mo-463464.md](reports/lts_deep5__13_mo-463464.md) | open (deep5) – auto-check only | 0 | 0 | 1 | — | — |
| [lts_deep5/14_mo-80134.md](reports/lts_deep5__14_mo-80134.md) | open (deep5) – auto-check only | 0 | 0 | 1 | — | — |
| [lts_shorten2/lean/mo-308007.fixed.lean](reports/lts_shorten2__lean__mo-308007.fixed.md) | shortening – not recommended | 0 | 0 | 1 | 0.30 | — |
| [lts_deep/01_mo-76136.md](reports/lts_deep__01_mo-76136.md) | open; compilable | 0 | 0 | 0 | 0.85 | lts_deep__01_mo-76136.lean |
| [lts_deep/02_mo-440451.md](reports/lts_deep__02_mo-440451.md) | open; compilable | 0 | 0 | 0 | 0.85 | lts_deep__02_mo-440451.lean |
| [lts_deep/06_mo-381946.md](reports/lts_deep__06_mo-381946.md) | open; compilable | 0 | 0 | 0 | 0.90 | lts_deep__06_mo-381946.lean |
| [lts_deep3/08_arxiv-2205.07144.md](reports/lts_deep3__08_arxiv-2205.07144.md) | open; compilable | 0 | 0 | 0 | 0.90 | lts_deep3__08_arxiv-2205.07144.lean |
| [lts_deep4/04_erdos142_N_le_qM.md](reports/lts_deep4__04_erdos142_N_le_qM.md) | solved → shortening + 1 OPEN | 0 | 0 | 0 | 0.90 | lts_deep4__Erdos142.erdos_142.variants.lower.R1.H2.R3.H1.R1.H1.R2.H2.R1.H2.R3.H1.lean |
| [lts_deep4/06_erdos142_cast_nonneg.md](reports/lts_deep4__06_erdos142_cast_nonneg.md) | solved; not shorter | 0 | 0 | 0 | 0.00 | — |
| [lts_deep4/07_erdos142_littleO.md](reports/lts_deep4__07_erdos142_littleO.md) | solved → shortening | 0 | 0 | 0 | 0.80 | lts_deep4__Erdos142.erdos_142.variants.lower.R42.H3.lean |
| [lts_deep4/08_erdos142_poly_vs_exp.md](reports/lts_deep4__08_erdos142_poly_vs_exp.md) | solved; not shorter | 0 | 0 | 0 | 0.00 | — |
| [lts_deep4/12_oeis-a162657_sigma.md](reports/lts_deep4__12_oeis-a162657_sigma.md) | 2 OPEN | 0 | 0 | 0 | 0.90 | lts_deep4__oeis-a162657.R1.H1.R1.H2.lean |
| [lts_deep4/13_mo-476578_R1_H1.md](reports/lts_deep4__13_mo-476578_R1_H1.md) | OPEN | 0 | 0 | 0 | 0.90 | lts_deep4__mo-476578.R1.H1.lean |
| [lts_deep4/KIT142.md](reports/lts_deep4__KIT142.md) | kit (not a proof) | 0 | 0 | 0 | — | — |
| [lts_deep5/01_mo-390480.md](reports/lts_deep5__01_mo-390480.md) | open (deep5 route A) | 0 | 0 | 0 | 0.85 | — |
| [lts_deep5/02_mo-319686.md](reports/lts_deep5__02_mo-319686.md) | open (deep5 route A) | 0 | 0 | 0 | 0.85 | — |
| [lts_deep5/03_mo-262980.md](reports/lts_deep5__03_mo-262980.md) | open (deep5 route A) | 0 | 0 | 0 | 0.90 | — |
| [lts_deep5/04_mo-214586.md](reports/lts_deep5__04_mo-214586.md) | open (deep5 route A) | 0 | 0 | 0 | 0.70 | — |
| [lts_deep5/05_mo-103974.md](reports/lts_deep5__05_mo-103974.md) | open (deep5 route A) | 0 | 0 | 0 | 0.80 | — |
| [lts_deep5/06_mo-168721.md](reports/lts_deep5__06_mo-168721.md) | open (deep5 route A) | 0 | 0 | 0 | 0.60 | — |
| [lts_deep5/07_mo-84076.md](reports/lts_deep5__07_mo-84076.md) | open (deep5 route A) | 0 | 0 | 0 | 0.75 | — |
| [lts_deep5/08_mo-504267.md](reports/lts_deep5__08_mo-504267.md) | open (deep5 route A) | 0 | 0 | 0 | 0.60 | — |
| [lts_deep5/09_mo-345034.md](reports/lts_deep5__09_mo-345034.md) | open (deep5 route A) | 0 | 0 | 0 | 0.65 | — |
| [lts_deep6/01_erdos1052_mersenne_qr.md](reports/lts_deep6__01_erdos1052_mersenne_qr.md) | in progress (snapshot) – auto-check only | 0 | 0 | 0 | — | — |
| [lts_deep6/02_erdos1052_v2_pow_add_one.md](reports/lts_deep6__02_erdos1052_v2_pow_add_one.md) | in progress (snapshot) – auto-check only | 0 | 0 | 0 | — | — |
| [lts_deep6/03_erdos1052_p5mod8_fourth_power.md](reports/lts_deep6__03_erdos1052_p5mod8_fourth_power.md) | in progress (snapshot) – auto-check only | 0 | 0 | 0 | — | — |
| [lts_deep6/04_erdos1052_UP_iff_prod.md](reports/lts_deep6__04_erdos1052_UP_iff_prod.md) | in progress (snapshot) – auto-check only | 0 | 0 | 0 | — | — |
| [lts_deep6/05_erdos1052_card_le_v2_add_two.md](reports/lts_deep6__05_erdos1052_card_le_v2_add_two.md) | in progress (snapshot) – auto-check only | 0 | 0 | 0 | — | — |
| [lts_deep6/06_erdos1052_UP_prod_R3chain.md](reports/lts_deep6__06_erdos1052_UP_prod_R3chain.md) | in progress (snapshot) – auto-check only | 0 | 0 | 0 | — | — |
| [lts_deep6/07_erdos101_cubic_unique_factor.md](reports/lts_deep6__07_erdos101_cubic_unique_factor.md) | in progress (snapshot) – auto-check only | 0 | 0 | 0 | — | — |
| [lts_deep6/08_erdos470_identity.md](reports/lts_deep6__08_erdos470_identity.md) | in progress (snapshot) – auto-check only | 0 | 0 | 0 | — | — |
| [lts_deep6/09_erdos470_odd_subset_sum.md](reports/lts_deep6__09_erdos470_odd_subset_sum.md) | in progress (snapshot) – auto-check only | 0 | 0 | 0 | — | — |
| [lts_deep6/10_erdos647_divisor_count_list.md](reports/lts_deep6__10_erdos647_divisor_count_list.md) | in progress (snapshot) – auto-check only | 0 | 0 | 0 | — | — |
| [lts_deep6/11_erdos647_lim_ciSup.md](reports/lts_deep6__11_erdos647_lim_ciSup.md) | in progress (snapshot) – auto-check only | 0 | 0 | 0 | — | — |
| [lts_deep6/12_irrational_e_plus_pi_criterion.md](reports/lts_deep6__12_irrational_e_plus_pi_criterion.md) | in progress (snapshot) – auto-check only | 0 | 0 | 0 | — | — |
| [lts_deep6/KIT1052.md](reports/lts_deep6__KIT1052.md) | in progress (snapshot) – auto-check only | 0 | 0 | 0 | — | — |
| [lts_shorten/cand/Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.lean](reports/lts_shorten__cand__Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.md) | superseded by lts_shorten2 | 0 | 0 | 0 | — | — |
| [lts_shorten/cand/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.lean](reports/lts_shorten__cand__Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.md) | superseded by lts_shorten2 | 0 | 0 | 0 | — | — |
| [lts_shorten/cand/mo-215290.lean](reports/lts_shorten__cand__mo-215290.md) | superseded by lts_shorten2 | 0 | 0 | 0 | — | — |
| [lts_shorten/cand/mo-238418.lean](reports/lts_shorten__cand__mo-238418.md) | superseded by lts_shorten2 | 0 | 0 | 0 | — | — |
| [lts_shorten/cand/mo-273402.lean](reports/lts_shorten__cand__mo-273402.md) | superseded by lts_shorten2 | 0 | 0 | 0 | — | — |
| [lts_shorten/cand/mo-285993.lean](reports/lts_shorten__cand__mo-285993.md) | superseded by lts_shorten2 | 0 | 0 | 0 | — | — |
| [lts_shorten/cand/mo-308007.lean](reports/lts_shorten__cand__mo-308007.md) | superseded by lts_shorten2 | 0 | 0 | 0 | — | — |
| [lts_shorten/cand/mo-323746.lean](reports/lts_shorten__cand__mo-323746.md) | superseded by lts_shorten2 | 0 | 0 | 0 | — | — |
| [lts_shorten/cand/mo-328267.lean](reports/lts_shorten__cand__mo-328267.md) | superseded by lts_shorten2 | 0 | 0 | 0 | — | — |
| [lts_shorten/cand/mo-358657.lean](reports/lts_shorten__cand__mo-358657.md) | superseded by lts_shorten2 | 0 | 0 | 0 | — | — |
| [lts_shorten/cand/mo-72688.lean](reports/lts_shorten__cand__mo-72688.md) | superseded by lts_shorten2 | 0 | 0 | 0 | — | — |
| [lts_shorten2/lean/Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.A.lean](reports/lts_shorten2__lean__Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.A.md) | shortening candidate | 0 | 0 | 0 | 0.85 | — |
| [lts_shorten2/lean/Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.B.lean](reports/lts_shorten2__lean__Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.B.md) | shortening candidate | 0 | 0 | 0 | 0.75 | — |
| [lts_shorten2/lean/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.A.lean](reports/lts_shorten2__lean__Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.A.md) | shortening candidate | 0 | 0 | 0 | 0.85 | — |
| [lts_shorten2/lean/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.B.lean](reports/lts_shorten2__lean__Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.B.md) | shortening candidate | 0 | 0 | 0 | 0.75 | — |
| [lts_shorten2/lean/mo-215290.A.lean](reports/lts_shorten2__lean__mo-215290.A.md) | shortening candidate | 0 | 0 | 0 | 0.75 | — |
| [lts_shorten2/lean/mo-215290.B.lean](reports/lts_shorten2__lean__mo-215290.B.md) | shortening candidate | 0 | 0 | 0 | 0.60 | — |
| [lts_shorten2/lean/mo-238418.A.lean](reports/lts_shorten2__lean__mo-238418.A.md) | shortening candidate | 0 | 0 | 0 | 0.70 | — |
| [lts_shorten2/lean/mo-238418.B.lean](reports/lts_shorten2__lean__mo-238418.B.md) | shortening candidate | 0 | 0 | 0 | 0.60 | — |
| [lts_shorten2/lean/mo-273402.A.lean](reports/lts_shorten2__lean__mo-273402.A.md) | shortening candidate | 0 | 0 | 0 | 0.80 | — |
| [lts_shorten2/lean/mo-273402.B.lean](reports/lts_shorten2__lean__mo-273402.B.md) | shortening candidate | 0 | 0 | 0 | 0.30 | — |
| [lts_shorten2/lean/mo-328267.A.lean](reports/lts_shorten2__lean__mo-328267.A.md) | shortening candidate | 0 | 0 | 0 | 0.85 | — |
| [lts_shorten2/lean/mo-328267.B.lean](reports/lts_shorten2__lean__mo-328267.B.md) | shortening candidate | 0 | 0 | 0 | 0.70 | — |
| [lts_shorten2/lean/mo-328267.C.lean](reports/lts_shorten2__lean__mo-328267.C.md) | shortening candidate | 0 | 0 | 0 | 0.60 | — |
| [lts_shorten2/lean/mo-358657.B.lean](reports/lts_shorten2__lean__mo-358657.B.md) | shortening candidate | 0 | 0 | 0 | 0.75 | — |

注：“概率”是推荐版本（有修订版时指修订版）首次编译通过的估计值。骨架或片段记为 0；“—”表示只做了自动检查。lts_deep5 第 10–14 号和 lts_deep6 没有做人工逐行核对。
