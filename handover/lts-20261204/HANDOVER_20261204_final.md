# 交接总览（最终版）：Left to Solve + 量化研发 — 2026-12-04

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

- 写作时间：2026-12-04 约 17:45（Europe/Oslo）。给“接手的其他 AI”读。
- 采集方式：**只读**。没有改任何 git 仓库、没有 push、没有发消息；本文件只放路径和名称，**不含任何凭据和账户信息**。（同步包版本：已剥离运行/额度/调度/账户类段落，原因见 sync_stage/MANIFEST.md）
- 事实带来源路径。拿不准的标“**未核实**”。数字取自采集时刻，调度器和 Codex 在持续跑，会漂移。
- 本文件是 `HANDOVER_quant_and_lts.md`（02:40 版）+ `LTS_pr_audit.md`（09:35 版）+ 今天下午的几批产出的整合；细节在原文件里，本文件只给结论和指路。
- 两个项目的主仓库：
  - 量化：https://github.com/thejaytang/Quantative-Strategy （PUBLIC，注意拼写）
  - LTS：https://github.com/thejaytang/open-math-agents （PUBLIC，fork）；PR 提到上游 https://github.com/lefttosolve2/open-math-agents

---

## 0. 三句话

1. **LTS**：今天 Codex 已提交 PR 的有 3 个新的（#192689 mo-211790、#191618 mo-259278、#189293 mse-4932367），GitHub 上我方 PR 共 19 个，全部 open、0 merged；还有约 20 个本地 ACCEPTED 的题没提交，另外有 30 道新题的**未编译**证明草稿（见 `lts_deep_index.md`）和 17 道“更短证明”机会（见 `lts_shorten/`）。
2. **量化**：独立审阅的结论是，68 个已收录策略里没有一个能被视为“有可信超额”，主要问题是事后选定的股票池、基准选错、没做多重检验校正；接手者先做 §1.2 的 10 件事，不要往已收录表里加新东西。
3. **卡点**：所有对外写入（提交 PR、刷新 PR、推仓库）都必须由仓库所有者批准并经独立复核，且只有一个执行者；在批准前请别动。

---

## 1. 两个项目当前状态（一页纸）

### 1.1 LTS（Left to Solve）

**规则要点**：官方客户端 `tools/oma.sh`；Lean 4 + Mathlib，恰好一个 `theorem OMA.solution`（或 `OMA.disproof`）；先合并者胜；后到的重复证明只有在“比已合并证明短 ≥5% 且 ≥20 字符”（`tools/prooflen.py`）才会被接受；“ACCEPTED”只代表本地检查器通过，**不等于**上游已合并。

#### (a) 已提交
- GitHub 搜索 `repo:lefttosolve2/open-math-agents type:pr author:thejaytang`，2026-12-04 17:33 读数：**19 个，全部 open**。（02:40 时是 16 个；新增 3 个：#192689 mo-211790（16:08 UTC）、#191618 mo-259278（09:12 UTC）、#189293 mse-4932367（02:57 UTC）。）
- 用户 09:17 批准 Codex 提交 8 题，10:35 又批准 6 题。我只看到上面 3 个新 PR，**其余是否已提交、是否因 429 或 GK 清关延后，未核实**。接手第一步先重新查一遍（§4）。
- 16 个老 PR 的分类（`LTS_pr_audit.md` §1，已按 `lts_shorten/README.md` 更新）：

