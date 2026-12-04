# lts_deep/01_mo-76136.md

- 状态：open; compilable
- 首次编译通过概率（推荐版本）：0.85
- 修订版：revised/lts_deep__01_mo-76136.lean
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=0

**备注**：fourierIntegral_gaussian 对应 _root_ 版本 (Analysis/SpecialFunctions/Gaussian/FourierTransform.lean:200)，签名与调用一致。

## 自动名字检查（check.py）

共解析标识符 10 个：OK=7, OK-generated=1, OK-module=1, OK-repo=1

## 修订代码

```lean
import OMAStatements.S_mo_76136
-- source: lts_deep/01_mo-76136.md block @34
-- unchanged (name check clean)

theorem OMA.solution : type_of% @OMA.S_mo_76136.main :=
  fun ω => fourierIntegral_gaussian (by simp [Complex.one_re]) (ω : ℂ)
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
