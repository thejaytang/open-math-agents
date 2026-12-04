# 12 · Irrational：Dirichlet 式逼近判据推出 e + π 无理

**未编译。**

## 步骤
- ID：`Irrational.irrational_e_plus_pi.R1.H1`（45 分，open PR **5** 个，抢先风险最高）
- 文件头：`import OMAReductions.R_Irrational_irrational_e_plus_pi_R1`
- 目标：`OMA.R_Irrational_irrational_e_plus_pi_R1.H1`

```lean
def H1 : Prop :=
  (∀ n : ℕ, ∃ (p : ℤ) (q : ℕ),
    0 < |(q : ℝ) * (Real.exp 1 + Real.pi) - (p : ℝ)| ∧
      |(q : ℝ) * (Real.exp 1 + Real.pi) - (p : ℝ)| < ((n : ℝ) + 1)⁻¹) →
  (Irrational (Real.exp 1 + Real.pi))
```
注意：这是“判据 ⇒ 无理”这一**容易的方向**，与 e+π 本身是否无理（未解决）无关。H2（判据本身成立）才是开放问题。

## 数学证明
设 α = a/b 是有理数（b = 分母 ≥ 1）。取 n = b，得到整数 p 和自然数 q，满足 0 < |qα − p| < 1/(b+1)。但 qα − p = (qa − pb)/b，分子 z = qa − pb 是非零整数（因为绝对值 > 0），所以 |qα − p| ≥ 1/b > 1/(b+1)，矛盾。∎

## Mathlib 引理（本地核对）
| 引理 | 位置 |
|---|---|
| `Irrational` 的定义 | `NumberTheory/Real/Irrational.lean:37`：`x ∉ Set.range ((↑) : ℚ → ℝ)` |
| `Rat.cast_def` | `Algebra/Field/Defs.lean:202`：`(q : K) = q.num / q.den` |
| `Rat.pos` | `Data/Rat/Defs.lean:44`：`0 < a.den` |
| `Rat.mul_den_eq_num` | 被 `Data/NNRat/Defs.lean:399` 引用（`exact Rat.mul_den_eq_num _`），形如 `q * q.den = q.num` |
| `Int.one_le_abs` | `Algebra/Order/Group/Unbundled/Int.lean:80`：`(h₀ : z ≠ 0) : 1 ≤ |z|` |
| `Int.cast_abs` | `Algebra/Order/Ring/Cast.lean:82`：`(↑|a| : R) = |(a : R)|` |
| `div_le_div_of_nonneg_right` | `Algebra/Order/GroupWithZero/Basic.lean:1199`：`(hab : a ≤ b) (hc : 0 ≤ c) : a / c ≤ b / c` |
| `inv_strictAnti₀` | 同文件 `:1229`：`(hb : 0 < b) (hba : b < a) : a⁻¹ < b⁻¹` |

## 路线 A（把 qα − p 写成 z / den）
```lean
import OMAReductions.R_Irrational_irrational_e_plus_pi_R1

theorem OMA.solution : OMA.R_Irrational_irrational_e_plus_pi_R1.H1 := by
  rintro h ⟨r, hr⟩
  obtain ⟨p, q, h0, h1⟩ := h r.den
  rw [← hr] at h0 h1
  have hd : (0 : ℝ) < r.den := by exact_mod_cast r.pos
  have hd0 : (r.den : ℝ) ≠ 0 := hd.ne'
  have key : (q : ℝ) * (r : ℝ) - p = (((q : ℤ) * r.num - p * r.den : ℤ) : ℝ) / r.den := by
    rw [Rat.cast_def]
    push_cast
    field_simp
  rw [key, abs_div, abs_of_pos hd] at h0 h1
  have hz : ((q : ℤ) * r.num - p * r.den) ≠ 0 := by
    intro hz
    rw [hz, Int.cast_zero, abs_zero, zero_div] at h0
    exact lt_irrefl _ h0
  have hz1 : (1 : ℝ) ≤ |(((q : ℤ) * r.num - p * r.den : ℤ) : ℝ)| := by
    rw [← Int.cast_abs]
    exact_mod_cast Int.one_le_abs hz
  have h3 := div_le_div_of_nonneg_right hz1 hd.le
  have h4 : ((r.den : ℝ) + 1)⁻¹ < (r.den : ℝ)⁻¹ := inv_strictAnti₀ hd (by linarith)
  rw [one_div] at h3
  linarith
```