| 类别 | PR | 说明 |
|---|---|---|
| 重复，但我方证明比 main 短很多，**应刷新而不是关闭**（待用户批准） | #170503 mo-459833（短 62.5%）、#170536 oeis-a179525（短 64.9%）、#171598 Weierstrass…R2.H2（短 35.5%）、#169183 mo-435068（短 10.0%） | 这 4 个开在 12-01，基于旧 main，需要用当前客户端对同一文件重跑 `tools/oma.sh submit` |
| 重复，B 类缩短候选待编译 | #157547、#157570（两个 Erdos1052 的 step） | 候选在 `lts_shorten/cand/`，未编译 |
| 重复，没有可行的缩短路线 | #171008 oeis-a358359、#168728 mo-254963（disproof）、#167066 oeis-a354960、#157383 Erdos1052 R2.H4…、#157502 oeis-a229141 | #157502 审计时记为“仍有机会”，但今天 upstream/main 已有该题证明（180510），我方 283683 更长，已成真正的重复 |
| 仍有机会（无他人已合并） | #171120 mo-333764、#170510 mo-362200、#170382 mo-198333（站点状态 sent，尚未检查）、#160271 mo-414796（CI success） | 竞争多，只能等 merger |
| 无法判断 | #168634 oeis-a395746 | 题已被拆成 reduction/step，直接证明是否仍被接受，没查到明文 |
- 为什么 0 merged：上游单个 merger 长跑任务逐个下判决，积压约 5 万个 open PR；我方 PR 被排到哪里查不到（**未核实**）。

#### (b) ACCEPTED 但未提交（本地检查器通过，GitHub 上没有对应 PR）
来源：`LTS_pr_audit.md` §2–3；已按 `lts_shorten/README.md` 与今天的 PR 列表更新。

| 类别 | 题目 | 状态 |
|---|---|---|
| 已提交（上面 #a） | mo-259278、mo-211790 | 已有 PR |
| 仍可提交（审计 §3 的建议顺序） | mo-207466、mo-365392（6 KB）、mo-459972（6.9 KB，竞争 3 个）、mo-264952（20 KB，已有更早的他人 open PR）、oeis-a117351（204 KB，最后做；先确认检查器能否在限制内通过） | 需用户批准，GK 清关，一个执行者 |
| **走“更短证明”通道**（今天有新发现） | **mo-209033**（今天被 thijsmissiaen 合并；我方 14275 对 main 27577，短 48.2%）、**mo-349777**（今天被 StartupBros #145471 合并；2460 对 2891，短 14.9%） | mo-209033 是新提交，**不在用户已批准的 8+6 名单里，需要另行批准**；mo-349777 同理 |
| 已被他人解出，不要重复提交 | mo-215290、mo-238418、mo-273402、mo-285993、mo-308007、mo-358657、mo-426184、mo-476575、mo-72688 | 我方本地文件与 main 逐字相同（worker 在含 main 证明的 worktree 里直接拿的），只能对 main 的证明做 golf |
| 无法判断，不要动 | mo-158437、mo-349777（见上，现已走缩短通道）、mo-402900、mo-460685、mo-88382、mse-2494916、oeis-a294472 | 见审计 §3 第 2 项的各题说明 |

#### (c) 更短证明机会（`/workspace/handover/lts_shorten/README.md`，只读分析，**候选全未编译**）
- A 类（现成 ACCEPTED，已满足 5%/20 字符，不用改代码）：mo-209033、mo-459833（#170503）、oeis-a179525（#170536）、mo-349777、Weierstrass…R2.H2（#171598）、mo-435068（#169183）。**推荐 Codex 先验证的前 3 题：mo-209033、mo-459833、oeis-a179525。**
- B 类（结构性缩短候选，在 `lts_shorten/cand/`）：mo-328267（短 30.6%）、mo-215290、mo-273402（改动最小）、mo-238418、两个 Erdos1052 题。
- C 类（靠改名，有规则风险）：mo-285993、mo-308007、mo-323746、mo-358657、mo-72688；D 类（纯机械改名）：不推荐；E 类：没有机会。join.ts 写明“只改变量名或删注释不够”，**C/D 类除非用户和 GK 明确接受，不要做**。
- 第二轮 `lts_shorten2/` 正在进行（17:33 才创建，只有 6 个 main 证明副本，没有结论）。

