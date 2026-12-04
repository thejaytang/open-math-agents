# LTS 更短证明 第二轮（静态设计，**全部未编译**）

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

生成：2026-12-04 约 17:55（Europe/Oslo）。作者：Grok Bot executor。
约束遵守情况：只读 + 只写本目录；没有运行 lake/lean/oma-check，没有改任何 git 仓库，没有 push，没有发消息。`tools/prooflen.py` 只做读取计算。
规则：新长度 ≤ 0.95×main 且至少短 20 字符（`tools/prooflen.py`）。**不靠改变量名**；靠改名才过线的归入 C 类，不推荐。

## 一、结果一览（长度全部由 prooflen.py 实测）

| 题目 | main | 门槛 | 版本 → 长度（缩短） | 不靠改名？ |
|---|---|---|---|---|
| mo-328267 | 408 | ≤387 | A 274（32.8%）· B 258（36.8%）· C 186（54.4%） | 是 |
| mo-215290 | 825 | ≤783 | A 674（18.3%）· **B 459（44.4%）** | 是 |
| mo-273402 | 1095 | ≤1040 | A 883（19.4%）· B 880（19.6%） | 是 |
| mo-238418 | 1650 | ≤1567 | A 1446（12.4%）· B 1335（19.1%） | 是（去 `private` 不算改名，见 problems/mo-238418.md） |
| Erdos R2…R3.H2.R1.H1（#157547） | 1464 | ≤1390 | A 1319（9.9%）· B 1178（19.5%） | 是 |
| Erdos R1…R1.H2.R1.H1（#157570） | 2557 | ≤2429 | A 1869（26.9%）· B 1659（35.1%） | 是 |
| mo-358657（原 C 类） | 936 | ≤889 | B 868（7.3%）；旧候选 834 靠改名 | **新版本不靠改名** |
| mo-308007（C） | 1801 | ≤1710 | fixed 1684（6.5%）；不改名只有 1755，**不过** | 否 |
| mo-285993（C） | 2397 | ≤2277 | 旧候选 2236；不改名只有 2360，**不过** | 否 |
| mo-323746（C） | 1121 | ≤1064 | 旧候选 1036；不改名只有 1081，**不过** | 否 |
| mo-72688（C） | 1474 | ≤1400 | 旧候选 1372；不改名只有 1454，**不过** | 否 |

每题的版本 A 是“保守、最可能一次编译过”，B（和 C）是“更激进、更短、风险更高”。

## 二、静态审阅发现的问题（旧 `lts_shorten/cand/`）
1. **mo-215290 旧候选会编译失败**：`IsLocalization.Away.isDomain g` 的 `S` 是显式参数（`Away/Basic.lean:200` 起 `variable (S)`），旧 README 说“隐式”是错的。已改用 `Localization.Away.isDomain g`（同文件 619 行）。
2. **mo-308007 旧候选会编译失败**：`mapped` 里 `exact ih.symm` 作用在 `Relation.EqvGen` 的构造子 `symm x y`（x y 显式）上，点记法无法填前面的显式参数。已改成 `exact .symm _ _ ih`。
3. 其余旧候选的引理名全部在本地 Mathlib 里存在（用 `namecheck.py` 按“全名索引”核对，不是只匹配最后一段；见 `work/namecheck_all.txt`）。`to_additive`/`to_dual`/`to_fun` 生成的名字（`add_zero`、`map_sub`、`iteratedDeriv_fun_add`、`Set.mem_Ioi` 等）靠属性反查确认。
4. C 类 5 题（mo-285993、308007、323746、72688、358657）：只保留结构性改动后都**达不到门槛**（差 17–83 字符），旧候选靠的是改名；见各自 md。mo-358657 另外找到不改名的合并写法，过线。
5. 旧候选 Erdos R1 只删了重复的 `prod_eq_two_mul`（2311）；这次把两个辅助定理并入主定理，到 1869/1659。

## 三、给 Codex 的编译清单（按 预估成功率 × 缩短率 排序）
成功率是我读源码后的主观估计。每题先编译“首选”，失败按 md 里的退路改，再编译“备选”。

