# lts_deep6：Erdos1052 / 101 / 470 / 647 / Irrational 的 23 个化归步骤证明草稿（批次 6）

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

生成时间：2026-12-04 19:1x（Oslo 时间）。数据来源：本地 `upstream/main`。开工时的提交是 `8a5995342b`（17:11 UTC，即 18:11 Oslo）；收尾复查时它已被别的进程更新到 `9c5c6dba9a`（18:04 UTC，即 19:04 Oslo），**我没有做任何 fetch**。在 `9c5c6dba9a` 上逐个复查过：23 个步骤**全部仍然没有 proof 文件**，reduction 文件都在。

**状态：全部未编译、未提交、未发消息、未调用付费 API、未改动任何 git 仓库。** Lean 代码都是草稿，Mathlib 引理名都用 `rg` 在 checker 用的 Mathlib（`/opt/lefttosolve/cache/fc-slot2/.lake/packages/mathlib`，Lean 4.33.1）里核对过，并写明了 `file:line`。

## 文件清单
| 文件 | 内容 |
|---|---|
| `README.md` | 本文件 |
| `KIT1052.md` | 两套已编译过的“单位因子和 = Π(1+p^e)”工具代码。KIT-A 来自 R1 第 44–165 行；KIT-B 来自他人已合并的自包含 proof。供祖先链里没有公开引理的步骤复制 |
| `01_erdos1052_mersenne_qr.md` | 5 个步骤共用一个核心：p ≡ 7 (mod 8) 的素数 p 不整除 2^a+1（二次剩余第二补充律 + Euler 判别法） |
| `02_erdos1052_v2_pow_add_one.md` | v₂(p^e+1) ≤ (e 奇 ? v₂(p+1) : 1) |
| `03_erdos1052_p5mod8_fourth_power.md` | p ≡ 5 (mod 8) 且 4 \| e 时，p ∤ 1+x^e |
| `04_erdos1052_UP_iff_prod.md` | IsUnitaryPerfect ↔ 0<n ∧ Π(1+p^e)=2n，7 个步骤，按祖先分 4 种模板 |
| `05_erdos1052_card_le_v2_add_two.md` | #素因子 ≤ v₂(n)+2（Subbarao–Warren） |
| `06_erdos1052_UP_prod_R3chain.md` | 2 个祖先链没有可用引理的乘积公式步骤（需复制 KIT） |
| `07_erdos101_cubic_unique_factor.md` | 次数 ≤ 3 的多项式最多只有一个非线性不可约因子 |
| `08_erdos470_identity.md` | ℤ 上的因子对恒等式 |
| `09_erdos470_odd_subset_sum.md` | 奇数的任何因子子集之和都不等于 2 |
| `10_erdos647_divisor_count_list.md` | d(u·ΠL) ≤ 2^{\|L\|}·d(u) |
| `11_erdos647_lim_ciSup.md` | 有限 iSup 不小于任一项（一行） |
| `12_irrational_e_plus_pi_criterion.md` | 逼近判据推出 Irrational(e+π) |
| `_work/` | 只留 3 个小型数值检验脚本（check_v2.py、check470.py、check647.py），其余临时文件已清理 |

## 步骤总表（23 个，合计 842 分）
“PR”列是 18:4x–18:5x（Oslo）用 `gh search prs` 查到的 open PR 数。每个步骤简报的 “Agents on it now” 都是 0。

