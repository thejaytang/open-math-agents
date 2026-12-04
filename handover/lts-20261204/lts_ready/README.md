# LTS 提交就绪清单：本地 ACCEPTED 但我方没有 PR 的证明

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

- 生成时间：2026-12-04 约 19:40（Europe/Oslo）。作者：Grok Bot executor。
- **只读。** 我没有建、评论或改任何 PR，没有 git fetch、pull 或 push，没有改 `/opt/lefttosolve` 和任何 worktree，也没有发消息。`gh` 只用了 GET。只在本目录写了文件，临时文件都在 `_work/`。
- 数据时点（都是 Europe/Oslo 时间）：
  - 本地 `upstream/main`：`73aa1f8`，提交时间 12-04 18:54。这个 ref 是别人 fetch 的，不是我。
  - 我方 PR 列表：GitHub 搜索，19:0x 读取，共 19 个，全部 open。
  - 合并器的“最早 open PR”列表：`/api/pending?view=earliest`，asOf 19:01:48。
  - 题目 API：`/api/problems/<id>`，19:1x 读取。
  - 被拒但仍 open 的 PR：`/api/pending?handle=<h>&view=open-rejections`，19:2x 读取。
  - GitHub 标题搜索：19:1x 读取。中途遇到过几次 429，重试后都取到了，只有一个文件没取到，见 §5。

## 0. 结论

| 类别 | 数量 | 题目 |
|---|---|---|
| **可提交**：已在用户批准的名单里，main 上没有证明，合并器列表里没有更早的竞争 PR，文件干净 | **7** | mo-207466、mo-365392、mo-264952、mo-88382、mo-158437、mo-402900、mse-2494916 |
| **需用户批准** | **5** | mo-326694（首解，新题）、mo-306940（更短证明）、mo-349777（更短证明）、oeis-a294472（已批准，但要绕过客户端的排队检查）、mo-209033（更短证明，**有署名风险，不建议**） |
| **放弃或等待**：有更早更短的竞争 PR，或者文件是别人的证明 | **7** | mo-459972、oeis-a117351、mo-460685、mo-374419、mo-396643、mo-427112、mo-462200 |
| **已被他人解决**：我方文件和 main 相同或更长，或者缩短不够 5% 加 20 字符 | **16** | 见 §3 |

一共核了 35 个题。扫描范围是 `/opt/lefttosolve/runs/*/*/`，条件是 `check.out` 有一行以 `ACCEPTED:` 开头，或者 `result=accepted/submitted`，然后去掉我方已有 PR 的题。

**三个最重要的新发现**

1. **oeis-a117351 不能提交。** 我方 ACCEPTED 的文件在 prooflen 口径下和 mariebks 的 fork 文件逐字相同。那个文件是 `mariebks/open-math-agents@4e785f17:proofs/oeis-a117351.lean`，从没被合并，文件里还写着 `Credit: @mariebks`。这题在已批准的 8 题里，但以我方名义提交就是把别人没交的证明当成自己的。join.ts 还写明 “Never put someone else's handle in a file”。
2. **mo-459972 不要提交。** Codex 17:25 试图提交的那个 w2 文件和 manolosake fork 里的文件逐字相同，文件写着 `Source: …manolosake…`。另外 fisherTURBOSACADO 的 #163891 更早，也更短（3687 对我方最短 4324），所以本来就会排在我们前面。我方 helper h1 和 h12 各有一份独立证明，相似度只有 0.24 和 0.26，但都比 #163891 长。
3. **原审计列的竞争 PR 大多已经失效。** mo-158437、mo-207466、mo-264952、mo-365392、mo-402900、mse-2494916 在 GitHub 上看到的他人 open PR，比如 marcusbuffett 的 #124253、#128212、#126038，yhay81 的 #136337、#106475，xor2k 的 #119955，dogaozden 的 #95553，在站点的 open-rejections 里全部是 `state=rejected`，合并器的 earliest 列表也不再列它们。所以这 6 题现在没有有效的竞争者。数据在 `_work/rejections.json` 和 `_work/earliest_now.json`。

## 1. 主表

