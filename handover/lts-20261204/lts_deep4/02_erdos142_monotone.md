# 02 · Erdos142：`∀ k, 3 ≤ k → Monotone (r k)`（2 个步骤）

| 步骤 ID | 分 | import |
|---|---|---|
| `Erdos142.erdos_142.variants.lower.R31.H3` | 62 | `OMAReductions.R_Erdos142_erdos_142_variants_lower_R31` |
| `Erdos142.erdos_142.variants.lower.R9.H2` | 62 | `OMAReductions.R_Erdos142_erdos_142_variants_lower_R9` |

两个父文件都只有 `r_two_le_one` / `two_littleO`，没有 `r_mono`，所以不能 re-export。

## 命题
```lean
def H3 : Prop := ∀ k : ℕ, 3 ≤ k → Monotone (r k)     -- R9 里叫 H2
```

## 数学证明
设 `M ≤ N`。`r k M` 对应的集合是 `C_M = {|S| : S ⊆ [1,M]，S 不含 k-AP}`。因为 `[1,M] ⊆ [1,N]`，有 `C_M ⊆ C_N`。
- `C_M` 非空：空集满足条件，所以 0 ∈ C_M。
- `C_N` 有上界 N：`|S| ≤ |[1,N]| = N`。

所以 `sSup C_M ≤ sSup C_N`（`csSup_le_csSup`）。这里其实不需要 `k ≥ 3`，只要 `k ≥ 1`，空集才不含 k-AP。∎

## Lean 路线 A：复制 KIT142（已编译）后一行收尾
把 `KIT142.md` 里 R3.lean 第 12–125 行粘进来；只需要 `apFree_iff`、`exists_maximizer`、`card_le_r`、`r_mono` 四个，`r_add_le` / `r_mul_le` 可以删掉以缩短文件。
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R31

open Asymptotics Erdos142 Filter
open scoped Topology

-- <<< 粘贴 KIT142：apFree_iff, exists_maximizer, card_le_r, r_mono（可加 private）>>>

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R31.H3 :=
  fun _ hk => r_mono (by omega)
```

## Lean 路线 B：不用 kit，直接用 `csSup_le_csSup`（更短，未编译）
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R31

open Erdos142

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R31.H3 := by
  intro k hk M N hMN
  unfold r Set.IsAPOfLengthFree.maxCard
  apply csSup_le_csSup
  · refine ⟨N, ?_⟩
    rintro m ⟨S, hS, -, rfl⟩
    simpa using Finset.card_le_card hS
  · refine ⟨0, ∅, by simp, fun T hT hAP => ?_, rfl⟩
    rw [Set.eq_empty_of_subset_empty (by simpa using hT)] at hAP
    exact (Set.not_isAPOfLength_empty (by exact_mod_cast (show 0 < k by omega)) hAP).elim
  · rintro m ⟨S, hS, hf, rfl⟩
    exact ⟨S, hS.trans (Finset.Icc_subset_Icc le_rfl hMN), hf, rfl⟩
```
R9 版：`R31` 换成 `R9`，`.H3` 换成 `.H2`。

## 引理与本地核对
- `csSup_le_csSup (hs : BddAbove s) (ht : t.Nonempty) (h : t ⊆ s) : sSup t ≤ sSup s`：Mathlib 的 `Order/ConditionallyCompleteLattice/Basic.lean`。参数顺序是 BddAbove → Nonempty → ⊆，与上面三个 `·` 一一对应。
- `Finset.card_le_card`、`Finset.Icc_subset_Icc`：标准。`card_le_r` 的已编译证明里用的正是 `simpa using Finset.card_le_card hS`（R3.lean:67-71）。
- `r_mono`：R3.lean:73，已编译。

## 可能出错的地方
- B：`Set.not_isAPOfLength_empty` 需要 `0 < (k : ℕ∞)`。`exact_mod_cast (show 0 < k by omega)` 应能转换；不行就改用 `by norm_cast; omega`，或用 `Nat.cast_pos.mpr`（ENat 版本是 `ENat.coe_pos`）。
- B：`unfold r` 之后，`csSup_le_csSup` 的隐式集合要与目标里 `sSup {m | ∃ S, ∃ _ : S ⊆ …, …}` 合一。这个形状与 `exists_maximizer` 已编译代码中的 `C` 相同，应该没问题。
- A：粘贴错位（缩进、漏行）。

## 信心：**A**（路线 A 是已编译代码加一行）；路线 B 为 A−。
## 冲突风险：低–中（未见同 ID 的 PR 标题）。