## 路线 B（乘以分母，不用除法）
```lean
theorem OMA.solution : OMA.R_Irrational_irrational_e_plus_pi_R1.H1 := by
  rintro h ⟨r, hr⟩
  obtain ⟨p, q, h0, h1⟩ := h r.den
  rw [← hr] at h0 h1
  have hd : (0 : ℝ) < r.den := by exact_mod_cast r.pos
  have hrd : (r : ℝ) * r.den = r.num := by exact_mod_cast Rat.mul_den_eq_num r
  set z : ℤ := (q : ℤ) * r.num - p * r.den with hzdef
  have hR : ((q : ℝ) * r - p) * r.den = (z : ℝ) := by
    rw [sub_mul, mul_assoc, hrd, hzdef]
    push_cast
    ring
  have hA : |(q : ℝ) * r - p| * r.den = |(z : ℝ)| := by
    rw [← hR, abs_mul, abs_of_pos hd]
  have hz : z ≠ 0 := by
    intro hz
    rw [hz, Int.cast_zero, abs_zero] at hA
    rcases mul_eq_zero.1 hA with h5 | h5
    · linarith
    · linarith
  have hz1 : (1 : ℝ) ≤ |(z : ℝ)| := by
    rw [← Int.cast_abs]
    exact_mod_cast Int.one_le_abs hz
  have h6 : ((r.den : ℝ) + 1)⁻¹ * ((r.den : ℝ) + 1) = 1 := inv_mul_cancel₀ (by positivity)
  nlinarith [abs_nonneg ((q : ℝ) * r - p)]
```
路线 B 的最后一步：令 x = |qr − p|，已知 x·den ≥ 1、x > 0、x < (den+1)⁻¹、(den+1)⁻¹·(den+1) = 1。nlinarith 把 h1 乘以 (den+1) > 0，得到 x·(den+1) < 1，再与 x·den + x ≥ 1 + x > 1 矛盾 ✓。

## 失败点预测
1. **`rintro h ⟨r, hr⟩`**：目标是 `(…) → Irrational …`，而 `Irrational x` 是 `x ∉ range …`，也就是 `x ∈ range … → False`。rintro 会把 Irrational 展开到 `∃ y, ↑y = x`（rcases 用 whnfD 展开）✓。Mathlib 中 `rintro ⟨q, rfl⟩` 是证 Irrational 的常见写法。
2. **`rw [← hr] at h0 h1`**：hr : `(↑r : ℝ) = Real.exp 1 + Real.pi`，h0、h1 里出现的 `Real.exp 1 + Real.pi` 与之语法一致 ✓。
3. **路线 A 的 `field_simp`**：它可能直接关闭目标，也可能剩下 `q * num - p * den = q * num - p * den` 的环式（需要 `ring`）。如果剩下目标，加 `ring`；如果没有剩下，`ring` 会报 “no goals”。**编译时看输出决定。** 这是本条最大的不确定性。
4. **`rw [key, abs_div, abs_of_pos hd] at h0 h1`**：`abs_of_pos hd : |(r.den:ℝ)| = r.den` ✓。
5. **路线 B 的 `exact_mod_cast Rat.mul_den_eq_num r`**：需要把 `((r * r.den : ℚ) : ℝ) = (r.num : ℝ)` 的 cast 推进去。`Rat.cast_mul`、`Rat.cast_natCast`、`Rat.cast_intCast` 都是 norm_cast 引理 ✓。**本地无法确认 `Rat.mul_den_eq_num` 的确切签名**（它定义在 core/Batteries 中，只确认 Mathlib 中有调用），参数可能是隐式的。如果报参数错误，改用 `Rat.mul_den_eq_num (q := r)` 或 `by simp`。
6. **`set z … with hzdef`** 之后，hR 的 `rw [hzdef]` 把 z 展开回去，再由 `push_cast; ring` 证完 ✓。

## 预估 prooflen
A ≈ 900，B ≈ 1000。

## 信心
**B+**（数学是 A；Lean 有两个“看输出再改一行”的点，分别是第 3 点和第 5 点）。

## 对抗式自审（B 档，必做）
- **反驳 1：“q = 0 时会怎样？”** 这时 |0·α − p| = |p|，0 < |p| < 1/(n+1) ≤ 1，对整数 p 不可能成立。所以这种情况下 h r.den 本身就推不出来，证明不用分情况。我们的 z = −p·den，|z| ≥ den ≥ 1，论证照样成立 ✓。
- **反驳 2：“n = r.den 的选择对吗？”** 需要 1/den > 1/(den+1)，只要 den ≥ 1 ✓（`Rat.pos`）。
- **反驳 3：“步骤陈述里的 p 是 ℤ、q 是 ℕ，cast 链会不会乱？”** z 写成 `(q : ℤ) * r.num - p * r.den`。其中 `(q : ℤ)` 是 ℕ→ℤ，`r.den` 自动 ℕ→ℤ，cast 到 ℝ 后 push_cast 得到 `(q:ℝ) * (r.num:ℝ) - (p:ℝ) * (r.den:ℝ)`。这里 `((q:ℤ):ℝ)` 由 `Int.cast_natCast` 化成 `(q:ℝ)` ✓。
- **反驳 4：“有没有更短的路线？”** Mathlib 的 `irrational_iff_ne_rational` 或 Liouville 判据都比手写更长。没找到 Mathlib 现成的 “Dirichlet ⇒ 无理” 引理（`rg "Dirichlet" NumberTheory/Real/Irrational.lean` 没有命中）。
- **修订**：初稿路线 A 用 `h2 ▸` 处理 `one_div`，改成显式的 `rw [one_div] at h3`。初稿路线 B 结尾用 `linarith`，审查发现需要乘积项，改成 `nlinarith` 并补了 `h6`。

## 抢先风险
5 个 open PR。分值 45，但被抢先的概率最高。只建议作为**备选**。
