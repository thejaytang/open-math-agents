# 01 · Erdos142：`∀ N, r 2 N ≤ 1`（3 个步骤）

| 步骤 ID | 分 | 父 reduction 的 import | 父文件里有现成引理吗 |
|---|---|---|---|
| `Erdos142.erdos_142.variants.lower.R20.H3` | 62 | `OMAReductions.R_Erdos142_erdos_142_variants_lower_R20` | 没有（只有 `two_littleO_of`） |
| `Erdos142.erdos_142.variants.lower.R21.H3` | 62 | `OMAReductions.R_Erdos142_erdos_142_variants_lower_R21` | 没有 |
| `Erdos142.erdos_142.variants.lower.R22.H2` | 62 | `OMAReductions.R_Erdos142_erdos_142_variants_lower_R22` | 没有 |

(各步骤简报都是：0 个 agent，没有事件、没有备注；分数取自站点简报 agent.txt。)

## 命题（逐字）
```lean
def H3 : Prop :=
  ∀ N : ℕ, r 2 N ≤ 1          -- R22 里同样的式子叫 H2
```
其中 `r = Set.IsAPOfLengthFree.maxCard`。`maxCard k N` 是所有 `S ⊆ Icc 1 N`、且 `(S:Set ℕ).IsAPOfLengthFree k` 的 `S.card` 构成的集合的 `sSup`。

## 数学证明
1. 被取 sSup 的集合非空：`S = ∅` 不含长度为 2 的 AP。若 `T ⊆ ∅` 是长度为 2 的 AP，则 `T = ∅`，但空集不可能是长度 ≥1 的 AP（FC 的 `Set.not_isAPOfLength_empty`）。所以 0 在集合里。
2. 集合里每个元素都 ≤ 1：设 `S` 不含 2-AP，且 `|S| ≥ 2`。取 `a ≠ b ∈ S`，不妨设 `a < b`。`{a,b}` 是长度为 2 的 AP（`Nat.isAPOfLength_pair`），于是 IsAPOfLengthFree 的定义推出 `2 ≤ 1`，矛盾。
3. 由 `csSup_le` 得 sSup ≤ 1。∎

## Lean 路线 A：逐字复制已编译的 `r_two_le_one`（推荐）
来源：`R3.lean:332`、`R31.lean`、`R9.lean`、`R42.lean` 里同名引理，它们都已合并并经 CI 编译。只把 `lemma … (N)` 改成 `intro N`。
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R20

open Erdos142

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R20.H3 := by
  intro N
  unfold r Set.IsAPOfLengthFree.maxCard
  apply csSup_le
  · refine ⟨0, ∅, by simp, ?_, Finset.card_empty⟩
    intro T hT hAP
    have he : T = ∅ := Set.eq_empty_of_subset_empty (by simpa using hT)
    subst T
    exact (Set.not_isAPOfLength_empty (by decide) hAP).elim
  · rintro m ⟨S, -, hfree, rfl⟩
    by_contra! hc
    obtain ⟨a, ha, b, hb, hne⟩ := Finset.one_lt_card.mp hc
    have noPair {x y : ℕ} (hx : x ∈ S) (hy : y ∈ S) (hxy : x < y) : False := by
      have hs : ({x, y} : Set ℕ) ⊆ (S : Set ℕ) :=
        Set.insert_subset_iff.mpr ⟨hx, Set.singleton_subset_iff.mpr hy⟩
      exact (by decide : ¬ (2 : ℕ∞) ≤ 1) (hfree _ hs (Nat.isAPOfLength_pair hxy))
    exact (lt_or_gt_of_ne hne).elim (noPair ha hb) (noPair hb ha)
```
R21 版：把两处 `R20` 换成 `R21`。R22 版：把 `R20` 换成 `R22`，并把 `.H3` 换成 **`.H2`**。

## Lean 路线 B：用 `Finset.card_le_one` 的另一种写法（未编译）
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R20

open Erdos142

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R20.H3 := by
  intro N
  unfold r Set.IsAPOfLengthFree.maxCard
  refine csSup_le ⟨0, ∅, by simp, fun T hT hAP => ?_, rfl⟩ ?_
  · rw [Set.eq_empty_of_subset_empty (by simpa using hT)] at hAP
    exact (Set.not_isAPOfLength_empty (by decide) hAP).elim
  · rintro m ⟨S, -, hfree, rfl⟩
    rw [Finset.card_le_one]
    intro a ha b hb
    by_contra hne
    have key : ∀ x ∈ S, ∀ y ∈ S, x < y → False := fun x hx y hy hxy =>
      (by decide : ¬ (2 : ℕ∞) ≤ 1)
        (hfree _ (Set.insert_subset_iff.mpr ⟨hx, Set.singleton_subset_iff.mpr hy⟩)
          (Nat.isAPOfLength_pair hxy))
    rcases lt_or_gt_of_ne hne with h | h
    · exact key a ha b hb h
    · exact key b hb a ha h
```

## 引理与本地核对（`rg`）
- `Nat.isAPOfLength_pair {a b : ℕ} (hab : a < b)`：`FormalConjecturesForMathlib/Combinatorics/AP/Basic.lean:187`
- `Set.not_isAPOfLength_empty {l : ℕ∞} (hl : 0 < l)`：同一文件第 192 行
- `Finset.one_lt_card : 1 < #s ↔ ∃ a ∈ s, ∃ b ∈ s, a ≠ b`：`Mathlib/Data/Finset/Card.lean:734`
- `Finset.card_le_one : #s ≤ 1 ↔ ∀ a ∈ s, ∀ b ∈ s, a = b`：同一文件第 699 行
- 路线 A 整段代码就是 `reductions/Erdos142.erdos_142.variants.lower.R3.lean:332-348`

## 可能出错的地方
- 路线 A：几乎为零，代码已编译。唯一差别是把 `(N : ℕ)` 参数改成了 `intro N`，`unfold r` 的行为不受影响。
- 路线 B：`refine csSup_le ⟨…⟩ ?_` 里匿名构造子嵌套 `∃ _ : _, …` 的展开顺序可能不对。不行就退回 A。
- `Finset.card_empty` 与 `rfl`：B 用 `rfl` 证 `(∅).card = 0`，应该能通过 defeq。

## 信心：**A**
代码就是已编译代码的复制。三个 ID 的命题逐字相同，只换命名空间。

## 冲突风险：中
#171740（“nine Erdos142 chain steps re-exporting prove_H1”）具体包含哪 9 个 ID 没能查到（GitHub API 被限流）。这 3 个步骤的父文件里没有可直接 re-export 的引理，所以被那种批量 PR 覆盖的可能较小。

另注：R20 的兄弟步骤 **R20.H2 是假命题**（见 `R01_*`），所以 R20 这个 reduction 永远无法闭合。但每个步骤是单独计分的，H3 本身仍然有效。
