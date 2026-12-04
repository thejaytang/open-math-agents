# lts_deep3/R05_mo-84207.md

- 状态：fragment
- 首次编译通过概率（推荐版本）：0.0
- 修订版：无
- 问题数：C(确定错误)=1  M(大概率错误)=0  L(风险/需编译确认)=0

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | `exists_eq_two_pow_mul_odd` 要写 Nat. 前缀，另有 `…` | 见 gemini__mo-84207.lean |

## 自动名字检查（check.py）

共解析标识符 3 个：MISSING=2, OK-generated=1

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| Icc | MISSING |  |  | BoxIntegral.Box.Icc, Multiset.Icc, Finset.Icc, Antitone.Icc, AntitoneOn.Icc, Mon |
| exists_eq_two_pow_mul_odd | MISSING |  |  | Nat.exists_eq_two_pow_mul_odd |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| PLACEHOLDER | 3 | `…` |
| PLACEHOLDER | 5 | `…` |

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
