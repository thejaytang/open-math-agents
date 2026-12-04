# lts_deep4/09_erdos142_R32_window.md

- 状态：1 OPEN
- 首次编译通过概率（推荐版本）：0.7
- 修订版：revised/lts_deep4__Erdos142.erdos_142.variants.lower.R32.H1.R1.H1.R1.H2.lean
- 问题数：C(确定错误)=0  M(大概率错误)=1  L(风险/需编译确认)=0

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| M | `apply pow_le_pow_left₀ (by positivity); linarith`：by 块在底数统一之前就 elaborate，positivity 看到的是元变量目标 | 改成 `gcongr; linarith`（和块 @69 相同） |

## 自动名字检查（check.py）

共解析标识符 23 个：MISSING=1, NS=1, OK=15, OK-generated=2, OK-module=1, OK-proj=2, OK-repo=1

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| atTop | MISSING |  |  | Filter.atTop |
| Topology | NS | Topology |  |  |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| APPLY_BY | 22 | `apply pow_le_pow_left₀ (by` |

## 修订代码

```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R32_H1_R1_H1_R1
-- OPEN on h1 HEAD. source lts_deep4/09 block @27
-- fix: apply pow_le_pow_left₀ (by positivity) elaborates the by-block before the base is unified (metavariable goal) -> gcongr; linarith (as in block @69)

open Filter
open scoped Topology

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R32_H1_R1_H1_R1.H2 := by
  intro C J
  have hg : ∀ᶠ L : ℕ in atTop, (3 * L + 3) ^ C ≤ 2 ^ L := by
    have ht := tendsto_pow_const_div_const_pow_of_one_lt C (by norm_num : (1 : ℝ) < 2)
    have hpos : (0 : ℝ) < 1 / 6 ^ C := by positivity
    filter_upwards [ht.eventually (gt_mem_nhds hpos), eventually_ge_atTop 1] with L hL hL1
    have h2 : (0 : ℝ) < 2 ^ L := by positivity
    rw [div_lt_iff₀ h2] at hL
    have hL1' : (1 : ℝ) ≤ L := by exact_mod_cast hL1
    have h6 : (0 : ℝ) < 6 ^ C := by positivity
    have key : ((3 * L + 3 : ℕ) : ℝ) ^ C ≤ 2 ^ L := by
      push_cast
      calc ((3 : ℝ) * L + 3) ^ C ≤ (6 * L) ^ C := by
            gcongr; linarith
        _ = 6 ^ C * (L : ℝ) ^ C := by rw [mul_pow]
        _ ≤ 6 ^ C * (1 / 6 ^ C * 2 ^ L) := mul_le_mul_of_nonneg_left hL.le h6.le
        _ = 2 ^ L := by field_simp
    exact_mod_cast key
  obtain ⟨L0, hL0⟩ := eventually_atTop.1 hg
  refine eventually_atTop.2 ⟨2 ^ (max L0 J), fun m hm => ?_⟩
  have hm0 : m ≠ 0 := by
    have : 0 < 2 ^ (max L0 J) := by positivity
    omega
  have hLge : max L0 J ≤ Nat.log 2 m := Nat.le_log_of_pow_le (by norm_num) hm
  refine ⟨3 * Nat.log 2 m + 3, by omega, ?_, ?_⟩
  · have hlt : m < 2 ^ (Nat.log 2 m).succ := Nat.lt_pow_succ_log_self (by norm_num) m
    calc m ^ 3 ≤ (2 ^ (Nat.log 2 m).succ) ^ 3 := Nat.pow_le_pow_left hlt.le 3
      _ = 2 ^ (3 * Nat.log 2 m + 3) := by rw [← pow_mul]; congr 1; omega
  · calc (3 * Nat.log 2 m + 3) ^ C ≤ 2 ^ Nat.log 2 m :=
          hL0 _ (le_trans (le_max_left _ _) hLge)
      _ ≤ m := Nat.pow_log_le_self 2 hm0
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
