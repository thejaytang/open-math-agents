# lts_deep4：第四批 Left to Solve 深度证明草稿

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

2026-12-04 生成（Europe/Oslo）。**全部未编译**：按要求没有跑 lake/lean，没有改任何 git 仓库，没有 push，没有发消息，也没有调付费 API；h1–h8 worktree 只读。本目录不含任何密钥。

## 本批的结论
1. **根问题池（mo / mse / arxiv 共 420 道未解）已经挖空**。我用脚本做了数值搜索，结果是：
   - mo-306760 到 2e5 只有 24、112、1984、32512；
   - mo-470571、mse-3587363、mo-499750 到 3e5 没有反例；
   - mo-479419 到 2e5 没有素数；
   - mse-3099983 没有见证；
   - arxiv-2603.17434 的 card ≤ 3 到 6 万都成立，但证明需要 Vieta 跳跃加上碰撞论证，太难。
   
   结合其他 agent 的笔记，没有找到适合“短证明”的新根问题。
2. 所以本批转向**无人认领的 reduction 步骤**：每个都有独立 ID、独立计分。简报都是 0 个 agent，没有事件、没有备注，分数大多 62。核心是 **Erdos142 家族**，因为：
   - 已合并的 `R3.lean` / `R42.lean` 第 12–125 行里有一套**已编译**的工具箱（`apFree_iff`、`exists_maximizer`、`card_le_r`、`r_mono`、`r_add_le`、`r_mul_le`，另有 `r_two_le_one`、`two_littleO`）。
   - **凡是祖先链包含 R3 的步骤，可以直接按全名引用（一行 re-export）**；其余的整段复制（见 `KIT142.md`）。
3. **发现两个假命题**：`R8.H2` 和 `R20.H2`（`r k N ≤ r 3 N`，方向写反了）。最小反例 k = 4、N = 3，已穷举验证。
   - 步骤反证目前在 lint 层面**未开放**：`tools/` 下没有 `step-disproofs-enabled` 文件。
   - 官方渠道是提交 false-step review report。这是对外动作，**我没有做**，草稿在 `R01_*.md` 里。

## 文件清单
| 文件 | 内容 |
|---|---|
| `KIT142.md` | 共享附录：R3.lean 第 12–125 行的已编译代码原文、`r_two_le_one` 原文、我推出的 `mul_r_le` / `r_le_of_le_mul`（未编译） |
| `01_erdos142_r2_le_one.md` | R20.H3、R21.H3、R22.H2 |
| `02_erdos142_monotone.md` | R31.H3、R9.H2 |
| `03_erdos142_block_mul.md` | R3.H2.R3.H1.R2.H2.R4.H2、R3.H2.R3.H1.R3.H2.R4.H2、R9.H1.R3.H2 |
| `04_erdos142_N_le_qM.md` | R3.H2.R2.H1.R3.H1、R3.H2.R2.H2.R3.H1、R1.H2.R2.H1.R1.H1.R2.H1、R1.H2.R3.H1.R1.H1.R2.H2.R1.H2.R3.H1 |
| `05_erdos142_ratio.md` | R1.H2.R14.H1（45 分）、R32.H2.R1.H1、R60.H1.R1.H2、R60.H3.R1.H2、R7.H1.R1.H2、R7.H1.R3.H1；含对抗式自审 |
| `06_erdos142_cast_nonneg.md` | R3.H2.R3.H1.R3.H2.R4.H1.R1.H2 |
| `07_erdos142_littleO.md` | R22.H3、R42.H3；含对抗式自审 |
| `08_erdos142_poly_vs_exp.md` | R12.H1.R2.H1.R1.H3；含对抗式自审 |
| `09_erdos142_R32_window.md` | R32.H1.R1.H1.R1.H2、R32.H1.R1.H1.R2.H2；含对抗式自审 |
| `10_erdos1204_log_harmonic.md` | Erdos1204.erdos_1204.parts.i.R1.H1.R1.H1 |
| `11_irrational_e.md` | Irrational.irrational_e_to_e.R1.H1（e 无理，42 分）；含对抗式自审 |
| `12_oeis-a162657_sigma.md` | oeis-a162657.R1.H1.R1.H2、oeis-a162657.R1.H2.R1.H2 |
| `13_mo-476578_R1_H1.md` | mo-476578.R1.H1 |
| `14_erdos39_R2_H1_R1_H2.md` | Erdos39.erdos_39.R2.H1.R1.H2 |
| `R01_erdos142_R8H2_R20H2_FALSE.md` | 两个假命题、反例、反证草稿、review report 草稿；含对抗式自审（自审时抓到并修掉了一个 `omega` 会失败的真漏洞） |
| `_work/` | 草稿区（脚本、简报缓存、`rk_bruteforce.py`），不是交付物 |

