# 11 · e 是无理数（Euler 1737）

- 步骤 ID：`Irrational.irrational_e_to_e.R1.H1`（42 分；0 个 agent）
- import：`OMAReductions.R_Irrational_irrational_e_to_e_R1`（父文件 import `FormalConjectures.Wikipedia.Irrational`，命名空间 `OMA.R_Irrational_irrational_e_to_e_R1`，`open IntermediateField`）
- 父文件的说明写着 “not in Mathlib on this pin”。我用 `rg` 确认本地 Mathlib 里没有 e 的无理性引理。

## 命题
```lean
def H1 : Prop := Irrational (Real.exp 1)
```
`Irrational x := x ∉ Set.range ((↑) : ℚ → ℝ)`（`NumberTheory/Real/Irrational.lean:37`）。

## 数学证明
设 `e = r ∈ ℚ`，并令 `n = r.den ≥ 1`，`S = ∑_{i=0}^{n} 1/i!`（共 n+1 项），`D = n!·(e − S)`。
1. **D 是整数**：
   - `n!·e = n!·num/n = num·(n!/n)`，而 `n ∣ n!`，所以是整数。
   - `n!·S = ∑_{i ≤ n} n!/i!`，每项都是整数（`i! ∣ n!`）。
2. **D > 0**：`e ≥ ∑_{i=0}^{n+1} 1/i! = S + 1/(n+1)!`（部分和 ≤ e），所以 `e − S ≥ 1/(n+1)! > 0`。
3. **D < 1**：取 x = 1、项数 n+1，`Real.exp_bound'` 给出 `e ≤ S + (n+2)/((n+1)!·(n+1))`。于是 `D ≤ n!(n+2)/((n+1)!(n+1)) = (n+2)/(n+1)²`。而 n ≥ 1 时 `n+2 < (n+1)² = n²+2n+1`（等价于 `1 < n² + n`）。所以 D < 1。
4. 整数 D 满足 0 < D < 1，矛盾。∎

## Lean 路线 A（未编译，约 45 行）
```lean
import OMAReductions.R_Irrational_irrational_e_to_e_R1

open Finset

theorem OMA.solution : OMA.R_Irrational_irrational_e_to_e_R1.H1 := by
  rintro ⟨r, hr⟩
  set n := r.den with hn
  have hn1 : 1 ≤ n := r.pos
  set S : ℝ := ∑ i ∈ range (n + 1), (1 : ℝ) ^ i / (i.factorial : ℝ) with hS
  have hF : (0 : ℝ) < (n.factorial : ℝ) := by exact_mod_cast Nat.factorial_pos n
  -- 上界：exp 1 ≤ S + 1^(n+1) * (n+1+1) / ((n+1)! * (n+1))
  have hup := Real.exp_bound' (x := 1) zero_le_one le_rfl (n := n + 1) (by omega)
  -- 下界：S + 1/(n+1)! ≤ exp 1
  have hlow := Real.sum_le_exp_of_nonneg (x := 1) zero_le_one (n + 2)
  rw [sum_range_succ] at hlow
  -- D 是整数
  have hint : ∃ z : ℤ, (n.factorial : ℝ) * (Real.exp 1 - S) = z := by
    obtain ⟨c, hc⟩ := Nat.dvd_factorial (by omega : 0 < n) (le_refl n)
    refine ⟨r.num * c - ∑ i ∈ range (n + 1), ((n.factorial / i.factorial : ℕ) : ℤ), ?_⟩
    rw [mul_sub, ← hr, Rat.cast_def, hS, mul_sum]
    push_cast
    congr 1
    · rw [hc, ← hn]
      push_cast
      have : (n : ℝ) ≠ 0 := by exact_mod_cast (show n ≠ 0 by omega)
      field_simp
      ring
    · refine sum_congr rfl fun i hi => ?_
      have hi' : i ≤ n := Nat.lt_succ_iff.mp (mem_range.mp hi)
      rw [Nat.cast_div (Nat.factorial_dvd_factorial hi') (by positivity)]
      simp [one_pow, div_eq_mul_inv]
  obtain ⟨z, hz⟩ := hint
  have hpos : (0 : ℝ) < z := by
    rw [← hz]
    apply mul_pos hF
    have : (0 : ℝ) < 1 ^ (n + 1) / ((n + 1).factorial : ℝ) := by positivity
    linarith
  have hlt : (z : ℝ) < 1 := by
    rw [← hz]
    have hn1' : (1 : ℝ) ≤ n := by exact_mod_cast hn1
    have hfs : ((n + 1).factorial : ℝ) = ((n : ℝ) + 1) * n.factorial := by
      rw [Nat.factorial_succ]; push_cast; ring
    have h1 : Real.exp 1 - S ≤ ((n : ℝ) + 1 + 1) / (((n : ℝ) + 1) * n.factorial * ((n : ℝ) + 1)) := by
      rw [hfs] at hup
      simp only [one_pow, one_mul] at hup
      push_cast at hup
      linarith
    calc (n.factorial : ℝ) * (Real.exp 1 - S)
        ≤ n.factorial * (((n : ℝ) + 1 + 1) / (((n : ℝ) + 1) * n.factorial * ((n : ℝ) + 1))) :=
          mul_le_mul_of_nonneg_left h1 hF.le
      _ = ((n : ℝ) + 2) / (((n : ℝ) + 1) * ((n : ℝ) + 1)) := by
          field_simp
          ring
      _ < 1 := by
          rw [div_lt_one (by positivity)]
          nlinarith
  have h0 : (0 : ℤ) < z := by exact_mod_cast hpos
  have h1 : z < 1 := by exact_mod_cast hlt
  omega
```

