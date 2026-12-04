# LTS 深度草稿总表（lts_deep + lts_deep3），按“编译优先级”排序

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

- 生成：2026-12-04 17:4x（Europe/Oslo）。来源：`lts_deep/README.md`、`lts_deep3/README.md`、`lts_scout/README.md`、`review_gemini/lts_review.md`、`/workspace/gemini_burn/web_answers/`。
- **所有草稿都没有编译过**（没人跑过 lake / lean / oma-check）。“信心”是草稿作者对数学和 Lean 写法的估计，不是编译结果。
- 编译优先级的定义：先按信心档（A → C），同档内按“竞争少 > 证明短 > 引理名已在本地 Mathlib 核对”排。竞争少是因为先合并者胜，后到者要比已合并证明短 ≥5% 且 ≥20 字符（`tools/prooflen.py`）。
- 本地 `upstream/main`（commit `8a5897a464`，2026-12-04 16:30 UTC 提交）检查：**mo-202645 已经在 main 上有 `proofs/mo-202645.lean`（888 字节），已被他人解出，从编译队列降为“仅当能更短才做”。** 其余 30 题在该 ref 上没有 `proofs/<id>.lean`。该 ref 只是本地副本，**开编译前先重新 fetch 并再查一次**（今天 mo-209033、mo-349777 就是在几小时内被他人合并的）。
- 路径前缀：`D1` = `/workspace/handover/lts_deep/`，`D3` = `/workspace/handover/lts_deep3/`，`GB` = `/workspace/gemini_burn/`。
- 预估 prooflen 是草稿作者的估计（去注释去空白字符数）。

## 一、总表（编译优先级顺序）

