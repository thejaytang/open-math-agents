# lts_deep/03_mo-204275.md

- 状态：open; compilable after fix
- 首次编译通过概率（推荐版本）：0.7
- 修订版：revised/lts_deep__03_mo-204275.lean
- 问题数：C(确定错误)=1  M(大概率错误)=0  L(风险/需编译确认)=1

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| L | `field_simp` 后接 `ring`：如果 field_simp 已经把目标关掉，`ring` 会报 no goals；第 2/3 分支只写 `field_simp`，可能留下需要 ring 的目标 | 改成 `field_simp <;> ring`（revised） |
| C | 备选块 @66 用了 `div_add_div_same`：根命名空间没有这个名字（MISSING） | 改用 `add_div` / `div_add_div_same` → `(a+b)/c`，或直接用主块 |

## 自动名字检查（check.py）

共解析标识符 9 个：MISSING=1, NS=1, OK=4, OK-module=1, OK-repo=2

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| OMA.S_mo_204275 | NS | OMA.S_mo_204275 |  |  |
| div_add_div_same | MISSING |  |  | ENNReal.div_add_div_same |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| FIELDSIMP_THEN_TAC | 18 | `field_simp⏎    ring` |
| FIELDSIMP_THEN_TAC | 23 | `field_simp⏎    ring` |
| FIELDSIMP_THEN_TAC | 46 | `field_simp⏎    ring` |

## 修订代码

```lean
import OMAStatements.S_mo_204275
-- source: lts_deep/03_mo-204275.md block @30
-- fix: field_simp ; ring -> field_simp <;> ring (robust whether or not field_simp closes the goal); bare field_simp on u/(1+w)=s may leave a ring goal

open OMA.S_mo_204275

theorem OMA.solution : type_of% @OMA.S_mo_204275.main := by
  intro s t
  have hD : (0:ℝ) < 1 + s^2 + t^2 := by positivity
  have hD0 : 1 + s^2 + t^2 ≠ 0 := hD.ne'
  have hw : 1 + w s t = 2 / (1 + s^2 + t^2) := by
    unfold w
    field_simp <;> ring
  refine ⟨?_, ?_, ?_⟩
  · unfold u v w
    field_simp <;> ring
  · rw [hw]
    unfold u
    field_simp <;> ring
  · rw [hw]
    unfold v
    field_simp <;> ring
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
