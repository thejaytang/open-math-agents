# lts_deep3/05_arxiv-1904.13284.md

- 状态：open; skeleton
- 首次编译通过概率（推荐版本）：0.0
- 修订版：无
- 问题数：C(确定错误)=1  M(大概率错误)=0  L(风险/需编译确认)=0

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | RingEquiv 结构体字段全是 `…` | — |

## 自动名字检查（check.py）

共解析标识符 16 个：MISSING=5, OK=7, OK-generated=2, OK-module=1, OK-repo=1

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| invFun | MISSING |  |  | MeasurableEmbedding.invFun, PartialEquiv.Continuous.invFun, MatrixEquivTensor.in |
| left_inv | MISSING |  |  | ModelWithCorners.left_inv, MatrixEquivTensor.left_inv, PolyEquivTensor.left_inv, |
| right_inv | MISSING |  |  | ModelWithCorners.right_inv, MatrixEquivTensor.right_inv, PolyEquivTensor.right_i |
| map_mul' | MISSING |  |  | FunctionField.InftyValuation.map_mul', IsDedekindDomain.HeightOneSpectrum.intVal |
| map_add' | MISSING |  |  | AddValuation.map_add', Valuation.map_add' |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| PLACEHOLDER | 12 | `…` |
| PLACEHOLDER | 13 | `…` |
| PLACEHOLDER | 14 | `…` |
| PLACEHOLDER | 15 | `…` |
| PLACEHOLDER | 16 | `…` |

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