| 优先级 | 题目 id | 批次 | 信心 | 预估 prooflen | 竞争（草稿时） | 上游 main（本地 ref） | 主草稿 | 其他可用草稿 | 备注 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | mo-137664 | D3 #01 | A | 90–150 | desk 0 submit | 无 | D3/01_mo-137664.md | – | 一行 `fib_gcd` |
| 2 | mo-76136 | D1 #01 | A | 110–130 | 仅 batch ×7 | 无 | D1/01_mo-76136.md | scout 01；GB/web_answers/w11_answer.md | 一行 `fourierIntegral_gaussian` |
| 3 | mo-412548 | D3 #04 | A− | 120–350 | desk 0 submit | 无 | D3/04_mo-412548.md | – | Heine–Borel 现成引理 |
| 4 | mo-440451 | D1 #02 | A− | 180–250 | 仅 batch ×10 | 无 | D1/02_mo-440451.md | scout 02；GB/web_answers/w12_answer.md | |
| 5 | arxiv-2205.07144 | D3 #08 | A− | 200–500 | desk 0 submit | 无 | D3/08_arxiv-2205.07144.md | – | 化简后非负性 / `linarith` |
| 6 | mo-370427 | D1 #07 | A− | 220–320 | 单题 ×1 | 无 | D1/07_mo-370427.md | scout 07；GB/web_answers/w16_answer.md | |
| 7 | mo-288505 | D1 #09 | A− | 200–280 | 单题 ×2 | 无 | D1/09_mo-288505.md | scout 09；GB/web_prompts2/x02（prompt 已写，无答案） | |
| 8 | arxiv-1804.05047 | D1 #08 | A− | 400–550 | 单题 ×3（2 个晚于陈述合并） | 无 | D1/08_arxiv-1804.05047.md | scout 08；GB/web_prompts2/x01（无答案） | |
| 9 | mo-204275 | D1 #03 | B+ | 200–450 | 仅 batch | 无 | D1/03_mo-204275.md | scout 03；GB/web_answers/w13_answer.md | `field_simp` |
| 10 | mo-396068 | D1 #04 | B+ | 320–550 | 仅 batch ×5 | 无 | D1/04_mo-396068.md | scout 04；GB/web_answers/w14_answer.md | tsum 绝对值界 |
| 11 | mo-285531 | D1 #05 | B+（已深化，3 条路线） | 350–1100 | 仅 batch ×7，无单题 open | 无 | D1/05_mo-285531.md | scout 05；GB/web_answers/w15_answer.md | 完整可粘贴 `theorem OMA.solution`；风险在 `deriv` 的形状 |
| 12 | arxiv-2307.06069 | D3 #06 | B+ | 350–900 | desk 0 submit | 无 | D3/06_arxiv-2307.06069.md | – | 矩阵计算归纳 |
| 13 | mo-52355 | D1 #11 | B+ | 600–1200 | 单题 ×3 + batch | 无 | D1/11_mo-52355.md | scout 10；GB/web_prompts2/x03（无答案） | 纯 `field_simp`，非零性已写 |
| 14 | mo-487403 | D1 #10 | B+（已深化） | 900–1300 | 单题 ×1 + batch | 无 | D1/10_mo-487403.md | scout 11；GB/web_prompts2/x04（无答案） | arctan 公式链 |
| 15 | arxiv-2312.15845 | D3 #07 | B | 500–1100 | desk 0 submit | 无 | D3/07_arxiv-2312.15845.md | – | 加权和上界 |
| 16 | mo-428554 | D1 #14 | B | 700–1200 | 单题 ×3 | 无 | D1/14_mo-428554.md | scout 16 | 先试归纳路线 B |
| 17 | arxiv-2008.11470 | D1 #12 | B | 500–900 | 单题 ×1? + batch | 无 | D1/12_arxiv-2008.11470.md | scout 14；GB/web_prompts2/x05（无答案） | 符号整理是风险 |
| 18 | mo-259569 | D1 #13 | B | 900–1500 | 单题 ×2 + batch ×3 | 无 | D1/13_mo-259569.md | scout 15 | filter 代码长但标准 |
| 19 | mo-382643 | D3 #03 | B | 700–1400 | desk 0 submit | 无 | D3/03_mo-382643.md | – | zeta HasSum，换序工程 |
| 20 | arxiv-1904.13284 | D3 #05 | B | 800–1600 | desk 0 submit | 无 | D3/05_arxiv-1904.13284.md | – | `TrivSqZeroExt` 同构 |
| 21 | arxiv-2610.15234 | D3 #09 | B | 700–1500 | desk 0 submit | 无 | D3/09_arxiv-2610.15234.md | – | `Ring.choose` 分母 |
| 22 | mo-84207 | D1 #16 + D3 R05 | B（修订后；竞争仍高） | 800–1400 | 单题 ×5（最高） | 无 | D3/R05_mo-84207.md（修订版）；D1/16_mo-84207.md | GB/lts_mo-84207.md（Gemini pass 2，非作者复核“可用，先拿去编译”）；scout 17 | 脆弱步：`ordCompl` 与 `exists_eq_two_pow_mul_odd` 一致性。竞争高，可能已晚 |
| 23 | mo-381946 | D1 #06 | A，但“时机 D” | 90–120 | 单题 ×3 | 无 | D1/06_mo-381946.md | scout 06 | 极短，但已被三个单题 PR 蜂拥，大概率已晚；只在有空闲额度时试 |
| 24 | mo-352463 | D1 #15 | B− | 500–900 | 单题 ×2 | 无 | D1/15_mo-352463.md | scout 13 | 第三同构 |
| 25 | mo-472150 | D1 #18 + D3 R01 | B−（修订后） | 1000–2000 | 单题 ×3 | 无 | D3/R01_mo-472150.md（修订版）；D1/18_mo-472150.md | GB/lts_mo-472150.md（Gemini pass 2，非作者复核“可用，先拿去编译”）；scout 18 | 脆弱步：素数幂望远镜 / `divisors_prime_pow` 形状 |
| 26 | mo-238012 | D1 #17 + D3 R04 | B−/C+（修订后） | 1000–2500 | 单题 ×1 | 无 | D3/R04_mo-238012.md（修订版）；D1/17_mo-238012.md | scout 12 | 全空间 `decide` 成本高；改见证表 + C(6,3) |
| 27 | mo-424136 | D1 #19 + D3 R02 | C+ | 900–1800 | 单题 ×2 + batch | 无 | D3/R02_mo-424136.md（修订版）；D1/19_mo-424136.md | GB/lts_mo-424136.md（Gemini pass 1）；scout 19 | 非作者复核：Gemini 草稿有 3 处脆弱（`pairPart_inj` simp、card=0 的 `simpa` 方向、`cons_swap`），**共轭路线不可用**（相关 Mathlib PR 晚于 checker 的 Mathlib） |
| 28 | mo-413429 | D1 #20 + D3 R03 | C+ | 1200–2500 | 单题 ×2 | 无 | D3/R03_mo-413429.md（修订版）；D1/20_mo-413429.md | GB/lts_mo-413429.md；scout 20 | Gemini 草稿有确定 bug（`hC` 的 `rw [← Subgroup.card_top]` 改写错对象，修法见 `review_gemini/lts_review.md`）。**公开仓库 Vilin97/lean-pool 有现成 Lean 证明（Apache-2.0），本批没有读也没有复用；要不要借用需用户和 Gatekeeper 决定（署名、“已在别处已知”审查）** |
| 29 | mse-2148523 | D3 #10 | C+ | 1500–3500 | desk 0 submit（多人 too_hard） | 无 | D3/10_mse-2148523.md | – | 长数论，最烧额度，最后做 |
| – | mo-202645 | D3 #02 | A− | 400–800 | desk 0 submit | **已在 main（888 字节）** | D3/02_mo-202645.md | – | **已被他人解出**。只有当草稿能比 main 上的证明再短 ≥5% 且 ≥20 字符才有意义，基本可跳过 |
| – | mo-415945 | scout 21（无 deep 草稿） | 草稿 pass 2 “可用”，pass 1 有 4 处错误 | – | 单题 ×1 + batch | 无 | GB/lts_mo-415945.md（用 pass 2 Sketch A，B 也可行；**pass 1 不要用**） | scout 21 | 奇阶 Galois ⇒ 全实；API 风险最高，Lean 风险中。没有 lts_deep 草稿，所以不在 1–29 的排序里 |

