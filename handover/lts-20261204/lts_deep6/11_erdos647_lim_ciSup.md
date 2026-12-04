# 11 · Erdos647（极限变体）：有限上确界不小于任一项

**未编译。**

## 步骤
- ID：`Erdos647.erdos_647.variants.lim.R2.H1`（11 分，open PR 2 个）
- 文件头：`import OMAReductions.R_Erdos647_erdos_647_variants_lim_R2`
- 目标：`OMA.R_Erdos647_erdos_647_variants_lim_R2.H1`

```lean
def H1 : Prop :=
  ∀ n m : ℕ, m < n → ∀ M : ℕ, M ≤ σ 0 m + m - n →
    M ≤ ⨆ k : Fin n, σ 0 (k : ℕ) + (k : ℕ) - n
```
reduction 文件里 `open Filter ArithmeticFunction.sigma`，`σ` 是作用域记号。我们的证明不需要写出 σ，所以不必 open。

## 数学证明
f(k) := σ₀(k) + k − n 是从有限集 Fin n 到 ℕ 的函数，值域有限，因此有上界，ℕ 上的 `iSup` 就是真正的最大值。取 k = ⟨m, m<n⟩，得 M ≤ f(k) ≤ sup f。∎

## 路线 A（通用条件完备格引理 + 值域有限）
```lean
import OMAReductions.R_Erdos647_erdos_647_variants_lim_R2

theorem OMA.solution : OMA.R_Erdos647_erdos_647_variants_lim_R2.H1 :=
  fun n m hmn M hM => le_ciSup_of_le (Set.finite_range _).bddAbove ⟨m, hmn⟩ hM
```

## 路线 B（`Finite.le_ciSup_of_le`，自动处理有界性）
```lean
theorem OMA.solution : OMA.R_Erdos647_erdos_647_variants_lim_R2.H1 :=
  fun n m hmn M hM => Finite.le_ciSup_of_le ⟨m, hmn⟩ hM
```

## 引理（本地核对）
| 引理 | 位置 |
|---|---|
| `le_ciSup_of_le` | `Order/ConditionallyCompleteLattice/Indexed.lean:146`：`(H : BddAbove (range f)) (c : ι) (h : a ≤ f c) : a ≤ iSup f` |
| `Set.finite_range` | `Data/Set/Finite/Range.lean:89`：`(f : ι → α) [Finite ι] : (range f).Finite` |
| `Set.Finite.bddAbove` | `Data/Set/Finite/Lattice.lean:418`（`[Preorder α] [IsDirected α (· ≤ ·)] [Nonempty α]`） |
| `Finite.le_ciSup_of_le` | `Data/Fintype/Order.lean:275`：`[Finite ι] [ConditionallyCompleteLattice α] (c : ι) (h : a ≤ f c) : a ≤ iSup f` |

## 失败点预测
1. **统一 f**：`le_ciSup_of_le … ⟨m, hmn⟩ hM` 需要把 `hM : M ≤ σ 0 m + m - n` 与 `M ≤ f ⟨m, hmn⟩` 对上，其中 `f = fun k : Fin n => σ 0 ↑k + ↑k - n`。期望类型先确定 f（来自目标的 `iSup f`），然后检查 `f ⟨m,hmn⟩` 经 beta 和 `Fin.val_mk` 的 iota 归约后与 `σ 0 m + m - n` 定义等价 ✓。`Fin.val ⟨m, h⟩` 是结构体投影作用在构造子上，whnf 能直接归约。
2. **`(Set.finite_range _).bddAbove`**：`_` 要由后续统一出 f。Lean 先展开参数，`_` 作为元变量延后处理，应能解决。如果报 “don't know how to synthesize placeholder”，就用路线 B，它没有这个问题。
3. **ℕ 的条件完备格实例**：`Nat.instConditionallyCompleteLinearOrderBot` ✓。

## 预估 prooflen：A ≈ 150，B ≈ 120。
## 信心：**A**（路线 B 是一行，Finite 实例 `Fin n` 自动可得）。

## 抢先风险
2 个 open PR。这类一行证明谁都写得出，同一形式的 PR 很可能已经存在。按“短 ≥5% 且 ≥20 字符”的规则，**路线 B 若已有人用路线 A 提交，我们的版本短约 30 字符，满足条件**；反之如果对手已经用 B，就没有提交的价值。
