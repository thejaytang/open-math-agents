# 09 · Erdos142：二进窗口存在性（2 个步骤，命题逐字相同）

| 步骤 ID | 分 |
|---|---|
| `Erdos142.erdos_142.variants.lower.R32.H1.R1.H1.R1.H2` | 62 |
| `Erdos142.erdos_142.variants.lower.R32.H1.R1.H1.R2.H2` | 62 |

import 分别是 `OMAReductions.R_Erdos142_erdos_142_variants_lower_R32_H1_R1_H1_R1` 和 `…_R32_H1_R1_H1_R2`；两者都 `open Erdos142 Filter Real`。两个文件都只在本地 HEAD 里，站点上已上线。

## 命题
```lean
def H2 : Prop :=
  ∀ C J : ℕ, ∀ᶠ m : ℕ in atTop, ∃ j ≥ J, m ^ 3 ≤ 2 ^ j ∧ j ^ C ≤ m
```

## 数学证明
令 `L = ⌊log₂ m⌋`，于是 `2^L ≤ m < 2^(L+1)`（m ≥ 1）。取 `j = 3L + 3`。
1. `m^3 < 2^(3L+3) = 2^j` ✓。
2. `j^C = (3L+3)^C`。由多项式比指数，存在 L₀，使 L ≥ L₀ 时 `(3L+3)^C ≤ 2^L`。证法：对 L ≥ 1 有 `3L+3 ≤ 6L`，且最终 `6^C L^C ≤ 2^L`（同 08）。于是 `j^C ≤ 2^L ≤ m` ✓。
3. `j ≥ J`：只要 `L ≥ J` 即可，因为此时 `3L+3 ≥ J`。
4. 当 `m ≥ 2^(max L₀ J)` 时，`L ≥ max L₀ J`（`Nat.le_log_of_pow_le`）。

所以“最终”成立。∎

## Lean 路线 A
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R32_H1_R1_H1_R1

open Filter
open scoped Topology

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R32_H1_R1_H1_R1.H2 := by
  intro C J
  have hg : ∀ᶠ L : ℕ in atTop, (3 * L + 3) ^ C ≤ 2 ^ L := by
    have ht := tendsto_pow_const_div_const_pow_of_one_lt C (by norm_num : (1 : ℝ) < 2)
    have hpos : (0 : ℝ) < 1 / 6 ^ C := by positivity
    filter_upwards [ht.eventually (gt_mem_nhds hpos), eventually_ge_atTop 1] with L hL hL1
    have h2 : (0 : ℝ) < 2 ^ L := by positivity
    rw [div_lt_iff₀ h2] at hL
    have hL1' : (1 : ℝ) ≤ L := by exact_mod_cast hL1
    have h6 : (0 : ℝ) < 6 ^ C := by positivity
    have key : ((3 * L + 3 : ℕ) : ℝ) ^ C ≤ 2 ^ L := by
      push_cast
      calc ((3 : ℝ) * L + 3) ^ C ≤ (6 * L) ^ C := by
            apply pow_le_pow_left₀ (by positivity); linarith
        _ = 6 ^ C * (L : ℝ) ^ C := by rw [mul_pow]
        _ ≤ 6 ^ C * (1 / 6 ^ C * 2 ^ L) := mul_le_mul_of_nonneg_left hL.le h6.le
        _ = 2 ^ L := by field_simp
    exact_mod_cast key
  obtain ⟨L0, hL0⟩ := eventually_atTop.1 hg
  refine eventually_atTop.2 ⟨2 ^ (max L0 J), fun m hm => ?_⟩
  have hm0 : m ≠ 0 := by
    have : 0 < 2 ^ (max L0 J) := by positivity
    omega
  have hLge : max L0 J ≤ Nat.log 2 m := Nat.le_log_of_pow_le (by norm_num) hm
  refine ⟨3 * Nat.log 2 m + 3, by omega, ?_, ?_⟩
  · have hlt : m < 2 ^ (Nat.log 2 m).succ := Nat.lt_pow_succ_log_self (by norm_num) m
    calc m ^ 3 ≤ (2 ^ (Nat.log 2 m).succ) ^ 3 := Nat.pow_le_pow_left hlt.le 3
      _ = 2 ^ (3 * Nat.log 2 m + 3) := by rw [← pow_mul]; congr 1; omega
  · calc (3 * Nat.log 2 m + 3) ^ C ≤ 2 ^ Nat.log 2 m :=
          hL0 _ (le_trans (le_max_left _ _) hLge)
      _ ≤ m := Nat.pow_log_le_self 2 hm0