## 二、分档摘要

- **第一梯队（先编译，预计一次到位概率较高）**：priority 1–8。其中 1、3、5 竞争最小（desk 0 submit）。
- **第二梯队**：priority 9–14（B+），其中 mo-285531 无单题 open 竞争。
- **第三梯队**：priority 15–23（B）。
- **工程重或竞争烈（最后做）**：priority 24–29。

建议的编译验证批次（跟 `lts_deep/README.md` 与 `lts_deep3/README.md` 的建议一致，只是合并了排序）：先 1–8（一个下午内可跑完），再 9–14，最后看额度决定 15 之后。

## 三、编译时必须做的三件事（来自 `lts_deep/README.md` 规则摘要）

1. 提交格式：`import OMAStatements.S_<ssan(id)>`，唯一 `theorem OMA.solution : type_of% @OMA.S_<ssan(id)>.main := …`；`ssan(id) = "S_" + 非字母数字→_`。
2. 禁用 `sorry`、`axiom`、`native_decide`、字符串字面量等（`tools/lint.py`）。
3. 官方 Lean 检查走 `scripts/oma-check.sh`（同一时间一个，实测约 7.6 GiB RSS），不要并行另开 `lake`；提交（`tools/oma.sh submit`）是对外写入，要用户批准 + Gatekeeper 清关，**且只能由一个执行者做**。

## 四、占位（将来补充）

### lts_deep4/（尚未生成）
| 优先级 | 题目 id | 批次 | 信心 | 预估 prooflen | 竞争 | 上游 main | 主草稿 | 其他草稿 | 备注 |
|---|---|---|---|---|---|---|---|---|---|
| （待补） | | | | | | | | | |

目录 `/workspace/handover/lts_deep4/` 在写本表时（17:40）还不存在。出现后，把它的 README 总表并入上表，再按上述优先级定义重排。

### lts_shorten2/（进行中）
`/workspace/handover/lts_shorten2/` 在 17:33 被创建，当时里面只有 `main/`（6 个 main 的证明副本：mo-215290、mo-238418、mo-273402、mo-328267 和两个 Erdos1052 R 题）以及空的 `stmt/`、`work/`，**还没有 README 或结论**。它是 `lts_shorten/`（更短证明机会）的第二轮，最可能是在把 B 类候选做真实编译。结论出来之前不要把它当事实。

| 题目 id | 上轮（lts_shorten）候选长度 | main 长度 | 第二轮结果 | 备注 |
|---|---|---|---|---|
| （待补） | | | | |

注意：`lts_shorten/` 的“更短证明”（17 题）与本表的“新题证明”是两个不同的队列，不要混。更短证明的队列见 `HANDOVER_20261204_final.md` §1.1。