#### (d) 新题草稿的编译队列（按信心排序）
全表见 `/workspace/handover/lts_deep_index.md`。**所有草稿都没有编译过。** 摘要：
| 档 | 题目（按编译优先级） |
|---|---|
| A / A−（先编译） | mo-137664、mo-76136、mo-412548、mo-440451、arxiv-2205.07144、mo-370427、mo-288505、arxiv-1804.05047 |
| B+ | mo-204275、mo-396068、mo-285531、arxiv-2307.06069、mo-52355、mo-487403 |
| B | arxiv-2312.15845、mo-428554、arxiv-2008.11470、mo-259569、mo-382643、arxiv-1904.13284、arxiv-2610.15234、mo-84207（竞争高） |
| 最后做 / 竞争烈 / 工程重 | mo-381946（极短但已被 3 个单题 PR 蜂拥）、mo-352463、mo-472150、mo-238012、mo-424136、mo-413429、mse-2148523 |
| 已被他人解出 | mo-202645（main 上已有证明）；不排编译队列 |
| 另有 | mo-415945（只有 Gemini 草稿 pass 2 可用，pass 1 有 4 处错误，别用） |

非作者复核（`/workspace/handover/review_gemini/lts_review.md`，静态审阅，没跑 Lean）：mo-84207、mo-472150 的 Gemini pass-2 草图“可用，先拿去编译”；mo-415945 用 pass 2；**mo-413429 有一处确定的 bug（`hC` 的 `rw [← Subgroup.card_top]`），mo-424136 有 3 处脆弱点，其共轭路线不可用**（相关 Mathlib PR 晚于 checker 用的 Mathlib，commit `0df444a`，2026-08-21）。mo-413429 公开仓库 Vilin97/lean-pool 有现成证明（Apache-2.0）：**本批没有读也没有复用**，借用前要用户 + GK 决定。

### 1.2 量化研发

**主仓库**：`Quantative-Strategy`；本地推送用克隆 `/workspace/quant_repo_staging/Quantative-Strategy`，HEAD `5fbb5a8`（11-30），工作树干净；远端 main `884c3a3`（12-01，docs only），本地**没有**未推送的提交，但落后远端 1 个提交（采集时，**现在是否变了未核实**）。

**状态**：
- 调度器 `sched_v5.sh` 在运行，但 `queue.txt` 为空（0 行）——没有新活。`d2/STAGE_HOLD` 和 `d2/HOLD_WRITERS` 两个标记文件仍在；`STOP`、`PAUSE_NEW` 不存在；`GKFIX_DONE` 存在。
- 仓库内容（README 统计，**行数可能与文字有出入，未核实**）：已收录 68、`strategies/` 197 个 .py、`strategies/` 内 PENDING 60、`pending/` 343 个目录。
- 未决项：self_932 等 GK 抽查才可发布；505 META sha 不一致留给 GK。

**今天的独立审阅结论**（`/workspace/handover/quant_review/README.md`，Grok Bot 做；197 个策略机械筛查 + 16 个逐行深审 + 2 个独立复现）：
- 68 个“已收录”策略里只有 21 个的原始 Sharpe 高于自带基准；领先 ≥0.1 的只有 6 个（543、148、323、463、100、504），其中 543 和 148 的超额主要来自事后选定的股票池（独立复现：543 同池等权 Sharpe 1.286 对策略 1.268；148 同池等权 0.814、随机选 6 只中位数 0.711，策略 0.872），504 换成超额 Sharpe 反而跑输 SPY，323 的绝对 Sharpe 只有 0.18。
- **结论：按当前证据，仓库里没有一个策略可被视为“有可信超额”。** 代码层面的前视处理普遍规范（t 收盘出信号、t+1 成交，ML 标签有成熟度检查），问题在研究设计和结论口径。
- 最严重的 5 个问题：幸存者/事后选定股票池（10 个策略）；基准选错或不展示（47/68 跑输自身基准）；README 用原始 Sharpe 而非超额；库级多重检验没校正（约 540 次试验，全零技能时最好的 Sharpe 也约 0.79）；OOS 是回顾性的且样本太短。
- 没做的：343 个 `pending/` 和 69 个 INVALID 策略没有逐个深审；没读其他仓库。
- Gemini 的 quant 研究笔记（`/workspace/gemini_burn/quant_*.md`）经非作者复核（`/workspace/handover/review_gemini/quant_review.md`）：引用大体可信，但有 6 处引用要更正（HOP 2017 的净收益应为 7.3%；HXZ 动量存活率应为 63.2%；AHXZ 原始价差 t 值应为 −3.10；Daniel & Moskowitz 的 Sharpe 数字找不到出处；Chordia 阈值 3.84/3.38；McLean–Pontiff 的 58% vs 32 个百分点）；Novy-Marx & Velikov 的 48bp/16bp 未核到出处，标“待核”；volscaling 笔记里的 MM 结论必须改成“全样本 c 下成立；实时 c 下优势消失”。数字复现（Ken French 公开数据）与 Gemini 一致。复现脚本 `/workspace/handover/review_gemini/repro/repro_volscaling.py`。
- cite-audit（BI 论文引用核对，Gemini 做 33 条，Grok Bot 抽查 15 条）：证据原文全部属实、状态标注保守；稿件 draft1105.txt L121–122 把 [19] 的刊期写成 5 月，应是 2024 年 4 月（DSS vol 179）。要把 UNVERIFIABLE/PARTIAL 升级，需要用浏览器打开 ScienceDirect（OA）和 SAGE 的 CARMA 补充材料，本机被 403 拦截，**没有人被派去做**。（`/workspace/handover/review_gemini/cite_review.md`）

