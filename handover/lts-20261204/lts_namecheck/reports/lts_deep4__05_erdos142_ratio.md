# lts_deep4/05_erdos142_ratio.md

- 状态：IDs solved on main
- 首次编译通过概率（推荐版本）：0.0
- 修订版：无
- 问题数：C(确定错误)=0  M(大概率错误)=0  L(风险/需编译确认)=1

**备注**：23/30 个 step ID 在 h1 HEAD（2026-12-04 18:11 Europe/Oslo）上已有 proof；只剩缩短或仍 open 的 ID 有价值。

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| L | 依赖 KIT 里未编译的 mul_r_le；人工核对未发现错误 | — |

## 自动名字检查（check.py）

共解析标识符 30 个：MISSING=6, NS=3, OK=16, OK-module=1, OK-repo=4

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| Asymptotics | NS | Asymptotics |  |  |
| Erdos142 | NS | Erdos142 |  |  |
| Topology | NS | Topology |  |  |
| mul_r_le | MISSING |  |  | mul_re, mul_le, smul_re, smul_le, nmul_le |
| mul_r_le | MISSING |  |  | mul_re, mul_le, smul_re, smul_le, nmul_le |
| mul_r_le | MISSING |  |  | mul_re, mul_le, smul_re, smul_le, nmul_le |
| mul_r_le | MISSING |  |  | mul_re, mul_le, smul_re, smul_le, nmul_le |
| r_mono | MISSING |  |  | or_mono, rel_mono, ord_mono, ker_mono, inr_mono |
| r_mul_le | MISSING |  |  | mul_le, rank_mul_le, norm_mul_le, card_mul_le, mk_mul_le |

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
