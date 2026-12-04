# lts_deep4/R01_erdos142_R8H2_R20H2_FALSE.md

- 状态：disproof draft
- 首次编译通过概率（推荐版本）：0.75
- 修订版：无
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=1

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| L | ⊆ 处用了 `le_rfl` | 改用 `subset_rfl`；step disproof 当前没开放 |

## 自动名字检查（check.py）

共解析标识符 15 个：MISSING=2, NS=3, OK=7, OK-module=1, OK-repo=2

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| Asymptotics | NS | Asymptotics |  |  |
| Erdos142 | NS | Erdos142 |  |  |
| Topology | NS | Topology |  |  |
| card_le_r | MISSING |  |  | card_le, card_le_four, card_le_card, card_le_sq, card_le_of |
| exists_maximizer | MISSING |  |  | exists_minimizer, exists_max_im, exists_max_image, exists_maximal, exists_maxima |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| RW_BY_ARG | 26 | `rw [apFree_iff (by norm_num)]` |

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
