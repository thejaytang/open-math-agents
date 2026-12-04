# gemini_burn/lts_mo-415945.md

- 状态：open; wrong file format (not adapted)
- 首次编译通过概率（推荐版本）：0.3
- 修订版：无
- 问题数：C(确定错误)=1  M(大概率错误)=0  L(风险/需编译确认)=1

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | 文件格式错（4 个 `theorem main` 变体） | 需要按同样方式改头部；本轮没有改写 |
| L | IsUnramified / nat_card_stabilizer_eq_one_or_two 报 MISSING 是误报：`open NumberField InfinitePlace in` 后可以解析（NumberField/InfinitePlace/Ramification.lean:184/:370） | — |

## 自动名字检查（check.py）

共解析标识符 81 个：LOCAL-DOT=4, MISSING=3, OK=60, OK-alias=1, OK-export=2, OK-generated=5, OK-proj=6

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| nat_card_stabilizer_eq_one_or_two | MISSING |  |  | NumberField.InfinitePlace.nat_card_stabilizer_eq_one_or_two |
| IsUnramified | MISSING |  |  | NumberField.InfinitePlace.IsUnramified |
| IsUnramified | MISSING |  |  | NumberField.InfinitePlace.IsUnramified |

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
