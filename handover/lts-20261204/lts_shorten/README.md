# Left to Solve：更短证明机会（只读分析）

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

生成时间：2026-12-04 约 16:30（Europe/Oslo）。作者：Grok Bot executor。**所有候选都未编译，标注“待 Codex 编译验证”。**

## 方法

- **长度口径：** `/opt/lefttosolve/open-math-agents/tools/prooflen.py`，只读运行。统计去掉注释和全部空白后的字符数，替换条件是新长度 ≤ 0.95×旧长度，且至少短 20 字符。
- **main 的证明：** 用本地 `git show upstream/main:proofs/<id>.lean` 读取。该 ref 已在本地 fetch 到 2026-12-04 15:16 CET，我没有 fetch。raw.githubusercontent 对本机返回 429，所以没用它。
- **我方证明：** `/opt/lefttosolve/runs/*/*-<id>/` 下 `check.out` 含 ACCEPTED 的 `proof.lean` 或 `proof-after-codex.lean`，且检查时间都晚于文件修改时间。open PR 的内容从本地 ref `origin/oma/<id>` 读出，与本地 ACCEPTED 文件长度一致。
- **Mathlib 名字：** 在检查器缓存的 Mathlib 源码 `/opt/lefttosolve/cache/fc-slot2/.lake/packages/mathlib` 里用 rg 逐一核实。
- **陈述：** 6 个 A 类题在检查器缓存里的陈述（或 reduction）都与今天的 upstream/main 完全相同。
- **没做的事：** 没有运行 lake、lean 或 oma-check，没有改 /opt/lefttosolve 或任何仓库，没有 push，没有发消息。

## 重要更正（影响“关闭 10 个重复 PR”的待决问题）

1. **审计列为“重复、预计 Not merged”的 10 个 PR 里，有 4 个的证明已经比 main 短很多，按 join.ts 的更短证明规则可以替换 main，不该关闭：**
   - #170503 mo-459833，短 62.5%
   - #170536 oeis-a179525，短 64.9%
   - #171598 Weierstrass…R2.H2，短 35.5%
   - #169183 mo-435068，短 10.0%

   这 4 个 PR 开在 12-01，基于旧 main，需要用当前客户端对同一文件重跑 `tools/oma.sh submit`，让 PR 以替换的形式基于 main（CONTRIBUTING 的说法）。
2. **mo-209033 和 mo-349777 今天已被他人合并**（mo-209033：thijsmissiaen；mo-349777：StartupBros #145471），但我方 ACCEPTED 证明更短，分别短 48.2% 和 14.9%。审计里这两题原记为“仍可提交”或“无法判断”，现在应走更短证明通道。
3. **#157502 oeis-a229141**：审计记为“仍有机会”，但今天的 upstream/main 已有该题证明，长 180510。我方长 283683，更长，所以这个 PR 现在成了真正的重复 PR。
4. 审计里“已被他人解出”的 9 题，以及 mo-323746、mo-328267、mo-380373、mo-418594、oeis-a336532：我方本地 ACCEPTED 文件与 main **逐字相同**（prooflen 后的字符串一致）。worker 是在包含 main 证明的 worktree 里直接拿了已有证明，所以本身没有长度优势，只能对 main 的证明做 golf。

## A 类：现成可用。我方 ACCEPTED 证明已满足 5%/20 字符规则，不用改代码

| 题目 | 我方 PR | main 长度 | 门槛 | 新长度 | 缩短 |
|---|---|---|---|---|---|
| [mo-209033](problems/mo-209033.md) | 无（本地 ACCEPTED，未提交） | 27577 | ≤26198 | 14275（现成 ACCEPTED） | −13302（48.2%） |
| [mo-459833](problems/mo-459833.md) | #170503（open，审计列为“重复”） | 44215 | ≤42004 | 16560（现成 ACCEPTED） | −27655（62.5%） |
| [oeis-a179525](problems/oeis-a179525.md) | #170536（open，审计列为“重复”） | 13231 | ≤12569 | 4643（现成 ACCEPTED） | −8588（64.9%） |
| [mo-349777](problems/mo-349777.md) | 无可见我方 PR（run 记录 submitted 却指向 StartupBros 的 #145471） | 2891 | ≤2746 | 2460（现成 ACCEPTED） | −431（14.9%） |
| [WeierstrassCurve.Affine.Rat.weakBSD.R1.H3.R2.H2](problems/WeierstrassCurve.Affine.Rat.weakBSD.R1.H3.R2.H2.md) | #171598（open，GitHub check success） | 106434 | ≤101112 | 68650（现成 ACCEPTED） | −37784（35.5%） |
| [mo-435068](problems/mo-435068.md) | #169183（open） | 9450 | ≤8977 | 8503（现成 ACCEPTED） | −947（10.0%） |

## B 类：结构性缩短候选，不靠改名就过线（候选在 `cand/`，待 Codex 编译验证）