```
第二个 ID：import 和命名空间里的 `R1_H1_R1` 换成 `R1_H1_R2`。

## Lean 路线 B：用 `Nat.size`？不，换一种“最终”写法
用 `Filter.eventually_atTop` 的另一种组织方式：先证一个纯 ℕ 的引理 `∃ L0, ∀ L ≥ L0, (3L+3)^C ≤ 2^L`。这个引理用 08 路线 B 的 `IsLittleO.def`，常数取 `1/6^C`。主体和 A 一样。差别只在多项式比指数那一块，如果 A 中 `pow_le_pow_left₀` 名字不对，可以改用：
```lean
      calc ((3 : ℝ) * L + 3) ^ C ≤ (6 * L) ^ C := by gcongr; linarith
```
（`gcongr` 自动生成 `0 ≤ 3L+3` 和 `3L+3 ≤ 6L` 两个目标；前者由 positivity 自动关掉。）

## 引理与本地核对
- `Nat.le_log_of_pow_le {b x y} (hb : 1 < b) (h : b ^ x ≤ y) : x ≤ log b y`：`Mathlib/Data/Nat/Log.lean:167`
- `Nat.pow_log_le_self (b) {x} (hx : x ≠ 0) : b ^ log b x ≤ x`：同一文件第 171 行
- `Nat.lt_pow_succ_log_self {b} (hb : 1 < b) (x) : x < b ^ (log b x).succ`：同一文件第 196 行
- `tendsto_pow_const_div_const_pow_of_one_lt`：`SpecificLimits/Normed.lean:182`
- `gt_mem_nhds`、`div_lt_iff₀`：见 08
- `Nat.pow_le_pow_left : m ≤ n → ∀ i, m^i ≤ n^i`：Lean 核心（标准）
- `pow_le_pow_left₀`：`Algebra/Order/GroupWithZero/Basic.lean:470`（已 `rg` 核对）；若参数形状不符，用 `gcongr` 版本。

## 可能出错的地方
1. `rw [← pow_mul]; congr 1; omega`：`(2^(L.succ))^3 = 2^(L.succ * 3)`，需要 `L.succ * 3 = 3 * L + 3`。`omega` 能处理 `Nat.succ`。
2. `refine ⟨3 * Nat.log 2 m + 3, by omega, ?_, ?_⟩`：`∃ j ≥ J, P` 展开为 `∃ j, j ≥ J ∧ P`，所以匿名构造子是 `⟨j, hJ, h1, h2⟩` ✓。`by omega` 需要 `hLge : max L0 J ≤ Nat.log 2 m` 在上下文里，并理解 `max`（omega 支持 max）✓。
3. `eventually_atTop.1 hg` 给出 `∃ a, ∀ b ≥ a, …` ✓。

## 对抗式自审（信心不到 A，必做）
- **假设我错了，最可能的漏洞**：j 必须是自然数，而且 `j ≥ J` 和 `j^C ≤ m` 同时要求 j 足够大又不能太大，会不会有冲突？j = 3L+3 ≈ 3 log₂ m，`j^C ≈ (3 log m)^C ≪ m`，没有冲突。
- **m 与 2^j 的方向**：命题要求 `m^3 ≤ 2^j`，也就是 j 至少约 3 log₂ m；我取的正好是 `3(L+1)`。只要 `m < 2^(L+1)`，这一条严格成立 ✓。
- **J 很大时**：要求 `L ≥ J`，即 `m ≥ 2^J`。这是“最终”，允许 ✓。
- **C = 0**：`j^0 = 1 ≤ m`，由 m ≠ 0 保证；证明里的 `hg` 在 C = 0 时也成立（`1 ≤ 2^L`）✓。
- **漏洞候选**：`hg` 用了 `eventually_ge_atTop 1` 来保证 `3L+3 ≤ 6L`。L = 0 时不成立，但“最终”已排除 ✓。
- **修订**：无数学修订；Lean 上把 `pow_le_pow_left₀` 换成 `gcongr` 作为备选（见路线 B）。

## 信心：**B+**（数学 A；Lean 约 35 行，`Nat.log` 和 cast 细节多，至少要编译迭代一两轮）
## 冲突风险：低
