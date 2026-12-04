# lts_shorten2/lean/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.A.lean

- 状态：shortening candidate
- 首次编译通过概率（推荐版本）：0.85
- 修订版：无
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=0

**备注**：独立核对与 shorten2 作者一致（namecheck.py + 人工）。B 路线风险来自 set/let 下的 defeq。

## 自动名字检查（check.py）

共解析标识符 24 个：OK=19, OK-module=2, OK-proj=3

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
