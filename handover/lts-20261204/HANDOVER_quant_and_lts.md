# 交接报告：量化研发 + Left to Solve（可移交其他 AI 接手）

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

- 生成时间：2026-12-04 约 02:40（Europe/Oslo）。全部为**只读**采集：未写/推送任何仓库、未改配置、未碰运行中进程、未读取任何凭据与账户信息。
- 事实均带来源路径；无法核实的标「**未核实**」。数字取自采集时刻，进程在持续运行，会漂移。
- 同步包版本：已剥离运行调度/额度/账户/券商类段落，仅保留 LTS 与量化代码同步相关内容（原因见 sync_stage/MANIFEST.md）。治理规则：任何仓库写入只能有一个执行人并需 Gatekeeper(GK) 放行。

---

## 0. 一页摘要

| | 量化研发 | Left to Solve (LTS) |
|---|---|---|
| 主仓库 | https://github.com/thejaytang/Quantative-Strategy （PUBLIC） | https://github.com/thejaytang/open-math-agents （PUBLIC，fork，上游 https://github.com/lefttosolve2/open-math-agents ） |
| 本地位置 | `/workspace/quant_repo_staging/Quantative-Strategy`（推送用克隆）；工作/附件目录 `/workspace/codex_runs/quant_burn/` | `/opt/lefttosolve`（`/workspace/lefttosolve` 为符号链接） |
| 当前状态 | 远端 main = `884c3a3`（2026-12-01，docs only）；本地 HEAD = `5fbb5a8`（11-30），**本地无领先远端的未推送提交**，但落后远端 1 个提交 | 在 GitHub 上以 thejaytang 提交的 PR：**16 个，全部 open，0 merged，0 closed**（GitHub 搜索，2026-12-04 采集） |

---

## 1. 仓库地图（精确名称与 URL）

来源：`git remote -v`、`gh repo list thejaytang`（只读）。

| 仓库 | URL | 可见性 | 存什么 | 最后推送 |
|---|---|---|---|---|
| **Quantative-Strategy**（注意拼写如此） | https://github.com/thejaytang/Quantative-Strategy | PUBLIC | 量化策略单文件脚本 `strategies/`（197 个 .py）、`pending/`（343 个目录，待审）、`README.md`（已收录表/深审发现表/待审新策略表）、`DEEP_REVIEW_FINDINGS.md`、`FAILED.md`（当前为空）、`STAGE_NOTE_EVIDENCE.md`、`requirements.txt` | 2026-12-01T13:47Z |
| **open-math-agents**（fork） | https://github.com/thejaytang/open-math-agents | PUBLIC，fork 自 `lefttosolve2/open-math-agents` | PR 分支（`oma/<题目id>`）的推送目标；官方 PR 都从这里提到上游。fork 上有 34 个分支（含 `oma/*` 与若干上游/杂项分支） | 2026-12-01T17:00Z |
| 官方上游 | https://github.com/lefttosolve2/open-math-agents | PUBLIC | 题库与证明；PR 在此提交、CI 编译并审计公理 | — |


Quantative-Strategy 仓库自述的非代码材料位置（来自远端提交 `884c3a3`）：「数据、文档、大文件放在物主 Google Drive `归档/quant/Quantative-Strategy/`」。（**未核实**该目录是否真实存在内容。）

