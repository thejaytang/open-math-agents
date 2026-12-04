# lts_deep5/07_mo-84076.md

- 状态：open (deep5 route A)
- 首次编译通过概率（推荐版本）：0.75
- 修订版：无
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=0

**备注**：Fintype.card_piFinset、Set.ncard_coe_finset、Finset.card_pair 都核对过；Set.mem_setOf_eq 是 deprecated 别名（只出警告）。

## 自动名字检查（check.py）

共解析标识符 36 个：NS=1, OK=24, OK-alias=1, OK-alias-DEPRECATED=2, OK-generated=4, OK-module=2, OK-repo=2

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| OMA.S_mo_84076 | NS | OMA.S_mo_84076 |  |  |
| Set.mem_setOf_eq | OK-alias-DEPRECATED | Set.mem_setOf_eq | conjectures/.lake/packages/mathlib/Mathlib/Data/Set/Operations.lean:82 |  |
| Set.mem_setOf_eq | OK-alias-DEPRECATED | Set.mem_setOf_eq | conjectures/.lake/packages/mathlib/Mathlib/Data/Set/Operations.lean:82 |  |

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
