# lts_deep4/02_erdos142_monotone.md

- 状态：IDs solved on main
- 首次编译通过概率（推荐版本）：0.0
- 修订版：无
- 问题数：C(确定错误)=1  M(大概率错误)=0  L(风险/需编译确认)=0

**备注**：23/30 个 step ID 在 h1 HEAD（2026-12-04 18:11 Europe/Oslo）上已有 proof；只剩缩短或仍 open 的 ID 有价值。 R31.H3（513 vs 293）不是缩短。

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | 备选块 @38：同一个裸元变量 rw 问题 | 补上 `(s := T)` |

## 自动名字检查（check.py）

共解析标识符 18 个：MISSING=1, NS=4, OK=8, OK-generated=1, OK-module=2, OK-repo=2

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| Asymptotics | NS | Asymptotics |  |  |
| Erdos142 | NS | Erdos142 |  |  |
| Topology | NS | Topology |  |  |
| r_mono | MISSING |  |  | or_mono, rel_mono, ord_mono, ker_mono, inr_mono |
| Erdos142 | NS | Erdos142 |  |  |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| RW_BY_ARG | 25 | `rw [Set.eq_empty_of_subset_empty (by simpa using hT)]` |

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
