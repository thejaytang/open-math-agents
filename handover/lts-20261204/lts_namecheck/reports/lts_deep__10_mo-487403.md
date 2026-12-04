# lts_deep/10_mo-487403.md

- 状态：open; compilable after fix
- 首次编译通过概率（推荐版本）：0.8
- 修订版：revised/lts_deep__10_mo-487403.lean
- 问题数：C(确定错误)=0  M(大概率错误)=1  L(风险/需编译确认)=2

**备注**：Real.arctan_add (h : x*y<1) 见 Arctan.lean:284；arctan_inv_of_pos 见 Arctan.lean:257。

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| M | h2/h3/h7 写成 `simpa [one_div] using (arctan_inv_of_pos _).symm`，要求 simp 后两边的正规形恰好一致（`a = b - c` 和 `b - a1 = c1` 形状不同） | 改成 `rw [inv_eq_one_div] at h; linarith` |
| L | `H3 := by simpa [a] using h3` 没必要（set 之后 h3 已经是 `π/2 - a`） | 直接用 h3 |
| L | 备选块 @112 用了 `abel`/`nlinarith` 当兜底 | 不需要：ring 能处理 π/2 与 π/4 之间的线性关系 |

## 自动名字检查（check.py）

共解析标识符 10 个：LOCAL-DOT=1, OK=7, OK-module=1, OK-repo=1

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| SIMPA_SYMM | 27 | `simpa [one_div] using this.symm` |
| SIMPA_SYMM | 29 | `simpa [one_div] using (arctan_inv_of_pos (by norm_num : (0:ℝ) < 3)).sy` |
| SIMPA_SYMM | 31 | `simpa [one_div] using (arctan_inv_of_pos (by norm_num : (0:ℝ) < 7)).sy` |

## 修订代码

```lean
import OMAStatements.S_mo_487403
-- source: lts_deep/10_mo-487403.md block @36
-- fix: h2/h3/h7 no longer rely on simpa-normal-form coincidence (simpa using h.symm); use inv_eq_one_div + linarith;
--      H3 is h3 itself (after set, h3 already mentions a)

open Real

theorem OMA.solution : type_of% @OMA.S_mo_487403.main := by
  have hA : arctan (1 / 2 : ℝ) + arctan (1 / 3 : ℝ) = arctan (1 : ℝ) := by
    have := arctan_add (show (1 / 2 : ℝ) * (1 / 3) < 1 by norm_num)
    rw [show ((1 / 2 : ℝ) + 1 / 3) / (1 - 1 / 2 * (1 / 3)) = 1 by norm_num] at this
    exact this
  have hB : arctan (1 / 3 : ℝ) + arctan (1 / 7 : ℝ) = arctan (1 / 2 : ℝ) := by
    have := arctan_add (show (1 / 3 : ℝ) * (1 / 7) < 1 by norm_num)
    rw [show ((1 / 3 : ℝ) + 1 / 7) / (1 - 1 / 3 * (1 / 7)) = 1 / 2 by norm_num] at this
    exact this
  have h2 : arctan (2 : ℝ) = π / 2 - arctan (1 / 2 : ℝ) := by
    have h := arctan_inv_of_pos (by norm_num : (0 : ℝ) < 2)
    rw [inv_eq_one_div] at h
    linarith
  have h3 : arctan (3 : ℝ) = π / 2 - arctan (1 / 3 : ℝ) := by
    have h := arctan_inv_of_pos (by norm_num : (0 : ℝ) < 3)
    rw [inv_eq_one_div] at h
    linarith
  have h7 : arctan (7 : ℝ) = π / 2 - arctan (1 / 7 : ℝ) := by
    have h := arctan_inv_of_pos (by norm_num : (0 : ℝ) < 7)
    rw [inv_eq_one_div] at h
    linarith
  have hp : arctan (1 : ℝ) = π / 4 := arctan_one
  set a : ℝ := arctan (1 / 3 : ℝ)
  have h12 : arctan (1 / 2 : ℝ) = π / 4 - a := by linarith [hA, hp]
  have h17 : arctan (1 / 7 : ℝ) = π / 4 - 2 * a := by linarith [hB, h12]
  have H2 : arctan (2 : ℝ) = π / 4 + a := by rw [h2, h12]; ring
  have H7 : arctan (7 : ℝ) = π / 4 + 2 * a := by rw [h7, h17]; ring
  rw [hp, H2, h3, H7]
  ring
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