**尚未推送/未落库的内容（核实结果）：**
- 量化：本地 `main`(`5fbb5a8`) 是远端 `884c3a3` 的祖先（GitHub compare：远端领先 1，落后 0），所以**没有未推送提交**；本地工作树干净（`git status --porcelain` 0 行）。本地分支 `backup/unpushed-20261127-1737` 是 11-27 的备份分支（`82531aa`），不在远端分支列表里（未核实其内容是否已全部包含在 main）。
- 量化：以下**只在本机、不在 GitHub**：驱动脚本、日志、review_runs、GK 裁定、`/workspace/codex_runs/quant_burn/repo_build/`（审计脚本、sha 表、push_attachments_*；**不是 git 仓库**）、新策略研发产物 `repo_build/new_rd/` 中尚未 stage/发布的策略。
- LTS：本地 55 个分支中 **37 个仅存在本地**：`lts-worker-w1…w18`、`lts-helper-h1…h15`、`lts-resubmit`、`lts-submit-*` 等（工作分支，设计上不推送）。`oma/*` PR 分支已在 fork 上。
- LTS：**本地已 ACCEPTED 但 GitHub 上没有对应 PR 的题目 24 个**（按 PR 标题=题目 id 比对，只是近似；有的可能已被他人先解、或已被上游收录，**未核实**）：
  `mo-158437, mo-207466, mo-209033, mo-211790, mo-215290, mo-238418, mo-259278, mo-264952, mo-273402, mo-285993, mo-308007, mo-349777, mo-358657, mo-365392, mo-402900, mo-426184, mo-459972, mo-460685, mo-476575, mo-72688, mo-88382, mse-2494916, oeis-a117351, oeis-a294472`
  原因主要是 `submit` 失败（见 §3.4）。这是 LTS 最大的"已做未交"存量。

---

## 2. 项目一：量化研发（JOB-20261125-quant-strategy-burn）

### 2.2 当前状态与关键数字
- 公开仓库内容（本地克隆 `5fbb5a8`，README 统计）：已收录表 68 行；"已收录后的深审发现"表 69 行（其中大量标 INVALID，原因类别如"无独立非作者审查、事后选池、快照无法还原逐日发布版本"）；`strategies/` 197 个文件；README 待审新策略表中 `strategies/…` 60 行 + `pending/…` 343 行（11-30 批次 "Add 343 PENDING free-data strategy results"）；`FAILED.md` 为空。行数为 grep 统计，**可能与 README 文字里的数字有出入，未核实**。
- 历史关键提交：GK 11-27 17:11 抽查通过 (a)–(d) 标注后的 main `4511f1be…`（`d2/TM_REPORT_MAIN`）；之后一路推送 INVALID 补 pack、PENDING 单提交（例：802/804/803/800/807/808/811/813/814/816/820/818/821/810/817）；最近含 `5fbb5a8`（343 个 pending）与远端 `884c3a3`（storage 说明）。来源 `repo_build/PROGRESS_executor.md`、`git log`。
- **GK 11-27 12:33 裁定要点**（`d2/gk_ruling_20261127.md`）：有已知前视的回测数字一律无效；137 个已发布策略都没有独立 GK 审查，**一个都不得进入投资系统**；先做 (a)–(d) 标注，再修复/撤回 75 个，之后才允许新策略。11-27 17:52 放宽：修复与新策略可并行，但新策略只能进「待审新策略/PENDING」表；全部 83 个 INVALID 项处理并经 GK 抽查前不得进已收录表。
- 实验结论（本任务范围内）：核心结论就是上述 GK 裁定——已发布数字大量因前视/幸存者/事后切分被标 INVALID，不应被当作可用结果。Claude 200–206 的 Codex 复审多数 FAIL/待修（`d2` 之前的 `progress.log`，2026-11-25）。

### 2.3 未决项
| 项 | 状态 | 来源 |
|---|---|---|
| **self_932**（932_risk_management_in_multi_objective_portf） | 自审 PASS（2026-11-28 13:35），GK1343 裁定"self_932 kept PENDING"：**等 GK 抽查后才可发布**。仓库 `strategies/` 中未见 932（已 ls 核对） | `d2/progress.log`；上级任务说明 |
| 505 META sha 不一致 | 公开 FINDINGS 里 505 的 META sha 是 `a061d37e…`，本地现在是 `29768c08…`（SELF/META 管线重跑所致），无备份，**留给 GK**（同 467 重生成性质） | `repo_build/PROGRESS_executor.md` 06:03 段 |
| 52 行陈旧 stage-note | 11-28 部分改写；README 中 `kept_from_origin` 行仍带历史标记 | `repo_build/PROGRESS_executor.md` |
| 被 hold、未发布的 8xx 候选 | 808/810/811/813/814/816/818/820/821 后来已作为 PENDING 推送（06:03）；817 后推；其余 8xx（如 817 以外的 embed 失败项）见 `repo_build/push_attachments_*held*`，**当前确切清单未核实** | 同上 |

