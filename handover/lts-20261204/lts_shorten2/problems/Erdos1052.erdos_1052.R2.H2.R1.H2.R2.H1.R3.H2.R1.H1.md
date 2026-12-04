# Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1（B 类，PR #157547）

main 1464，门槛 ≤1390。旧候选 1376（余量只有 14）。> 全部静态分析，**没有编译**，没有改任何仓库。长度用 `/opt/lefttosolve/open-math-agents/tools/prooflen.py` 实测（只读）。
> 成功率是我读源码后的主观估计，不是测量值。


## 改动
- `generalize hu : (∏ ...) = u at hbal ⊢`，用 `hu` 得到 `u ≠ 0`：`by subst hu; positivity`。这样大乘积只写一次（原来写两次）。
- `hodd` 里 `have e : 2 = p := ...; subst e` 改成 `obtain rfl := ...`。
- `hc0`/`hcodd` 保持 `rcases ⟨k, rfl⟩; omega`（A）；B 用 `hc.pos.ne'`（`Odd.pos`，Algebra/Order/Ring/Canonical.lean:33）和 `hc.not_two_dvd_nat`（Algebra/Ring/Parity.lean:271）。
- `fun x => x.factorization 2` 换成 `(·.factorization 2)`。
- `hP1`、`hu0` 用 `positivity`（Tactic/Positivity/Finset.lean 有 `Finset.prod` 扩展）。
- B 去掉 `hb0`、`hP1`，把四个 `factorization_mul` 的非零证明改成 `(by positivity)`。我核对过：每个 `factorization_mul` 都有一个参数用显式证明固定了一个因子（`hu0`、`hP`、`two_ne_zero`、`hc0`），所以 rw 的模式没有歧义；`by` 块在 rw 里是延迟到统一之后才跑。

| 版本 | 文件 | 长度 | 门槛 | 缩短 | 说明 |
|---|---|---|---|---|---|
| A | `lean/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.A.lean` | 1319 | ≤1390 | −145（9.9%） | ~0.8 |
| B | `lean/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.B.lean` | 1178 | ≤1390 | −286（19.5%） | ~0.5 |

## 风险
- `positivity` 对 `∏ ... ≠ 0` 的支持：旧候选也用了，但没编译过。失败时退回 `Finset.prod_ne_zero_iff.mpr fun q _ => by positivity`（原写法）。
- `subst hu` 的方向（变量在右边）没问题。

## 给 Codex 的验证步骤（只建议，未执行）
1. 把候选放到某 worker 的 `proofs/<id>.lean`（基于最新 upstream/main）。
2. `python3 tools/prooflen.py <main 上的文件> proofs/<id>.lean`，应输出 `shorter`。
3. `oma-check`（要拿锁，约 7.6GiB 内存）。只有 ACCEPTED 且公理只含 propext、Classical.choice、Quot.sound 才继续。
4. 提交要先过 Gatekeeper 并取得用户批准；不在已批准的 8+6 题名单里。
