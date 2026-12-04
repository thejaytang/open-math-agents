# lts_deep/08_arxiv-1804.05047.md

- 状态：open; compilable after cleanup
- 首次编译通过概率（推荐版本）：0.85
- 修订版：revised/lts_deep__08_arxiv-1804.05047.lean
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=1

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| L | `hq1 := by exact_mod_cast (Nat.succ_ne_zero q)` 和 hq1' 重复，靠 succ 与 +1 的 defeq 才能过，属于多余的风险行 | 删掉；hq1 改用 `positivity` |

## 自动名字检查（check.py）

共解析标识符 19 个：LOCAL-DOT=1, OK=10, OK-generated=4, OK-module=1, OK-proj=2, OK-repo=1

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| FIELDSIMP_THEN_TAC | 26 | `field_simp [hden]⏎    ring` |

## 修订代码

```lean
import OMAStatements.S_arxiv_1804_05047
-- source: lts_deep/08_arxiv-1804.05047.md block @31
-- fix: dropped the risky duplicate hq1 (exact_mod_cast Nat.succ_ne_zero); hq1 by positivity; field_simp <;> ring

theorem OMA.solution : type_of% @OMA.S_arxiv_1804_05047.main := by
  intro q a hq
  have hq0 : (q : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_zero_of_lt hq)
  have hq1 : (q : ℚ) + 1 ≠ 0 := by positivity
  refine ⟨?_, ?_⟩
  · congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    have hden : ((q : ℚ) + 1) * ((q : ℚ) ^ i) ≠ 0 := mul_ne_zero hq1 (pow_ne_zero i hq0)
    field_simp [hden] <;> ring
  · induction a with
    | zero => simp
    | succ n ih =>
      rw [Finset.sum_range_succ, ← add_assoc, ih]
      ring
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
