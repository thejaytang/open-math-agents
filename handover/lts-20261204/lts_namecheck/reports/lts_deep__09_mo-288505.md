# lts_deep/09_mo-288505.md

- 状态：open; compilable
- 首次编译通过概率（推荐版本）：0.75
- 修订版：revised/lts_deep__09_mo-288505.lean
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=1

**备注**：FiniteField.sum_pow_lt_card_sub_one (i) (h : i < q - 1)，见 FieldTheory/Finite/Basic.lean:309；Fintype.sum_mul_sum 见 Algebra/BigOperators/Ring/Finset.lean:66。`univ` MISSING 是误报（出现在注释备选块）。

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| L | `rw [← Fintype.sum_mul_sum]` 依赖高阶模式统一 `?f x =?= x^m` | 需编译确认；备选：`simp_rw [← Finset.mul_sum, ← Finset.sum_mul]` |

## 自动名字检查（check.py）

共解析标识符 12 个：MISSING=1, OK=7, OK-export=2, OK-module=1, OK-repo=1

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| univ | MISSING |  |  | MulAction.IsBlock.univ, MulAction.IsFixedBlock.univ, MeasurableEquiv.Set.univ, M |

## 修订代码

```lean
import OMAStatements.S_mo_288505
-- source: lts_deep/09_mo-288505.md block @25
-- unchanged (name check clean)

open Finset

theorem OMA.solution : type_of% @OMA.S_mo_288505.main := by
  intro K _ _ m n h

  rw [← Fintype.sum_mul_sum]

  rcases min_lt_iff.mp h with hm | hn
  · rw [FiniteField.sum_pow_lt_card_sub_one m hm, zero_mul]
  · rw [FiniteField.sum_pow_lt_card_sub_one n hn, mul_zero]
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
