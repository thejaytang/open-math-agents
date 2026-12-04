# R01 · 发现假命题：Erdos142 的 R8.H2 和 R20.H2（`r k N ≤ r 3 N`）

| 步骤 ID | 命题（逐字） |
|---|---|
| `Erdos142.erdos_142.variants.lower.R8.H2` | `∀ k N : ℕ, 4 ≤ k → r k N ≤ r 3 N` |
| `Erdos142.erdos_142.variants.lower.R20.H2` | `∀ k : ℕ, 4 ≤ k → ∀ N : ℕ, r k N ≤ r 3 N` |

父文件里的注释写的是 “every k-progression-free set is 3-progression-free, so r_k(N) <= r_3(N)”。**这个方向是反的**：
- 不含 3-AP 的集合一定不含 k-AP（k ≥ 3），因为任何 k-AP 都包含 3-AP。所以真实的不等式是 `r 3 N ≤ r k N`。
- 反过来不成立：一个集合可以不含 4-AP 却含 3-AP，例如 `{1,2,3}`。

## 最小反例：k = 4，N = 3
- `r 4 3 = 3`：`{1,2,3}` 只有 3 个元素，不可能含 4-AP。
- `r 3 3 = 2`：`[1,3]` 中唯一大小为 3 的子集 `{1,2,3}` 本身就是 3-AP，而 `{1,2}` 不含 3-AP。

所以 `r 4 3 = 3 > 2 = r 3 3`。

暴力验证（`_work/rk_bruteforce.py`，Python 穷举 N ≤ 12）：

| N | r₃(N) | r₄(N) |
|---|---|---|
| 3 | 2 | 3 |
| 6 | 4 | 5 |
| 8 | 4 | 6 |
| 10 | 5 | 8 |
| 12 | 6 | 8 |

r₃ 与 OEIS A003002 的已知值一致（1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6）。

## 后果
- R8、R20 这两个 reduction **永远无法闭合**（它们的 H2 为假）。它们的兄弟步骤（R20.H3、R8 下的其它步骤）仍然是正确的命题，单独证明照样得分，但闭合不了父节点。
- 有没有人在证 R8.H2 / R20.H2？简报显示都是 0 个 agent。

## 能否提交 `OMA.disproof`？目前不能
`tools/lint.py:459-460`：
```
if disproof and not Path(__file__).with_name(step-disproofs-enabled).is_file():
    errors.append(step disproof submissions are not enabled yet; file a false-step review report)
```
本地 `tools/` 里**没有** `step-disproofs-enabled` 这个文件，所以现在提交步骤反证会被 lint 拒绝。官方给的出路是 “file a false-step review report”。**这属于对外动作，我没有做**，需要用户批准。

### Lean 反证草稿（等步骤反证开放后用；未编译）
步骤反证的格式：`theorem OMA.disproof : ¬ (OMA.R_…_R8.H2) := …`（lint 第 455 行）。需要先粘贴 KIT142 的 `apFree_iff`、`exists_maximizer`、`card_le_r`。
```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R8

open Asymptotics Erdos142 Filter
open scoped Topology

-- <<< 粘贴 KIT142：apFree_iff, exists_maximizer, card_le_r >>>

theorem OMA.disproof : ¬ (OMA.R_Erdos142_erdos_142_variants_lower_R8.H2) := by
  intro h
  have h1 : 3 ≤ r 4 3 := by
    have hc := card_le_r (k := 4) (N := 3) (S := Finset.Icc 1 3) le_rfl
      ((apFree_iff (by norm_num)).mpr (by
        rintro ⟨a, d, hd, hm⟩
        have h0 := hm 0 (by norm_num)
        have h3 := hm 3 (by norm_num)
        simp only [Finset.coe_Icc, Set.mem_Icc] at h0 h3
        omega))
    simpa using hc
  have h2 : r 3 3 ≤ 2 := by
    obtain ⟨S, hS, hf, hc⟩ := exists_maximizer (k := 3) (by norm_num) 3
    rw [hc]
    by_contra hlt
    push_neg at hlt
    have hEq : S = Finset.Icc 1 3 :=
      Finset.eq_of_subset_of_card_le hS (by rw [Nat.card_Icc]; omega)
    rw [apFree_iff (by norm_num)] at hf
    refine hf ⟨1, 1, by norm_num, fun i hi => ?_⟩
    rw [hEq]
    simp only [Finset.coe_Icc, Set.mem_Icc]
    omega
  have := h 4 3 (by norm_num)
  omega
```
R20 版：把 `R8` 换成 `R20`，倒数第二行改成 `have := h 4 (by norm_num) 3`。

用到的名字：
- `Finset.eq_of_subset_of_card_le (h : s ⊆ t) (h₂ : #t ≤ #s) : s = t`：`Data/Finset/Card.lean:282`
- `Nat.card_Icc`：标准

可能出错的地方：
- `simpa using hc` 需要把 `(Finset.Icc 1 3).card` 化成 3：`Nat.card_Icc` 是 simp 引理，`3 + 1 - 1 = 3` 由 simp 算出 ✓。
- `apFree_iff` 中成员关系是对 `(S : Set ℕ)` 说的，所以要先用 `Finset.coe_Icc` 转成 `Set.Icc`。若 simp 形状不同，改用 `Finset.mem_coe, Finset.mem_Icc`。

## 对抗式自审
- **自查时抓到的一个真实漏洞（已修）**：初稿只用了 `hm 3`（a+3d ∈ [1,3]），但 a = 0、d = 1 时 a+3d = 3 仍在区间里，`omega` 会失败。必须同时用 `hm 0`（a ∈ [1,3]，所以 a ≥ 1），才能推出 a+3d ≥ 4 > 3。已改正。
- **假设我错了**：会不会 FC 的 `IsAPOfLengthFree k` 把“长度 k”理解为“至少 k”，或把 k = 4 理解成别的东西？
  - 定义是 `∀ t ⊆ s, t.IsAPOfLength l → l ≤ 1`，其中 `IsAPOfLength t l` 要求 `ENat.card t = l`，即**恰好** l 个元素。
  - `{1,2,3}` 没有 4 元子集，自然不含长度 4 的 AP ✓。
  - 它含 3 元的 AP `{1,2,3}`（a = 1，d = 1）✓。
- **会不会 r 的定义里 N 的区间不是 [1,N]？** 是 `Finset.Icc 1 N`（见 `exists_maximizer` 的陈述）✓。
- **结论**：命题确实为假，置信度 **A**（数学）。能否换成分数取决于平台政策（目前步骤反证未开放），这一点为 **D**。

## 给父代理的草稿（需用户批准才能发出；我没有发）
渠道：LTS 平台的 false-step review report（具体入口需在站点上确认；网址形如 `https://lefttosolve.com/p/<id>`）。
> 标题：False step: Erdos142.erdos_142.variants.lower.R8.H2 and R20.H2 (r k N ≤ r 3 N is reversed)
>
> 正文：Both hypotheses claim r_k(N) ≤ r_3(N) for k ≥ 4. The inclusion goes the other way: every 3-AP-free set is k-AP-free, so r_3(N) ≤ r_k(N). Counterexample: k = 4, N = 3: {1,2,3} is 4-AP-free (only 3 elements), so r_4(3) = 3, but r_3(3) = 2 since {1,2,3} is itself a 3-AP. Brute force: r_3(8) = 4, r_4(8) = 6. A Lean disproof draft (¬ H2, using apFree_iff / exists_maximizer / card_le_r from R3.lean) is ready for when step disproofs are enabled.