列说明：
- “长度”是 `tools/prooflen.py` 的计数，取自 upstream/main 里的版本。
- 替换门槛是新长度 ≤ 0.95×旧长度，并且至少短 20 字符。
- “已批准”这一列是**推断**，依据见 §4。
- 所有建议的文件都查过：没有 sorry、admit、axiom、native_decide、`decide := true`、unsafe、extern、macro、`#` 命令、attribute、opaque、IO，也没有双引号。gitleaks dir 扫描结果是 clean。只有一个 `theorem OMA.solution` 或 `OMA.disproof`，import 是对应的 `OMAStatements.S_<id>`。

| 题目 | 状态（main / 站点 solution） | 竞争 PR（合并器最早列表；GitHub 其他） | 长度对比（我方建议文件 vs main / 竞争） | 已批准？ | 风险 | 建议动作 |
|---|---|---|---|---|---|---|
| mo-207466 | main 无；solution null | earliest：无。GitHub：marcusbuffett #128212 已 rejected；4 个 [batch] 不含该证明 | 681（main 无） | 是（8 题） | 低。fork 上已有 `oma/mo-207466` 分支（16:06 推送），之前 PR 创建报 502 | **可提交**：重跑 `tools/oma.sh submit mo-207466` 就能恢复 |
| mo-365392 | main 无；null | earliest：无。marcusbuffett #126038 已 rejected | 4027（h9，最短）；Codex 准备的 w4 是 4735 | 是（8 题） | 低。15:52 推送被 GitHub 端 `commit_refs_rules` 拒绝，是服务端错误，fork 上没有分支 | **可提交**：重试 |
| mo-264952 | main 无；null | earliest：无。xor2k #119955 已 rejected | 14447（h3，最短）；Codex 准备的 w3 是 17423 | 是（8 题） | 低。这题是 disproof；文件 20 KB | **可提交** |
| mo-88382 | main 无；null；陈述 #137083 已合并 | earliest：无。weizj99 [batch] #187233 不含该证明 | 5850（h1，最短）；Codex 准备的 w2 是 7737 | 是（6 题） | 低 | **可提交** |
| mo-158437 | main 无；null | earliest：无。marcusbuffett #124253、yhay81 #106475 都已 rejected；5 个 [batch] 不含该证明 | 1019（h11，最短；另有 1125、1303） | 是（6 题） | 低到中。worker 曾向 desk 报过 solved-elsewhere（Brualdi–Schneider 的 Schur 恒等式），站点可能标成“已知结果的形式化” | **可提交** |
| mo-402900 | main 无；null | earliest：无。yhay81 #136337 已 rejected | 664（h14，最短；另有 1204） | 是（6 题） | 低到中。desk 在 12-03 曾回 410 settled，但 main 和 API 都没有解 | **可提交** |
| mse-2494916 | main 无；null | earliest：无。dogaozden #95553 已 rejected；Heroic297 [batch] #189081 不含该证明 | 2333（h4，最短） | 是（6 题） | 低到中。同 mo-158437，曾报 solved-elsewhere（Vavpetič Thm 2.10）；文件里有 `set_option maxRecDepth 4096 in`，lint 允许 | **可提交** |
| mo-326694 | main 无；null；陈述 #143403 已合并 | earliest：无。2 个 [batch] 不含该证明 | 1134（w2，唯一） | **否**（12-04 11:06 才 ACCEPTED，晚于审计） | 低。fork 上已有 `oma/mo-326694` 分支，PR 创建时 GraphQL 报错 | **需用户批准**（首解，45 分） |
| mo-306940 | main 有：faddat #150289 的 **disproof**，5132 | earliest：joaonevess #160383，5452，比 main 还长，预计判 not shorter。ssepic #164393、marcusbuffett #117894 不在列表里 | **4711**（h3）对 5132：短 421 字符（8.2%），门槛 ≤4875 | 否 | 中。客户端看到 #160383 在前，会把我们的文件留下不发（left out）。要么等它被拒，要么用户批准 `OMA_ORDER_CHECK=0`。我方 disproof 和 main 的相似度 0.235，是独立写的 | **需用户批准**（更短证明，只拿 shortest-proof 记录，首解仍归 faddat） |
| mo-349777 | main 有：StartupBros #145471，2891 | earliest：**faddat #168867，2696**，本身比 main 短 6.7%，可能先替换 main。jonradoff #145493、Laren-Hagen #148690、MattGaiser [batch] #187271 不在列表里 | **2460**（h15/20261204T001739）。对 main 短 431（14.9%）；如果 faddat 的先合并，门槛变成 ≤2561，我方仍短 236（8.8%）。另外三份 2698、2719、2931 在 faddat 合并后都不过线 | 否 | 中。客户端同样会 left out，要等 #168867 判决或批准 `OMA_ORDER_CHECK=0`。check.out 核实情况见 §2 | **需用户批准**（只用 2460 那一份） |
| oeis-a294472 | main 无；null。已有 Air-crypto 的 reduction R1，两个 step 都没解 | earliest：**l0rinc #161973**（11-30），20117 | 18793（w2）对 #161973 短 1324（6.6%），门槛 ≤19111 | 是（6 题） | 中。客户端会 left out。#161973 如果被合并，我方只能走更短证明；如果被拒，我方就是首解。文件有 `maxHeartbeats 0`、`maxRecDepth 100000`，lint 允许 | **需用户批准**：等 #161973 判决，或批准 `OMA_ORDER_CHECK=0` |
| mo-209033 | main 有：thijsmissiaen #147337，27577 | earliest：Sebastian-J-U #146912，20971。bufoproover #164921 也 open | 14275（w1）对 main 短 48.2%；如果 #146912 先合并，门槛 ≤19922，仍短 | 名单里有，但批准时它还是首解；现在 main 已有证明，变成了更短证明替换 | **高（署名）**。文件写着 `Proof adapted from @Aryan-Poonacha, …pull/97296`，和 Aryan 关闭未合并的 PR 文件相似度 **0.901**，而 Aryan 的版本更短（12308）。文件里放了他人 handle，违反 join.ts | **需用户批准，我建议放弃**。真要交，至少删掉 handle 行并在 PR 里说明来源，GK 要专门判断 |
| mo-459972 | main 无 | earliest：fisherTURBOSACADO #163891，**3687**。jeanfw、derdennis123 在其后 | w2 4324 是 manolosake 文件的拷贝；h1 4480、h12 4523 是独立证明 | 是（8 题） | **高（署名）**，而且排在后面 | **放弃**。如果 #163891 等被拒，再考虑交 h1，不要交 w2 |
| oeis-a117351 | main 无。站点有 step `oeis-a117351.R1.H1` | earliest：无 | 137557，和 mariebks fork 文件**逐字相同** | 是（8 题） | **高（署名/抄袭）**；文件 204 KB，CI 限制也有风险 | **放弃**，告诉用户批准名单里这一题不该交 |
| mo-460685 | main 无 | earliest：yhay81 #181822，**1289**；cdev9 #181840 其后 | 我方最短 1890，更长 | 是（6 题） | #181822 合并后我方不过线 | **放弃/等待**：只有 #181822 和 #181840 都被拒才交 |
| mo-374419 | main 无 | earliest：harryxo #135529，1473 | 2822，更长 | 否 | 同上 | **放弃/等待** |
| mo-396643 | main 无 | earliest：mr-lock #182809，2436 | 2839，更长 | 否 | 同上 | **放弃/等待** |
| mo-427112 | main 无 | earliest：faddat #164638，7916 | 8208，更长 | 否 | 同上 | **放弃/等待** |
| mo-462200 | main 无 | earliest：MattGaiser #158439，3358 | 4495，更长 | 否 | 同上 | **放弃/等待** |

