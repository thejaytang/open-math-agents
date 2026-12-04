# 03 · Erdos1052：p ≡ 5 (mod 8) 且 4 | e 时 p ∤ 1 + x^e

**未编译。**

## 步骤
- ID：`Erdos1052.erdos_1052.R2.H1.R2.H2.R1.H1.R4.H3.R1.H1`（9 分；GitHub open PR **3** 个——18:5x 查询；抢先风险高，分值低，放在编译优先级末尾）
- 文件头：`import OMAReductions.R_Erdos1052_erdos_1052_R2_H1_R2_H2_R1_H1_R4_H3_R1`
- 目标：`OMA.R_Erdos1052_erdos_1052_R2_H1_R2_H2_R1_H1_R4_H3_R1.H1`

```lean
def H1 : Prop :=
  ∀ p x e : ℕ, p.Prime → p % 8 = 5 → 4 ∣ e → ¬ p ∣ 1 + x ^ e
```

## 数学证明
设 e = 4k，y = x^k (mod p)。若 p | 1 + y⁴，则 y⁴ ≡ −1，y ≢ 0。p − 1 = 8t + 4 = 4(2t+1)，
由 Fermat，1 ≡ y^(p−1) = (y⁴)^(2t+1) ≡ (−1)^(2t+1) = −1，所以 p | 2，与 p ≥ 5 矛盾。∎
（等价说法：y 的阶是 8，但 8 ∤ p − 1。）e = 0 时 1 + x^0 = 2，p ∤ 2，同一证明自动覆盖（k = 0，y = 1，y⁴ = 1 ≠ −1 时 hd 不成立；Lean 中不需单独处理）。

## Mathlib 引理
| 引理 | 位置 |
|---|---|
| `ZMod.natCast_eq_zero_iff` | `Data/ZMod/Basic.lean:519` |
| `eq_neg_of_add_eq_zero_right` | `Algebra/Group/Basic.lean:359`（`eq_inv_of_mul_eq_one_right` 的 to_additive）：`a + b = 0 → b = -a` |
| `ZMod.pow_card_sub_one_eq_one` | `FieldTheory/Finite/Basic.lean:608` |
| `ZMod.orderOf_dvd_card_sub_one` | `FieldTheory/Finite/Basic.lean:622`：`{a : ZMod p} (ha : a ≠ 0) : orderOf a ∣ p - 1` |
| `orderOf_eq_prime_pow` | `GroupTheory/OrderOfElement.lean:541`：`(hnot : ¬x ^ p ^ n = 1) (hfin : x ^ p ^ (n + 1) = 1) : orderOf x = p ^ (n + 1)`（需 `[hp : Fact p.Prime]`） |
| `ZMod.neg_one_ne_one` | `Data/ZMod/Basic.lean:953` |
| `Odd.neg_one_pow` | `Algebra/Ring/Parity.lean:193` |

## 路线 A（Fermat 直接算）

```lean
import OMAReductions.R_Erdos1052_erdos_1052_R2_H1_R2_H2_R1_H1_R4_H3_R1

theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R2_H1_R2_H2_R1_H1_R4_H3_R1.H1 := by
  rintro p x e hp h5 ⟨k, rfl⟩ hd
  haveI := Fact.mk hp
  rw [← ZMod.natCast_eq_zero_iff] at hd
  push_cast at hd
  have hy : ((x : ZMod p) ^ k) ^ 4 = -1 := by
    rw [← pow_mul, mul_comm k 4]
    exact eq_neg_of_add_eq_zero_right hd
  have hy0 : (x : ZMod p) ^ k ≠ 0 := by
    intro h0
    rw [h0] at hy
    norm_num at hy
  have hf := ZMod.pow_card_sub_one_eq_one hy0
  have he : p - 1 = 4 * (2 * (p / 8) + 1) := by omega
  rw [he, pow_mul, hy, Odd.neg_one_pow ⟨p / 8, rfl⟩] at hf
  haveI : Fact (2 < p) := ⟨by omega⟩
  exact ZMod.neg_one_ne_one hf
```

