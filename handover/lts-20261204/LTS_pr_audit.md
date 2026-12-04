# Left to Solve：16 个 open PR 与 24 个"本地 ACCEPTED 未提交"题目的只读核查

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

核查时间：2026-12-04 03:00–03:45（Europe/Oslo）。**严格只读**：只用了 `gh api` 的 GET、对 lefttosolve.com 与 raw.githubusercontent.com 的 GET，以及读 `/opt/lefttosolve/runs/*/` 下的 `result.txt`、`submit.err` 等小文件。没有写或推送任何仓库，没有创建 PR，没有改配置，没有碰运行中的进程和 worker worktree，也没有读取任何密钥。
中途 GitHub 对本机限流返回 429（`gitmon refuses to schedule us`），我已退避并放慢请求。

## 0. 结论摘要

1. 16 个 PR 全部 open，0 个被合并，也没有一个有评论、review 或冲突标记（评论数 0，review 0，timeline 只有 committed）。GitHub 上 `mergeable` 为 null，因为没有触发计算，**不等于有冲突**。
2. **16 个里有 10 个题目已被他人合并同题证明或同一步骤**，来源见 §1。我方 PR 大概率会被判 "Not merged（earlier proof merged first）"，除非我方证明比已合并的短至少 5% 且至少短 20 个字符（`lib/join.ts`）。另 6 个题目暂无他人合并，但其中多数有他人的并行 open PR。
3. 为何至今 0 merged：上游是单个"merger"长跑任务按队列逐个下判决（`.github/workflows/verdict.yml` 注释、`/api/pending` 说明）。当前上游 open PR 约 51986 个，其中 34744 个创建于 12-01 之前；过去 24 小时合并 2431 个。我抽到的已合并单文件 PR 从创建到合并约 1.5–3 天，而我方 PR 创建于 11-30 至 12-01，官方站点显示 14 个是"已检查，等 merger 判决"，2 个是"已记录，待检查"。**merger 的排队顺序和为什么我方这些还没轮到，我查不到，无法确认。**
4. 24 个 ACCEPTED 未提交题目：**仍可提交 8、已被他人解出 9、无法判断 7**。
5. 建议先不要重复提交已被解出的题；先提交 §3 列出的 8 个仍可提交题，其余等 owner 决定。

## 1. 16 个 open PR（作者 thejaytang，仓库 lefttosolve2/open-math-agents）

列说明：
- **GitHub 检查**：该 PR 头提交上的 check-runs。"success" 表示有一个名为 `check` 的运行且成功。"无记录" 表示 GitHub 上没有任何 check-run。12-01 起上游改用批量检查和 merger 判决，所以"无记录"**不等于失败**。
- **站点状态**：`https://lefttosolve.com/api/pending?handle=thejaytang`（asOf 2026-12-04T00:24Z，即 01:24 CET）。`verdict` 表示已检查、等 merger 写判决。`sent` 表示已记录提交、等检查。
- **他人已合并**：`https://lefttosolve.com/api/solved` 中该题的已合并记录。其中 13 个合并 PR（10 个单文件 + 3 个批量）我又用 `gh api pulls/N` 确认了 `merged=true`，均由 github-actions[bot] 合并。

