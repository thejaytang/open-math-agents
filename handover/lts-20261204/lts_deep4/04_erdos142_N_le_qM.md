# 04 · Erdos142：`N ≤ q*M → r k N ≤ q * r k M`（4 个步骤）

| 步骤 ID | 分 | 命题 | 祖先里的 kit |
|---|---|---|---|
| `Erdos142.erdos_142.variants.lower.R3.H2.R2.H1.R3.H1` | 62 | `∀ q M N, N ≤ q*M → r 4 N ≤ q * r 4 M` | **R3 全套**：直接 re-export |
| `Erdos142.erdos_142.variants.lower.R3.H2.R2.H2.R3.H1` | 62 | `∀ k q M N, 5 ≤ k → N ≤ q*M → r k N ≤ q * r k M` | **R3 全套**：直接 re-export |
| `Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R1.H1.R2.H1` | 22 | 与第一行相同（k=4） | 只有 R1 的 `card_bound_two` → 复制 kit |
| `Erdos142.erdos_142.variants.lower.R1.H2.R3.H1.R1.H1.R2.H2.R1.H2.R3.H1` | 1 | `∀ k M N, 2 ≤ k → N ≤ 3*M → r k N ≤ 3 * r k M` | 本 reduction 文件里有 `apFree_iff`、`card_le_r`、`exists_maximizer`，但没有 `r_mono` / `r_mul_le` → 复制 kit |

## 数学证明
`r k` 单调（见 02），且 `r k (qM) ≤ q·r k M`（见 03）。所以 `r k N ≤ r k (qM) ≤ q·r k M`。只需要 k ≥ 2。∎

## Lean 路线 A
**R3 系列（前两个 ID）：一行 re-export**
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R3_H2_R2_H1_R3

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R3_H2_R2_H1_R3.H1 :=
  fun q M _ h =>
    (OMA.R_Erdos142_erdos_142_variants_lower_R3.r_mono (by norm_num) h).trans
      (OMA.R_Erdos142_erdos_142_variants_lower_R3.r_mul_le (by norm_num) M q)
```
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R3_H2_R2_H2_R3

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R3_H2_R2_H2_R3.H1 :=
  fun _ q M _ hk h =>
    (OMA.R_Erdos142_erdos_142_variants_lower_R3.r_mono (by omega) h).trans
      (OMA.R_Erdos142_erdos_142_variants_lower_R3.r_mul_le (by omega) M q)
```
**R1 系列（后两个 ID）：复制 KIT142，再**
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R1_H2_R2_H1_R1_H1_R2

open Asymptotics Erdos142 Filter
open scoped Topology

-- <<< 粘贴 KIT142 全部 6 个引理（建议 private）>>>

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R1_H2_R2_H1_R1_H1_R2.H1 :=
  fun q M _ h => (r_mono (by norm_num) h).trans (r_mul_le (by norm_num) M q)
```
1 分的那个 ID（import `OMAReductions.R_Erdos142_erdos_142_variants_lower_R1_H2_R3_H1_R1_H1_R2_H2_R1_H2_R3`）：
```lean
theorem OMA.solution :
    OMA.R_Erdos142_erdos_142_variants_lower_R1_H2_R3_H1_R1_H1_R2_H2_R1_H2_R3.H1 :=
  fun _ M _ hk h => (r_mono (by omega) h).trans (r_mul_le (by omega) M 3)
```
复制的 kit 引理放在根命名空间（或 private），父文件里的同名 `apFree_iff` 等在 `OMA.R_…` 命名空间里，没有 open，所以不冲突。

## Lean 路线 B：用 `calc` 写开（防止 `fun` 模式里的隐式参数推断失败）
```lean
theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R3_H2_R2_H1_R3.H1 := by
  intro q M N h
  calc Erdos142.r 4 N ≤ Erdos142.r 4 (q * M) :=
        OMA.R_Erdos142_erdos_142_variants_lower_R3.r_mono (k := 4) (by norm_num) h
    _ ≤ q * Erdos142.r 4 M :=
        OMA.R_Erdos142_erdos_142_variants_lower_R3.r_mul_le (k := 4) (by norm_num) M q
```
（R1 系列同理，把全名换成复制进来的 `r_mono` / `r_mul_le`。）

## 引理与本地核对
- `r_mono {k} (hk : 1 < k) : Monotone (r k)`：R3.lean:73
- `r_mul_le {k} (hk : 1 < k) (N q : ℕ) : r k (q * N) ≤ q * r k N`：R3.lean:116
- 两者都在命名空间 `OMA.R_Erdos142_erdos_142_variants_lower_R3`（R3.lean:7），不是 private。
- `Monotone` 应用到 `h : N ≤ q * M` 上得到 `r k N ≤ r k (q * M)`，与 `r_mul_le … M q` 的左边 `r k (q * M)` 逐字相同。

## 可能出错的地方
- `fun _ q M _ hk h` 的参数个数必须与 `∀ k q M N, 5 ≤ k → N ≤ q*M → …` 完全对应（6 个）。已核对。
- 路线 A 用 `(by norm_num)` 证 `1 < ?k`：`?k` 要先由 `h` 的类型合一确定。tactic 块会延后执行，通常没问题；保险起见用路线 B 的 `(k := 4)`。

## 信心：**A+**（R3 系列），**A**（R1 系列，复制已编译代码）
## 冲突风险：R3 系列中–高（批量 re-export 的典型目标）；R1 系列低–中。
