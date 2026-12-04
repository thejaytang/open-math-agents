# lts_deep/17_mo-238012.md

- 状态：open; skeleton (no revision)
- 首次编译通过概率（推荐版本）：0.02
- 修订版：无
- 问题数：C(确定错误)=2  M(大概率错误)=0  L(风险/需编译确认)=0

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | `fin_cases A 0 0` 不是合法语法（fin_cases 只接受假设或变量） | — |
| C | 对 16 个 A 各做 6^3 个三元组的 `decide`：kernel 计算 det 的规模不可行；native_decide 又被禁止 | 建议：用 Matrix.det_fin_two 化成 4 个 ZMod 2 变量，⇐ 方向逐例给出显式 B,C,D，⇒ 方向用 SL₂(𝔽₂) 只有 6 个元素加 fin_cases；需要重新设计 |

## 自动名字检查（check.py）

共解析标识符 10 个：LOCAL-DOT=2, MISSING=2, OK=2, OK-generated=2, OK-module=1, OK-repo=1

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| B.det | MISSING |  |  | IsIntegral.det, LinearEquiv.det, Module.Basis.det, LinearMap.transvection.det, M |
| A.det | MISSING |  |  | IsIntegral.det, LinearEquiv.det, Module.Basis.det, LinearMap.transvection.det, M |

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
