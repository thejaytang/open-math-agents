# lts_deep/18_mo-472150.md

- 状态：open; skeleton → replaced
- 首次编译通过概率（推荐版本）：0.5
- 修订版：revised/gemini__mo-472150.lean
- 问题数：C(确定错误)=1  M(大概率错误)=1  L(风险/需编译确认)=0

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | 有 `sorry_structure` 和 `…` 占位 | — |
| M | `primeFactors_mul (hmn.ne_bot_left)` 的参数形状不对（实际要的是 a ≠ 0, b ≠ 0） | 整体改用 gemini_burn/lts_mo-472150.md @298 |

## 自动名字检查（check.py）

共解析标识符 16 个：MISSING=1, NS=2, OK=9, OK-generated=1, OK-module=1, OK-proj=1, OK-repo=1

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| BigOperators | NS | BigOperators |  |  |
| OMA.S_mo_472150 | NS | OMA.S_mo_472150 |  |  |
| sorry_structure | MISSING |  |  | orderStructure, structure |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| PLACEHOLDER | 37 | `sorry_structure` |
| PLACEHOLDER | 45 | `…` |

## 修订代码

```lean
import OMAStatements.S_mo_472150
-- source: gemini_burn/lts_mo-472150.md block @298 (also replaces skeleton lts_deep/18_mo-472150.md)
-- change: header adapted; local def jordan removed and OMA.S_mo_472150 opened (statement defines jordan identically)

open OMA.S_mo_472150

theorem OMA.solution : type_of% @OMA.S_mo_472150.main := by
  intro k n hn
  let J : ArithmeticFunction ℚ := ⟨fun m => if m = 0 then 0 else jordan k m, by simp⟩
  let P : ArithmeticFunction ℚ := ⟨fun m => if m = 0 then 0 else (m : ℚ) ^ k, by simp⟩
  have hJ0 (m : ℕ) (hm : m ≠ 0) : J m = jordan k m := by simp [J, hm]
  have hP0 (m : ℕ) (hm : m ≠ 0) : P m = (m : ℚ) ^ k := by simp [P, hm]
  have hJ1 : jordan k 1 = 1 := by simp [jordan]
  have hJ : J.IsMultiplicative := by
    refine ⟨by rw [hJ0 1 one_ne_zero, hJ1], ?_⟩
    intro a b hab
    rcases eq_or_ne a 0 with rfl | ha
    · simp
    rcases eq_or_ne b 0 with rfl | hb
    · simp
    rw [hJ0 _ (mul_ne_zero ha hb), hJ0 _ ha, hJ0 _ hb]
    simp only [jordan]
    rw [Nat.primeFactors_mul ha hb, Finset.prod_union hab.disjoint_primeFactors,
      Nat.cast_mul, mul_pow]
    ring
  have hP : P.IsMultiplicative := by
    refine ⟨by simp [hP0 1 one_ne_zero], ?_⟩
    intro a b _
    rcases eq_or_ne a 0 with rfl | ha
    · simp
    rcases eq_or_ne b 0 with rfl | hb
    · simp
    rw [hP0 _ (mul_ne_zero ha hb), hP0 _ ha, hP0 _ hb, Nat.cast_mul, mul_pow]
  have hEq : J * (ArithmeticFunction.zeta : ArithmeticFunction ℚ) = P := by
    rw [ArithmeticFunction.IsMultiplicative.eq_iff_eq_on_prime_powers _
      (hJ.mul ArithmeticFunction.isMultiplicative_zeta.natCast) _ hP]
    intro p i hp
    have hp0 : (p : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr hp.ne_zero
    have hpk : (p : ℚ) ^ k ≠ 0 := pow_ne_zero k hp0
    have hkey : (p : ℚ) ^ k * (1 - 1 / (p : ℚ) ^ k) = (p : ℚ) ^ k - 1 := by
      rw [mul_sub, mul_one, mul_one_div_cancel hpk]
    rw [ArithmeticFunction.coe_mul_zeta_apply, Nat.sum_divisors_prime_pow hp,
      hP0 _ (pow_ne_zero i hp.ne_zero)]
    induction i with
    | zero => simp [hJ0 1 one_ne_zero, hJ1]
    | succ e ih =>
      rw [Finset.sum_range_succ, ih, hJ0 _ (pow_ne_zero (e + 1) hp.ne_zero)]
      simp only [jordan]
      rw [Nat.primeFactors_prime_pow (by omega : e + 1 ≠ 0) hp, Finset.prod_singleton]
      push_cast
      rw [pow_succ, mul_pow]
      linear_combination ((p : ℚ) ^ e) ^ k * hkey
  have hApp : (J * (ArithmeticFunction.zeta : ArithmeticFunction ℚ)) n = P n := by rw [hEq]
  rw [ArithmeticFunction.coe_mul_zeta_apply, hP0 _ hn.ne'] at hApp
  rw [← hApp]
  exact Finset.sum_congr rfl fun d hd => (hJ0 d (Nat.pos_of_mem_divisors hd).ne').symm
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
