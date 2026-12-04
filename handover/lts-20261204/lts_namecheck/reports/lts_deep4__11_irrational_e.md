# lts_deep4/11_irrational_e.md

- 状态：solved; shortening low
- 首次编译通过概率（推荐版本）：0.4
- 修订版：无
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=1

**备注**：23/30 个 step ID 在 h1 HEAD（2026-12-04 18:11 Europe/Oslo）上已有 proof；只剩缩短或仍 open 的 ID 有价值。

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| L | hint 步骤 `rw [Nat.cast_div …]` 形状未确认 | 需编译确认；1599 vs 1995 |

## 自动名字检查（check.py）

共解析标识符 29 个：OK=21, OK-alias=2, OK-generated=2, OK-module=1, OK-proj=2, OK-repo=1

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| FIELDSIMP_THEN_TAC | 28 | `field_simp⏎      ring` |
| FIELDSIMP_THEN_TAC | 54 | `field_simp⏎          ring` |
| RW_BY_ARG | 32 | `rw [Nat.cast_div (Nat.factorial_dvd_factorial hi') (by positivity)]` |
| RW_BY_ARG | 57 | `rw [div_lt_one (by positivity)]` |

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