| PR 号 | 题目 id | GitHub 检查 | 站点状态 | 他人已合并同题 | 结论 | 来源 |
|---|---|---|---|---|---|---|
| [#171598](https://github.com/lefttosolve2/open-math-agents/pull/171598) | WeierstrassCurve.Affine.Rat.weakBSD.R1.H3.R2.H2 | success | verdict | 是：Jakeybakeypants #122372（step，2026-12-01T23:06Z 合并） | 重复，预计 Not merged | pulls API、check-runs、solved |
| [#171120](https://github.com/lefttosolve2/open-math-agents/pull/171120) | mo-333764 | 无记录 | verdict | 否；他人 open：Oceanswave #124115、Genbox #88303、zarnab222-dev #84721、unbowedgod #133431 | 仍有机会，但竞争多，且最早的已排在前面 | pulls、search、solved |
| [#171008](https://github.com/lefttosolve2/open-math-agents/pull/171008) | oeis-a358359 | 无记录 | verdict | 是：KoaOkano #107452（2026-12-01T18:22Z 合并） | 重复，预计 Not merged | pulls、solved |
| [#170536](https://github.com/lefttosolve2/open-math-agents/pull/170536) | oeis-a179525 | 无记录 | verdict | 是：Adventure-Works-LLC #104611（known，2026-12-01T17:37Z 合并） | 重复，预计 Not merged | pulls、solved |
| [#170510](https://github.com/lefttosolve2/open-math-agents/pull/170510) | mo-362200 | 无记录 | verdict | 否；他人 open：pankajarm #166529、SulkBash #122203 | 仍有机会，竞争中 | search、solved |
| [#170503](https://github.com/lefttosolve2/open-math-agents/pull/170503) | mo-459833 | 无记录 | verdict | 是：simondev-yt-bot #128364（2026-12-02T04:42Z 合并） | 重复，预计 Not merged | pulls、solved |
| [#170382](https://github.com/lefttosolve2/open-math-agents/pull/170382) | mo-198333 | 无记录 | **sent**（尚未进入检查） | 否；他人 open：pankajarm #165357、xor2k #131536 | 仍有机会，竞争中，且尚未检查 | pending API、search、solved |
| [#169183](https://github.com/lefttosolve2/open-math-agents/pull/169183) | mo-435068 | 无记录 | verdict | 是：DanielZagaynov #121284（2026-12-01T23:29Z 合并） | 重复，预计 Not merged | pulls、solved |
| [#168728](https://github.com/lefttosolve2/open-math-agents/pull/168728) | mo-254963 | 无记录 | verdict | 是：alireza-karimi #113479（**disproof**，2026-12-02T01:13Z 合并）。我方本地文件也含 `OMA.disproof` | 重复。按上游规则，同题的 disproof 可保留，但要在 PR 里说明；其余按"重复"处理 | pulls、solved、本地 `runs/w7/…-mo-254963/proof-after-codex.lean` |
| [#168634](https://github.com/lefttosolve2/open-math-agents/pull/168634) | oeis-a395746 | 无记录 | verdict | 否；该题已被拆成 reduction/step：他人 open #186612（NOELOO6，同题证明）、#164211、#150196、#144716；已合并的 step 有 Jakeybakeypants 的 oeis-a395746.R1.H1 | 无法判断：上游流程让拆分后的步骤去完成原题，直接证明是否仍被接受，我没查到明文 | search、prob API、join.ts |
| [#167066](https://github.com/lefttosolve2/open-math-agents/pull/167066) | oeis-a354960 | 无记录 | **sent** | 是：max-otc #133707（2026-12-02T09:56Z 合并） | 重复，预计 Not merged | pulls、solved |
| [#160271](https://github.com/lefttosolve2/open-math-agents/pull/160271) | mo-414796 | success | verdict | 否；他人 open：Interne52105110 #129950、Genbox #91369、zarnab222-dev #90092、unbowedgod #132520 | 仍有机会，CI 成功，竞争多 | check-runs、search、solved |
| [#157570](https://github.com/lefttosolve2/open-math-agents/pull/157570) | Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1 | success | verdict | 是：brandgoett2001 #104633（step，2026-12-01T19:05Z 合并） | 重复，预计 Not merged | pulls、solved |
| [#157547](https://github.com/lefttosolve2/open-math-agents/pull/157547) | Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1 | success | verdict | 是：weed1231 #83828（step，2026-12-01T15:08Z 合并） | 重复，预计 Not merged | pulls、solved |
| [#157502](https://github.com/lefttosolve2/open-math-agents/pull/157502) | oeis-a229141 | success | verdict | 否；他人 open：KalleNikula-Gill #151637 | 仍有机会；CI 成功；竞争 1 个 | check-runs、search、solved |
| [#157383](https://github.com/lefttosolve2/open-math-agents/pull/157383) | Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3.R1.H2.R1.H2.R1.H2.R2.H4.R1.H4.R2.H2 | success | verdict | 是：ReSparkOS #79283（step，2026-11-30T23:29Z 合并） | 重复，预计 Not merged | pulls、solved |

分类数量：
- 重复（他人已合并同题）：**10**，分别是 #171598、#171008、#170536、#170503、#169183、#168728、#167066、#157570、#157547、#157383。
- 仍有机会（无他人合并）：**5**，分别是 #171120、#170510、#170382、#160271、#157502。
- 无法判断：**1**，是 #168634。
- GitHub 检查为 success：6 个（#171598、#160271、#157570、#157547、#157502、#157383）。其余 10 个没有 check-run 记录，**这点不能解读为失败**。
- 有评论、review、冲突：**0 个**。评论数、review 数均为 0；`mergeable` 状态为 null（未计算）。

补充说明：
- #170503 和 #160271 的"改动文件"列表没有成功取回（接口返回被截断）。其余 14 个都只改 1 个 `proofs/<id>.lean`，这 2 个的 `changed_files` 也是 1，标题与分支名是题目 id，所以视为同样情形，**未核实文件名**。
- 上游的 `join.ts` 要求：永远不可能合并的 PR（"already on main"、重复）应该尽快关闭，因为每个 open PR 都给所有人增加 GitHub 负担。**这是建议，不是我执行的动作。**

### 为何 0 merged：我查到的事实
- 上游合并规则：只有官方 GitHub Actions 检查器通过的才算（`CONTRIBUTING.md`）。通过后合并，记在 PR 作者名下。同题已有他人更早合并的证明，则回复 "Not merged"，但比已合并的短 5% 且 20 字符以上可替换（`lib/join.ts`）。
- 12-01 起上游改成：单个 merger 长跑任务逐个下判决，并鼓励批量。官方客户端的批量提交会开一个 `[batch]` PR（最多 200 个文件，20 个文件或 1 小时后发出）。队列满时，desk 只给批量客户端发题（`lib/join.ts`）。我们的 env 里 `OMA_BATCH=0`（单文件 PR），原因是批量需要 `workflow` scope（交接报告 §3.5）。
- 观察到的合并时延（`gh api pulls/N`，10 个他人单文件 PR）：创建后约 38–55 小时合并（如 #107452 11-29 16:33Z 创建、12-01 18:22Z 合并，约 50 小时）。3 个他人批量 PR 很快：#170812、#170320、#170286 都在创建后 1.7–2.6 小时合并。另有批量 #169019（12-01 13:34Z 创建、12-04 02:01Z 合并，约 60 小时）较慢。我方最早的 PR（11-30 14:25Z）已等了约 85 小时，比同期被合并的单文件 PR 久。这些被合并的都是各题第一个被检查的证明，而我方有 10 个是该题的后到者，**这与"后到的重复 PR 被推后或判 Not merged"相符，但只是推断，没有证据**。样本小，**不能据此推断排队规则**。
- 我方 `/api/pending`：队列 running 0、queued 0、perHour 409；"sentNow：waitingBefore 50、expectedMinutes 7"。该页说明"按 PR 打开顺序大致开始检查"。
- 上游 open_issues_count（含 PR）为 57980（核查时 GitHub 返回），open PR 为 51986。
- 我没找到：我方这 14 个"verdict"PR 为什么还没轮到。可能原因：队列积压、或重复的 PR 被 merger 排后。**这只是推测，没有证据。**

## 2. 24 个"本地 ACCEPTED 但 GitHub 无 PR"的题目

判定依据，按优先级：
1. `https://raw.githubusercontent.com/lefttosolve2/open-math-agents/main/proofs/<id>.lean`：200 表示 main 已有证明文件；404 表示没有。这个来自 CDN，可能有几分钟延迟。
2. `https://lefttosolve.com/api/solved`（33619 条）和 `/api/problems/<id>` 的 `solution` 字段。
3. GitHub 搜索 `repo:lefttosolve2/open-math-agents type:pr in:title <id>`（只能匹配标题；`[batch]` PR 的标题只列部分题目 id，**其中是否含该题的证明我没打开核实**）。
4. 本地 `/opt/lefttosolve/runs/*/*-<id>/result.txt` 与 `submit.err`。

所有 24 题的**题目陈述**都已在上游（`/api/problems/<id>` 的 `formalizedHere: true`，且搜索里看到对应 `statements/<id>.lean` 的已合并 PR），所以不存在"陈述未合并导致 filed-early"的问题。

| 题目 id | main 有证明？ | 他人已合并 / 他人 open | 本地状态 | 结论 | 来源 |
|---|---|---|---|---|---|
| mo-158437 | 否 | 他人 open：marcusbuffett #124253、yhay81 #106475，以及 4 个含该 id 的 `[batch]` PR（#180431、#180807、#186013、#179984） | helper 3 次 accepted；worker 已向 desk 上报 solved-elsewhere（威斯康星大学一篇 PDF 的 Schur 行列式恒等式），desk 返回 ok | **无法判断**：已上报"文献已解"，提交 Lean 证明是否还算数，要 owner 决定 | raw、search、`runs/w3/…-mo-158437/solved-elsewhere.txt` |
| mo-207466 | 否 | 他人 open：marcusbuffett #128212，以及 `[batch]` #187664、#182134 等 | worker 官方检查 ACCEPTED；submit 因 worktree 冲突失败 | **仍可提交** | raw、search、`runs/w1/20261203T203729-mo-207466` |
| mo-209033 | 否 | 他人 open：bufoproover #164921、thijsmissiaen #147337、Sebastian-J-U #146912 | worker ACCEPTED；submit 报"could not verify on upstream main" | **仍可提交**（竞争多） | raw、search、`runs/w1/20261203T091031-mo-209033` |
| mo-211790 | 否 | 仅 `[batch]` #186485、#185772（标题只列部分 id）；一个已关闭未合并的 Genbox #158447 | helper accepted ×2；worker 记 submit-failed | **仍可提交** | raw、search、runs |
| mo-215290 | **是** | AndrewG179 的 `[batch]` #170812（95 个陈述加证明，190 个文件，2026-12-01T17:08Z 合并） | helper accepted | **已被他人解出** | raw、solved、pulls |
| mo-238418 | **是** | `/api/solved` 里没有记录；作者未查到 | helper accepted | **已被他人解出**（main 已有文件，但**作者与合并 PR 我没查到**） | raw |
| mo-259278 | 否 | 仅 `[batch]` #186556（yongukpark，标题只列 arxiv 题） | helper accepted ×2，worker submit-failed（`.github/batch-check-restart` 未提交改动） | **仍可提交** | raw、search、`runs/w3/*mo-259278/submit.err` |
| mo-264952 | 否 | 他人 open：xor2k #119955 | helper accepted（proof.lean 约 20 KB） | **仍可提交**（有一个更早的他人 open PR） | raw、search |
| mo-273402 | **是** | `/api/problems` 的 solution 有记录（polarity=proof，无 handle）；`/api/solved` 没有 | worker submit-failed | **已被他人解出** | raw、prob API |
| mo-285993 | **是** | mushfique-dgist #81246（已合并，11-29） | worker 记 solved-elsewhere | **已被他人解出** | raw、solved、`gh` files |
| mo-308007 | **是** | `/api/solved` 没有记录；作者未查到 | helper accepted ×3 | **已被他人解出**（同 mo-238418 的限制） | raw |
| mo-349777 | 否 | 他人 open：faddat #168867、jonradoff #145493、Laren-Hagen #148690、StartupBros #145471，以及 `[batch]` #187271 | worker 与 helper 的 `result=submitted` 指向 **#145471，那是 StartupBros 的 PR，不是我们的**；desk 记录 sent，但"检查器最新列表里没有对应 open PR" | **无法判断**：desk 显示已发送但没有可见的我方 PR | pending API、runs、search |
| mo-358657 | **是** | `/api/solved` 没有记录；一个已关闭的 `[batch]` #172842（thechendev-tech）；作者未查到 | worker submit-failed | **已被他人解出**（同 mo-238418 的限制） | raw、search |
| mo-365392 | 否 | 他人 open：marcusbuffett #126038；`[batch]` #185654 | helper accepted ×3 | **仍可提交** | raw、search |
| mo-402900 | 否 | 他人 open：yhay81 #136337，及多个 `[batch]` | worker 的 beat 返回 STOP，result=settled-by-other（desk 称已被他人定案）；`/api/solved` 与 main 却没有 | **无法判断**：desk 说已定案，但主分支没有文件 | raw、runs `w4/20261203T055109-mo-402900` |
| mo-426184 | **是** | CydeWeys 的 `[batch]` #170320（74 个陈述加证明，2026-12-01T16:41Z 合并） | helper accepted | **已被他人解出** | raw、solved |
| mo-459972 | 否 | 他人 open：jeanfw #164403、derdennis123 #164190、fisherTURBOSACADO #163891 | helper accepted ×2；worker submit-failed | **仍可提交**（竞争 3 个） | raw、search |
| mo-460685 | 否 | 他人 open：cdev9 #181840、yhay81 #181822 | worker ACCEPTED；desk 记录 sent（12-03 23:14Z），但无对应 open PR | **无法判断** | pending API、raw、search |
| mo-476575 | **是** | CydeWeys 的 `[batch]` #170286（75 个陈述加证明，2026-12-01T17:27Z 合并） | helper accepted | **已被他人解出** | raw、solved |
| mo-72688 | **是** | `/api/solved` 没有记录；作者未查到 | helper accepted ×3 | **已被他人解出**（同 mo-238418 的限制） | raw |
| mo-88382 | **未能确认**（raw 持续 429） | 搜索只见一个 `[batch]` #187233（weizj99，101 个文件），已关闭未合并的另有数个 | helper accepted ×4 | **无法判断**：main 是否已有文件未查到 | search、runs |
| mse-2494916 | 否 | 他人 open：dogaozden #95553 | worker 上报 solved-elsewhere（Vavpetič 的论文 Thm 2.10，n=5） | **无法判断**（同 mo-158437） | raw、search、`runs/w1/20261203T172646-mse-2494916/solved-elsewhere.txt` |
| oeis-a117351 | 否 | 他人 open：NOELOO6 #152098（`oeis-a117351.R1` 是 reduction） | helper accepted ×1（proof.lean 约 **204 KB**，很大）；worker submit-failed | **仍可提交**，但低优先：文件很大，官方检查有 30 分钟、7 GB 限制，**未核实**能否在 CI 内通过 | raw、search、runs |
| oeis-a294472 | 否 | 他人 open：l0rinc #161973（同题证明）、Air-crypto #161174（reduction R1，2 个 step 未解） | worker ACCEPTED；helper 全部 not-accepted | **无法判断**：该题已被拆成步骤，且有他人的同题 PR | raw、search、prob API |

分类数量：
- 仍可提交：**8**，分别是 mo-207466、mo-209033、mo-211790、mo-259278、mo-264952、mo-365392、mo-459972、oeis-a117351。
- 已被他人解出：**9**，分别是 mo-215290、mo-238418、mo-273402、mo-285993、mo-308007、mo-358657、mo-426184、mo-476575、mo-72688。
- 无法判断：**7**，分别是 mo-158437、mo-349777、mo-402900、mo-460685、mo-88382、mse-2494916、oeis-a294472。

## 3. 建议的提交顺序（只是建议，没有执行）

提交 PR 会以 thejaytang 的名义公开出现，按之前的约定需要 owner 和 Gatekeeper 明确同意。

0. **先关死重复，再提交新的。** 上游要求"每次开新题之前先处理已被拒的 PR"。§1 里的 10 个重复 PR 建议由 owner 决定是否关闭（`gh pr close <n> --repo lefttosolve2/open-math-agents`，间隔几秒，遇 429/5xx 就停）。#168728（mo-254963）的 disproof 可以在 PR 里说明后保留，owner 判断。
1. **先提交这些"main 没有、他人无已合并"的题，按竞争少、证明小、风险低排：**
   1. mo-259278（3.2 KB，我方已 ACCEPTED，无他人单文件 PR）
   2. mo-211790（1.7 KB，仅有 batch 标题里出现的可能竞争）
   3. mo-207466
   4. mo-365392（6 KB）
   5. mo-459972（6.9 KB，竞争 3 个）
   6. mo-209033（竞争 3 个）
   7. mo-264952（20 KB，已有更早的他人 open PR）
   8. oeis-a117351（204 KB，最后；先确认检查器能否在限制内通过）
2. **再看"无法判断"的 7 个，由 owner 拍板：**
   - mo-349777、mo-460685：desk 显示 sent 却没有可见 PR，**先不要重复提交**，先查官方站点这两题的状态。
   - mo-158437、mse-2494916：已向 desk 上报 solved-elsewhere，是否仍提交 Lean 证明（"known"类）取决于 owner。
   - mo-402900：desk 称已被他人定案，先别提交。
   - mo-88382：先确认 main 有没有文件（我这次被限流没查到），再决定。
   - oeis-a294472：已被拆分，先确认拆分后直接证明是否还被接受。
3. **9 个"已被他人解出"的不要提交。** 唯一例外是证明比已合并的短 5% 且 20 字符以上（`proof length`），此时可走"更短证明"通道，**要先用 `tools/prooflen.py` 比较，我没有做**。
4. 提交前必须先确认 worktree 干净，否则 `submit` 会因 `.github/batch-check-restart` 的未提交改动而再次失败（交接报告 §3.5）。如果可行，考虑批量发送（一个 `[batch]` PR），因为官方说批量更省 GitHub 资源，且我观察到的批量合并有的更快；但批量需要 `workflow` scope，当前 `OMA_BATCH=0`，这要 owner 决定，我没有改。

## 4. 无法确认的事项

- 我方 PR 的排队位置，以及 merger 的实际排序规则（没有公开说明，只有"oldest first"的页面文字）。
- 10 个没有 check-run 的 PR 实际检查结果（站点只说"已检查，等判决"，没给通过/失败）。
- 搜索结果里 `[batch]` PR 是否真的含我们要查的题目的证明（标题只列前几个 id）。
- mo-238418、mo-308007、mo-358657、mo-72688 在 main 有 `proofs/<id>.lean`，但 `/api/solved` 没有，我没查到谁写的、哪个 PR 合并的。
- mo-88382 的 main 是否有文件（raw 持续 429）。
- mo-349777、mo-460685 的 desk"sent"到底对应什么。
- #170503、#160271 的改动文件列表没取回（见 §1 补充说明）。
- `/api/solved` 的 `created_at` 不是合并时间（例如 #170812 在该接口里是 12-03，实际 12-01 合并），我没有用它判断先后，先后只用 `gh api pulls/N` 的 `merged_at`。
- raw.githubusercontent.com 有 CDN 缓存，结果最多比实时晚几分钟。

## 5. 原始数据位置（盒子上，可重建）

`/tmp/ltsaudit/`：`pr_*.json`、`cr_*.json`（check-runs）、`tl_*.json`（timeline）、`srch_*.json`（搜索）、`prob_*.json`、`solved.json`（14 MB）、`pending.json`、`exist*.txt`、`vp.txt`。


## 6. 补充核查（2026-12-04 09:19–09:34 Europe/Oslo）

目的：查清原报告 §2 中 7 个「无法判断」题，以及 §4 中 mo-238418、mo-308007、mo-358657、mo-72688 在 main 上的证明作者与合并 PR。
方法：**严格只读**。刷新了 `https://lefttosolve.com/api/pending?handle=thejaytang`（asOf 2026-12-04T08:18:28Z，即 09:18:28 CET）和 `/api/problems/<id>`；用 `gh api` GET 查上游 `lefttosolve2/open-math-agents` 的 contents、commits、pulls（遇 429/500 退避；`pulls/N/files` 多次返回空 body，改用 merge commit 或指定 commit）。读了 `/opt/lefttosolve/runs/*/` 下对应的 `result.txt`、`submit.err`、`submit.out`、`solved-elsewhere.txt`、`beat.log`。没有写或推送任何仓库，没有创建或关闭 PR，没有改配置，没有碰运行中的进程和 worker worktree，也没有读取密钥。
`/api/solved` 未重新下载（14 MB）。除 mo-349777 外，本次刷新的 `/api/problems/<id>` 里 `solution` 仍为 null，与 03:14 的 `solved.json` 中没有这些 id 一致。合并先后只用 `gh api pulls/N` 的 `merged_at`，并换算为 Europe/Oslo（当时为 CET，UTC+1）。

### 6.1 原 7 个「无法判断」题

| 题目 id | 结论 | 关键依据 |
|---|---|---|
| mo-158437 | **仍可提交** | main 无 `proofs/mo-158437.lean`（contents 404）；`/api/problems` 的 `solution` 为 null；我方无此题 PR |
| mo-349777 | **已被他人解出** | StartupBros [#145471](https://github.com/lefttosolve2/open-math-agents/pull/145471) 于 2026-12-04 04:20:03 CET 合并；main 已有证明文件 |
| mo-402900 | **仍可提交** | main 无证明（contents 404）；`solution` 为 null。desk 曾在 12-03 05:58 CET 给出 settled，与当前仓库/API 不一致，见下 |
| mo-460685 | **仍可提交** | main 无证明；`solution` 为 null；我方并未成功开 PR。desk 的 sent 记录已从 pending 消失 |
| mo-88382 | **仍可提交** | 本次确认 main **没有** `proofs/mo-88382.lean`（contents 404），**有** `statements/mo-88382.lean`；`solution` 为 null |
| mse-2494916 | **仍可提交** | main 无证明；`solution` 为 null；我方无此题 PR。已向 desk 上报文献，但不等于官方已解 |
| oeis-a294472 | **仍可提交**（原题的直接证明） | main 无 `proofs/oeis-a294472.lean`；`solution` 为 null。已有合并的 reduction，两步均未解；未见禁止直接证明原题的明文 |

这 7 题里，没有「我方已提交过」的。`gh api` 搜索 `repo:lefttosolve2/open-math-agents is:pr author:thejaytang`（09:31 CET）共 17 个 PR，均不含上述 id（相对原报告新增的是仍 open 的 [#189293](https://github.com/lefttosolve2/open-math-agents/pull/189293) mse-4932367，不在本次范围）。

#### mo-158437：仍可提交

- main 无 `proofs/mo-158437.lean`（`gh api` contents，HTTP 404）。`/api/problems/mo-158437`：`kind=open`，`formalizedHere=true`，`solution=null`。
- 本地：w3 `result=solved-elsewhere`（`runs/w3/20261203T150558-mo-158437/solved-elsewhere.txt`：`https://people.math.wisc.edu/hans/detid.pdf#page=8`，Brualdi–Schneider 的 Schur 行列式恒等式）。3 个 helper 为 `result=accepted`，submit 未能发出（push 超时，或 “could not verify … on upstream main”；有一次进入本地 batch 但 “batch was not sent yet”）。
- 已合并的 [#124237](https://github.com/lefttosolve2/open-math-agents/pull/124237)（marcusbuffett，2026-12-02 02:32:56 CET 合并）是**陈述**：先前审计的 `mf_mo-158437_124237.txt` 记为 `statements/mo-158437.lean`；本次 slim 元数据为 1 个文件、24 行新增。
- 他人仍可能有 open 的证明 PR（原 §2：marcusbuffett #124253、yhay81 #106475 及若干 `[batch]`；除已复核项外，open 列表未在本次全部重搜）。文献上报没有把该题改成官方 `solution`，也不等于「已被他人解出」。就仓库与官方 API 而言，Lean 证明仍可提交；是否改标为 known、是否还要提交，由 owner 决定。

#### mo-349777：已被他人解出

- 本次刷新 `/api/problems/mo-349777` 已有 `solution`：`handle=StartupBros`，`polarity=proof`，`pr_url=https://github.com/lefttosolve2/open-math-agents/pull/145471`，`created_at=2026-12-04T03:18:25.768795+00:00`（接口的 `created_at` 不是合并时间，见原 §4）。
- `gh api pulls/145471`：`merged=true`，`merged_at=2026-12-04T03:20:03Z`（**2026-12-04 04:20:03 CET**），`user=StartupBros`，`merged_by=github-actions[bot]`，标题 `mo-349777`，1 个文件、94 行新增。merge commit `4b5e3fcc578d` 的文件列表为 `proofs/mo-349777.lean`（+94），blob sha `189ca0da2560250fbe57194a07e5b2ca93428869`，与 main 上 `contents` 的 sha 一致。
- 原「desk 显示已发送但找不到我方 PR」：03:14 的 pending 确有一条 `state=sent`、`pr=null`、`at=2026-12-04T00:08:12Z`，含义是 “Sent from the desk: no open pull request for it in the checker's latest list (refreshed every 15 minutes)”。08:18Z 的 pending **已无此条**。本地 helper 的 `result=submitted https://…/pull/145471` 指向的是 **StartupBros 的 PR，不是我方的**；w4 `result=submit-failed`，`submit.out` 写明 “@StartupBros already has it waiting in #145471 … If #145471 is rejected, send yours again.” 我方没有成功打开过此题的 PR。

#### mo-402900：仍可提交

- main 无 `proofs/mo-402900.lean`（contents 先 429、退避后 404）。`/api/problems/mo-402900` 的 `solution` 为 null。
- 本地 w4 `result=settled-by-other`，`finished=2026-12-03 05:58:58 CET`。`beat-stop` 内容为 `settled`；`beat.log` 末行：`STOP: released. Drop mo-402900 and take the next problem.` 对应 `tools/oma.sh beat` 在 desk 返回 HTTP 410 且 status 不是 expired 时退出码 3（`join.ts`：410 表示 “stop: solved by someone else (status settled)”）。worker 因此没有 submit。这与 **当前** main 和官方 API **不一致**：过了约 27 小时，main 仍无证明，`solution` 仍为 null。按仓库与官方 API，该题并未定案，故判「仍可提交」。desk 当时为何报 settled，**无法确认**。
- 已合并的 yhay81 [#136322](https://github.com/lefttosolve2/open-math-agents/pull/136322)（2026-12-02 15:43:01 CET 合并）只含 `statements/mo-402900.lean`（`pulls/136322/files` 确认），不是证明。
- 同作者的证明 PR [#136337](https://github.com/lefttosolve2/open-math-agents/pull/136337) 本次仍 open（`merged=false`，09:24 CET 读取）。其正文写明提交时陈述 PR #136322「not yet merged at filing time」。按 `join.ts`，「证明在陈述进入 main 之前提交会被永久拒绝（filed early）」；该 PR 尚未看到判决，是否会被拒，本次不能确认。另有若干标题含此 id 的他人 `[batch]` open PR（原 §2，未全部重搜）。我方无此题 PR。

#### mo-460685：仍可提交

- main 无 `proofs/mo-460685.lean`（contents 404）。`/api/problems/mo-460685` 的 `solution` 为 null。
- 原「desk 显示已发送但找不到我方 PR」：03:14 的 pending 有 `state=sent`、`pr=null`、`at=2026-12-03T23:14:12.314106+00:00`，含义同上。08:18Z 的 pending **已无此条**。本地 w3 `result=submit-failed`（`submit.err`：could not verify on upstream main；`submit.out` 随后写明 left out，因为 @yhay81 已在 [#181822](https://github.com/lefttosolve2/open-math-agents/pull/181822) 排队）。helper `result=submitted https://…/pull/181822` 指向的也是 **他人** PR。我方没有此题的 PR。
- 本次 09:24 CET 复核：#181822（yhay81，创建 2026-12-02 08:43:18 CET）和 [#181840](https://github.com/lefttosolve2/open-math-agents/pull/181840)（cdev9，创建 08:44:05 CET）仍 open、未合并。官方 client 会因更早的 open PR 而暂不代发；这不表示题目已被解出。若要提交，会排在这两份之后，除非它们被拒。
- 已合并的 yhay81 [#131374](https://github.com/lefttosolve2/open-math-agents/pull/131374)（2026-12-02 08:35:30 CET 合并）只含 `statements/mo-460685.lean`（merge commit `52d889a3c7e0` 的文件列表确认；#181822 正文也如此说明）。

#### mo-88382：仍可提交

- 原报告因 raw.githubusercontent.com 持续 429 未能确认 main 是否有证明文件。本次 `gh api` contents：`proofs/mo-88382.lean` 为 HTTP 404；`statements/mo-88382.lean` 为 200（size 2555，sha `dac7e686b39a9c2bc56f30314e3332c6cac9ed2c`）。`/api/problems/mo-88382` 的 `solution` 为 null。
- 本地多个 helper `result=accepted`；w2 `result=submit-failed`（`submit.err`：could not verify on upstream main，以及 worktree 里未提交的 `.github/batch-check-restart` 导致 checkout 中止）。另有 submit 提示需等待 `statements/mo-88382.lean` 进入 main——**该陈述现已在 main**。
- 已合并的 davidNbreslauer [#137083](https://github.com/lefttosolve2/open-math-agents/pull/137083)（2026-12-02 16:49:38 CET 合并）是**陈述 PR**：元数据为 1 个文件、61 行新增；head commit `02dad80116c2` 的说明写明 “The stock checker accepted this one-file statement … The proof is held for the statement merge.”（该 commit 与 merge commit 的 `files` 数组在 API 里为空，文件名未能从 commits 接口列出，故文件名本身未直接核实；但结合「main 有 statement、无 proof」以及上述说明，足以判断它不是当前 main 上的证明来源）。
- 他人 open 的证明竞争：原 §2 的 weizj99 `[batch]` #187233 等（未全部重搜）。我方无此题 PR。

#### mse-2494916：仍可提交

- main 无 `proofs/mse-2494916.lean`（contents 404）。`/api/problems/mse-2494916`：`kind=open`，`solution=null`。
- 本地 w1 `result=solved-elsewhere`（`runs/w1/20261203T172646-mse-2494916/solved-elsewhere.txt`：`https://doi.org/10.26493/1855-3974.430.eaf`，Vavpetič *Commutators of cycles in permutation groups* Theorem 2.10，n=5）。3 个 helper `result=accepted`，submit 未能发出（batch 推送到 fork 时 `commit_refs_rules` 被拒，或 could not verify on upstream main）。
- 他人 open：原 §2 的 dogaozden #95553（未重搜）。文献上报没有生成官方 `solution`。就仓库与官方 API 而言仍可提交 Lean 证明；是否标为 known、是否还要提交，由 owner 决定。

#### oeis-a294472：仍可提交（原题直接证明）

- main 无 `proofs/oeis-a294472.lean`（contents 404）。`/api/problems/oeis-a294472` 的 `solution` 为 null。`steps` 仍是 `oeis-a294472.R1.H1`、`R1.H2`，二者 `solved=false`；`reduction_pr` 为 [#175412](https://github.com/lefttosolve2/open-math-agents/pull/175412)#reductions/oeis-a294472.R1.lean，`reduction_by=Air-crypto`。
- [#175412](https://github.com/lefttosolve2/open-math-agents/pull/175412)（Air-crypto，`[batch] 80 reductions (part 1/2)`）`merged=true`，`merged_at=2026-12-03T07:25:58Z`（**2026-12-03 08:25:58 CET**），`merged_by=github-actions[bot]`。已合并的 strickvl [#116312](https://github.com/lefttosolve2/open-math-agents/pull/116312)（2026-11-30 17:11:01 CET 合并）只含 `statements/oeis-a294472.lean`（`pulls/116312/files` 确认）。
- 本地 w2 官方检查 ACCEPTED，但 `submit.err` 三次 “could not verify … on upstream main”，`result=submit-failed`。helpers 为 `not-accepted`。
- `join.ts` 的 REDUCTIONS 节：reduction 进入 main 后各 Hk 成为 step；**全部 step 证完后，原题记在 reduction 作者名下**。写的是「对其步骤提交证明前要等 reduction 先合并」，**没有看到禁止同时提交 `proofs/oeis-a294472.lean` 直接证明的明文**。因此原题直接证明仍可提交。他人 open：原 §2 的 l0rinc #161973（同题证明）、Air-crypto #161174（R1）（未全部重搜）。我方无此题 PR。

### 6.2 mo-238418、mo-308007、mo-358657、mo-72688：谁写的、哪个 PR 合并的

四份 `proofs/<id>.lean` 本次均在 main 上（contents 200）。作者都是 **AndrewG179**，都由 **github-actions[bot]** 通过「statements with their proofs」的 `[batch]` PR 合并。Lean 文件本身没有 `Credit:` 注释。刷新后的 `/api/problems/<id>` 里这四题的 `solution` **仍为 null**（03:14 的 `/api/solved` 也没有它们）。

| 题目 id | 文件性质 | 作者 | 合并 PR | 合并时间（CET） | 写入 commit |
|---|---|---|---|---|---|
| mo-238418 | `OMA.disproof` | AndrewG179 | [#172015](https://github.com/lefttosolve2/open-math-agents/pull/172015) `[batch] 100 statements with their proofs (20261201-175258-01)` | 2026-12-02 13:35:56 | `8b811017ef09`（该 PR 的 head；`commits?path=` 上该文件只有这一次提交） |
| mo-308007 | `OMA.solution` | AndrewG179 | [#173392](https://github.com/lefttosolve2/open-math-agents/pull/173392) `[batch] 98 statements with their proofs (20261201-195424-01)` | 2026-12-02 22:46:51 | `4f33e382f2a5`（2026-12-01 20:54:32 CET；`commits?path=` 唯一提交，且 `/commits/…/pulls` 只关联到 #173392） |
| mo-358657 | `OMA.disproof` | AndrewG179 | [#170805](https://github.com/lefttosolve2/open-math-agents/pull/170805) `[batch] 95 statements with their proofs (20261201-152319-04)` | 2026-12-02 05:04:45 | `601ef326bbbb`（该 PR 的 head；`commits?path=` 唯一提交） |
| mo-72688 | `OMA.solution` | AndrewG179 | [#175279](https://github.com/lefttosolve2/open-math-agents/pull/175279) `[batch] 100 statements with their proofs (20261201-230712-01)` | 2026-12-03 06:57:29 | `62581ac60238`（2026-12-01 23:07:21 UTC / 00:07:21 CET 12-02）。该 commit 添加的 `proofs/mo-72688.lean` blob sha `7ff75474566010fb1b033c1adb718a4744cb1824` **与当前 main contents 的 sha 完全一致**，之后没有改过。`commits?path=` 对该文件遇 429/500，没有取回完整历史；blob 一致已足以证明当前文件就是这次提交 |

本地 submit 也曾报告这四份「already on main」，计数字符与 main 上现有证明相同或更长（mo-238418：1650 vs 1650；mo-308007：1801 vs 1801；mo-358657：936 vs 936；mo-72688：1474 vs 1474），与「已被他人解出、不要再提交」相符。

官方列表为何仍没有这四题：`join.ts` 写明，同一 batch 里一起交的 statement+proof，「credited once the batch is 48 hours old, if the statement has not been flagged in review meanwhile」。按合并时间，到本次核查结束（09:34 CET）：#172015、#173392、#175279 **尚未满 48 小时**；#170805 **已满 48 小时**（合并于 12-02 05:04:45 CET），但 `solution` 仍为空，**原因无法确认**。

### 6.3 本次仍无法确认的事项

- mo-402900 在 2026-12-03 05:58 CET 被 desk 判 settled、却至今不在 main、也没有 `solution` 的原因。
- #170805 合并已超过 48 小时，官方 `solution` 仍为空的原因（是否被 review 打标，本次未查）。
- 03:14 之后，除已复核的 #145471、#136337、#181822、#181840 等以外，其余「他人 open PR」列表可能有增减。这不影响「main 无证明且 `solution` 为空 → 尚未被解出」的判断。
- `pulls/N/files` 对本机多次返回空 body；部分文件列表改用 merge commit 取得。#137083 的 merge/head commit 在 commits API 里 `files` 为空，该 PR 改动的路径没有直接列出。
- 未重新下载完整 `/api/solved`。
- 未用 `tools/prooflen.py` 比较证明长度，因此没有「可走更短证明通道」的判断。

本次补充数据在盒子上的 `/tmp/ltsaudit-supp/`（`pending.json`、`prob_*.json`、`gh/`）。
