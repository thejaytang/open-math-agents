# 05 · Erdos142：比值不等式家族（6 个步骤）

| 步骤 ID | 分 | 命题 | k 的范围 | 祖先 kit |
|---|---|---|---|---|
| `Erdos142.erdos_142.variants.lower.R1.H2.R14.H1` | **45** | `∀ k M N, M ≤ N → r k N * M ≤ 2 * (r k M * N)` | **所有 k** | 没有 |
| `Erdos142.erdos_142.variants.lower.R32.H2.R1.H1` | 62 | 同上，逐字相同 | 所有 k | 没有 |
| `Erdos142.erdos_142.variants.lower.R60.H1.R1.H2` | 62 | `∀ k M N, 0 < M → M ≤ N → M * r k N ≤ 2 * N * r k M` | 所有 k | 没有 |
| `Erdos142.erdos_142.variants.lower.R60.H3.R1.H2` | 62 | `∀ k M N, 0 < M → M ≤ N → M * r k N ≤ (N + M) * r k M` | 所有 k | 没有 |
| `Erdos142.erdos_142.variants.lower.R7.H1.R1.H2` | 62 | `∀ k M N, 3 ≤ k → 0 < M → M ≤ N → M * r k N ≤ 2 * N * r k M` | k ≥ 3 | 没有 |
| `Erdos142.erdos_142.variants.lower.R7.H1.R3.H1` | 62 | `∀ k b N, 3 ≤ k → 0 < b → b ≤ N → r k N * b ≤ 2 * N * r k b` | k ≥ 3 | 没有 |

## 数学证明
**核心引理**：k ≥ 2 且 M > 0 时，`M·r(N) ≤ (N+M)·r(M)`。

证明：令 `q = ⌊N/M⌋ + 1`，则 `N < qM`，所以 `r(N) ≤ r(qM) ≤ q·r(M)`（单调性加块乘法）。又 `M·q = M⌊N/M⌋ + M ≤ N + M`。所以 `M·r(N) ≤ Mq·r(M) ≤ (N+M)·r(M)`。

推论：若 `M ≤ N`，则 `N + M ≤ 2N`，得到 `M·r(N) ≤ 2N·r(M)`，交换乘法顺序即得各个版本。

**边界情形**（只对“所有 k”的四个 ID）：
- k = 0 或 1：FC 有 `maxCard_zero/one : r k X = X`。命题变成 `N·M ≤ 2(M·N)`、`M·N ≤ 2N·M`、`M·N ≤ (N+M)·M`，都显然成立（自然数，非负）。
- M = 0（只有 R14 / R32 没有 `0 < M` 前提）：左边是 `r k N * 0 = 0`，显然成立。
∎

## Lean 路线 A：复制 KIT142，加上 `mul_r_le`（见 KIT142.md 末尾）
R1.H2.R14.H1（R32.H2.R1.H1 只需换 import 和命名空间）：
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R1_H2_R14

open Asymptotics Erdos142 Filter
open scoped Topology

-- <<< 粘贴 KIT142 全部 6 个引理 + mul_r_le（建议 private）>>>

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R1_H2_R14.H1 := by
  intro k M N hMN
  rcases Nat.eq_zero_or_pos M with rfl | hM
  · simp
  rcases (show k = 0 ∨ k = 1 ∨ 1 < k by omega) with rfl | rfl | hk
  · rw [show r 0 N = N from Set.IsAPOfLengthFree.maxCard_zero N,
      show r 0 M = M from Set.IsAPOfLengthFree.maxCard_zero M]
    nlinarith [Nat.zero_le (N * M)]
  · rw [show r 1 N = N from Set.IsAPOfLengthFree.maxCard_one N,
      show r 1 M = M from Set.IsAPOfLengthFree.maxCard_one M]
    nlinarith [Nat.zero_le (N * M)]
  · have h1 := mul_r_le (N := N) hk hM
    have h2 : (N + M) * r k M ≤ (2 * N) * r k M := Nat.mul_le_mul_right _ (by omega)
    nlinarith [h1, h2]
```
R60.H1.R1.H2（`0 < M` 已给出）：
```lean
theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R60_H1_R1.H2 := by
  intro k M N hM hMN
  rcases (show k = 0 ∨ k = 1 ∨ 1 < k by omega) with rfl | rfl | hk
  · rw [show r 0 N = N from Set.IsAPOfLengthFree.maxCard_zero N,
      show r 0 M = M from Set.IsAPOfLengthFree.maxCard_zero M]
    nlinarith
  · rw [show r 1 N = N from Set.IsAPOfLengthFree.maxCard_one N,
      show r 1 M = M from Set.IsAPOfLengthFree.maxCard_one M]
    nlinarith
  · calc M * r k N ≤ (N + M) * r k M := mul_r_le hk hM
      _ ≤ 2 * N * r k M := Nat.mul_le_mul_right _ (by omega)
```
R60.H3.R1.H2：同上，第三个分支直接 `exact mul_r_le hk hM`；k ≤ 1 分支的目标变成 `M * N ≤ (N + M) * M`，`nlinarith` 能证。

R7.H1.R1.H2（k ≥ 3，无边界情形）：
```lean
theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R7_H1_R1.H2 := by
  intro k M N hk hM hMN
  calc M * r k N ≤ (N + M) * r k M := mul_r_le (by omega) hM
    _ ≤ 2 * N * r k M := Nat.mul_le_mul_right _ (by omega)
