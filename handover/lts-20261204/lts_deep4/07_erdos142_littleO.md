# 07 · Erdos142：两个 little-o 步骤

| 步骤 ID | 分 | 命题 |
|---|---|---|
| `Erdos142.erdos_142.variants.lower.R22.H3` | 62 | `(fun _ : ℕ => (1 : ℝ)) =o[atTop] (fun N : ℕ => N / (N : ℝ).log)` |
| `Erdos142.erdos_142.variants.lower.R42.H3` | 62 | `(fun N => (r 2 N : ℝ)) =o[atTop] (fun N : ℕ => N / (N : ℝ).log)` |

import 分别是 `OMAReductions.R_Erdos142_erdos_142_variants_lower_R22` 和 `…_R42`。两个父文件都 `open Asymptotics Erdos142 Filter`（R22 还 open 了 `Real`）。

**重要发现**：`R42.lean:349` 本身就有已编译的 `lemma two_littleO`，陈述与 R42.H3 **逐字相同**。所以 R42.H3 是一行 re-export。

## 数学证明
- `log N / N → 0`，所以 `N / log N → ∞`。常数 1 是 `o(N / log N)`：对任意 c > 0，最终有 `log N < cN`，即 `1 ≤ c·N / log N`。
- R42.H3：`0 ≤ r 2 N ≤ 1`（见 01），所以 `r 2 N = O(1)`，再与上一条组合。∎

## R42.H3
**路线 A（re-export，推荐）**
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R42

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R42.H3 :=
  OMA.R_Erdos142_erdos_142_variants_lower_R42.two_littleO
```
**路线 B**：把 R42.lean 里 `two_littleO` 的证明体（第 349 行起，约 17 行）原样复制进 `theorem OMA.solution … := by …`。它依赖同文件的 `r_two_le_one`，可以写成 `OMA.R_…_R42.r_two_le_one` 引用。

## R22.H3
**路线 A：复制 R20 `two_littleO_of` 里已编译的 `hc` 子证明（R20.lean:30-38）**
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R22

open Asymptotics Filter
open scoped Topology

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R22.H3 := by
  have hlog :
      Tendsto (fun N : ℕ => Real.log (N : ℝ) / (N : ℝ)) atTop (𝓝 0) :=
    Real.isLittleO_log_id_atTop.tendsto_div_nhds_zero.comp tendsto_natCast_atTop_atTop
  apply isLittleO_of_tendsto'
  · filter_upwards [eventually_gt_atTop (1 : ℕ)] with N hN
    have hp : (1 : ℝ) < (N : ℝ) := by exact_mod_cast hN
    exact fun h => (div_pos (zero_lt_one.trans hp) (Real.log_pos hp)).ne' h |>.elim
  · simpa only [one_div, inv_div] using hlog
```
**路线 B：用 `isLittleO_iff` 按 ε 写开（未编译）**
```lean
theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R22.H3 := by
  have hlog :
      Tendsto (fun N : ℕ => Real.log (N : ℝ) / (N : ℝ)) atTop (𝓝 0) :=
    Real.isLittleO_log_id_atTop.tendsto_div_nhds_zero.comp tendsto_natCast_atTop_atTop
  rw [Asymptotics.isLittleO_iff]
  intro c hc
  filter_upwards [hlog.eventually (gt_mem_nhds hc), eventually_gt_atTop (1 : ℕ)] with N hN h1
  have hp : (1 : ℝ) < N := by exact_mod_cast h1
  have hl : 0 < Real.log N := Real.log_pos hp
  have hN0 : (0 : ℝ) < N := by linarith
  rw [div_lt_iff₀ hN0] at hN
  rw [norm_one, Real.norm_eq_abs, abs_of_pos (div_pos hN0 hl), mul_div_assoc', le_div_iff₀ hl]
  linarith
```

## 引理与本地核对
- `Real.isLittleO_log_id_atTop : log =o[atTop] id`：`Analysis/SpecialFunctions/Log/Basic.lean:450`
- `Real.log_pos (hx : 1 < x)`：同一文件第 188 行
- `Asymptotics.isLittleO_of_tendsto'`：`Analysis/Asymptotics/Lemmas.lean:396`（`alias ⟨_, isLittleO_of_tendsto'⟩ := isLittleO_iff_tendsto'`）；路线 A 的代码在 R20 / R21 / R3 / R42 里都编译过
- `gt_mem_nhds`：由 `lt_mem_nhds` 经 `@[to_dual gt_mem_nhds]` 生成（`Topology/Order/Basic.lean:126-128`）。形式为 `a < b → ∀ᶠ x in 𝓝 a, x < b`。
- `div_lt_iff₀ (hc : 0 < c) : b / c < a ↔ b < a * c`：`Algebra/Order/GroupWithZero/Basic.lean:1146`
- `two_littleO`：`reductions/Erdos142.erdos_142.variants.lower.R42.lean:349`

## 可能出错的地方
- R22 路线 A：R22 父文件还 open 了 `Real`，但我们的证明文件不会继承父文件的 `open`，需要自己写 `open Asymptotics Filter` 和 `open scoped Topology`（用来写 `𝓝`）。代码里 `Real.` 都写全了，安全。
- R22 路线 B：`mul_div_assoc'` 的方向（`a * (b / c) = a * b / c`）。如果 `rw` 失败，改用 `rw [← mul_div_assoc]`。

## 对抗式自审（R22.H3 的路线 B 不到 A 级，这里做一次）
- **假设错误**：最可能出在 `hlog.eventually (gt_mem_nhds hc)`，得到的是 `∀ᶠ N, log N / N < c`。漏洞在于：N 小时 `log N / N` 可能为负或无定义吗？N = 0 时 `log 0 / 0 = 0 < c`，没有影响。“最终”只关心大 N，而且我们另外要求了 N > 1。
- **第二处**：`abs_of_pos (div_pos hN0 hl)` 要求 `N / log N > 0`，已由 N > 1 保证。
- **结论**：数学无误，Lean 细节风险集中在 `rw` 链。修订为“A 失败才用 B”。

## 信心：R42.H3 **A+**（一行 re-export）；R22.H3 **A**（路线 A 是已编译代码的子块）
## 冲突风险：R42.H3 **高**。父文件里有同名引理，是批量 re-export PR 的典型目标，#171740 或 #180040（4 个 R42 / R1 步骤）可能已包含。**提交前先查。** R22.H3 低–中。
