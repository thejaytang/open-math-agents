# lts_deep4/14_erdos39_R2_H1_R1_H2.md

- 状态：OPEN
- 首次编译通过概率（推荐版本）：0.9
- 修订版：revised/lts_deep4__Erdos39.erdos_39.R2.H1.R1.H2.lean
- 问题数：C(确定错误)=0  M(大概率错误)=1  L(风险/需编译确认)=0

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| M | 草稿同样有 `apply pow_le_pow_left₀ (by …)` 的问题 | 不必修：reduction 里已有 envelope_subexponential : H2（:122）→ re-export |

## 自动名字检查（check.py）

共解析标识符 16 个：NS=1, OK=8, OK-generated=1, OK-module=2, OK-proj=1, OK-repo=3

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| Topology | NS | Topology |  |  |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| APPLY_BY | 29 | `apply pow_le_pow_left₀ (by` |

## 修订代码

```lean
import OMAReductions.R_Erdos39_erdos_39_R2_H1_R1
-- OPEN on h1 HEAD. re-export: reductions/Erdos39.erdos_39.R2.H1.R1.lean:122 theorem envelope_subexponential : H2

theorem OMA.solution : OMA.R_Erdos39_erdos_39_R2_H1_R1.H2 :=
  OMA.R_Erdos39_erdos_39_R2_H1_R1.envelope_subexponential
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