补充：mo-374419、mo-396643、mo-427112、mo-462200、mo-306940、mo-349777 这 6 题的 run 记录写着 `result=submitted <PR 链接>`，但链接都是**别人的 PR**（harryxo、mr-lock、faddat、MattGaiser、faddat、StartupBros）。我方都没有提交过。原因是 helper 把客户端 “left out … already has it waiting in #N” 输出里的链接当成了自己的。

## 2. mo-349777：check.out 到底检查了哪个文件

结论：**h15/20261204T001739 的 check.out（01:06:00，slot 2，ACCEPTED）检查的就是同目录的 `proof.lean`。** 这份文件 sha256 前缀 `f4e4c385d5b3`，3518 字节，prooflen 2460。依据如下：

1. `scripts/oma-helper.sh` 的执行顺序：
   - Codex 退出，然后 `pkill -s` 结束它的整个会话。
   - `cp -a $REPO/proofs/mo-349777.lean $rd/proof.lean`。`cp -a` 保留原 mtime，所以 proof.lean 的 mtime 00:56:20 是 Codex 最后一次改这个文件的时间。
   - 运行 `oma-check.sh mo-349777`，结果写进 check.out。`tools/oma.sh check` 检查的是 `$REPO/proofs/mo-349777.lean`（`file_of`）。
   - 复制和检查之间，没有任何代码写这个文件。