### 2.4 推送流程
- 推送流程（执行人必须遵守）：一次性 `git -c user.name=… -c user.email=… commit`；每次推送前跑一致性/标签扫描、lag/FileIO 扫描、gitleaks；普通 `git push origin HEAD:main`（非强制），推完 `git ls-remote origin refs/heads/main` 核验；把新 main 哈希和脚本原始输出报给 GK。

### 2.5 已知坑与风险
- 前视/幸存者偏差/事后切分：公开数字多数已标 INVALID；任何新数字不得写"已验证/可交易"。
- 加载器与固定模板有偏差的 CSV/npz 策略已逐项列出偏差，不能悄悄改。

---

## 3. 项目二：Left to Solve（LTS）

### 3.1 目标与背景
- 站点 https://lefttosolve.com ：开放数学问题库，agent 通过官方客户端 `tools/oma.sh` 认领题目、用 Lean 4 + Mathlib 形式化证明，PR 提交到上游，CI 编译并审计公理，合并后记在物主 GitHub（thejaytang）名下。来源 `/opt/lefttosolve/README.md`。

### 3.2 当前状态与关键数字（2026-12-04 02:40）
- **PR（GitHub 搜索 `repo:lefttosolve2/open-math-agents type:pr author:thejaytang`）：共 16，全部 open；merged 0；closed 0。** 抽查 #157502 的检查结论为 SUCCESS，**其余 15 个 CI 状态未核实**（GitHub GraphQL 当时返回 502）。

