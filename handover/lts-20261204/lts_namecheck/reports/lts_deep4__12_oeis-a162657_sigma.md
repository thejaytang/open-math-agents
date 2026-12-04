# lts_deep4/12_oeis-a162657_sigma.md

- 状态：2 OPEN
- 首次编译通过概率（推荐版本）：0.9
- 修订版：revised/lts_deep4__oeis-a162657.R1.H1.R1.H2.lean
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=0

**备注**：两个 H2 都是 ∀ m, ∑ d ∈ divisors, d = σ 1 m；直接 re-export OMA.R_oeis_a162657_R1.sigma_eq（非 private，在 import 链上）。见 revised/lts_deep4__oeis-*.lean。

## 自动名字检查（check.py）

共解析标识符 7 个：OK=2, OK-module=2, OK-repo=3

## 修订代码

```lean
import OMAReductions.R_oeis_a162657_R1_H1_R1
-- OPEN on h1 HEAD. H2 := ∀ m, ∑ d ∈ m.divisors, d = σ 1 m (reductions/oeis-a162657.R1.H1.R1.lean:28)
-- re-export of OMA.R_oeis_a162657_R1.sigma_eq (reductions/oeis-a162657.R1.lean:184, non-private, in import chain)
-- alternative: fun m => (ArithmeticFunction.sigma_one_apply m).symm

theorem OMA.solution : OMA.R_oeis_a162657_R1_H1_R1.H2 := OMA.R_oeis_a162657_R1.sigma_eq
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