```
R7.H1.R3.H1：
```lean
theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R7_H1_R3.H1 := by
  intro k b N hk hb hbN
  have h := mul_r_le (N := N) (by omega : 1 < k) hb
  have h2 : (N + b) * r k b ≤ 2 * N * r k b := Nat.mul_le_mul_right _ (by omega)
  calc r k N * b = b * r k N := Nat.mul_comm _ _
    _ ≤ 2 * N * r k b := h.trans h2
```
各 import：`OMAReductions.R_Erdos142_erdos_142_variants_lower_` 后接 `R1_H2_R14`、`R32_H2_R1`、`R60_H1_R1`、`R60_H3_R1`、`R7_H1_R1`、`R7_H1_R3`。

## Lean 路线 B：`mul_r_le` 的另一种证明（不用 `N / M`，用归纳出的 q）
`mul_r_le` 是唯一没编译过的部分。备用写法：取 `q := N / M + 1`，但用 `Nat.lt_div_mul_add`（若存在），或直接用 `Nat.div_add_mod` 配合 `set` 后 `nlinarith`：
```lean
private lemma mul_r_le' {k M N : ℕ} (hk : 1 < k) (hM : 0 < M) :
    M * r k N ≤ (N + M) * r k M := by
  set q := N / M with hq
  have hdm : M * q + N % M = N := Nat.div_add_mod N M
  have hlt : N % M < M := Nat.mod_lt N hM
  have hN : N ≤ (q + 1) * M := by nlinarith
  have h1 : r k N ≤ (q + 1) * r k M := (r_mono hk hN).trans (r_mul_le hk M (q + 1))
  have h2 : M * (q + 1) ≤ N + M := by nlinarith
  calc M * r k N ≤ M * ((q + 1) * r k M) := Nat.mul_le_mul_left _ h1
    _ = (M * (q + 1)) * r k M := by ring
    _ ≤ (N + M) * r k M := Nat.mul_le_mul_right _ h2
```
在 ℕ 里，`hdm` / `hlt` 加上 `nlinarith` 对 `M*q` 是线性的（把 `M*q` 当原子），应该能过。

## 引理与本地核对
- `Set.IsAPOfLengthFree.maxCard_zero (N) : maxCard 0 N = N`：`FormalConjecturesForMathlib/Combinatorics/AP/Basic.lean:221`
- `maxCard_one`：同一文件第 228 行
- `Erdos142.r` 是 `noncomputable abbrev r := Set.IsAPOfLengthFree.maxCard`（`FormalConjectures/ErdosProblems/142.lean:32`），所以 `show r 0 N = N from …maxCard_zero N` 能靠 defeq 通过。
- `Nat.div_add_mod (m n) : n * (m / n) + m % n = m`：Lean 核心 `Init/Data/Nat/Div/Basic.lean:233`
- `Nat.div_mul_le_self`：同一文件第 302 行
- `Nat.mod_lt`：标准

## 可能出错的地方（对抗式自审，见下）
1. R14 的最后一步 `nlinarith [h1, h2]`：要从 `M * r N ≤ 2N * r M` 推出 `r N * M ≤ 2 * (r M * N)`。这只是交换律，linarith 的线性化预处理会把 `M * r N` 和 `r N * M` 识别为同一个单项式（经 `ring_nf`）。若失败，改成 `calc r k N * M = M * r k N := by ring` 再接下去。
2. `simp` 处理 M = 0：目标 `r k N * 0 ≤ 2 * (r k 0 * N)`，`mul_zero` 加 `zero_le` 即可，`simp` 应该能关掉。
3. `rcases (show k = 0 ∨ k = 1 ∨ 1 < k by omega) with rfl | rfl | hk`：`rfl` 替换 k 后，目标里的 `r 0 N` 需要与 `show r 0 N = N` 逐字匹配。`r` 在目标里显示为 `Erdos142.r 0 N`，`open Erdos142` 后写 `r 0 N` 是同一个项。

## 对抗式自审（假设我错了）
- **最可能的漏洞**：“所有 k”的版本里 k = 0 时，`maxCard 0 N = N` 真的成立吗？还是 FC 对 k = 0 有怪异定义（例如“任何集合都 0-AP-free”时 sSup 无上界）？
  - **核查**：FC 已证 `maxCard_zero (N) : maxCard 0 N = N`（Basic.lean:221，用 `IsGreatest.csSup_eq` 加 `Icc 1 N`），所以 k = 0 时 r = N，有界，没问题。
  - 那么命题对 k = 0 是否成立？`N * M ≤ 2 * (M * N)` 成立。
- **第二个漏洞**：M = 0、N 任意时，R60 / R7 都有 `0 < M` 前提，R14 / R32 没有。R14 在 M = 0 时左边为 0，成立；而且不需要 `r k 0 = 0`。
- **第三个漏洞**：`mul_r_le` 在 N < M 时也要成立吗？引理不要求 M ≤ N。此时 q = 1，`r N ≤ r M`（单调），`M·r N ≤ M·r M ≤ (N+M)·r M` ✓。
- **修订**：无需改数学。Lean 上把 R14 最后一步改为显式 `calc`，作为备选写进说明（见“可能出错的地方”第 1 条）。

## 信心：**A−**（kit 已编译；新写的 `mul_r_le` 约 12 行，加上边界分支，主要风险是 `nlinarith` 的细节）
## 冲突风险：低–中。R1.H2.R14.H1 有 45 分，值得优先做。