| # | 题目 | 首选 | 缩短率 | 估计成功率 | 得分 | 备选/退路 |
|---|---|---|---|---|---|---|
| 1 | mo-328267 | A | 32.8% | 0.80 | 0.26 | B（0.65）、C（0.45）；`noncomm_ring` 失败时用 `by rw [Matrix.add_mul]; abel` |
| 2 | mo-215290 | B | 44.4% | 0.55 | 0.24 | A（0.80，缩短 18.3%）；B 失败先加回 Finite 的 have |
| 3 | Erdos R1（#157570） | A | 26.9% | 0.65 | 0.17 | B（0.40，缩短 35.1%） |
| 4 | mo-273402 | A | 19.4% | 0.85 | 0.165 | B 只多省 3 字符，不必编译 |
| 5 | Erdos R2（#157547） | B | 19.5% | 0.50 | 0.10 | A（0.80，缩短 9.9%，仍过线余量 71） |
| 6 | mo-238418 | A | 12.4% | 0.70 | 0.087 | B（0.45） |
| 7 | mo-358657 | B | 7.3% | 0.75 | 0.055 | 余量只有 21 字符 |
| — | mo-308007 | fixed | 6.5% | 0.60 | 0.04 | 依赖改名，不建议 |
| — | mo-285993 / mo-323746 / mo-72688 | — | — | — | — | 依赖改名，不建议编译 |

**前 5 条编译优先建议**
1. **mo-328267 A**（`lean/mo-328267.A.lean`，274 对 408）：改动最小，引理 `Matrix.nonsing_inv_mul_cancel_left` 已核对；失败再试 B、C。
2. **mo-215290 B**（`lean/mo-215290.B.lean`，459 对 825，缩短 44%）：赢面最大；若失败，A（674）几乎一定能过。一定要用修订版（旧候选有编译错误）。
3. **Erdos R1 A**（`lean/Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.A.lean`，1869 对 2557）：并入两个辅助定理；成功后是刷新 open PR #157570。
4. **mo-273402 A**（`lean/mo-273402.A.lean`，883 对 1095）：主要是 `hasFDerivAt_prodMk_left` 替换。
5. **Erdos R2 B**（`lean/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.B.lean`，1178 对 1464）：失败改 A（1319）；成功后是刷新 open PR #157547。

提交一律还要过 Gatekeeper 和用户批准；这些题不在已批准的 8+6 名单里。

## 四、mo-349777 “已提交”记录
见 `problems/mo-349777.md`。**没有我方 PR**：所有 `result=submitted` 都指向 StartupBros 的 #145471，而 `submit.out` 明确写了 “left out proofs/mo-349777.lean … send yours again”；w4 的结果是 `submit-failed`，没有 `oma/mo-349777` 分支。另外有 3 份互不相同的本地 ACCEPTED 证明（2460 / 2698 / 2719，均过 main 2891 的门槛），但 `check.out` 没记录被检文件，提交前需对确切文件重跑 oma-check。

## 五、文件清单
- `README.md`：本文件。
- `problems/<id>.md`：11 个（6 个 B 类 + 5 个 C 类）+ `mo-349777.md`。
- `lean/`：本轮所有 .lean 版本（`<id>.A/B/C.lean`、`mo-308007.fixed.lean`、`mo-358657.B.lean`）。
- `cand_revised/`：11 个旧候选的修订版。`<id>.lean` = 建议先编译的保守版（B 类取 A）；`<id>.alt.lean` = 激进版；`mo-328267.alt2.lean` = C；`mo-308007.lean` = 修复版；`mo-358657.lean` = 不改名新版本；`mo-285993/323746/72688.lean` = 旧候选原样（审阅未发现编译错误，但靠改名）。
- `main/`：各题 upstream/main 上的证明（本地 `git show upstream/main:proofs/<id>.lean`，ref 是 12-04 15:16 CET 抓的）。
- `stmt/`：检查器缓存里的陈述。
- 工具（只读）：`plen.sh`（调 prooflen.py）、`mkindex.py`（扫本地 Mathlib/core 建全名索引 → `work/index.txt`）、`namecheck.py`（按索引核对标识符，`open` 与 `to_additive` 等都处理）。
- `work/`：索引、长度表 `lengths.json`、`namecheck_all.txt`、`struct/`（不改名的结构性版本，用于判断 C 类能否过线）。

## 六、没做 / 局限
- 没有编译；成功率是估计。静态核对只能证明“名字存在、签名对得上”，不能证明 `simp`/`omega`/`positivity` 一定收尾，每个 md 里写了退路。
- 没有对 C 类 5 题再找真结构缩短（差 17–83 字符），只给出差距。
- 没有读 `LTS_pr_audit.md` 全文，只读了和 mo-349777 相关的行。