共 15 个题目文件（14 组可证 + 1 组假命题）、**30 个可证步骤 ID** 和 2 个假命题 ID。

**对抗式自审**写在 05、07、08、09、11、R01 中（共 6 处，要求至少 5 处），覆盖所有低于 A 的项：09 是 B+，11 是 B，R01 的“能否得分”一项是 D，05 / 08 是 A−，07 的路线 B 是 A−。

## 汇总表
前缀 `E142` 代表 `Erdos142.erdos_142.variants.lower`。编译优先级 P1 最高；冲突风险：高 = 父文件或祖先里已有同名引理，是批量 re-export PR 的典型目标。

| # | 步骤 ID | 分 | 信心 | 编译优先级 | 冲突风险 | 证明方式 |
|---|---|---|---|---|---|---|
| 01 | E142.R20.H3 | 62 | A | **P1** | 中 | 复制已编译的 `r_two_le_one` |
| 01 | E142.R21.H3 | 62 | A | **P1** | 中 | 同上 |
| 01 | E142.R22.H2 | 62 | A | **P1** | 中 | 同上 |
| 06 | E142.R3.H2.R3.H1.R3.H2.R4.H1.R1.H2 | 62 | A+ | **P1** | 中 | `Nat.cast_nonneg` |
| 03 | E142.R3.H2.R3.H1.R2.H2.R4.H2 | 62 | A+ | **P1** | 中–高 | re-export `R3.r_mul_le` |
| 03 | E142.R3.H2.R3.H1.R3.H2.R4.H2 | 62 | A+ | **P1** | 中–高 | 同上 |
| 04 | E142.R3.H2.R2.H1.R3.H1 | 62 | A+ | **P1** | 中–高 | `R3.r_mono` + `R3.r_mul_le` |
| 04 | E142.R3.H2.R2.H2.R3.H1 | 62 | A+ | **P1** | 中–高 | 同上 |
| 02 | E142.R31.H3 | 62 | A | P2 | 低–中 | kit 加一行；或 `csSup_le_csSup` |
| 02 | E142.R9.H2 | 62 | A | P2 | 低–中 | 同上 |
| 03 | E142.R9.H1.R3.H2 | 62 | A | P2 | 低–中 | kit + `r_mul_le` |
| 04 | E142.R1.H2.R2.H1.R1.H1.R2.H1 | 22 | A | P2 | 低–中 | kit |
| 04 | E142.R1.H2.R3.H1.R1.H1.R2.H2.R1.H2.R3.H1 | 1 | A | P4 | 低 | kit（只有 1 分） |
| 05 | E142.R1.H2.R14.H1 | **45** | A− | **P2** | 低–中 | kit + `mul_r_le` + k≤1 / M=0 分支 |
| 05 | E142.R32.H2.R1.H1 | 62 | A− | P2 | 低–中 | 同上 |
| 05 | E142.R60.H1.R1.H2 | 62 | A− | P2 | 低–中 | 同上 |
| 05 | E142.R60.H3.R1.H2 | 62 | A− | P2 | 低–中 | 同上 |
| 05 | E142.R7.H1.R1.H2 | 62 | A− | P2 | 低–中 | kit + `mul_r_le` |
| 05 | E142.R7.H1.R3.H1 | 62 | A− | P2 | 低–中 | 同上 |
| 07 | E142.R42.H3 | 62 | A+ | P1（先查 PR） | **高** | re-export `R42.two_littleO` |
| 07 | E142.R22.H3 | 62 | A | P2 | 低–中 | 复制 R20 里已编译的 `hc` 子块 |
| 10 | Erdos1204.erdos_1204.parts.i.R1.H1.R1.H1 | 17 | A | P2 | 低 | `log_add_one_le_harmonic` / 初等归纳 |
| 08 | E142.R12.H1.R2.H1.R1.H3 | 62 | A− | P3 | 低 | `tendsto_pow_const_div_const_pow_of_one_lt` |
| 09 | E142.R32.H1.R1.H1.R1.H2 | 62 | B+ | P3 | 低 | `Nat.log 2` 窗口 + 多项式比指数 |
| 09 | E142.R32.H1.R1.H1.R2.H2 | 62 | B+ | P3 | 低 | 同上 |
| 11 | Irrational.irrational_e_to_e.R1.H1 | 42 | B | P3 | 低–中 | 阶乘截断 + `Real.exp_bound'` |
| 13 | mo-476578.R1.H1 | 26 | A+ | P3（先查 PR） | **高** | re-export `h1_proof` |
| 14 | Erdos39.erdos_39.R2.H1.R1.H2 | 24 | A+ | P3（先查 PR） | **高** | re-export `envelope_subexponential` |
| 12 | oeis-a162657.R1.H1.R1.H2 | 11 | A+ | P4（先查 PR） | **高** | re-export `R1.sigma_eq` |
| 12 | oeis-a162657.R1.H2.R1.H2 | 11 | A+ | P4（先查 PR） | **高** | 同上 |
| R01 | E142.R8.H2 / E142.R20.H2 | — | 数学 A / 得分 D | 不编译 | — | **假命题**；步骤反证未开放 |

