# 09 · Erdos470：奇数 n 的任何因子子集之和都不等于 2

**未编译。**

## 步骤
- ID：`Erdos470.erdos_470.parts.i.R2.H2.R3.H1`（19 分，open PR 2 个）
- 文件头：`import OMAReductions.R_Erdos470_erdos_470_parts_i_R2_H2_R3`
- 目标：`OMA.R_Erdos470_erdos_470_parts_i_R2_H2_R3.H1`

```lean
def H1 : Prop := ∀ n : ℕ, Odd n → ∀ s ⊆ n.divisors, ∑ d ∈ s, d ≠ 2
```
（reduction 文件第 456 行。该文件有 `open Finset ArithmeticFunction`，但这不会影响 H1 的项：`n.divisors` 是 `Nat.divisors`。）

## 数学证明
设 n 是奇数，s ⊆ divisors(n)，并假设 Σ_{d∈s} d = 2。s 中每个 d 都整除 n，所以 d 是奇数且 d ≥ 1。又因为各项非负，d ≤ Σ = 2，所以 d = 1，即 s ⊆ {1}，Σ ≤ 1 < 2，矛盾。∎

## 路线 A（逐项 = 1，再比较和）
```lean
import OMAReductions.R_Erdos470_erdos_470_parts_i_R2_H2_R3

theorem OMA.solution : OMA.R_Erdos470_erdos_470_parts_i_R2_H2_R3.H1 := by
  intro n hn s hs h2
  have h1 : ∀ d ∈ s, d = 1 := by
    intro d hd
    have hpos : 0 < d := Nat.pos_of_mem_divisors (hs hd)
    have hle : d ≤ 2 :=
      (Finset.single_le_sum (f := fun i => i) (fun i _ => Nat.zero_le i) hd).trans h2.le
    obtain ⟨k, rfl⟩ := hn.of_dvd_nat (Nat.dvd_of_mem_divisors (hs hd))
    omega
  have h3 : ∑ d ∈ s, d ≤ ∑ d ∈ ({1} : Finset ℕ), d :=
    Finset.sum_le_sum_of_subset fun d hd => by simp [h1 d hd]
  rw [Finset.sum_singleton] at h3
  omega
```

## 路线 B（`subset_singleton_iff` 分情况）
```lean
theorem OMA.solution : OMA.R_Erdos470_erdos_470_parts_i_R2_H2_R3.H1 := by
  intro n hn s hs h2
  have hsub : s ⊆ {1} := by
    intro d hd
    have hpos : 0 < d := Nat.pos_of_mem_divisors (hs hd)
    have hle : d ≤ 2 :=
      (Finset.single_le_sum (f := fun i => i) (fun i _ => Nat.zero_le i) hd).trans h2.le
    obtain ⟨k, rfl⟩ := hn.of_dvd_nat (Nat.dvd_of_mem_divisors (hs hd))
    rw [Finset.mem_singleton]
    omega
  rcases Finset.subset_singleton_iff.1 hsub with rfl | rfl <;> simp at h2
```

## Mathlib 引理（本地核对）
| 引理 | 位置 |
|---|---|
| `Odd.of_dvd_nat` | `Algebra/Order/Ring/Abs.lean:274`：`(hn : Odd n) (hm : m ∣ n) : Odd m` |
| `Nat.dvd_of_mem_divisors` | `NumberTheory/Divisors.lean:114` |
| `Nat.pos_of_mem_divisors` | `NumberTheory/Divisors.lean:272` |
| `Finset.single_le_sum` | `Algebra/Order/BigOperators/Group/Finset.lean:224`（`single_le_prod'` 的 to_additive）：`(hf : ∀ i ∈ s, 0 ≤ f i) {a} (h : a ∈ s) : f a ≤ ∑ x ∈ s, f x` |
| `Finset.sum_le_sum_of_subset` | 同文件 `:446`（`prod_le_prod_of_subset'` 的 to_additive，要求规范有序，ℕ 满足） |
| `Finset.sum_singleton` | `Algebra/BigOperators/Group/Finset/Basic.lean:75`（`prod_singleton` 的 to_additive） |
| `Finset.subset_singleton_iff` | `Data/Finset/Insert.lean:149`：`s ⊆ {a} ↔ s = ∅ ∨ s = {a}` |

## 失败点预测
1. `Finset.single_le_sum (f := fun i => i) …`：结论是 `(fun i => i) d ≤ ∑ x ∈ s, (fun i => i) x`，要和 `h2 : ∑ d ∈ s, d = 2` 做 `.trans`，需要两边 defeq（beta），`.trans` 能接受 ✓。若报类型不匹配，在 `hle` 前加 `simp only at`，或改写成 `have := Finset.single_le_sum …; simp only at this; omega`。
2. `obtain ⟨k, rfl⟩ := hn.of_dvd_nat …`：d 被替换成 `2*k+1`。但 d 出现在 `hd : d ∈ s`、`hpos`、`hle` 里，`rfl` 要求 d 是局部变量 ✓（d 由 intro 引入）。
3. 路线 B 中 `simp at h2`：s = ∅ 时 h2 : `∑ d ∈ ∅, d = 2` 变成 `0 = 2`，即 False ✓；s = {1} 时变成 `1 = 2`，即 False ✓。
4. 路线 A 中 `simp [h1 d hd]`，目标是 `d ∈ {1}`：simp 先用 `h1 d hd : d = 1` 把 d 改写成 1，再由 `Finset.mem_singleton` 关闭 ✓。

## 预估 prooflen
A ≈ 560，B ≈ 520。

## 信心
**A**（两条路线都是基本 Finset 操作）。
