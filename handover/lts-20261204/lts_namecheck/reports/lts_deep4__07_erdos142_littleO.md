# lts_deep4/07_erdos142_littleO.md

- 状态：solved → shortening
- 首次编译通过概率（推荐版本）：0.8
- 修订版：revised/lts_deep4__Erdos142.erdos_142.variants.lower.R42.H3.lean
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=0

**备注**：23/30 个 step ID 在 h1 HEAD（2026-12-04 18:11 Europe/Oslo）上已有 proof；只剩缩短或仍 open 的 ID 有价值。 R42.H3 re-export two_littleO（182 vs 1653，≈0.9）；R22.H3 用块 @29（522 vs 683，≈0.8）。

## 自动名字检查（check.py）

共解析标识符 36 个：MISSING=2, NS=3, OK=18, OK-alias=1, OK-export=1, OK-generated=2, OK-module=2, OK-proj=3, OK-repo=4

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| Asymptotics | NS | Asymptotics |  |  |
| Topology | NS | Topology |  |  |
| Tendsto | NS | Tendsto |  |  |
| atTop | MISSING |  |  | Filter.atTop |
| eventually_gt_atTop | MISSING |  |  | Filter.eventually_gt_atTop, Filter.Tendsto.eventually_gt_atTop |

## 修订代码

```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R42
-- lts_deep4 candidate
-- SHORTENING (prooflen 182 vs main 1653): re-export R42.two_littleO, type identical to H3

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R42.H3 :=
  OMA.R_Erdos142_erdos_142_variants_lower_R42.two_littleO
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
