# lts_deep/20_mo-413429.md

- 状态：open; skeleton → replaced
- 首次编译通过概率（推荐版本）：0.4
- 修订版：revised/gemini__mo-413429.lean
- 问题数：C(确定错误)=3  M(大概率错误)=0  L(风险/需编译确认)=0

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | `card_noncyclic_ge_four`、`isCyclic_of_card_le_three` 是编出来的名字 | — |
| C | `omega_or_nlinarith` 不是 tactic | — |
| C | 3 处 `…` | 整体改用 gemini_burn/lts_mo-413429.md @179（five_eighths） |

## 自动名字检查（check.py）

共解析标识符 27 个：MISSING=3, OK=20, OK-module=1, OK-proj=1, OK-repo=2

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| card_noncyclic_ge_four | MISSING |  |  |  |
| omega_or_nlinarith | MISSING |  |  |  |
| isCyclic_of_card_le_three | MISSING |  |  | alternatingGroup.isCyclic_of_card_le_three |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| PLACEHOLDER | 34 | `omega_or_nlinarith` |
| PLACEHOLDER | 40 | `…` |
| PLACEHOLDER | 44 | `…` |
| PLACEHOLDER | 56 | `…` |

## 修订代码

```lean
import OMAStatements.S_mo_413429
-- source: gemini_burn/lts_mo-413429.md block @179 (also replaces skeleton lts_deep/20_mo-413429.md)
-- change: Mathlib sub-imports dropped (statement module imports Mathlib), five_eighths turned into OMA.solution with intro G _ _ h a b

theorem OMA.solution : type_of% @OMA.S_mo_413429.main := by
  intro G _ _ h a b
  by_contra hab
  haveI := Fintype.ofFinite G
  classical
  have h2 : ∀ {H K : Subgroup G}, H ≤ K → (∃ x ∈ K, x ∉ H) → 2 * Nat.card H ≤ Nat.card K := by
    intro H K hle ⟨x, hxK, hxH⟩
    have hlt : Nat.card H < Nat.card K := by
      rw [Nat.card_eq_fintype_card, Nat.card_eq_fintype_card]
      exact Fintype.card_lt_of_injective_not_surjective (Subgroup.inclusion hle)
        (Subgroup.inclusion_injective hle) fun hs => by
          rcases hs ⟨x, hxK⟩ with ⟨⟨y, hyH⟩, hy⟩
          exact hxH ((congrArg Subtype.val hy : y = x) ▸ hyH)
    rcases Subgroup.card_dvd_of_le hle with ⟨k, hk⟩
    have hk2 : 2 ≤ k := by rcases k with _ | _ | k <;> simp_all <;> omega
    exact (Nat.mul_le_mul_right _ hk2).trans_eq (by rw [mul_comm, ← hk])
  have memC (g k : G) : k ∈ Subgroup.centralizer ({g} : Set G) ↔ g * k = k * g := by
    simp [Subgroup.mem_centralizer_iff]
  have hC (g : G) (hg : g ∉ Subgroup.center G) :
      2 * Nat.card (Subgroup.centralizer ({g} : Set G)) ≤ Nat.card G := by
    rw [Subgroup.mem_center_iff, not_forall] at hg
    obtain ⟨x, hx⟩ := hg
    rw [← Subgroup.card_top]
    exact h2 le_top ⟨x, trivial, fun hm => hx ((memC g x).mp hm).symm⟩
  have haZ : a ∉ Subgroup.center G := fun ha => hab (Subgroup.mem_center_iff.mp ha b).symm
  have hZ : 4 * Nat.card (Subgroup.center G) ≤ Nat.card G := by
    have := h2 (Subgroup.center_le_centralizer ({a} : Set G)) ⟨a, (memC a a).mpr rfl, haZ⟩
    have := hC a haZ; omega
  have hcard : Nat.card { p : G × G // Commute p.1 p.2 } =
      ∑ g : G, Nat.card (Subgroup.centralizer ({g} : Set G)) := by
    rw [← Nat.card_sigma]
    exact Nat.card_congr
      ⟨fun ⟨⟨g, k⟩, h⟩ => ⟨g, k, (memC g k).mpr h.eq⟩,
       fun ⟨g, k, h⟩ => ⟨⟨g, k⟩, (memC g k).mp h⟩, fun ⟨⟨_, _⟩, _⟩ => rfl, fun ⟨_, _, _⟩ => rfl⟩
  have hsum : 2 * Nat.card { p : G × G // Commute p.1 p.2 } ≤
      Nat.card G * Nat.card G + Nat.card (Subgroup.center G) * Nat.card G := by
    rw [hcard, Finset.mul_sum]
    calc ∑ g : G, 2 * Nat.card (Subgroup.centralizer ({g} : Set G))
        ≤ ∑ g : G, (Nat.card G + if g ∈ Subgroup.center G then Nat.card G else 0) :=
          Finset.sum_le_sum fun g _ => by
            split_ifs with hg
            · have := Nat.card_le_card_of_injective
                (Subtype.val : Subgroup.centralizer ({g} : Set G) → G) Subtype.val_injective
              omega
            · simpa using hC g hg
      _ = Nat.card G * Nat.card G + Nat.card (Subgroup.center G) * Nat.card G := by
          rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, smul_eq_mul,
              ← Nat.card_eq_fintype_card, ← Finset.sum_filter, Finset.sum_const, smul_eq_mul,
              ← Fintype.card_subtype (· ∈ Subgroup.center G), ← Nat.card_eq_fintype_card]
  have hZn : 4 * (Nat.card (Subgroup.center G) * Nat.card G) ≤ Nat.card G * Nat.card G := by
    rw [← mul_assoc]; exact Nat.mul_le_mul_right _ hZ
  have h8 : (8 : ℚ) * Nat.card { p : G × G // Commute p.1 p.2 } ≤ 5 * (Nat.card G : ℚ) ^ 2 := by
    exact_mod_cast (show 8 * Nat.card { p : G × G // Commute p.1 p.2 } ≤ 5 * Nat.card G ^ 2 by
      rw [sq]; omega)
  have hpos : (0 : ℚ) < (Nat.card G : ℚ) ^ 2 := by
    have : 0 < Nat.card G := Nat.card_pos_iff.mpr ⟨⟨1⟩, ‹Finite G›⟩; positivity
  rw [commProb_def, lt_div_iff₀ hpos] at h
  linarith
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
