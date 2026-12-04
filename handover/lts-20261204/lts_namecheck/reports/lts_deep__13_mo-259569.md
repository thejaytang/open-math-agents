# lts_deep/13_mo-259569.md

- 状态：open; compilable after fixes
- 首次编译通过概率（推荐版本）：0.55
- 修订版：revised/lts_deep__13_mo-259569.lean
- 问题数：C(确定错误)=3  M(大概率错误)=0  L(风险/需编译确认)=2

**备注**：hasSum_iff_tendsto_nat_of_nonneg (hf) (r) 见 Topology/Algebra/InfiniteSum/ENNReal.lean:556；Finset.sum_range_sub 是 prod_range_div 的 to_additive 版本（显式 f n）。

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | `pow_inv_of_ne_zero` 不存在（refs/alias 索引里都没有） | hπ2 改成 `tendsto_const_nhds.div_atTop (tendsto_pow_atTop_atTop_of_one_lt _)`（Topology/Algebra/Order/Field.lean:212; Analysis/SpecificLimits/Basic.lean:181） |
| C | 结尾 `convert hsinc.const_mul π using 1` 后跟两个 bullet：函数部分会被自动关掉，只剩一个目标，第二个 `· simp` 报 no goals | `simpa using hsinc.const_mul π` |
| C | gN 的 N=0 分支：`simp [g, sinc_zero, sin_pi]` 算不出 `sinc π`（sinc_zero 只管 sinc 0） | 去掉分情况：对所有 N 都有 π/2^N ≠ 0（positivity），然后 sinc_of_ne_zero (Sinc.lean:45) |
| L | hx 用 `rw [pow_succ]; field_simp; ring`，有 no goals 风险 | 改成 `ring` |
| L | hnn 用 positivity 处理 `1 - cos …`（只能靠 compareHyp） | 改用显式 mul_nonneg |

## 自动名字检查（check.py）

共解析标识符 31 个：MISSING=3, NS=1, OK=20, OK-generated=3, OK-module=1, OK-proj=2, OK-repo=1

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| sin | MISSING |  |  | Float.sin, Float32.sin, AEMeasurable.sin, Measurable.sin, PowerSeries.sin, Compl |
| cos | MISSING |  |  | Float.cos, Float32.cos, AEMeasurable.cos, Measurable.cos, PowerSeries.cos, Compl |
| Topology | NS | Topology |  |  |
| pow_inv_of_ne_zero | MISSING |  |  | coe_inv_of_ne_zero, pow_of_ne_zero, inv_of_ne_zero, opow_of_ne_zero, num_inv_of_ |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| CONVERT_USING | 58 | `convert h2.const_mul π using 1` |
| CONVERT_USING | 67 | `convert hsinc.const_mul π using 1` |
| RW_BY_ARG | 59 | `rw [div_eq_mul_inv, pow_inv_of_ne_zero (by norm_num)]` |
| SIMPRW_COND | 38 | `simp_rw [hterm]` |
| SIMPRW_COND | 40 | `simp_rw [hsum]` |

## 修订代码

```lean
import OMAStatements.S_mo_259569
-- source: lts_deep/13_mo-259569.md block @38
-- fix: pow_inv_of_ne_zero does not exist -> hπ2 via Filter.Tendsto.div_atTop + tendsto_pow_atTop_atTop_of_one_lt;
--      gN: no case split (π/2^N ≠ 0 for all N; sinc π is not simp-evaluable); final convert-with-two-bullets (second bullet has no goal) -> simpa;
--      hx proved by ring; hnn by explicit mul_nonneg; field_simp <;> ring

open Real Filter Topology

theorem OMA.solution : type_of% @OMA.S_mo_259569.main := by
  set g : ℕ → ℝ := fun n => (2 : ℝ) ^ n * sin (π / 2 ^ n)
  have hterm : ∀ n : ℕ,
      (2 : ℝ) ^ (n + 1) * sin (π / 2 ^ (n + 1)) * (1 - cos (π / 2 ^ (n + 1)))
        = g (n + 1) - g n := by
    intro n
    simp only [g]
    have hx : π / (2 : ℝ) ^ n = 2 * (π / 2 ^ (n + 1)) := by ring
    have h2 : sin (π / (2 : ℝ) ^ n) = 2 * sin (π / 2 ^ (n + 1)) * cos (π / 2 ^ (n + 1)) := by
      rw [hx, sin_two_mul]
    rw [h2]
    ring
  have hnn : ∀ n, 0 ≤ (2 : ℝ) ^ (n + 1) * sin (π / 2 ^ (n + 1)) * (1 - cos (π / 2 ^ (n + 1))) := by
    intro n
    have hx0 : 0 ≤ π / (2 : ℝ) ^ (n + 1) := by positivity
    have hxπ : π / (2 : ℝ) ^ (n + 1) ≤ π := by
      have : (1 : ℝ) ≤ 2 ^ (n + 1) := by exact_mod_cast Nat.one_le_pow _ _ (by norm_num)
      exact div_le_self Real.pi_pos.le this
    have hs := sin_nonneg_of_nonneg_of_le_pi hx0 hxπ
    have hc : 0 ≤ 1 - cos (π / 2 ^ (n + 1)) := by linarith [cos_le_one (π / 2 ^ (n + 1))]
    exact mul_nonneg (mul_nonneg (by positivity) hs) hc
  rw [hasSum_iff_tendsto_nat_of_nonneg hnn]
  have hsum : ∀ N, ∑ n ∈ Finset.range N,
      (2 : ℝ) ^ (n + 1) * sin (π / 2 ^ (n + 1)) * (1 - cos (π / 2 ^ (n + 1))) = g N - g 0 := by
    intro N
    simp_rw [hterm]
    exact Finset.sum_range_sub (g ·) N
  simp_rw [hsum]
  have g0 : g 0 = 0 := by simp [g, sin_pi]
  simp_rw [g0, sub_zero]
  have gN : ∀ N, g N = π * sinc (π / 2 ^ N) := by
    intro N
    have hx : π / (2 : ℝ) ^ N ≠ 0 := by positivity
    rw [sinc_of_ne_zero hx]
    simp only [g]
    field_simp [Real.pi_ne_zero] <;> ring
  simp_rw [gN]
  have hπ2 : Tendsto (fun N : ℕ => π / (2 : ℝ) ^ N) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1 : ℝ) < 2))
  have hsinc : Tendsto (fun N : ℕ => sinc (π / 2 ^ N)) atTop (𝓝 1) := by
    have : Tendsto (fun N : ℕ => sinc (π / 2 ^ N)) atTop (𝓝 (sinc 0)) :=
      (continuous_sinc.continuousAt (x := (0 : ℝ))).tendsto.comp hπ2
    simpa [sinc_zero] using this
  simpa using hsinc.const_mul π
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
