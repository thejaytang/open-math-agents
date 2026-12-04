# lts_deep/02_mo-440451.md

- 状态：open; compilable
- 首次编译通过概率（推荐版本）：0.85
- 修订版：revised/lts_deep__02_mo-440451.lean
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=0

## 自动名字检查（check.py）

共解析标识符 17 个：OK=9, OK-generated=1, OK-module=1, OK-proj=4, OK-repo=2

## 修订代码

```lean
import OMAStatements.S_mo_440451
-- source: lts_deep/02_mo-440451.md block @24
-- unchanged (name check clean)

theorem OMA.solution : type_of% @OMA.S_mo_440451.main := by
  refine ⟨?_, ?_⟩
  · intro a b h
    have h1 : (1 : ℤ) ≤ |a - b| := Int.one_le_abs (sub_ne_zero.mpr h)
    have h2 : (1 : ℝ) ≤ |(a : ℝ) - (b : ℝ)| := by

      simpa [Int.cast_abs, Int.cast_sub] using (mod_cast h1 : (1:ℝ) ≤ (|a - b| : ℝ))
    linarith
  · intro a
    push_cast

    simp [add_sub_cancel_left, abs_one]
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
