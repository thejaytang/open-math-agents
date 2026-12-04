# lts_deep/11_mo-52355.md

- 状态：open; restructured
- 首次编译通过概率（推荐版本）：0.55
- 修订版：revised/lts_deep__11_mo-52355.lean
- 问题数：C(确定错误)=3  M(大概率错误)=1  L(风险/需编译确认)=0

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | hden1：`this : q = q⁻¹` 之后 `rw [this]` 会把目标里**所有** q 都改写成 `q⁻¹ * q⁻¹ = 1`，与 `mul_inv_cancel₀` 对不上 | 改用闭式 `q - q⁻¹ = (q-1)(q+1)/q` |
| C | h6num 也是 `rw [this]` 改写全部出现位置，同一问题 | 整个删掉（新证法用不到） |
| C | `h12 this`：`this : (q^6)^2 = 1`，而 h12 要的是 `q^12 = 1`，类型不匹配（在 simpa 之前先 elaborate） | 整个删掉 |
| M | 最后的 `field_simp`：分母 `q - q⁻¹` 会被它化成 `(q*q-1)/q`，但它推不出 `q*q-1 ≠ 0` | 先求 e2/e3/e6 闭式（div_eq_div_iff, GroupWithZero/Units/Basic.lean:468），再做一次 field_simp；需编译确认 |

## 自动名字检查（check.py）

共解析标识符 21 个：NS=1, OK=12, OK-generated=3, OK-module=1, OK-proj=3, OK-repo=1

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| OMA.S_mo_52355 | NS | OMA.S_mo_52355 |  |  |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| FIELDSIMP_THEN_TAC | 52 | `field_simp [hden1, h6num, hq0, hpos, pow_ne_zero]⏎  ring` |
| FIELDSIMP_THEN_TAC | 62 | `field_simp⏎  ring` |

## 修订代码

```lean
import OMAStatements.S_mo_52355
-- source: lts_deep/11_mo-52355.md block @41 (restructured)
-- fix: original hden1/h6num used rw [this] with this : q = q⁻¹ (rewrites every q -> wrong goal) and h12 this (type mismatch (q^6)^2 vs q^12);
--      pow_eq_one_iff_of_nonneg/abs_eq route dropped. New route: closed forms e2/e3/e6 via div_eq_div_iff, then one field_simp.

open OMA.S_mo_52355

theorem OMA.solution : type_of% @OMA.S_mo_52355.main := by
  intro q hq0 hq1 hq2
  have hm : q - 1 ≠ 0 := sub_ne_zero.mpr hq1
  have hp : q + 1 ≠ 0 := fun h => hq2 (by linarith)
  have hden1 : q - q⁻¹ ≠ 0 := by
    have e : q - q⁻¹ = (q - 1) * (q + 1) / q := by field_simp <;> ring
    rw [e]
    exact div_ne_zero (mul_ne_zero hm hp) hq0
  have e2 : qint 2 q = (q ^ 2 + 1) / q := by
    rw [qint, div_eq_div_iff hden1 hq0]
    field_simp <;> ring
  have e3 : qint 3 q = (q ^ 4 + q ^ 2 + 1) / q ^ 2 := by
    rw [qint, div_eq_div_iff hden1 (pow_ne_zero 2 hq0)]
    field_simp <;> ring
  have e6 : qint 6 q = (q ^ 4 + q ^ 2 + 1) * (q ^ 6 + 1) / q ^ 5 := by
    rw [qint, div_eq_div_iff hden1 (pow_ne_zero 5 hq0)]
    field_simp <;> ring
  have h4 : q ^ 4 + q ^ 2 + 1 ≠ 0 := by positivity
  have h6 : q ^ 6 + 1 ≠ 0 := by positivity
  have hpos : 1 - q ^ 2 + q ^ 4 ≠ 0 := by
    have : 0 < 1 - q ^ 2 + q ^ 4 := by nlinarith [sq_nonneg (q ^ 2 - 1 / 2)]
    exact this.ne'
  rw [e2, e3, e6]
  field_simp <;> ring
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
