# lts_deep/07_mo-370427.md

- 状态：open; compilable after fix
- 首次编译通过概率（推荐版本）：0.9
- 修订版：revised/lts_deep__07_mo-370427.lean
- 问题数：C(确定错误)=1  M(大概率错误)=0  L(风险/需编译确认)=0

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | `rw [..., Polynomial.coeff_zero_eq_eval_zero.symm, ...]`：这个引理是 ∀ 型（Pi），`.symm` 会解析成 `Function.symm`，不存在，报错 | 改成 `← Polynomial.coeff_zero_eq_eval_zero`（草稿块 @45 已经这样写） |

## 自动名字检查（check.py）

共解析标识符 13 个：OK=5, OK-generated=4, OK-module=1, OK-proj=2, OK-repo=1

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| RW_SYMM | 13 | `rw [sub_zero, hx, Polynomial.coeff_zero_eq_eval_zero.symm` |

## 修订代码

```lean
import OMAStatements.S_mo_370427
-- source: lts_deep/07_mo-370427.md block @24
-- fix: coeff_zero_eq_eval_zero.symm inside rw (Pi-typed lemma -> Function.symm, error) replaced by ← form (= block @45)

theorem OMA.solution : type_of% @OMA.S_mo_370427.main := by
  intro f
  refine ⟨?_, ?_⟩
  · rintro ⟨x, hx⟩
    refine ⟨x, ?_, hx⟩
    have h := Polynomial.sub_dvd_eval_sub x (0:ℤ) f

    rw [sub_zero, hx, zero_sub, ← Polynomial.coeff_zero_eq_eval_zero] at h

    exact (dvd_neg).1 h
  · rintro ⟨k, _, hk⟩
    exact ⟨k, hk⟩
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
