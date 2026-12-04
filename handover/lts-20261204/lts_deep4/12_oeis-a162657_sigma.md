# 12 · oeis-a162657：`∑ d ∈ m.divisors, d = σ₁ m`（2 个步骤）

| 步骤 ID | 分 | import |
|---|---|---|
| `oeis-a162657.R1.H1.R1.H2` | 11 | `OMAReductions.R_oeis_a162657_R1_H1_R1` |
| `oeis-a162657.R1.H2.R1.H2` | 11 | `OMAReductions.R_oeis_a162657_R1_H2_R1` |

## 命题
```lean
def H2 : Prop := ∀ m : ℕ, (∑ d ∈ m.divisors, d) = ArithmeticFunction.sigma 1 m
```

## 数学证明
σ₁ 的定义就是因子和。∎

## Lean 路线 A：re-export 祖先根 reduction 里已编译的 `sigma_eq`
`reductions/oeis-a162657.R1.lean:184`：`theorem sigma_eq (m : ℕ) : ∑ d ∈ m.divisors, d = ArithmeticFunction.sigma 1 m`。它在命名空间 `OMA.R_oeis_a162657_R1` 中，是两个步骤 reduction 共同的祖先。
```lean
import OMAReductions.R_oeis_a162657_R1_H1_R1

theorem OMA.solution : OMA.R_oeis_a162657_R1_H1_R1.H2 :=
  OMA.R_oeis_a162657_R1.sigma_eq
```
（另一个 ID：两处 `R1_H1_R1` 换成 `R1_H2_R1`。）

## Lean 路线 B：直接用 Mathlib
```lean
import OMAReductions.R_oeis_a162657_R1_H1_R1

theorem OMA.solution : OMA.R_oeis_a162657_R1_H1_R1.H2 :=
  fun m => (ArithmeticFunction.sigma_one_apply m).symm
```

## 引理与本地核对
- `ArithmeticFunction.sigma_one_apply (n : ℕ) : σ 1 n = ∑ d ∈ divisors n, d`：`Mathlib/NumberTheory/ArithmeticFunction/Misc.lean:169`。`σ` 是 `ArithmeticFunction.sigma` 的 scoped 记号，项完全相同。
- `OMA.R_oeis_a162657_R1.sigma_eq`：`reductions/oeis-a162657.R1.lean:184`，已合并编译。

## 可能出错的地方
- B：`m.divisors` 与 `divisors m` 是同一个项（`Nat.divisors m`）✓。
- A：`sigma_eq` 的类型与 `H2` 的 body 只差一层 `∀ m`，`H2` 是 `def`，需要 delta 展开。`theorem … : H2 := sigma_eq` 能靠 defeq 通过（类似 re-export 已有大量先例）。

## 信心：**A+**
## 冲突风险：**高**。祖先里有同名定理，正是“re-export prove_H1”式批量 PR 的目标（#171740 / #170942 一类）。分低（11 分），建议排在批次后面，或先查 open PR 再提交。
