# lts_deep4/04_erdos142_N_le_qM.md

- 状态：solved → shortening + 1 OPEN
- 首次编译通过概率（推荐版本）：0.9
- 修订版：revised/lts_deep4__Erdos142.erdos_142.variants.lower.R1.H2.R3.H1.R1.H1.R2.H2.R1.H2.R3.H1.lean
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=0

**备注**：23/30 个 step ID 在 h1 HEAD（2026-12-04 18:11 Europe/Oslo）上已有 proof；只剩缩短或仍 open 的 ID 有价值。 唯一仍 open 的 R1.H2.R3.H1.R1.H1.R2.H2.R1.H2.R3.H1 可以直接 re-export reduction 文件里的 prove_H1。另有缩短：R3.H2.R2.H1.R3.H1 295 vs 1406，R3.H2.R2.H2.R3.H1 292 vs 1283。

## 自动名字检查（check.py）

共解析标识符 23 个：MISSING=4, NS=3, OK=1, OK-module=3, OK-repo=12

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| Asymptotics | NS | Asymptotics |  |  |
| Erdos142 | NS | Erdos142 |  |  |
| Topology | NS | Topology |  |  |
| r_mono | MISSING |  |  | or_mono, rel_mono, ord_mono, ker_mono, inr_mono |
| r_mul_le | MISSING |  |  | mul_le, rank_mul_le, norm_mul_le, card_mul_le, mk_mul_le |
| r_mono | MISSING |  |  | or_mono, rel_mono, ord_mono, ker_mono, inr_mono |
| r_mul_le | MISSING |  |  | mul_le, rank_mul_le, norm_mul_le, card_mul_le, mk_mul_le |

## 修订代码

```lean
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R1_H2_R3_H1_R1_H1_R2_H2_R1_H2_R3
-- lts_deep4 candidate
-- OPEN on h1 HEAD: re-export of prove_H1 that already sits in the reduction file (type = H1 verbatim)

theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R1_H2_R3_H1_R1_H1_R2_H2_R1_H2_R3.H1 :=
  OMA.R_Erdos142_erdos_142_variants_lower_R1_H2_R3_H1_R1_H1_R2_H2_R1_H2_R3.prove_H1
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
