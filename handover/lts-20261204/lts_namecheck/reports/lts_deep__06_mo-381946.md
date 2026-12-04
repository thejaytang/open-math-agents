# lts_deep/06_mo-381946.md

- 状态：open; compilable
- 首次编译通过概率（推荐版本）：0.9
- 修订版：revised/lts_deep__06_mo-381946.lean
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=0

## 自动名字检查（check.py）

共解析标识符 14 个：LOCAL-DOT=1, OK=9, OK-alias=1, OK-generated=1, OK-module=1, OK-repo=1

## 修订代码

```lean
import OMAStatements.S_mo_381946
-- source: lts_deep/06_mo-381946.md block @23
-- unchanged (name check clean)

theorem OMA.solution : type_of% @OMA.S_mo_381946.main :=
  fun _ I => IsNoetherian.noetherian I
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
