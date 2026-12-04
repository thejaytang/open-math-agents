# 03 · Erdos142：块乘法不等式（3 个步骤）

| 步骤 ID | 分 | 命题 | 能否直接 re-export |
|---|---|---|---|
| `Erdos142.erdos_142.variants.lower.R3.H2.R3.H1.R2.H2.R4.H2` | 62 | `∀ M, r 4 (4 * M) ≤ 4 * r 4 M` | **能**：祖先 R3 有 `r_mul_le` |
| `Erdos142.erdos_142.variants.lower.R3.H2.R3.H1.R3.H2.R4.H2` | 62 | `∀ M, r 4 (3 * M) ≤ 3 * r 4 M` | **能** |
| `Erdos142.erdos_142.variants.lower.R9.H1.R3.H2` | 62 | `∀ k, 3 ≤ k → ∀ M, r k (2 * M) ≤ 2 * r k M` | 不能：祖先只有 R9（只有 `r_two_le_one`）→ 要复制 kit |

祖先链（逐个文件 `rg` 过）：
- `R3.H2.R3.H1.R2.H2.R4 → R3.H2.R3.H1.R2 → R3.H2.R3 → R3`：R3 里有全套 kit。
- `R9.H1.R3 → R9`：R9 里只有 `r_two_le_one`。

## 数学证明
对 k ≥ 2 有次可加性 `r(M+N) ≤ r(M) + r(N)`：把最优集合 S 拆成 `S ∩ [1,M]` 和 `S ∩ [M+1, M+N]`，后者平移 −M 后仍不含 k-AP，且落在 `[1,N]` 里。对 q 归纳即得 `r(qM) ≤ q·r(M)`。这正是 R3 / R42 里已编译的 `r_add_le`、`r_mul_le`。∎

## Lean 路线 A：re-export 祖先 R3 的 `r_mul_le`（前两个 ID）
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R3_H2_R3_H1_R2_H2_R4

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R3_H2_R3_H1_R2_H2_R4.H2 :=
  fun M => OMA.R_Erdos142_erdos_142_variants_lower_R3.r_mul_le (by norm_num) M 4
```
`r_mul_le {k} (hk : 1 < k) (N q : ℕ) : r k (q * N) ≤ q * r k N`（R3.lean:116）。代入 `N := M, q := 4` 后的形状就是 `r 4 (4 * M) ≤ 4 * r 4 M`，与命题逐字一致。
第二个 ID：import 和命名空间里的 `R2_H2_R4` 换成 `R3_H2_R4`，最后的 `4` 换成 `3`。

R9.H1.R3.H2 的路线 A：复制 KIT142，然后
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R9_H1_R3

open Asymptotics Erdos142 Filter
open scoped Topology

-- <<< 粘贴 KIT142：apFree_iff, exists_maximizer, card_le_r, r_add_le, r_mul_le（r_mono 可删）>>>

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R9_H1_R3.H2 :=
  fun _ hk M => r_mul_le (by omega) M 2
```
注意：kit 里 `r_mul_le` 的证明只依赖 `r_add_le`，`r_add_le` 又依赖 `apFree_iff`、`exists_maximizer`、`card_le_r`。`r_mono` 可以删。

## Lean 路线 B
- 前两个 ID：用 `r_add_le` 手动展开，例如 `4*M = M+M+M+M`。比 A 长，只在 A 因为名字解析失败时备用：
```lean
theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R3_H2_R3_H1_R3_H2_R4.H2 := by
  intro M
  have h := OMA.R_Erdos142_erdos_142_variants_lower_R3.r_add_le (k := 4) (by norm_num)
  calc Erdos142.r 4 (3 * M) = Erdos142.r 4 (M + M + M) := by ring_nf
    _ ≤ Erdos142.r 4 (M + M) + Erdos142.r 4 M := h _ _
    _ ≤ Erdos142.r 4 M + Erdos142.r 4 M + Erdos142.r 4 M := by gcongr; exact h _ _
    _ = 3 * Erdos142.r 4 M := by ring
```
- R9.H1.R3.H2：也可以 `open` 后用祖先 **R9.H1.R1**（它有 `r_add_le`）？不行，R9.H1.R1 不是 R9.H1.R3 的祖先，不能 import。只能复制 kit。

## 可能出错的地方
- 如果 `OMA.R_..._R3.r_mul_le` 因为命名空间里还开了 `Erdos142`，参数类型显示成 `Erdos142.r`：这只是显示问题，defeq 上完全一样，不会影响。
- 路线 B 的 `by ring_nf` 改写 `r 4 (3*M)` 的参数：`ring_nf` 可能把 `M+M+M` 归一成 `M*3` 而不是 `3*M`。替换成 `congr 1; ring` 或 `rw [show 3 * M = M + M + M by ring]`。
- lint 需要 import 行精确：`OMAReductions.` 加上 san(rid)（`tools/lint.py:172`）。

## 信心：**A+**（前两个，是已编译引理的一行 re-export）；R9.H1.R3.H2 为 **A**。
## 冲突风险：中。这类“祖先里已有引理”的步骤正是批量 re-export PR 的目标，比如 #171740 有 9 个 Erdos142 ID，但具体哪些未能查清。**建议 Codex 先查一下 open PR 文件列表，再提交。**