## Lean 路线 B：用 `irrational_iff_ne_rational`，配合绝对值版的 `Real.exp_bound`
思路相同，换两处：
1. 开头写 `rw [irrational_iff_ne_rational]; intro a b hb he`，然后取 `n = b.natAbs`。坏处是要处理 b 的符号，所以 A 用 `r.den` 更干净。
2. 上界改用 `Real.exp_bound (x := 1) (by simp) (n := n+1) (by omega)`：`|exp 1 − S| ≤ |1|^(n+1) * ((n+1).succ / ((n+1)! * (n+1)))`，再用 `le_abs_self` 取出 `exp 1 − S ≤ …`。

`exp_bound'`（实数版）的形状是 `exp x ≤ S + x^n * (n+1) / (n! * n)`，注意 `(n+1)` 是实数加法而不是 `succ`，所以 A 的 `push_cast` 负担更小，**推荐 A**。

## 引理与本地核对
- `Real.exp_bound' {x} (h1 : 0 ≤ x) (h2 : x ≤ 1) {n} (hn : 0 < n) : exp x ≤ ∑ m ∈ range n, x^m/m.factorial + x^n * (n+1) / (n.factorial * n)`：`Analysis/Complex/Exponential.lean:523`（在 `namespace Real` 内，第 513–690 行）
- `Real.exp_bound {x : ℝ} (hx : |x| ≤ 1) {n} (hn : 0 < n)`：同一文件第 517 行
- `Real.sum_le_exp_of_nonneg {x} (hx : 0 ≤ x) (n) : ∑ i ∈ range n, x^i / i ! ≤ exp x`：同一文件第 248 行（`namespace Real`，第 202–347 行）
- `Rat.cast_def (q : ℚ) : (q : K) = q.num / q.den`：`Algebra/Field/Defs.lean:202`
- `Rat.pos (a : ℚ) : 0 < a.den`：`Data/Rat/Defs.lean:44`
- `Nat.dvd_factorial : 0 < m → m ≤ n → m ∣ n !`：`Data/Nat/Factorial/Basic.lean:81`
- `Nat.factorial_dvd_factorial {m n} (h : m ≤ n) : m ! ∣ n !`：同一文件第 76 行
- `Nat.factorial_succ (n) : (n + 1)! = (n + 1) * n !`：同一文件第 55 行
- `Nat.cast_div (hnm : n ∣ m) (hn : (n : K) ≠ 0) : (↑(m / n) : K) = m / n`：`Data/Nat/Cast/Field.lean:32`
- `irrational_iff_ne_rational`：`NumberTheory/Real/Irrational.lean:40`