**接手者最先该核对的 10 件事**（原文 `quant_review/README.md` §4）：
1. 每个 ACCEPTED 策略按“策略 − 同池等权基准”重算超额，加 bootstrap 置信区间；README 表加基准列和差值列。
2. README 的 Sharpe 列统一改成超额 Sharpe（BIL 或 ^IRX）。
3. 对 10 个个股名单策略（106、107、112、148、167、194、199、307、391、543）标“仅限该存续名单”，或改用按时点的股票池重跑；没有按时点的数据就标“不可评估”。
4. 391：修正前不要引用 OOS 结论（名单出自 2025 年 7 月论文，却回测 2023–2025 OOS）。
5. 107：撤下“非流动性溢价”的结论。
6. 按全库约 540 次试验计算 deflated Sharpe 或做 Reality Check，再决定是否保留任何“有效”的表述。
7. 对没算滑点的高换手策略（125、304、130、100 等）跑 5bp 和 10bp 两档成本敏感性。
8. 336、350、304：延长样本或延长 IS/OOS 后重跑。
9. 抽查 60 个 `strategies/` 内 PENDING 和 343 个 `pending/` 的股票池（已作废的 484、551、553 内嵌了个股名单，PENDING 里可能有同类问题）。
10. 把每次复跑用的价格快照存档（哈希加文件，放 Drive），修正约 40 个文件 MDD 未计初始 1.0 的问题。

> 注：1–3、6 是研究层面的重算，**改 README 或仓库内容属于对外写入**，要走 §3 的流程；纯本地重算不受此限。

---

## 3. 规则与禁区

来源：仓库治理规则（同步包省略路径）。

### 3.1 通用
- **Git 身份**：禁止 `git config --local user.name/user.email`（所有 worktree 共用一份 `.git/config`）。提交一律用一次性 `git -c user.name="…" -c user.email="…" commit …`，或 `--author`。Codex 用 `--reset-author` 时不得保存或恢复 local git 配置。已误标的历史不改写。（`git-identity.md`）
- **不 force push，不改写历史**。fork 的 main 不得 force push。
- **推送前先跑 gitleaks**，再推；推完用 `git ls-remote origin refs/heads/main` 核验，并把新 main 哈希和脚本原始输出报给 GK。（`HANDOVER_quant_and_lts.md` §2.4）
- 提交 PR 会以 `thejaytang` 的名义公开出现，用户和 GK 都要明确同意。（`LTS_pr_audit.md` §3）

### 3.2 量化（GK 规则，仍有效）
- 只用**公开免费数据**（其余数据与账户类限制见仓库治理规则，本同步包不含相关内容）。
- 新策略**只能进 PENDING**（11-27 17:52 放宽）；全部 83 个 INVALID 项处理并经 GK 抽查前，不得进已收录表。已发布的 137 个策略没有独立 GK 审查，**一个都不得进入投资系统**。（`d2/gk_ruling_20261127.md`）
- 有已知前视的回测数字一律无效。禁用词：“可交易/已验证/tradable/verified”。README 必须有“研究用途，非投资建议”。
- **STAGE_HOLD、HOLD_WRITERS 保持**。