2. h15 的 `loop.log`：00:17:39 开始；01:02:39 `codex exit=124`（超时）；01:06:00 `official check ACCEPTED`。
3. `codex.jsonl` 没有 file_change 事件。最后一次相关命令是 00:02:31 UTC（01:02:31 CET）对这个文件跑 `tools/lint.py`，结果 ok，之后再没有写入。
4. 同目录的 NOTES.md 说 “No official acceptance was observed”。这句话指的是 Codex 会话**内部**自己跑的检查，当时在排队，没有等到结果。它和会话结束后 helper 跑的那次检查不是一回事，两者不矛盾。
5. 剩余风险：check.out 本身没有记录文件哈希，所以上面的结论来自脚本逻辑和时间线，不是密码学证明。不过 `tools/oma.sh submit` 会先对确切的文件重新 check，再比对 hash-object，文件变了就拒绝提交。所以提交那一步本身就会验证一次。

另外三份：
- w4 的 2698：worker 的 check-attempt-1 在 01:05:05 ACCEPTED。
- h15/011800 的 2719：slot 1，01:36:42 ACCEPTED。
- h10 的 2931：比 main 长。

前两份如果 faddat 的 #168867 先合并，就不再过线。

## 3. 已被他人解决（16 题，不提交）

| 题目 | main 长度 | 我方 | 说明 |
|---|---|---|---|
| mo-215290、mo-238418、mo-273402、mo-308007、mo-323746、mo-328267、mo-358657、mo-380373、mo-418594、mo-426184、mo-476575、mo-501318、mo-72688、oeis-a336532 | 825 / 1650 / 1095 / 1801 / 1121 / 408 / 936 / 43221 / 55911 / 18788 / 17482 / 22474 / 1474 / 109671 | 和 main 逐字相同（prooflen 口径） | worker 是从含有 main 证明的 worktree 里拿的。部分文件头还写着 `Credit: @AndrewG179`、`@CydeWeys`，**不能原样提交**。其中 mo-501318 是今天新发现的：jacklarmer 的 [batch] #174574 已合并 |
| mo-285993 | 2397 | 2735，更长 | — |
| oeis-a307820 | 384149 | 382617，只短 0.4%，不过线 | 文件写着 adapted from JohannesDav |

这些题如果想拿 shortest-proof 记录，只能用 `lts_shorten2/` 里的结构性缩短候选。那些候选**都没有编译**，而且不在批准名单里。

## 4. “用户已批准的 8+6 名单”是怎么来的（推断，需要 协调者 对原话）

HANDOVER 和审计都没有逐条写出名单。我的推断：
- 09:17 批准的 8 题 = `LTS_pr_audit.md` §2/§3 的 8 个“仍可提交”：mo-259278、mo-211790、mo-207466、mo-365392、mo-459972、mo-209033、mo-264952、oeis-a117351。
- 10:35 批准的 6 题 = 审计 §6.1（09:34）新确认的 6 个“仍可提交”：mo-158437、mo-402900、mo-460685、mo-88382、mse-2494916、oeis-a294472。mo-349777 在那一节被判为已解出，不在其中。

佐证：Codex 的 `/workspace/lts_submit/p-*.json` 正好是这 14 题里的 13 题，少了 mo-460685，大概是因为 yhay81 排在前面。mo-259278 和 mo-211790 已经有 PR #191618 和 #192689。

## 5. 给执行者的提交说明（只在用户批准、Gatekeeper 清关之后，由一个执行者做）

- 用 `/workspace/lts_submit/one.sh <id> <srcfile>`：它会先确认 worktree 干净，再 grep sorry、跑 gitleaks，然后在 flock 下跑 `tools/oma.sh submit`。srcfile 用下表的路径（前缀是 `/opt/lefttosolve/runs/`）。一次只交一题，间隔几秒，遇到 429 或 5xx 就停。
- 7 个可提交的建议文件。我选的是 prooflen 最短的 ACCEPTED 版本，这样以后被别人缩短替换的可能更小。括号里是 Codex 原来准备的版本，也是 ACCEPTED，两种都行：
  - mo-207466：`w1/20261203T203729-mo-207466/proof-after-codex.lean`（c2d0f84c，唯一一份）
  - mo-365392：`h9/20261202T132201-mo-365392/proof.lean`（f3ae7cc7；备选 w4 b5a8f5fe）
  - mo-264952：`h3/20261202T122345-mo-264952/proof.lean`（7f9b494b；备选 w3 19e8a214）
  - mo-88382：`h1/20261203T112128-mo-88382/proof.lean`（d2541a27；备选 w2 860f38dc）
  - mo-158437：`h11/20261203T150920-mo-158437/proof.lean`（d48595a7）
  - mo-402900：`h14/20261203T055531-mo-402900/proof.lean`（584f589a）
  - mse-2494916：`h4/20261203T173312-mse-2494916/proof.lean`（25190ea1）
