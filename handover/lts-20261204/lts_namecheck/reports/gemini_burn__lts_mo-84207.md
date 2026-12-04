# gemini_burn/lts_mo-84207.md

- 状态：open; wrong file format
- 首次编译通过概率（推荐版本）：0.8
- 修订版：revised/gemini__mo-84207.lean
- 问题数：C(确定错误)=1  M(大概率错误)=0  L(风险/需编译确认)=0

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | 文件格式错：`import Mathlib` + `theorem main`；提交文件必须写 `import OMAStatements.S_…` + `theorem OMA.solution : type_of% @….main` | 已改写（revised/gemini__mo-84207.lean，用块 @246） |

## 自动名字检查（check.py）

共解析标识符 39 个：LOCAL-DOT=5, OK=26, OK-generated=2, OK-module=2, OK-proj=4

## 修订代码

```lean
import OMAStatements.S_mo_84207
-- source: gemini_burn/lts_mo-84207.md block @246 (also replaces skeleton lts_deep/16_mo-84207.md)
-- change: header adapted to proof-file format (import OMAStatements + theorem OMA.solution : type_of%); names verified:
--   Nat.not_dvd_ordCompl (Factorization/Basic.lean:197), Nat.ordCompl_le (:112), Nat.ordProj_mul_ordCompl_eq_self (:115),
--   Finset.exists_ne_map_eq_of_card_lt_of_maps_to (Data/Finset/Card.lean:452), ordCompl notation global (Factorization/Defs.lean:294)

theorem OMA.solution : type_of% @OMA.S_mo_84207.main := by
  intro n S hS hcard
  have hodd : ∀ m ∈ S, ordCompl[2] m % 2 = 1 := fun m hm => by
    have h0 : m ≠ 0 := by have := Finset.mem_Icc.mp (hS hm); omega
    have := Nat.not_dvd_ordCompl Nat.prime_two h0
    omega
  obtain ⟨a, ha, b, hb, hab, h⟩ :=
    Finset.exists_ne_map_eq_of_card_lt_of_maps_to (s := S) (t := Finset.range ((n + 1) / 2))
      (by rw [Finset.card_range]; exact hcard) (f := fun m => ordCompl[2] m / 2)
      (fun m hm => by
        show ordCompl[2] m / 2 ∈ Finset.range ((n + 1) / 2)
        rw [Finset.mem_range]
        have h1 := Finset.mem_Icc.mp (hS hm)
        have h2 := Nat.ordCompl_le m 2
        have h3 := hodd m hm
        omega)
  have h' : ordCompl[2] a / 2 = ordCompl[2] b / 2 := h
  have heq : ordCompl[2] a = ordCompl[2] b := by
    have := hodd a ha; have := hodd b hb; omega
  have key : ∀ x y, ordCompl[2] x = ordCompl[2] y →
      x.factorization 2 ≤ y.factorization 2 → x ∣ y := fun x y hxy hle => by
    rw [← Nat.ordProj_mul_ordCompl_eq_self x 2, ← Nat.ordProj_mul_ordCompl_eq_self y 2, hxy]
    exact mul_dvd_mul_right (Nat.pow_dvd_pow 2 hle) _
  rcases le_total (a.factorization 2) (b.factorization 2) with hle | hle
  · exact ⟨a, ha, b, hb, hab, key a b heq hle⟩
  · exact ⟨b, hb, a, ha, hab.symm, key b a heq.symm hle⟩
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
