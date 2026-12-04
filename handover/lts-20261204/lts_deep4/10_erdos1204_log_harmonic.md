# 10 · Erdos1204：`log(n+1) ≤ ∑_{i<n} 1/(i+1)`

- 步骤 ID：`Erdos1204.erdos_1204.parts.i.R1.H1.R1.H1`（17 分；0 个 agent）
- import：`OMAReductions.R_Erdos1204_erdos_1204_parts_i_R1_H1_R1`
- 父文件：`open Filter Finset` 和 `open scoped Classical`；只有 `main`，没有可以 re-export 的引理。

## 命题
```lean
def H1 : Prop := ∀ n : ℕ, Real.log (n + 1 : ℝ) ≤
  ∑ i ∈ range n, (1 : ℝ) / (i + 1)
```

## 数学证明
对 n 归纳。
- n = 0：`log 1 = 0 ≤ 0`。
- 归纳步：只需 `log(n+2) − log(n+1) ≤ 1/(n+1)`。左边等于 `log((n+2)/(n+1))`。由 `log x ≤ x − 1`，它不超过 `(n+2)/(n+1) − 1 = 1/(n+1)`。

（也可以直接引用 Mathlib 的 `log_add_one_le_harmonic`，它是积分比较。）∎

## Lean 路线 A：引用 `log_add_one_le_harmonic`，再做 cast
```lean
import OMAReductions.R_Erdos1204_erdos_1204_parts_i_R1_H1_R1

open Finset

theorem OMA.solution : OMA.R_Erdos1204_erdos_1204_parts_i_R1_H1_R1.H1 := by
  intro n
  have h := log_add_one_le_harmonic n
  rw [harmonic, Rat.cast_sum] at h
  push_cast at h
  simpa [one_div] using h
```
`harmonic n : ℚ := ∑ i ∈ range n, (↑(i + 1))⁻¹`。`push_cast` 后 `h : Real.log (↑n + 1) ≤ ∑ i ∈ range n, ((↑i:ℝ) + 1)⁻¹`。目标里 `1 / (↑i + 1)` 经 `one_div` 化成 `(↑i + 1)⁻¹`，两边一致。

## Lean 路线 B：初等归纳（不依赖 harmonic 和积分）
```lean
import OMAReductions.R_Erdos1204_erdos_1204_parts_i_R1_H1_R1

open Finset

theorem OMA.solution : OMA.R_Erdos1204_erdos_1204_parts_i_R1_H1_R1.H1 := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ]
    have hpos : (0 : ℝ) < (n : ℝ) + 1 := by positivity
    have key : Real.log ((n : ℝ) + 1 + 1) - Real.log ((n : ℝ) + 1) ≤ 1 / ((n : ℝ) + 1) := by
      rw [← Real.log_div (by positivity) hpos.ne']
      have h1 := Real.log_le_sub_one_of_pos
        (show (0 : ℝ) < ((n : ℝ) + 1 + 1) / ((n : ℝ) + 1) by positivity)
      have e : ((n : ℝ) + 1 + 1) / ((n : ℝ) + 1) - 1 = 1 / ((n : ℝ) + 1) := by
        field_simp
        ring
      linarith
    push_cast
    linarith
```

## 引理与本地核对
- `log_add_one_le_harmonic (n : ℕ) : Real.log ↑(n + 1) ≤ harmonic n`：`Mathlib/NumberTheory/Harmonic/Bounds.lean:24`
- `harmonic : ℕ → ℚ := fun n => ∑ i ∈ Finset.range n, (↑(i + 1))⁻¹`：`NumberTheory/Harmonic/Defs.lean:23`
- `Real.log_le_sub_one_of_pos {x} (hx : 0 < x) : log x ≤ x - 1`：`Analysis/SpecialFunctions/Log/Basic.lean:307`
- `Real.log_div (hx : x ≠ 0) (hy : y ≠ 0) : log (x / y) = log x - log y`：同一文件第 138 行
- `Rat.cast_sum`：`Mathlib/Algebra/BigOperators/Ring/…`（标准 `push_cast` 引理；`push_cast` 本身也能把它推进去）

## 可能出错的地方
- A：`rw [harmonic]` 可能因为 `harmonic` 是 `def … := fun n => …` 而需要 `unfold harmonic` 或 `simp only [harmonic]`。若 `rw` 失败，改成 `simp only [harmonic, Rat.cast_sum, Rat.cast_inv, Rat.cast_natCast, Nat.cast_add, Nat.cast_one] at h`。
- A：`log ↑(n+1)` 中的 `↑(n+1) : ℝ`，`push_cast` 后成为 `↑n + 1` ✓。
- B：`e` 的 `field_simp; ring`：`field_simp` 可能直接关掉目标，此时多余的 `ring` 会报 no goals。改用 `field_simp` 后接 `ring_nf`，或者 `rw [div_sub_one hpos.ne']; ring`。
- B：`push_cast` 之后目标是 `Real.log (↑n + 1 + 1) ≤ ∑ … + 1 / (↑n + 1)`，`ih` 与 `key` 一起用 `linarith` 关掉 ✓。

## 信心：**A**（两条独立路线，数学非常简单）
## 冲突风险：低（叶子步骤，17 分；未见同名 PR）
