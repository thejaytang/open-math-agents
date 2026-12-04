# 08 · Erdos142：`∀ C, ∀ᶠ j in atTop, (3*j)^C ≤ 2^j`

- 步骤 ID：`Erdos142.erdos_142.variants.lower.R12.H1.R2.H1.R1.H3`（62 分；0 个 agent）
- import：`OMAReductions.R_Erdos142_erdos_142_variants_lower_R12_H1_R2_H1_R1`（父文件只 `open Filter`）
- 状态：这个 reduction 文件在本地 h1 分支 HEAD（e18ba946e5）里，**不在**陈旧的 origin/main（abfa9da840）里。站点简报存在，说明已上线。

## 命题
```lean
def H3 : Prop := ∀ C : ℕ, ∀ᶠ j : ℕ in atTop, (3 * j) ^ C ≤ 2 ^ j
```

## 数学证明
`j^C / 2^j → 0`（多项式比指数），所以最终有 `j^C / 2^j < 1/3^C`，即 `3^C j^C < 2^j`。而 `(3j)^C = 3^C j^C`。∎

## Lean 路线 A：用 `tendsto_pow_const_div_const_pow_of_one_lt`
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R12_H1_R2_H1_R1

open Filter
open scoped Topology

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R12_H1_R2_H1_R1.H3 := by
  intro C
  have ht := tendsto_pow_const_div_const_pow_of_one_lt C (by norm_num : (1 : ℝ) < 2)
  have hpos : (0 : ℝ) < 1 / 3 ^ C := by positivity
  filter_upwards [ht.eventually (gt_mem_nhds hpos)] with j hj
  have h2 : (0 : ℝ) < 2 ^ j := by positivity
  rw [div_lt_iff₀ h2] at hj
  have h3 : (0 : ℝ) < 3 ^ C := by positivity
  have key : ((3 * j : ℕ) : ℝ) ^ C ≤ 2 ^ j := by
    push_cast
    rw [mul_pow]
    calc (3 : ℝ) ^ C * (j : ℝ) ^ C ≤ 3 ^ C * (1 / 3 ^ C * 2 ^ j) :=
          mul_le_mul_of_nonneg_left hj.le h3.le
      _ = 2 ^ j := by field_simp
  exact_mod_cast key
```

## Lean 路线 B：用 `isLittleO_pow_const_const_pow_of_one_lt` 加 `IsLittleO.def`
```lean
theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R12_H1_R2_H1_R1.H3 := by
  intro C
  have h3 : (0 : ℝ) < 3 ^ C := by positivity
  have h := (isLittleO_pow_const_const_pow_of_one_lt (R := ℝ) C
    (by norm_num : (1 : ℝ) < 2)).def (show (0 : ℝ) < 1 / 3 ^ C by positivity)
  filter_upwards [h] with j hj
  rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg (by positivity),
    abs_of_nonneg (by positivity)] at hj
  have key : ((3 * j : ℕ) : ℝ) ^ C ≤ 2 ^ j := by
    push_cast
    rw [mul_pow]
    calc (3 : ℝ) ^ C * (j : ℝ) ^ C ≤ 3 ^ C * (1 / 3 ^ C * 2 ^ j) :=
          mul_le_mul_of_nonneg_left hj h3.le
      _ = 2 ^ j := by field_simp
  exact_mod_cast key
```

## 引理与本地核对
- `tendsto_pow_const_div_const_pow_of_one_lt (k : ℕ) {r : ℝ} (hr : 1 < r) : Tendsto (fun n ↦ (n:ℝ)^k / r^n : ℕ → ℝ) atTop (𝓝 0)`：`Analysis/SpecificLimits/Normed.lean:182`
- `isLittleO_pow_const_const_pow_of_one_lt {R} [NormedRing R] (k) {r : ℝ} (hr : 1 < r) : (fun n ↦ (n:R)^k) =o[atTop] fun n ↦ r^n`：同一文件第 146 行
- `Asymptotics.IsLittleO.def (h : f =o[l] g) (hc : 0 < c) : ∀ᶠ x in l, ‖f x‖ ≤ c * ‖g x‖`：`Analysis/Asymptotics/Defs.lean:205`
- `gt_mem_nhds`（to_dual，`Topology/Order/Basic.lean:126`）
- `div_lt_iff₀`（`GroupWithZero/Basic.lean:1146`）

## 可能出错的地方
1. `exact_mod_cast key`：目标是 ℕ 上的 `(3 * j) ^ C ≤ 2 ^ j`，`key` 是 `((3*j : ℕ):ℝ)^C ≤ 2^j`。`Nat.cast_pow`、`Nat.cast_ofNat` 都是 norm_cast 引理，应该能过。
2. 路线 B 中 `r ^ n` 的范数：`‖(2:ℝ)^j‖`。`Real.norm_eq_abs` 改写顺序可能与 `hj` 里出现的顺序不同，导致 `rw` 失败。改用 `simp only [Real.norm_eq_abs, abs_pow, abs_two, Nat.abs_cast] at hj`。
3. 路线 A 的 `field_simp` 收尾：`3^C * (1/3^C * 2^j) = 2^j`。若 `field_simp` 没有完全关掉，补一个 `ring`。

## 对抗式自审
- **假设错误**：C = 0 时，`(3j)^0 = 1 ≤ 2^j` 永远成立。上面的证明在 C = 0 时 `1/3^0 = 1`，`j^0 / 2^j = 1/2^j < 1` 最终成立，证明是统一的，无需分情况。
- **假设错误 2**：`tendsto_pow_const_div_const_pow_of_one_lt` 的函数形状写作 `(fun n ↦ (n:ℝ)^k / r^n : ℕ → ℝ)`，与 `hj` 解包后的形状一致；`filter_upwards` 会 beta 化简，`hj : (j:ℝ)^C / 2^j < 1/3^C`。
- **最可能的真实失败点**：`rw [div_lt_iff₀ h2] at hj`，如果 `hj` 仍是未 beta 化简的 `(fun n => …) j < …`，`rw` 会找不到模式。修订：在 `rw` 之前加 `simp only at hj` 或 `dsimp only at hj`。
- **修订后**仍然是 A−。

## 信心：**A−**
## 冲突风险：低（叶子步骤，未见同名 PR）
