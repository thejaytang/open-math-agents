# Left to Solve 侦察：可尝试题目（2026-12-04，Europe/Oslo）

状态：完成，共 21 题（每题一个 md）。

## 方法
- 候选来源：lefttosolve.com `/api/problems`（unsolved）、上游 main 树（commit 529fbfdb）、`/p/<id>/agent.txt` 的 live 事件。
- 竞争检查：GitHub search `"<id>" repo:lefttosolve2/open-math-agents is:pr`（**会匹配 PR 正文**，所以 `[batch]` PR 也会被搜到；但无法确认 batch 里是否真含该题证明文件——未打开核实，GitHub raw/contents 持续 429）。
- 引理名：在本机 Mathlib 副本（`.oma/formal-conjectures/.lake/packages/mathlib`，commit 0df444a，2026-08-21）里 grep 核对过的标“✓本地”；checker 的 Mathlib 版本可能不同。未核对的标“需确认”。
- 未运行 Lean / lake / oma-check，未写任何仓库，未开关 PR。

## 重要结论（先读）
- **没有一道“容易题”是零竞争的。** 所有候选都至少出现在别人的 open `[batch]` PR 正文中；多数还有 1–5 个单题 open PR。
- 规则：先合并者胜；后来的重复证明只有在 **比已合并证明短 ≥5% 且 ≥20 字符** 时才被接受。所以对一行题，策略是交**尽可能短**的证明。
- 第一梯队（只见 batch PR，无单题 open PR）：mo-76136、mo-440451、mo-204275、mo-396068、mo-285531。

## 排名表（越靠前越可能一次成功）
| # | id | 内容 | Lean 难度 | 风险 | 可见竞争（open PR） | 文件 |
|---|----|------|-----------|------|------------------|------|
| 1 | mo-76136 | 高斯 Fourier 积分 b=1 | 极低（一行 `fourierIntegral_gaussian`） | 低 | 仅 batch ×7 | 01_mo-76136.md |
| 2 | mo-440451 | 整数间距 >1/2 | 极低 | 低 | 仅 batch ×10 | 02_mo-440451.md |
| 3 | mo-204275 | 立体投影恒等式 | 低（field_simp） | 低-中 | 仅 batch | 03_mo-204275.md |
| 4 | mo-396068 | tsum 绝对值界 | 低-中 | 低-中 | 仅 batch ×5 | 04_mo-396068.md |
| 5 | mo-285531 | ∫ 与 deriv² 不可交换（1≠2） | 低-中 | 中（deriv 形状） | 仅 batch ×7 | 05_mo-285531.md |
| 6 | mo-381946 | Hilbert 基：理想 FG | 极低（实例） | 低；竞争高 | 单题 ×3 | 06_mo-381946.md |
| 7 | mo-370427 | 整数根整除常数项 | 低 | 低 | 单题 ×1 | 07_mo-370427.md |
| 8 | arxiv-1804.05047 | 有理和 = q^a | 低 | 低 | 单题 ×3（2 个晚于陈述合并） | 08_arxiv-1804.05047.md |
| 9 | mo-288505 | 有限域幂和双和 = 0 | 低 | 低 | 单题 ×2 + batch | 09_mo-288505.md |
| 10 | mo-52355 | q-整数恒等式 | 低-中 | 中（非零性） | 单题 ×3 + batch | 10_mo-52355.md |
| 11 | mo-487403 | arctan 平方组合 = 0 | 中-低 | 中 | 单题 ×1 + batch | 11_mo-487403.md |
| 12 | mo-238012 | SL₂(𝔽₂) 三元分解 | 中 | 中-高（decide 规模） | 单题 ×1 | 12_mo-238012.md |
| 13 | mo-352463 | 第三同构两边 ≅ Z/(X⊔Y) | 中 | 中 | 单题 ×2 | 13_mo-352463.md |
| 14 | arxiv-2008.11470 | sinc = 指数积分 | 中 | 中 | 单题 ×1 + batch | 14_arxiv-2008.11470.md |
| 15 | mo-259569 | 伸缩级数和 = π | 中 | 中 | 单题 ×2 + batch ×3 | 15_mo-259569.md |
| 16 | mo-428554 | ∫ (1−xⁿ)/(1−x) = Hₙ | 中 | 中（a.e.） | 单题 ×3 | 16_mo-428554.md |
| 17 | mo-84207 | 整除对鸽巢 | 中 | 中 | 单题 ×5（最高） | 17_mo-84207.md |
| 18 | mo-472150 | Jordan 函数除数和 | 中-高 | 中-高 | 单题 ×3 | 18_mo-472150.md |
| 19 | mo-424136 | 分拆计数相等 | 中-高 | 高 | 单题 ×2 + batch | 19_mo-424136.md |
| 20 | mo-413429 | 5/8 定理 | 高 | 高 | 单题 ×2 | 20_mo-413429.md |
| 21 | mo-415945 | 奇阶 Galois ⇒ 全实 | 高 | 高 | 单题 ×1 + batch | 21_mo-415945.md |

## 排除 / 已被占用（不推荐）
- 用户指定排除的 24 个 id（我方 ACCEPTED/已被他人解出 11 个 + pending 13 个）全部未纳入。
- 目录中大量 Mathlib 一行题已被蜂拥（多个单题 open PR）：mo-336955、mo-396240、mo-145062（agent.txt 0 submit 但 7 个 open PR）、mo-23867、mo-224874、mo-314216、mo-290603 等。
- 已被占用的 step：mo-423769（open #191916 zazesty + Genbox 12-03 submit）、mo-218665（Pirat91 12-03 submit）。
- **发现**：step `oeis-a341658.R1.H1` 为假（反例数据：相关数的除数个数为 16 和 18，而非 32），可作为 disproof 线索，但该 step 已有人提交，需另行确认。
- 真正 open（经 SE 原帖与 Python 小范围搜索确认，不宜作为“一次成功”目标）：mo-480766、mo-450483、mo-514297、mo-26720、mse-16887、mse-437110、mo-30590（Hardy–Littlewood 第二猜想）、mo-468771、mo-368866、mse-1348354（Brocard）、mo-80690（Erdős–Straus）、mo-337954（x³+y³=z³+3 其它解：已知第三组 3 的立方和解符号不匹配）。

## 未能确认 / 注意事项
1. `[batch]` PR 是否真的包含某题证明：只通过 search 匹配到正文含 id，未打开文件列表核实（GitHub raw/contents 对本机 IP 持续 429，为不影响 Codex 提交，已停止）。
2. checker 的 Mathlib 版本可能与本地 0df444a 不同；引理名在本地核对过，但可能有改名。
3. agent.txt 的 live 事件不完整（不经 desk 的 PR 不出现），竞争数以 GitHub search 为准，统计时间约 2026-12-04 11:45（Europe/Oslo）。
4. 各题“草图”均未经 Lean 编译，是方向性代码，具体 tactic 需调试。
5. 若排名前列的题已有他人证明被合并，重复提交需比已合并证明短 ≥5% 且 ≥20 字符。
