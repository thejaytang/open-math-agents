# lts_deep6/06_erdos1052_UP_prod_R3chain.md

- 状态：in progress (snapshot) – auto-check only
- 首次编译通过概率（推荐版本）：—
- 修订版：无
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=0

**备注**：lts_deep6 在本轮运行期间仍在写入（18:50–19:10 Europe/Oslo 期间文件数从 3 增加到 13）。只做了自动检查；报 MISSING 的都是跨块引用的局部或 KIT 引理（误报）。作者完成后重跑：cd _tools && python3 check.py && python3 pitfalls.py

## 自动名字检查（check.py）

共解析标识符 9 个：LOCAL-DOT?=1, MISSING=2, OK=1, OK-module=2, OK-repo=3

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| sum_udiv_eq_prod | MISSING |  |  | OMA.R_Erdos1052_erdos_1052_R1_H2_R1_H1_R1.sum_udiv_eq_prod, OMA.R_Erdos1052_erdo |
| sum_udiv_eq_sum_proper_add | MISSING |  |  | OMA.R_Erdos1052_erdos_1052_R1_H2_R1_H1_R1.sum_udiv_eq_sum_proper_add, OMA.R_Erdo |
| T3.iup_iff | LOCAL-DOT? | iup_iff |  |  |

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
