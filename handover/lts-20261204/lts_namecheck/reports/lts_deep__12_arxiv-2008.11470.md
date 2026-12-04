# lts_deep/12_arxiv-2008.11470.md

- 状态：open; candidate only
- 首次编译通过概率（推荐版本）：0.3
- 修订版：revised/lts_deep__12_arxiv-2008.11470.lean
- 问题数：C(确定错误)=1  M(大概率错误)=1  L(风险/需编译确认)=1

**备注**：integral_exp_mul_complex {c} (hc : c ≠ 0)，a b 隐式（Analysis/SpecialFunctions/Integrals/Basic.lean:242）。

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | 代码里出现 `linear_combination (解释系数)` 这种非 Lean 文本，语法错误 | 重写 z≠0 分支（候选，需编译确认） |
| M | z=0 分支：`simp …` 之后又接 `simpa using integral_const …`；simp 多半已经算完，后面报 no goals | `norm_num [integral_const]` |
| L | `two_sin` 与 `I_sq` 的整理步骤没写完 | candidate 用 Complex.sin 定义 + field_simp + ring_nf + I_sq；预计还要 1–3 轮 |

## 自动名字检查（check.py）

共解析标识符 22 个：OK=15, OK-export=2, OK-generated=2, OK-module=1, OK-proj=1, OK-repo=1

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| PLACEHOLDER | 34 | `解释系数` |

## 修订代码

```lean
import OMAStatements.S_arxiv_2008_11470
-- source: lts_deep/12_arxiv-2008.11470.md block @38
-- fix: original contains the literal non-Lean placeholder (解释系数) -> syntax error; z=0 branch simplified;
--      z≠0 branch is a CANDIDATE only (I^2 bookkeeping) - 需编译确认; expected 1-3 iterations

open Complex intervalIntegral

theorem OMA.solution : type_of% @OMA.S_arxiv_2008_11470.main := by
  intro z
  split_ifs with hz
  · subst hz
    norm_num [integral_const]
  · have hw : (Real.pi : ℂ) * z ≠ 0 := mul_ne_zero (ofReal_ne_zero.mpr Real.pi_ne_zero) hz
    have hc : I * (Real.pi : ℂ) * z ≠ 0 := by
      rw [mul_assoc]
      exact mul_ne_zero I_ne_zero hw
    rw [integral_exp_mul_complex hc, Complex.sin]
    push_cast
    field_simp
    ring_nf
    simp only [I_sq]
    ring_nf
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
