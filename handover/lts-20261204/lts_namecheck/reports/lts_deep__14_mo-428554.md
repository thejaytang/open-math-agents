# lts_deep/14_mo-428554.md

- 状态：open; repaired
- 首次编译通过概率（推荐版本）：0.55
- 修订版：revised/lts_deep__14_mo-428554.lean
- 问题数：C(确定错误)=3  M(大概率错误)=2  L(风险/需编译确认)=1

**备注**：geom_sum_eq (h : x ≠ 1) (n) 见 Algebra/Field/GeomSum.lean:43；Finset.sum_bij 参数顺序 (i hi i_inj i_surj h) 见 BigOperators/Group/Finset/Defs.lean:445。

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | `rw [← sum_Ico_add' … (by omega)]`（标了需确认）没有注释掉，形状对不上，会失败 | 删除 |
| C | `simp_rw [hterm]`，但 hterm 带条件 `k ∈ range n`，simp 在 ∑ 绑定变量下解不出这个条件 | `rw [sum_congr rfl hterm]` |
| C | 先 `refine Eq.symm ?_`，后面的 `this` 却是原方向，`exact this` 类型不符 | 删掉 Eq.symm |
| M | bij 的最后一步用 `rfl` 证 `1/(↑k+1) = 1/↑(k+1)`：ℝ 上 Nat.cast 不能靠 rfl 便宜地展开 | 改用 `simp` |
| M | hi 中 omega 看不懂 `k ∈ range n` | `simp only [mem_range, mem_Icc] at hk ⊢; omega` |
| L | 同时 open MeasureTheory 和 intervalIntegral，rw 里的 `integral_congr_ae` 有重载歧义 | 用全限定名（intervalIntegral.integral_congr_ae, Basic.lean:1242；integral_finsetSum, :778） |

## 自动名字检查（check.py）

共解析标识符 26 个：MISSING=4, NS=1, OK=16, OK-generated=2, OK-module=1, OK-proj=1, OK-repo=1

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| MeasureTheory | NS | MeasureTheory |  |  |
| fun_prop | MISSING |  |  | fun_prod, of_prop, fun_pow, funProp, ofFun_prod |
| integral_congr_ae | MISSING |  |  | intervalIntegral.integral_congr_ae, MeasureTheory.integral_congr_ae, MeasureTheo |
| integral_add | MISSING |  |  | circleIntegral.integral_add, intervalIntegral.integral_add, MeasureTheory.L1.Sim |
| sum_Icc_succ_top | MISSING |  |  | prod_Icc_succ_top |

## Tactic pitfall lint（pitfalls.py）

| 规则 | 行(代码块拼接后) | 片段 |
|---|---|---|
| FIELDSIMP_THEN_TAC | 22 | `field_simp [hg, hne, sub_ne_zero.mpr hx1]⏎      ring` |
| RW_BY_ARG | 41 | `rw [← sum_Ico_add' (fun j => (1:ℝ)/j) 1 (n+1) (by omega)]` |
| SIMPRW_COND | 36 | `simp_rw [hterm]` |

## 修订代码

```lean
import OMAStatements.S_mo_428554
-- source: lts_deep/14_mo-428554.md block @27 (repaired)
-- fix: removed dangling rw [← sum_Ico_add ... (by omega)] (需确认 line, would fail); simp_rw [hterm] with conditional hterm -> sum_congr rfl hterm;
--      refine Eq.symm + exact this direction mismatch removed; last bij goal rfl (Nat cast, not defeq-cheap) -> simp;
--      hi/hsurj: simp only [mem_range, mem_Icc] at hk ⊢ before omega; geom_sum_eq used directly; qualified names to avoid
--      MeasureTheory/intervalIntegral overload ambiguity inside rw

open intervalIntegral Finset

theorem OMA.solution : type_of% @OMA.S_mo_428554.main := by
  intro n
  have hae :
      (∫ x in (0 : ℝ)..1, (1 - x ^ n) / (1 - x)) =
      (∫ x in (0 : ℝ)..1, ∑ k ∈ range n, x ^ k) := by
    apply intervalIntegral.integral_congr_ae
    filter_upwards [MeasureTheory.Measure.ae_ne MeasureTheory.volume (1 : ℝ)] with x hx1 _
    rw [← neg_div_neg_eq, neg_sub, neg_sub, geom_sum_eq hx1]
  have hInt : ∀ k ∈ range n, IntervalIntegrable (fun x : ℝ => x ^ k) MeasureTheory.volume 0 1 :=
    fun k _ => (continuous_pow k).intervalIntegrable 0 1
  rw [hae, intervalIntegral.integral_finsetSum hInt]
  have hterm : ∀ k ∈ range n, (∫ x in (0 : ℝ)..1, x ^ k) = 1 / ((k : ℝ) + 1) := by
    intro k _
    rw [integral_pow]
    norm_num
  rw [sum_congr rfl hterm]
  refine sum_bij (fun k _ => k + 1) ?_ ?_ ?_ ?_
  · intro k hk
    simp only [mem_range, mem_Icc] at hk ⊢
    omega
  · intro a _ b _ h
    omega
  · intro b hb
    refine ⟨b - 1, ?_, ?_⟩
    · simp only [mem_range, mem_Icc] at hb ⊢
      omega
    · simp only [mem_Icc] at hb
      omega
  · intro k _
    simp
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
