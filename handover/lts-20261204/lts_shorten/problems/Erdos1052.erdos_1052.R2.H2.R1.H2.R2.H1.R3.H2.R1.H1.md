# Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1

- 类别：B 结构性缩短候选（待 Codex 编译验证）
- 我方 PR：#157547（open，check success）
- main 上的证明作者：weed1231 #83828
- main 长度（prooflen 口径）：**1464**；替换门槛：新长度 ≤ **1390**
- 我方 ACCEPTED 文件：`/opt/lefttosolve/runs/w1/20261130T151931-Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1/proof-after-codex.lean`，长度 1464
- 缩短候选：`/workspace/handover/lts_shorten/cand/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.lean`，长度 **1376**（**未编译，待 Codex 编译验证**）
- 结论：满足 5%/20 字符规则，比 main 短 88 字符（6.0%）

## 依据与删减说明

- 我方 PR 的文件与 main 等长（1464），来自 port，所以现在的 PR 必然判 Not merged。
- 两处 `Finset.prod_ne_zero_iff.mpr fun q _ => by positivity` 换成 `by positivity`（Mathlib 有 Finset.prod 的 positivity 扩展，见 Algebra/Order/BigOperators/Ring/Finset.lean:227）。
- `simp only [Finsupp.add_apply] at hv; rw [hS1] at hv` 并进后面的 simp only。这个版本没改名，长 1376，满足门槛 ≤1390。如果再把 hu0、hc0 等假设名缩短，可到 1347。

## 风险

- 余量只有 14 字符。若 positivity 对 ∏ 的 `≠ 0` 失败，就不达标。

## 给 Codex 的验证步骤（只建议，未执行）

1. 把 `/workspace/handover/lts_shorten/cand/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.lean` 放到某个 worker 的 `proofs/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.lean`（基于最新的 upstream/main）。
2. 运行 `python3 tools/prooflen.py <main 上的文件> proofs/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1.lean`，应输出 `shorter`。
3. 用 `oma-check` 做官方检查（要拿锁，约 7.6GiB 内存）。只有 ACCEPTED 且公理只含 propext、Classical.choice、Quot.sound 才继续。
4. 过 Gatekeeper 清关并取得用户批准后，用当前客户端运行 `tools/oma.sh submit Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1`；已有 PR 的会更新原 PR。

## 候选全文

```lean
import OMAReductions.R_Erdos1052_erdos_1052_R2_H2_R1_H2_R2_H1_R3_H2_R1
import Mathlib
-- Step Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1.H1: hypothesis H1 of reduction Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R3.H2.R1
-- Credit: @weed1231

theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R2_H2_R1_H2_R2_H1_R3_H2_R1.H1 := by
  intro c a S hc ha hS hbal
  have hu0 : (∏ q ∈ (2 ^ a * c).primeFactors, (1 + q ^ (2 ^ a * c).factorization q)) ≠ 0 := by
    positivity
  generalize (∏ q ∈ (2 ^ a * c).primeFactors, (1 + q ^ (2 ^ a * c).factorization q)) = u at hbal hu0 ⊢
  have hc0 : c ≠ 0 := by rcases hc with ⟨k, rfl⟩; omega
  have hcodd : ¬ 2 ∣ c := by rcases hc with ⟨k, rfl⟩; omega
  have hb0 : 2 ^ a * c ≠ 0 := mul_ne_zero (pow_ne_zero _ two_ne_zero) hc0
  have hP1 : (∏ p ∈ S, (1 + p)) ≠ 0 := by positivity
  have hP : (∏ p ∈ S, p) ≠ 0 := Finset.prod_ne_zero_iff.mpr fun p hp => (hS p hp).1.ne_zero
  have hodd : ¬ 2 ∣ ∏ p ∈ S, p := by
    intro h
    obtain ⟨p, hp, h2p⟩ := (Prime.dvd_finsetProd_iff Nat.prime_two.prime _).1 h
    have e : 2 = p := (Nat.prime_dvd_prime_iff_eq Nat.prime_two (hS p hp).1).1 h2p
    subst e
    exact (hS 2 hp).2 (dvd_mul_of_dvd_left (dvd_pow_self 2 (by omega)) c)
  have hS1 : (∏ p ∈ S, (1 + p)).factorization 2 = ∑ p ∈ S, (1 + p).factorization 2 := by
    rw [Nat.factorization_prod (fun p _ => by positivity), Finsupp.finsetSum_apply]
  have hv := congrArg (fun x => x.factorization 2) hbal
  rw [Nat.factorization_mul hu0 hP1, Nat.factorization_mul (mul_ne_zero two_ne_zero hb0) hP,
    Nat.factorization_mul two_ne_zero hb0, Nat.factorization_mul (pow_ne_zero _ two_ne_zero) hc0] at hv
  simp only [Finsupp.add_apply, hS1, Nat.factorization_pow, Finsupp.smul_apply, Nat.prime_two.factorization_self,
    smul_eq_mul, mul_one, Nat.factorization_eq_zero_of_not_dvd hcodd,
    Nat.factorization_eq_zero_of_not_dvd hodd] at hv
  omega
```