### 3.3 LTS
- 一个 handle 的租约最多 10 个（`too_many_leases`）；每个 worker 独立 worktree，**不要碰运行中 worker 的 worktree 和进程**。
- 官方检查走 `scripts/oma-check.sh`，持 `runs/check.lock`，同一时间一个，实测约 7.6 GiB RSS；机器 16 GB，Lean 并发会被内存击杀，**不要加并发**。
- 不重复提交已被他人解出的题；“先关死重复再提交新的”是上游要求（用户尚未批准关闭）。
- 不要把 `result=submitted https://…/pull/N` 里的 N 当作我方 PR，以 GitHub 搜索为准。
- 不要靠单纯改变量名或删注释去满足 5% 规则；join.ts 明说不行。
- 官方证明规则：恰好一个 `theorem OMA.solution`/`OMA.disproof`，禁用 `sorry/axiom/native_decide`，只许公理 propext/Classical.choice/Quot.sound。
- 不要对 GitHub 密集调 API：本机对 GitHub 和 raw.githubusercontent.com 频繁被 429，退避并放慢。

---

## 4. 接手第一步操作清单

按顺序，前 6 步都是只读：

1. **读本文件，再读 `lts_deep_index.md`、`lts_shorten/README.md`、`quant_review/README.md`。**
2. **查 PR 现状**（只读，一两次 GET 即可）：`gh api -X GET search/issues -f q='repo:lefttosolve2/open-math-agents type:pr author:thejaytang' -f per_page=100`。对照 §1.1(a) 的 19 个，看 Codex 有没有新提交；对 08:00 之后提交的，确认哪些 8+6 名单里的题还没交。
4. **查 `lts_shorten2/` 是否已有 README**，若有，把结论并进 `lts_deep_index.md` 的占位；**查 `lts_deep4/` 是否出现**，同样并入。
5. **重新 fetch 上游并重查**每个要编译的题在 main 上有没有 `proofs/<id>.lean`（今天已有两题几小时内被他人合并）。
8. 获得仓库所有者批准之后：
   - 若批准 PR 刷新：向 Gatekeeper 申请清关 → 指定**一个**执行者（建议 Codex）→ 逐个 `source /opt/lefttosolve/env.sh && tools/oma.sh submit`，先确认 worktree 干净，遇 429/5xx 就停，间隔几秒。
   - 若继续量化：先做 §1.2 的 1–2、4–5、7（纯重算，不碰仓库），产出写进 `/workspace/handover/` 之类的本地目录，再由 GK 决定怎么进仓库。
9. 编译验证：先 `lts_deep_index.md` 的 priority 1–8，再 9–14；一次一个，持 `check.lock`，不开并发。编译通过的才能进“ACCEPTED 未提交”清单，之后按 §3 流程提交。
10. 每条结论带来源路径；没核实就标“未核实”。

---

## 6. 本文件没有核实的事项

1. Codex 对 8+6 题的实际提交进度（只看到 3 个新 PR）；mo-259278 是否因之前的 submit 失败而需要特别处理。
2. LTS worker w1–w4 现在是否仍在运行，及其今天的 ACCEPTED 新增（`runs/` 下可能还有 02:40 之后的新结果，我没有重扫）。
3. `lts_shorten/cand/` 所有候选、`lts_deep*`、`G/lts_*`、`G/web_answers/w11–w16` 里所有证明：**全部未编译**。
4. 量化远端 main 是否仍是 `884c3a3`；self_932 GK 抽查结果；505 META sha。
5. `lts_shorten2/` 的结论；Gemini 在 18:35 后的新产出（它会补跑 LTS/量化与 BI prompts，并在剩约 5% 时停手）。
6. 用户说的“两个 GitHub 仓库”的本意：我判断是 `Quantative-Strategy` 和 `open-math-agents`。
