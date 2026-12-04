# lts_deep4/10_erdos1204_log_harmonic.md

- 状态：OPEN
- 首次编译通过概率（推荐版本）：0.75
- 修订版：revised/lts_deep4__Erdos1204.erdos_1204.parts.i.R1.H1.R1.H1.lean
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=1

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| L | `rw [harmonic, Rat.cast_sum] at h` 依赖 harmonic 的展开形状 | 需编译确认；兜底：`simpa [harmonic, one_div] using log_add_one_le_harmonic n` |

## 自动名字检查（check.py）

共解析标识符 15 个：OK=10, OK-generated=1, OK-module=2, OK-repo=2

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| FIELDSIMP_THEN_TAC | 31 | `field_simp⏎        ring` |

## 修订代码

```lean
import OMAReductions.R_Erdos1204_erdos_1204_parts_i_R1_H1_R1
-- OPEN on h1 HEAD. source lts_deep4/10 block @22 (P≈0.75)
-- fallback one-liner if the rw fails: simpa [harmonic, one_div] using log_add_one_le_harmonic n (需编译确认)

open Finset

theorem OMA.solution : OMA.R_Erdos1204_erdos_1204_parts_i_R1_H1_R1.H1 := by
  intro n
  have h := log_add_one_le_harmonic n
  rw [harmonic, Rat.cast_sum] at h
  push_cast at h
  simpa [one_div] using h
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