| 题目 | 我方 PR | main 长度 | 门槛 | 新长度 | 缩短 |
|---|---|---|---|---|---|
| [mo-328267](problems/mo-328267.md) | 无（本地 ACCEPTED 是 main 的拷贝） | 408 | ≤387 | 283（候选（未编译）） | −125（30.6%） |
| [mo-215290](problems/mo-215290.md) | 无（本地是 main 的拷贝） | 825 | ≤783 | 705（候选（未编译）） | −120（14.5%） |
| [mo-273402](problems/mo-273402.md) | 无（本地是 main 的拷贝） | 1095 | ≤1040 | 953（候选（未编译）） | −142（13.0%） |
| [mo-238418](problems/mo-238418.md) | 无（本地是 main 的拷贝） | 1650 | ≤1567 | 1511（候选（未编译）） | −139（8.4%） |
| [Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1](problems/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.md) | #157547（open，check success） | 1464 | ≤1390 | 1376（候选（未编译）） | −88（6.0%） |
| [Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1](problems/Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.md) | #157570（open，check success） | 2557 | ≤2429 | 2311（候选（未编译）） | −246（9.6%） |

## C 类：依赖改名的候选（待 Codex 编译验证，有规则风险）

join.ts 写明“Renaming variables or deleting comments is not enough to pass the 5% bar”。下面这些主要靠缩短 lemma 名和假设名、去掉 `private` 才过线，建议先不做，除非用户和 Gatekeeper 明确接受。

| 题目 | 我方 PR | main 长度 | 门槛 | 新长度 | 缩短 |
|---|---|---|---|---|---|
| [mo-285993](problems/mo-285993.md) | 无（我方本地文件或与 main 相同，或更长） | 2397 | ≤2277 | 2236（候选（未编译）） | −161（6.7%） |
| [mo-308007](problems/mo-308007.md) | 无（我方本地文件或与 main 相同，或更长） | 1801 | ≤1710 | 1697（候选（未编译）） | −104（5.8%） |
| [mo-323746](problems/mo-323746.md) | 无（我方本地文件或与 main 相同，或更长） | 1121 | ≤1064 | 1036（候选（未编译）） | −85（7.6%） |
| [mo-358657](problems/mo-358657.md) | 无（我方本地文件或与 main 相同，或更长） | 936 | ≤889 | 834（候选（未编译）） | −102（10.9%） |
| [mo-72688](problems/mo-72688.md) | 无（我方本地文件或与 main 相同，或更长） | 1474 | ≤1400 | 1372（候选（未编译）） | −102（6.9%） |

## D 类：只能靠机械改名过线，不推荐

`_src/renamer.py` 的做法是去掉 `private`，把文件内定义的 lemma 改成短名。用它对 main 的证明试算，只是统计，没有保存候选：

| 题目 | 我方 PR | main | 门槛 | 机械改名后 | 结果 |
|---|---|---|---|---|---|
| mo-426184 | 无 | 18788 | ≤17848 | 17478 | 过线 |
| mo-476575 | 无 | 17482 | ≤16607 | 15654 | 过线 |
| oeis-a354960 | #167066 | 14595 | ≤13865 | 13814 | 过线（余量 51）。我方 PR 文件与 max-otc 已合并的证明逐字相同 |
| mo-380373 | 无 | 43221 | ≤41059 | 37092 | 过线 |
| oeis-a336532 | 无 | 109671 | ≤104187 | 99898 | 过线，但多层 namespace，改名出错的风险高 |
| mo-254963 | #168728 | 27262（disproof） | ≤25898 | 24587；我方 h3 文件改名后为 25681 | 过线。我方现有 27916，更长 |
| oeis-a358359 | #171008 | 11731 | ≤11144 | 10868 | 过线。我方 16821，更长 |
| mo-418594 | 无 | 55911 | ≤53115 | 53872 | 不过线 |

这一类纯属改名，违背规则本意，**不建议提交**。若想走正路，需要真正的结构性 golf，每题要删 900 字符以上，本次没做。

## E 类：没有机会

- **Erdos1052…R2.H4.R1.H4.R2.H2（#157383）：** 我方文件与 main 逐字相同，都是 18272；只靠改名不过线。
- **oeis-a229141（#157502）：** 我方更长。

## 推荐 Codex 先验证的前 3 题

1. **mo-209033**：我方 14275 对 main 27577，短 48.2%。ACCEPTED 在 12-03，最新。这是新提交，要过 Gatekeeper 和用户批准；不在用户已批准的 8+6 题名单里，需要另行批准。
2. **mo-459833（PR #170503）**：16560 对 44215，短 62.5%。只需刷新现有 PR。
3. **oeis-a179525（PR #170536）**：4643 对 13231，短 64.9%。只需刷新现有 PR。

接下来：
- Weierstrass（#171598，文件大，放在内存空闲时）、mo-435068（#169183）、mo-349777。
- B 类里改动最小、把握最大的三题：mo-273402（只改一处）、mo-328267、Erdos R1（#157570，删掉与 R1 重复的定理）。

## 文件

- `problems/<id>.md`：每题一个，共 17 个，含长度、依据、风险、验证步骤和候选全文。
- `cand/<id>.lean`：11 个缩短候选，未编译。
- `_src/`：`locals.py`（找本地 ACCEPTED 文件）、`cmp.py`（对比长度）、`golfstat.py`、`renamer.py`（D 类试算）、`gen_md.py`、`fetch.sh`（raw 抓取，被 429 后已停用）。
