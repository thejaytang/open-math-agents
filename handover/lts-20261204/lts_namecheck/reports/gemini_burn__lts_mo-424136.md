# gemini_burn/lts_mo-424136.md

- 状态：open; wrong file format
- 首次编译通过概率（推荐版本）：0.35
- 修订版：revised/gemini__mo-424136.lean
- 问题数：C(确定错误)=1  M(大概率错误)=0  L(风险/需编译确认)=1

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | 文件格式错 | 已改写 |
| L | parts_pos/parts_sum 报 MISSING 是误报（Nat.Partition 结构体字段）；多处 simp + Multiset.filter_cons | 需编译确认 |

## 自动名字检查（check.py）

共解析标识符 33 个：MISSING=2, OK=19, OK-generated=5, OK-module=1, OK-proj=6

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| parts_pos | MISSING |  |  | parts_top, parts_map, parts_bot, eps_pos, asq_pos |
| parts_sum | MISSING |  |  | as_sum, parts_map, as_tsum |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| SIMPA_SYMM | 61 | `simpa [h0] using p.parts_sum.symm` |

## 修订代码

```lean
import OMAStatements.S_mo_424136
-- source: gemini_burn/lts_mo-424136.md block @190 (also replaces skeleton lts_deep/19_mo-424136.md)
-- change: header adapted; parts_pos/parts_sum flagged by the name index are Nat.Partition structure fields (false positive)

private def pairPart {n : ℕ} (a b : ℕ) (h : a + b = n) : n.Partition where
  parts := (a ::ₘ b ::ₘ 0 : Multiset ℕ).filter (· ≠ 0)
  parts_pos := by intro i hi; exact Nat.pos_of_ne_zero (Multiset.mem_filter.mp hi).2
  parts_sum := by
    by_cases ha : a = 0 <;> by_cases hb : b = 0 <;>
      simp [ha, hb, Multiset.filter_cons] <;> omega

private lemma pairPart_inj {n a₁ b₁ a₂ b₂ : ℕ}
    (hle₁ : b₁ ≤ a₁) (h₁ : a₁ + b₁ = n) (hle₂ : b₂ ≤ a₂) (h₂ : a₂ + b₂ = n)
    (heq : pairPart a₁ b₁ h₁ = pairPart a₂ b₂ h₂) : b₁ = b₂ := by
  by_cases h0 : max b₁ b₂ = 0
  · omega
  · have hmem : max b₁ b₂ ∈ (pairPart a₁ b₁ h₁).parts ↔
        max b₁ b₂ ∈ (pairPart a₂ b₂ h₂).parts := by rw [heq]
    simp [pairPart, h0] at hmem
    rcases le_total b₁ b₂ with hle | hle
    · have := hmem.mpr (Or.inr (max_eq_right hle)); rw [max_eq_right hle] at this; omega
    · have := hmem.mp (Or.inr (max_eq_left hle)); rw [max_eq_left hle] at this; omega

private lemma parts_le_two {n : ℕ} {q : n.Partition} (hq : ∀ i ∈ q.parts, i ≤ 2) :
    q.parts = Multiset.replicate (q.parts.count 2) 2 + Multiset.replicate (q.parts.count 1) 1 ∧
      q.parts.card + q.parts.count 2 = n ∧ q.parts.card = q.parts.count 2 + q.parts.count 1 := by
  have hr : q.parts =
      Multiset.replicate (q.parts.count 2) 2 + Multiset.replicate (q.parts.count 1) 1 := by
    ext x
    by_cases hx : x ∈ q.parts
    · have := q.parts_pos hx; have := hq x hx; interval_cases x <;> simp
    · have := Multiset.count_eq_zero.mpr hx
      simp only [Multiset.count_add, Multiset.count_replicate]
      split_ifs <;> simp_all
  have h1 : q.parts.sum = q.parts.count 2 * 2 + q.parts.count 1 := by
    simpa [smul_eq_mul] using congrArg Multiset.sum hr
  have h2 : q.parts.card = q.parts.count 2 + q.parts.count 1 := by
    simpa using congrArg Multiset.card hr
  exact ⟨hr, by have := q.parts_sum; omega, h2⟩

theorem OMA.solution : type_of% @OMA.S_mo_424136.main := by
  intro n
  symm
  refine Finset.card_bij
    (fun q hq => pairPart q.parts.card (q.parts.count 2)
      (parts_le_two (Finset.mem_filter.mp hq).2).2.1) ?_ ?_ ?_
  · intro q _
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, pairPart]
    exact le_trans (Multiset.card_le_card (Multiset.filter_le _ _)) (by simp)
  · intro q₁ hq₁ q₂ hq₂ heq
    obtain ⟨hr₁, hs₁, hc₁⟩ := parts_le_two (Finset.mem_filter.mp hq₁).2
    obtain ⟨hr₂, hs₂, hc₂⟩ := parts_le_two (Finset.mem_filter.mp hq₂).2
    have h2 := pairPart_inj (Multiset.count_le_card 2 _) hs₁ (Multiset.count_le_card 2 _) hs₂ heq
    exact Nat.Partition.ext (by rw [hr₁, hr₂, h2, show q₁.parts.count 1 = q₂.parts.count 1 by omega])
  · intro p hp
    have hcard : p.parts.card ≤ 2 := (Finset.mem_filter.mp hp).2
    have hex : ∃ a b, b ≤ a ∧ ∃ h : a + b = n, p = pairPart a b h := by
      have hcases : p.parts.card = 0 ∨ p.parts.card = 1 ∨ p.parts.card = 2 := by omega
      rcases hcases with h0 | h1 | h2
      · rw [Multiset.card_eq_zero] at h0
        refine ⟨0, 0, le_rfl, by simpa [h0] using p.parts_sum.symm, Nat.Partition.ext ?_⟩
        simp [pairPart, h0, Multiset.filter_cons]
      · obtain ⟨x, hx⟩ := Multiset.card_eq_one.mp h1
        have hxpos : 0 < x := p.parts_pos (by simp [hx])
        refine ⟨x, 0, Nat.zero_le _, by simpa [hx] using p.parts_sum, Nat.Partition.ext ?_⟩
        simp [pairPart, hx, hxpos.ne', Multiset.filter_cons]
      · obtain ⟨x, y, hxy⟩ := Multiset.card_eq_two.mp h2
        have hxpos : 0 < x := p.parts_pos (by simp [hxy])
        have hypos : 0 < y := p.parts_pos (by simp [hxy])
        have hsum_xy : x + y = n := by simpa [hxy] using p.parts_sum
        rcases le_total y x with hle | hle
        · refine ⟨x, y, hle, hsum_xy, Nat.Partition.ext ?_⟩
          simp [pairPart, hxy, hxpos.ne', hypos.ne', Multiset.filter_cons]
        · refine ⟨y, x, hle, by omega, Nat.Partition.ext ?_⟩
          simp [pairPart, hxy, hxpos.ne', hypos.ne', Multiset.filter_cons]
          exact Multiset.cons_swap x y 0
    obtain ⟨a, b, hba, hab, rfl⟩ := hex
    let q : n.Partition :=
      ⟨Multiset.replicate b 2 + Multiset.replicate (a - b) 1,
       by intro i hi; simp at hi; omega,
       by simp [smul_eq_mul]; omega⟩
    refine ⟨q, by simp only [Finset.mem_filter, Finset.mem_univ, true_and];
      intro i hi; simp [q] at hi; omega, Nat.Partition.ext ?_⟩
    have hqc : q.parts.card = a := by simp [q]; omega
    have hq2 : q.parts.count 2 = b := by simp [q]
    simp only [pairPart, hqc, hq2]
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
