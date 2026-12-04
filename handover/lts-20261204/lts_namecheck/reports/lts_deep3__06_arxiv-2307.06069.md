# lts_deep3/06_arxiv-2307.06069.md

- 状态：open; compilable after fix
- 首次编译通过概率（推荐版本）：0.65
- 修订版：revised/lts_deep3__06_arxiv-2307.06069.lean
- 问题数：C(确定错误)=0  M(大概率错误)=1  L(风险/需编译确认)=0

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| M | `simp [mul_apply]` 会留下 Fin 2 上的 ∑（缺 Fin.sum_univ_two），而且 zero 分支用 simp 证 `1 = !![…]` 不一定成功 | 改用 Matrix.mul_fin_two (LinearAlgebra/Matrix/Notation.lean:479) + ext/fin_cases + `<;> ring` |

## 自动名字检查（check.py）

共解析标识符 8 个：OK=4, OK-generated=2, OK-module=1, OK-repo=1

## 修订代码

```lean
import OMAStatements.S_arxiv_2307_06069
-- source: lts_deep3/06_arxiv-2307.06069.md block @59
-- fix: simp [mul_apply] leaves Finset sums over Fin 2 -> use Matrix.mul_fin_two (LinearAlgebra/Matrix/Notation.lean:479); zero case via ext/fin_cases;
--      trailing <;> ring for the cast/linear entries

open Matrix

theorem OMA.solution : type_of% @OMA.S_arxiv_2307_06069.main := by
  intro m
  have aux : (!![1, 2; 0, 1] : Matrix (Fin 2) (Fin 2) ℂ) ^ m = !![1, 2 * (m : ℂ); 0, 1] := by
    induction m with
    | zero => ext i j; fin_cases i <;> fin_cases j <;> simp
    | succ m ih =>
      rw [pow_succ, ih, mul_fin_two]
      ext i j; fin_cases i <;> fin_cases j <;> simp <;> ring
  rw [aux, mul_fin_two]
  ext i j; fin_cases i <;> fin_cases j <;> simp <;> ring
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