## 可能出错的地方
1. **`hint` 的 `congr 1`**：`push_cast` 之后，左右两边的 `−` 结构要对齐：左边是 `n!·num/n − ∑ n!·(1^i/i!)`，右边是 `num·c − ∑ ↑(n!/i!)`。若 `push_cast` 把右边的 `↑(n!/i!)` 也动了（它不会推进 ℕ 除法），对齐应该没问题；若 `congr 1` 拆错层，改用 `rw [sub_eq_sub_iff…]` 或分别证两个等式再 `linarith`。
2. **`rw [hc, ← hn]`**：`set n := r.den with hn` 之后，上下文里的 `r.den` 都被替换成 n，`hn : n = r.den`。`Rat.cast_def` 产生的 `↑r.den` 可能已经显示为 `↑n`，此时 `← hn` 会报找不到，删掉即可。`hc : n ! = n * c` 用来改写 `↑n !`，注意改写目标是 `(n ! : ℝ)` 里面的 ℕ 项，需要在 `push_cast` **之前** `rw`。
3. **`exp_bound'` 的 `x^n * (n+1)` 里 `n` 被代成 `n+1`**：变成 `1^(n+1) * (↑(n+1) + 1) / (↑(n+1)! * ↑(n+1))`，cast 的位置要靠 `push_cast` 化简。`linarith` 需要它与 `h1` 的右边逐项一致，`field_simp` 前的形状可能不完全吻合。备选：直接用 `calc` 加 `div_le_div_iff₀`。
4. **`omega` 收尾**：`h0 : 0 < z`、`h1 : z < 1`，其中 z : ℤ ✓。

## 对抗式自审（信心 B，必做）
- **假设我错了，最可能的数学漏洞**：`D < 1` 的估计在 n = 1 时还成立吗？(n+2)/(n+1)² = 3/4 < 1 ✓。上界里 `exp_bound'` 的余项系数是 `(n+1)/(n!·n)`，代入的是 n+1，得到 `(n+2)/((n+1)!(n+1))` ✓。
- **漏洞 2**：r 为负或 0 怎么办？`e > 0` 不影响证明，`n = r.den ≥ 1` 总成立；`num` 可以是任意整数，D 仍是整数 ✓。
- **漏洞 3**：`D` 的整数性要求 `n ∣ n!`，n = r.den ≥ 1 ✓。
- **Lean 层最可能的失败点**：`hint` 里的 cast 体操。修订方案：把 `hint` 拆成两个独立的 `have`：
  - `hA : (n.factorial : ℝ) * Real.exp 1 = ((r.num * c : ℤ) : ℝ)`
  - `hB : (n.factorial : ℝ) * S = ((∑ i ∈ range (n+1), (n.factorial / i.factorial : ℕ) : ℕ) : ℝ)`
  
  然后 `⟨_, by rw [mul_sub, hA, hB]; push_cast; ring⟩`。这样每一块的失败都能被单独定位。Codex 编译时建议从这个拆分版开始。
- **结论**：数学 A；Lean B（需要 1–3 轮编译迭代）。

## 信心：**B**
## 冲突风险：低–中。42 分，题目经典，可能有人在做，但简报显示 0 个 agent。`Irrational.irrational_pi_to_e.R1` 的 H1 若也是 e 的无理性，同一份证明可能可以复用，需另查。