| # | 步骤 ID | 分 | 信心 | PR | 文件 |
|---|---|---|---|---|---|
| 1 | `Erdos1052.erdos_1052.R13.H3.R1.H1` | 69 | A | 2 | 04a |
| 2 | `Erdos1052.erdos_1052.R10.H2.R1.H1.R1.H1` | 69 | A− | 3 | 04b |
| 3 | `Erdos1052.erdos_1052.R2.H2.R11.H2.R2.H1.R1.H1` | 39 | A− | 2 | 01a |
| 4 | `Erdos1052.erdos_1052.R2.H2.R10.H2.R3.H1.R1.H1` | 39 | A− | 1（另有 batch PR #174628 已合并，但合并时把这个文件丢掉了） | 01b |
| 5 | `Erdos1052.erdos_1052.R2.H2.R10.H1.R2.H1.R2.H1` | 39 | A− | 2 | 01c |
| 6 | `Erdos1052.erdos_1052.R2.H2.R6.H1.R1.H1.R2.H1` | 39 | A− | 2 | 01d |
| 7 | `Erdos1052.erdos_1052.R2.H2.R9.H2.R2.H1.R2.H1` | 39 | A− | 2 | 01e |
| 8 | `Erdos1052.erdos_1052.R1.H2.R4.H1.R2.H2.R1.H1` | 39 | A | 2 | 04c |
| 9 | `Erdos1052.erdos_1052.R1.H2.R5.H3.R1.H1.R1.H1.R1.H1` | 39 | A | 1 | 04d |
| 10 | `Erdos1052.erdos_1052.R1.H2.R6.H3.R3.H2.R1.H1` | 39 | A | 1 | 04e |
| 11 | `Erdos1052.erdos_1052.R3.H2.R14.H2.R2.H1.R1.H1.R1.H1` | 39 | A | 1 | 04f |
| 12 | `Erdos1052.erdos_1052.R3.H2.R14.H2.R2.H1.R1.H2.R1.H1` | 39 | A | 2 | 04g |
| 13 | `Erdos1052.erdos_1052.R3.H2.R14.H3.R1.H1.R1.H1.R1.H1` | 39 | B+ | 1 | 06b |
| 14 | `Erdos1052.erdos_1052.R3.H2.R14.H2.R3.H3.R2.H3` | 39 | B+ | 1 | 02 |
| 15 | `Erdos101.erdos_101.R1.H2.R4.H2.R2.H2.R1.H3` | 45 | B+ | 2 | 07 |
| 16 | `Irrational.irrational_e_plus_pi.R1.H1` | 45 | B+ | 5 | 12 |
| 17 | `Erdos470.erdos_470.parts.i.R2.H2.R1.H1` | 39 | A | 4 | 08 |
| 18 | `Erdos647.erdos_647.R3.H1` | 30 | A− | 3 | 10 |
| 19 | `Erdos1052.erdos_1052.R2.H1.R2.H1.R4.H3.R1.H3.R1.H2` | 19 | A− | 3 | 05 |
| 20 | `Erdos1052.erdos_1052.R3.H2.R1.H2.R3.H3.R2.H2.R2.H2` | 19 | B+ | 1 | 06a |
| 21 | `Erdos470.erdos_470.parts.i.R2.H2.R3.H1` | 19 | A | 2 | 09 |
| 22 | `Erdos647.erdos_647.variants.lim.R2.H1` | 11 | A | 2 | 11 |
| 23 | `Erdos1052.erdos_1052.R2.H1.R2.H2.R1.H1.R4.H3.R1.H1` | 9 | A− | 3 | 03 |

信心定义：
- **A**：与已编译代码同构，或者只用到基础 tactic，预计一次编译通过。
- **A−**：预计最多改 1 处。
- **B+**：数学没有问题，但有 2–3 个点要看编译输出再改一行。
- 没有 C 或 D：选题时已经剔除了看不清的步骤。

**假命题**：没有发现。对 02、03、08、10 做了数值穷举或随机检验（脚本在 `_work/`），05、07、12 做了手工边界检查，都没有反例，所以不需要反证草稿。

