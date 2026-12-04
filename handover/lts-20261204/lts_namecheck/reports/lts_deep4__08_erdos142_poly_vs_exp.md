# lts_deep4/08_erdos142_poly_vs_exp.md

- 状态：solved; not shorter
- 首次编译通过概率（推荐版本）：0.0
- 修订版：无
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=0

**备注**：23/30 个 step ID 在 h1 HEAD（2026-12-04 18:11 Europe/Oslo）上已有 proof；只剩缩短或仍 open 的 ID 有价值。 582 vs 457。

## 自动名字检查（check.py）

共解析标识符 16 个：MISSING=1, NS=1, OK=9, OK-generated=2, OK-module=1, OK-repo=2

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| atTop | MISSING |  |  | Filter.atTop |
| Topology | NS | Topology |  |  |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| RW_BY_ARG | 30 | `rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg (by positivity),` |

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