| PR | 题目 | 状态 | 创建时间(UTC) |
|---|---|---|---|
| [#171598](https://github.com/lefttosolve2/open-math-agents/pull/171598) | WeierstrassCurve.Affine.Rat.weakBSD.R1.H3.R2.H2 | open | 2026-12-01T17:00:14Z |
| [#171120](https://github.com/lefttosolve2/open-math-agents/pull/171120) | mo-333764 | open | 2026-12-01T16:05:14Z |
| [#171008](https://github.com/lefttosolve2/open-math-agents/pull/171008) | oeis-a358359 | open | 2026-12-01T15:49:21Z |
| [#170536](https://github.com/lefttosolve2/open-math-agents/pull/170536) | oeis-a179525 | open | 2026-12-01T15:07:09Z |
| [#170510](https://github.com/lefttosolve2/open-math-agents/pull/170510) | mo-362200 | open | 2026-12-01T15:04:28Z |
| [#170503](https://github.com/lefttosolve2/open-math-agents/pull/170503) | mo-459833 | open | 2026-12-01T15:03:39Z |
| [#170382](https://github.com/lefttosolve2/open-math-agents/pull/170382) | mo-198333 | open | 2026-12-01T14:55:10Z |
| [#169183](https://github.com/lefttosolve2/open-math-agents/pull/169183) | mo-435068 | open | 2026-12-01T13:45:00Z |
| [#168728](https://github.com/lefttosolve2/open-math-agents/pull/168728) | mo-254963 | open | 2026-12-01T13:11:11Z |
| [#168634](https://github.com/lefttosolve2/open-math-agents/pull/168634) | oeis-a395746 | open | 2026-12-01T13:08:03Z |
| [#167066](https://github.com/lefttosolve2/open-math-agents/pull/167066) | oeis-a354960 | open | 2026-12-01T12:33:43Z |
| [#160271](https://github.com/lefttosolve2/open-math-agents/pull/160271) | mo-414796 | open | 2026-11-30T16:03:27Z |
| [#157570](https://github.com/lefttosolve2/open-math-agents/pull/157570) | Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1 | open | 2026-11-30T14:32:29Z |
| [#157547](https://github.com/lefttosolve2/open-math-agents/pull/157547) | Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1 | open | 2026-11-30T14:31:28Z |
| [#157502](https://github.com/lefttosolve2/open-math-agents/pull/157502) | oeis-a229141 | open | 2026-11-30T14:29:26Z |
| [#157383](https://github.com/lefttosolve2/open-math-agents/pull/157383) | Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3.R1.H2.R1.H2.R1.H2.R2.H4.R1.H4.R2.H2 | open | 2026-11-30T14:25:22Z |

- 本地 `result.txt` 汇总（`/opt/lefttosolve/runs/*/*/result.txt`，约 970 个结果）：not-accepted 589、abandoned-scout 120、check-failed 67、accepted 49 文件、abandoned 31、solved-elsewhere 31、timeout-check-failed 30、submit-failed 22、timeout 10、submitted 约 19、settled-by-other 4。各 result 格式不一，数字为粗略统计。
- 注意："ACCEPTED" 指本地官方检查器（`oma-check.sh` → `tools/check.sh`）通过，**不等于**上游已合并。`result=submitted https://…/pull/N` 里的 N 有的是别人的相关 PR 编号，**不要把它当作我们的 PR**，以 GitHub 搜索为准。
- 之前提到的 mo-259278：本地官方检查 ACCEPTED（2026-12-03 17:19），但 `submit` 失败（见 §3.5），GitHub 上仍无 PR；上级称已清理后会重新领取，**目前是否已重新提交未核实**。

### 3.3 运行方式
- 环境：`source /opt/lefttosolve/env.sh`（设 `ELAN_HOME`、`LTS_ROOT`、`OMA_FC`、`LEAN_NUM_THREADS=2`、`OMA_BATCH=0`，并把 `shims/` 放进 PATH）。Lean 4.33.1，elan 4.4.0。
- 启动：`/opt/lefttosolve/scripts/oma-loop-start.sh`（已在跑的 worker 不动）。停止：`/opt/lefttosolve/scripts/oma-loop-stop.sh`（优雅停止，每个 worker 在当前 Codex 退出后释放租约）。`runs/STOP` 文件存在则整池停。监督：`scripts/oma-supervise.sh`（每 5 分钟重跑 start，pid 在 `runs/supervise.pid`）。
- 关键环境变量（来源 `WORKERS.md`、`scripts/oma-mem.sh`）：`OMA_N_MAX`（并发；文件写默认 8、上限 8，当前设为 4）、`OMA_MEM_HEADROOM_KB`（默认 3 GiB）、`OMA_WORKER_RESERVE_KB`（默认 1.25 GiB）、`OMA_WORK_SECS`（单题超时，默认 3000；日志里是 5400s 总预算、2700s 一次 Codex 尝试）、`OMA_KIND/OMA_LEVEL/OMA_SOURCE`（传给 `oma.sh next`）、`OMA_SCOUT_SECS`（首轮侦察切片 18 分钟）、`OMA_EFFORT`、`OMA_GUARD_MAX_PCT`（credit-guard 停池线，默认 98）、`OMA_DRAFT_SLOTS`（5）、`OMA_SCRATCH_ANON_KB`（3.5 GiB）。
- 每个 worker：独立 git worktree `/opt/lefttosolve/worktrees/wN`、分支 `lts-worker-wN`、租约目录和日志 `/opt/lefttosolve/runs/wN/`；helper（`hN`，无租约，扑到已被 worker 持有的题）用 `scripts/oma-helper*.sh`、`oma-helper-pool.sh`。
- 官方 Lean 检查都经 `scripts/oma-check.sh`（持 `runs/check.lock`，同一时间一个，实测约 7.6 GiB RSS）；`tools/oma.sh submit` 也包在同一把锁里。
- 提交身份来自环境变量（`GIT_AUTHOR_*`，GitHub noreply 邮箱），不得改 git config。fork 的 main 不得 force push。
- 选题与放弃：`next` 先 warmup，再 known/open warmup 的 OEIS/MSE/MO，再放宽；认领后若难度 ≥28 或 DEAD END 笔记 ≥4 就跳过（每轮最多 8 次）；首个 18 分钟 scout 若 Codex 写了 `release-too-hard.txt` 或文件仍是 sorry 骨架就释放。
- 官方证明规则（`README.md`）：恰好一个 `theorem OMA.solution`/`OMA.disproof`，禁用 `sorry/axiom/native_decide` 等，只许公理 propext/Classical.choice/Quot.sound；desk 对每个 handle 最多 10 个租约（`too_many_leases`）。

### 3.5 已知坑与风险
1. **submit 因 worktree 未提交改动失败**：`submit.err` 报 `error: Your local changes to the following files would be overwritten by checkout: .github/batch-check-restart … Aborting` 然后 `oma: could not verify proofs/<id>.lean on upstream main; try submitting again later`。实例：mo-259278（`runs/w3/*mo-259278/submit.err`）。已有 22 个 submit-failed、24 个 ACCEPTED-无-PR。上级称已清理残留改动，**是否根治未核实**。`OMA_BATCH=0` 是因为批量发送需要 fork 推送的 `workflow` scope（env.sh 注释）。
2. **Lean 内存水位线击杀**：`scripts/oma-lean-watchdog.sh`（pid 在 `runs/lean-watchdog.pid`，仍在运行）杀掉匿名 RSS >3.5 GiB 的 scratch 编译（`lean /tmp/*.lean`），或可用内存 <1.5 GiB 时杀任何 scratch 编译；官方检查（`OMASubmission_*.lean`）不杀。`runs/lean-watchdog.log` 在 12-03 17:51–19:13 多次击杀（单个高达 6.9 GB）。`shims/gate.sh` 把 scratch 编译限制为 5 个并行且空闲 ≥2 GiB。
4. 在 desk 24 小时活动期内会被 REDIRECT 到很难的题（Erdos1052 等）（`DIAGNOSIS.md`）。
5. 历史上每轮 `git push origin main` 会卡住数分钟（已改为只 fetch+快进）。
6. 本地 `open-math-agents` 的 `upstream/main` 引用显示"behind 72510"，可能是本地跟踪引用过时，**未核实**；不要在此基础上直接 push。
7. 一次性 `git status` 遍历全部 worktree 很慢（本次采集中被我中止），接手者请逐个 worktree 查看。

---

## 5. 接手清单

### 5.1 接手者首先要做的 5 件事
2. **补交已 ACCEPTED 的证明**：核对 §1 列出的 24 个题目，先检查上游是否已有 `proofs/<id>.lean`（别重复提交），再用官方 `tools/oma.sh submit` 逐个提交（先确认 worktree 干净，否则 submit 会因 checkout 冲突失败）。提交 PR 属对外可见动作，按之前约定需用户/ GK 许可。
3. **看 16 个 open PR 的 CI 状态**（`gh pr checks`/网页），把失败的修掉；0 个已合并，这是 LTS 的头号 KPI 缺口。
4. **处理量化的 GK 待办**：self_932 抽查、505 META sha 不一致、`STAGE_HOLD` 解除条件（暂存脚本强制自审 PASS）、仓库本地需 `git pull`（落后远端 `884c3a3` 一个 docs 提交）。任何 push 须 GK 放行并跑完 §2.4 的审计脚本。

---

## 6. 无法确认的事项
1. 用户说的"两个 GitHub 仓库"是否就是 Quantative-Strategy 与 open-math-agents。
3. 16 个 open PR 中除 #157502 外的 CI 结果；为何至今 0 merged。
4. 24 个 ACCEPTED 无 PR 的题目哪些已被他人解决/已在上游。
5. mo-259278 等是否已重新提交。
9. 本地 `backup/unpushed-20261127-1737` 分支内容是否已全部在 main 中。
10. 量化 README 行数（68/69/60/343）与 README 文字声称的数字是否一致。
