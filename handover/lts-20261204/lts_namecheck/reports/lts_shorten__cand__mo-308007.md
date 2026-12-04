# lts_shorten/cand/mo-308007.lean

- 状态：superseded by lts_shorten2
- 首次编译通过概率（推荐版本）：—
- 修订版：无
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=0

**备注**：旧版候选，已被 lts_shorten2 取代（同一批题，shorten2 有修订版和逐项审查）。这里只做了自动检查。

## 自动名字检查（check.py）

共解析标识符 32 个：LOCAL-DOT=2, MISSING=3, NS=4, OK=16, OK-generated=5, OK-module=2

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| CategoryTheory | NS | CategoryTheory |  |  |
| Simplicial | NS | Simplicial |  |  |
| OMA.S_mo_308007 | NS | OMA.S_mo_308007 |  |  |
| Hom | NS | CategoryTheory.Hom |  |  |
| comp | MISSING |  |  | Function.Injective.comp, Function.Surjective.comp, Aesop.GoalDiff.comp, Plausibl |
| invFun | MISSING |  |  | MeasurableEmbedding.invFun, PartialEquiv.Continuous.invFun, MatrixEquivTensor.in |
| left_inv | MISSING |  |  | ModelWithCorners.left_inv, MatrixEquivTensor.left_inv, PolyEquivTensor.left_inv, |

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
