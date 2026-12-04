# lts_deep/05_mo-285531.md

- 状态：open; compilable after fix
- 首次编译通过概率（推荐版本）：0.75
- 修订版：revised/lts_deep__05_mo-285531.lean
- 问题数：C(确定错误)=1  M(大概率错误)=0  L(风险/需编译确认)=0

**备注**：deriv_const_mul_field (Analysis/Calculus/Deriv/Mul.lean:384) 和 deriv_pow_field (Deriv/Pow.lean:145) 的显式参数与调用一致。

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | h2 中 `convert this using 2` 两边完全相同（`2 * s * x` 本来就是 `(2*s)*x`），convert 直接关掉目标，后面的 `funext x; ring` 报 no goals | 改成 `exact this` |

## 自动名字检查（check.py）

共解析标识符 34 个：OK=30, OK-module=2, OK-repo=2

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| CONVERT_USING | 41 | `convert this using 2` |
| CONVERT_USING | 92 | `convert (hasDerivAt_pow 2 x).const_mul s using 1` |
| CONVERT_USING | 97 | `convert (hasDerivAt_id (0:ℝ)).const_mul (2*s) using 1` |
| SIMPRW_COND | 47 | `simp_rw [h2]` |
| SIMPRW_COND | 85 | `simp_rw [h2]` |

## 修订代码

```lean
import OMAStatements.S_mo_285531
-- source: lts_deep/05_mo-285531.md block @32
-- fix: convert this using 2 closes the goal (terms syntactically identical) so funext x; ring would hit no goals -> exact this

open Real intervalIntegral

theorem OMA.solution : type_of% @OMA.S_mo_285531.main := by

  dsimp only

  have h1 : ∀ (s : ℝ),
      (deriv fun x : ℝ => s * x ^ 2) = fun x => 2 * s * x := by
    intro s
    funext x

    rw [deriv_const_mul_field]

    have hp : deriv (fun y : ℝ => y ^ 2) x = 2 * x := by
      simpa [pow_two, Nat.cast_ofNat, pow_one] using
        (deriv_pow_field (𝕜 := ℝ) (n := 2) (x := x))

    rw [hp]
    ring

  have h2 : ∀ (s : ℝ),
      deriv (deriv fun x : ℝ => s * x ^ 2) 0 = 2 * s := by
    intro s
    rw [h1 s]

    have : (deriv fun x : ℝ => (2 * s) * x) 0 = 2 * s := by
      rw [deriv_const_mul_field]
      simp [deriv_id'']
    exact this

  have hL :
      (∫ s in (0 : ℝ)..1, deriv (deriv fun x : ℝ => s * x ^ 2) 0) = 1 := by
    simp_rw [h2]
    calc
      (∫ s in (0 : ℝ)..1, 2 * s)
          = 2 * ∫ s in (0 : ℝ)..1, s := intervalIntegral.integral_const_mul _ _
      _ = 2 * (((1 : ℝ) ^ 2 - (0 : ℝ) ^ 2) / 2) := by rw [integral_id]
      _ = 1 := by norm_num

  have hI1 : (∫ _s in (0 : ℝ)..1, (1 : ℝ)) = 1 := by

    simpa using (integral_one (a := (0:ℝ)) (b := (1:ℝ)))
  have hR2 : deriv (deriv fun x : ℝ => (1 : ℝ) * x ^ 2) 0 = 2 := by
    simpa using h2 1
  have hR :
      (∫ _s in (0 : ℝ)..1, (1 : ℝ)) *
        deriv (deriv fun x : ℝ => (1 : ℝ) * x ^ 2) 0 = 2 := by
    rw [hI1, hR2]; norm_num

  change
    (∫ s in (0:ℝ)..1, deriv (deriv fun x : ℝ => s * x ^ 2) 0) ≠
      (∫ _s in (0:ℝ)..1, (1:ℝ)) *
        deriv (deriv fun x : ℝ => (1:ℝ) * x ^ 2) 0
  rw [hL, hR]
  norm_num
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
