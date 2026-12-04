# lts_deep3/08_arxiv-2205.07144.md

- 状态：open; compilable
- 首次编译通过概率（推荐版本）：0.9
- 修订版：revised/lts_deep3__08_arxiv-2205.07144.lean
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=0

**备注**：linarith 把 q₁*ρ、q₀*ρ 当作单项式原子处理，h 线性展开后即可关闭目标。

## 自动名字检查（check.py）

共解析标识符 8 个：OK=3, OK-alias=1, OK-generated=1, OK-module=1, OK-proj=1, OK-repo=1

## 修订代码

```lean
import OMAStatements.S_arxiv_2205_07144
-- source: lts_deep3/08_arxiv-2205.07144.md block @48
-- unchanged except comment removal; names verified (Real.exp_pos, mul_nonneg, add_nonneg, sub_nonneg)
theorem OMA.solution : type_of% @OMA.S_arxiv_2205_07144.main := by
  intro α ρ q₀ q₁ hα0 hα1 hρ0 hρ1 hαρ hq0 hlo hhi
  have hq1 : 0 ≤ q₁ := le_trans (mul_nonneg (Real.exp_pos _).le hq0) hlo

  have h : 0 ≤ q₁ * ρ + q₀ * (1 - ρ) :=
    add_nonneg (mul_nonneg hq1 hρ0) (mul_nonneg hq0 (sub_nonneg.mpr hρ1))

  linarith
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