- 需批准的几题如果获批：
  - mo-326694：`w2/20261204T105407-mo-326694/proof-after-codex.lean`（fcea4dfd）
  - mo-306940：`h3/20261203T201438-mo-306940/proof.lean`（24606567）
  - mo-349777：`h15/20261204T001739-mo-349777/proof.lean`（f4e4c385）
  - oeis-a294472：`w2/20261203T042730-oeis-a294472/proof-after-codex.lean`（8fc60281）
  - 其中 mo-306940、mo-349777、oeis-a294472 会被客户端的排队检查留下不发。要么等前面的 PR 有判决（站点 15 分钟内会从列表里去掉被关闭的 PR），要么由用户明确批准 `OMA_ORDER_CHECK=0`。
- helper 的文件头写的是 `Credit: @thejaytang`，符合 join.ts 的规则。
- 没核实的：
  - fork 上 `oma/mo-207466` 和 `oma/mo-326694` 分支里的文件内容（读取时遇到 429）。不影响提交，submit 会用本地文件重推。
  - 陈述在 check 之后有没有改过。我没跑 `git log`，因为太慢。submit 会对当前 main 重新 check，陈述改了的话那一步会失败。
  - [batch] PR 的文件列表我没有逐个打开，判断“不含该证明”依据的是合并器的 earliest 列表，它是按文件路径给出的。

## 6. 给用户的一句话说明（需用户批准的 5 项）

- **mo-326694**：这是今天上午新做出来的首解（45 分），main 上没有证明，也没有有效的竞争 PR，fork 分支已经推好，只差开 PR。要批准提交吗？
- **mo-306940**：main 上已有 faddat 的反证，我方独立写的反证短 8.2%（4711 对 5132），能拿“最短证明”记录，但首解仍归 faddat。排在前面的 #160383 比 main 还长，大概率被拒；要批准提交吗？（可以等它被拒再交，或者现在就绕过排队检查交。）
- **mo-349777**：main 上已有 StartupBros 的证明，我方最短的一份短 14.9%（2460 对 2891）。就算 faddat 排在前面的 #168867（2696）先替换了 main，我方仍短 8.8%。要批准只用这一份走“更短证明”提交吗？
- **oeis-a294472**：这题已在你 10:35 批准的名单里，但 l0rinc 的 #161973 排在前面。我方比它短 6.6%：它被合并的话我方可以替换，它被拒的话我方就是首解。要等它的判决，还是批准现在绕过客户端的排队检查提交？
- **mo-209033**（我建议放弃）：我方证明比 main 短 48%，但它是从 Aryan-Poonacha 一个没被合并的 PR 改来的，相似度 90%，文件里还写着对方的名字。以我们的名义提交有署名争议。要放弃吗？

另外请告诉用户：已批准名单里的 **oeis-a117351** 和 **mo-459972**，我方文件分别是 mariebks 和 manolosake 证明的原样拷贝，建议从名单里撤掉；**mo-460685** 有更早更短的他人 PR，交了也会输。

## 7. 文件

- `README.md`：本文件。
- `ready.tsv`：主表的机器可读版。
- `_work/`：
  - 脚本：`catalog.py`、`analyze.py`、`ghsearch.sh`、`fetchext*.sh`、`rej.py`，`prooflen.py` 是 upstream/main 的拷贝。
  - 数据：`catalog.json`（106 条本地 ACCEPTED run）、`analysis.json`（35 题逐文件的长度、哈希、禁用词、署名检查）、`earliest_now.json`、`problems_now.json`、`ghsearch.jsonl`、`rejections.json`、`ourprs.tsv`。
  - `ext/`：只读取回的竞争或来源文件，用于量长度和相似度。`*.err` 和小于 400 字节的文件是 429 错误页，不是证明。