## 编译优先级（分值 × 信心 ÷ 拥挤度）
1. **04a `R13.H3.R1.H1`（69）和 04b `R10.H2.R1.H1.R1.H1`（69）**。分值最高；04a 与已合并的 971 字节证明结构相同。04b 要内联 `sum_nbij'`（代码逐字来自已编译的 R10.H2.R1 第 177–184 行）。
2. **01 QR 核心族（5 × 39 = 195）**。写好一个 15 行的私有引理，5 个文件只换胶水部分。01b 有一次被合并时丢掉的旧 PR，值得先编译、尽早提交。
3. **04c/d/e/f/g iff（5 × 39）**。模板几乎可以复制粘贴，难点只在抢先风险。
4. **07 Erdos101 H3（45）**。数学很短；风险集中在 MvPolynomial 的 UFD 实例链能否解析，编译一次就能确认。
5. **02 v₂ 界（39）和 06b（39）**。只有 1 个 open PR，竞争最小。02 的路线 B（对 k 归纳）比 A 更稳。

其后依次是：10（30），05（19），09（19），06a（19），08（39，但有 4 个 PR），12（45，但有 5 个 PR），11（11），03（9）。

## 抢先风险说明
- 合并积压很大，几乎每个容易的步骤都已有 1–5 个 open PR。后提交的证明必须比已有的短 **≥5% 且 ≥20 字符**。
- **提交前必须**：
  1. 先 `git fetch`，确认 `proofs/<id>.lean` 仍然不存在（这一步由上层执行，本批没有 fetch）；
  2. `gh pr list --search <id>` 查看已有 PR 的长度和 CI 状态；
  3. 如果已有 PR 的写法与我们相同且 CI 通过，就放弃该步骤。
- 04 的 T1 模板已经接近最短，很难再短 5%。11 的路线 B（约 120 字符）可能比对手的路线 A 短约 30 字符。

## 对抗式自审记录（要求至少 6 个 B 档或以下的步骤）
B 档（B+）共 6 个步骤，**全部做了**对抗式自审并据此修订：
1. 02：反例穷举；偶数分支的 omega 处理不了非线性项，改为 `Nat.dvd_add_right`；路线 B 原来是带 sorry 的占位，重写成完整的归纳证明。
2. 06a：检查从 R1 命名空间搬到根命名空间后，名字解析和 private 互相引用是否正常。
3. 06b：检查祖先里的 private 同名引理会不会与我们的根命名空间引理冲突；删掉用不到的 `prod_primeFactors_pow_self`。
4. 07：检查 Associated 的方向、实例链、真值；路线 B 改用 `right_ne_zero_of_mul`。
5. 12：检查 q = 0、分母选取、cast 链；路线 B 的结尾改用 nlinarith 并补上 h6。
6. 13（即 06b）和 20（即 06a）共用 KIT，已按两个步骤分别计入上面第 2、3 条。

另外对 A− 级的 01（Fact 冲突、p/2 奇偶、#174628 来历、私有名冲突 → 改名为 `qr7_*`）、03（e = 0、x ≡ 0、穷举）、05、10 也做了自审。

## 其他注意事项
- proof 文件规则（来自 deep4 README）：
  - 第一行 `import OMAReductions.R_<stem 中的 . 和 - 换成 _>`，之后只允许 import Mathlib；
  - 恰好一个 `theorem OMA.solution`；
  - 禁止 sorry、axiom、native_decide、双引号和 `#` 命令；
  - 允许 private 引理。
  - 本批所有草稿都已按这些规则自查：没有双引号，02 文件里早先的 sorry 已删除。
- **#174628 的来历**：这是一个 batch PR，2026-12-03 01:36（Oslo）合并，PR 文件列表里有 01b 的 proof，但合并提交 `fb88ce80` 的树里没有这个文件。推测合并时被过滤掉了（编译、lint 或重复检查没通过），因此 01b 仍然开放。
- 祖先模块会被传递 import，所以公开引理可以用全名 `OMA.R_<stem>.<name>` 引用；private 引理不能引用（06 的情况就是这样）。
- 各 md 中提到的 `_work/red/*.lean`、`_work/kit_r1_core.lean` 等是祖先 reduction 的临时副本，已按 inode 提醒删除。需要时可以用只读命令重建：`git -C /opt/lefttosolve/open-math-agents show upstream/main:reductions/<stem>.lean`。