## 冲突检查的局限（如实说明）
- 只做了一次 GitHub 搜索（open PR 中含 `erdos_142.variants.lower` 的有 23 个）。没有一个 PR 标题包含上表的 ID，但大多数 PR 标题并不写 ID。
- **#171740**（“nine Erdos142 chain steps re-exporting prove_H1”，外加 mo-207236.R1.H1 等）和 **#170942** 的文件列表没拉到（API 返回空，或被限流），所以无法排除它们覆盖了表中“高”风险的 re-export 项。
- **#180040** 是 4 个 R42 / R1 步骤，具体 ID 未知。
- **#45962** 是 OpenAI 整题记录式证明，不是 checker 能收的大小。如果被接受，Erdos142 根题直接关闭，所有步骤可能失去意义。这是全家族的系统性风险。
- 另有一批 Salofe 在 11-28 提交、尚未合并的步骤 PR，它们的 ID 与本批不重合（按标题判断）。
- **建议 Codex 提交前对每个 ID 跑一次** `gh pr list --search <ID> --state open`（或查 PR 的 files），再提交。

## 编译前提示（给 Codex）
- 证明文件第一行必须是 `import OMAReductions.R_<reduction stem 中点号换成下划线>`（`tools/lint.py:172` 的 `module_of`），后面只能 import Mathlib。
- 文件里必须恰好有一个 `theorem OMA.solution : OMA.R_<…>.H<k> := …`。
- 不能出现 `sorry` / `axiom` / `native_decide` / 双引号字符 / `#` 命令；引理可以用 `private`。本目录所有 Lean 块都没有双引号。
- 复制 kit 时，建议给 6 个引理都加 `private`，并删掉没用到的引理，以缩短文件（lint 要求后来的重复提交必须短 ≥5% 且 ≥20 字符）。
