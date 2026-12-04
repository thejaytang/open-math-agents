# Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1（B 类，PR #157570）

main 2557，门槛 ≤2429。旧候选 2311（只删了重复的 `prod_eq_two_mul`）。> 全部静态分析，**没有编译**，没有改任何仓库。长度用 `/opt/lefttosolve/open-math-agents/tools/prooflen.py` 实测（只读）。
> 成功率是我读源码后的主观估计，不是测量值。


## 改动：把两个辅助定理并进 `OMA.solution`，共用 `hprod`/`hn0`
- 去掉 `namespace OMA.KrabSeed23807` 和两个定理头（`padic_pos`、`two_pow_add_one_dvd` 各只用一次）。
- `open OMA.R_Erdos1052_erdos_1052_R1`（里面的 `prod_eq_two_mul`、`prod_primeFactors_pow_self` 在 `reductions/Erdos1052.erdos_1052.R1.lean` 第 266、161 行，都是公开 theorem）。
- `hodd := fun h => ha (one_le_padicValNat_of_dvd hn0 h)`：`ha : ¬ 0 < padicValNat 2 n`，`1 ≤ x` 与 `0 < x` 在 ℕ 上是定义相等。
- `hev` 用 `even_iff_two_dvd.1 (odd_one.add_odd hpo.pow)` 替换 `obtain ⟨k, hk⟩ := hpo.pow; exact ⟨k+1, by omega⟩`。
- 去掉 `rw [hself] at hprod`：`omega` 把 `p ^ n.factorization p` 当原子，`hself` 和 `hprod` 里都是同一项。
- B 版：`set a := padicValNat 2 n`（省去 13 处 `padicValNat 2 n`）；去掉 `hconst`，改用 `rw [← hprod, ← Finset.prod_const]`；把 `hdvd/hodd/hcop` 合成一个 `refine ... ⟨∏ ..., ?_⟩`；`Nat.Coprime.pow_right (a + 1) ...` 显式给出指数（用 `_` 的话 `?_` 目标里的指数是元变量）。

| 版本 | 文件 | 长度 | 门槛 | 缩短 | 说明 |
|---|---|---|---|---|---|
| A | `lean/Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.A.lean` | 1869 | ≤2429 | −688（26.9%） | ~0.65 |
| B | `lean/Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.B.lean` | 1659 | ≤2429 | −898（35.1%） | ~0.4 |

## 风险
- 单个 `OMA.solution` 里 `rw ... at hprod hself` 只改块内副本，不影响外层 `hprod`。
- `set` 引入的 let 变量要被 defeq 展开（`pow_padicValNat_dvd`、`Nat.factorization_def`）。
- `obtain`/`omega` 在 `n.primeFactors = {p}` 分支的原子化（A、B 都有）：失败时把 `rw [hself] at hprod` 加回（+20）。
- 已经有 open PR #157570，成功后是刷新该 PR。

## 给 Codex 的验证步骤（只建议，未执行）
1. 把候选放到某 worker 的 `proofs/<id>.lean`（基于最新 upstream/main）。
2. `python3 tools/prooflen.py <main 上的文件> proofs/<id>.lean`，应输出 `shorter`。
3. `oma-check`（要拿锁，约 7.6GiB 内存）。只有 ACCEPTED 且公理只含 propext、Classical.choice、Quot.sound 才继续。
4. 提交要先过 Gatekeeper 并取得用户批准；不在已批准的 8+6 题名单里。