## 路线 B（阶 = 8 整除 p − 1）

```lean
theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R2_H1_R2_H2_R1_H1_R4_H3_R1.H1 := by
  rintro p x e hp h5 ⟨k, rfl⟩ hd
  haveI := Fact.mk hp
  haveI : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  haveI : Fact (2 < p) := ⟨by omega⟩
  rw [← ZMod.natCast_eq_zero_iff] at hd
  push_cast at hd
  have hy : ((x : ZMod p) ^ k) ^ 4 = -1 := by
    rw [← pow_mul, mul_comm k 4]
    exact eq_neg_of_add_eq_zero_right hd
  have hy0 : (x : ZMod p) ^ k ≠ 0 := by
    intro h0; rw [h0] at hy; norm_num at hy
  have ho : orderOf ((x : ZMod p) ^ k) = 2 ^ (2 + 1) := by
    apply orderOf_eq_prime_pow
    · rw [show (2 : ℕ) ^ 2 = 4 by norm_num, hy]
      exact ZMod.neg_one_ne_one
    · rw [show (2 : ℕ) ^ (2 + 1) = 4 * 2 by norm_num, pow_mul, hy]
      norm_num
  have := ZMod.orderOf_dvd_card_sub_one hy0
  rw [ho] at this
  omega
```

最后一步：`this : 2 ^ (2+1) ∣ p - 1`，omega 能否把 `2^(2+1)` 当字面量 8？omega 会对字面量幂做常量折叠（`2^3` 是闭项）——**不确定**，保险写法：`norm_num at this; omega`（norm_num 把它变成 `8 ∣ p - 1`）。

## 失败点预测
1. `push_cast at hd`：期望 `1 + (x : ZMod p) ^ (4 * k) = 0` ✓（`Nat.cast_add`, `Nat.cast_one`, `Nat.cast_pow`）。
2. `norm_num at hy`（hy : `0 ^ 4 = -1`）：化为 `0 = -1` → `zero_eq_neg` → `1 = 0` → `one_ne_zero` 需 `Nontrivial (ZMod p)`，由 `Fact p.Prime` 的 Field 实例提供 ✓。若 norm_num 停在 `(0 : ZMod p) = -1`，补 `exact one_ne_zero (neg_eq_zero.1 hy.symm)`。
3. 路线 A 的 `rw [he, …] at hf`：hf 是 `((x:ZMod p)^k) ^ (p - 1) = 1`；`he` 的左边 `p - 1` 在 hf 中字面出现 ✓。`pow_mul` 把 `y^(4*m)` 变成 `(y^4)^m` ✓。
4. 路线 B 的 `orderOf_eq_prime_pow`：隐式 p 由目标 `2 ^ (2+1)` 推断为 2，需 `Fact (Nat.Prime 2)` 实例（Mathlib 有全局 `Nat.fact_prime_two` 实例，手写 haveI 也无害）。

## 预估 prooflen：A ≈ 560，B ≈ 800。
## 信心：**A−**（数学 A；Lean 只有 `norm_num at hy` 一个需看输出的点）。

## 对抗式自审
- **e = 0 时真的自动成立吗？** 此时 k = 0，hd 化为 `1 + x^(4*0) = 0`，hy 变成 `((x:ZMod p)^0)^4 = -1`。`hy0` 的证明与 k 无关（假设 `x^0 = 0`，把 hy 改写成 `0^4 = -1`，再由 norm_num 推出 False）✓。之后 Fermat 照常推出 `-1 = 1` ✓。所以 k = 0 不需要特判。
- **x ≡ 0 (mod p) 的情况**：e > 0 时 1 + 0 = 1，p ∤ 1；Lean 里由 `hy0` 的矛盾分支（`0^4 = -1` 推出 False）处理 ✓。
- **反例搜索**：穷举 p ∈ {5, 13, 29, 37, 53, 61}、x < 200、e ∈ {0, 4, 8, 12}，没有 p | 1 + x^e 的情况（理论上也不可能：x^4 ≡ −1 要求 8 | p − 1）。
