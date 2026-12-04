# lts_deep/04_mo-396068.md

- 状态：open; compilable after fix
- 首次编译通过概率（推荐版本）：0.8
- 修订版：revised/lts_deep__04_mo-396068.lean
- 问题数：C(确定错误)=1  M(大概率错误)=1  L(风险/需编译确认)=0

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| M | `norm_tsum_le_tsum_norm (by simpa … using hsum)`：内层 `by simpa` 面对的是含元变量 `?f` 的 Summable 目标 | 直接写 `hsum : Summable fun i => ‖a i j * X i‖`（Real 范数与 abs 定义相等），再用 `norm_tsum_le_tsum_norm hsum`（Analysis/Normed/Group/InfiniteSum.lean:147） |
| C | 备选块 @76 的 `tsum_le_tsum`：根名字 MISSING | 用 `Summable.tsum_le_tsum` 或 `Summable.tsum_mono`（to_additive 生成，Topology/Algebra/InfiniteSum/Order） |

## 自动名字检查（check.py）

共解析标识符 18 个：MISSING=2, OK=9, OK-generated=5, OK-module=1, OK-repo=1

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| tsum_le_tsum | MISSING |  |  | ENNReal.tsum_le_tsum |
| hsum | MISSING |  |  | HahnSeries.SummableFamily.hsum |

## 修订代码

```lean
import OMAStatements.S_mo_396068
-- source: lts_deep/04_mo-396068.md block @27 (+@56 idea)
-- fix: nested simpa on a metavariable Summable goal removed; norm-summability stated directly (Real norm is defeq to abs);
--      tsum_le_tsum (root, MISSING) not used; Summable.tsum_mono (to_additive-generated, Topology/Algebra/InfiniteSum/Order) used

theorem OMA.solution : type_of% @OMA.S_mo_396068.main := by
  intro a X C hX hs hC j
  have hle : ∀ i, |a i j * X i| ≤ |a i j| := fun i => by
    rw [abs_mul]
    exact mul_le_of_le_one_right (abs_nonneg _) (hX i)
  have hsum : Summable fun i => ‖a i j * X i‖ :=
    Summable.of_nonneg_of_le (fun _ => abs_nonneg _) hle (hs j)
  calc |∑' i, a i j * X i| ≤ ∑' i, ‖a i j * X i‖ := norm_tsum_le_tsum_norm hsum
    _ ≤ ∑' i, |a i j| := Summable.tsum_mono hsum (hs j) hle
    _ ≤ C := hC j
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
