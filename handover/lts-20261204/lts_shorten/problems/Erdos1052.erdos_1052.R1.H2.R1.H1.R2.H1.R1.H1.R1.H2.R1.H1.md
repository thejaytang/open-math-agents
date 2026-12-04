# Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1

- 类别：B 结构性缩短候选（待 Codex 编译验证）
- 我方 PR：#157570（open，check success）
- main 上的证明作者：brandgoett2001 #104633
- main 长度（prooflen 口径）：**2557**；替换门槛：新长度 ≤ **2429**
- 我方 ACCEPTED 文件：`/opt/lefttosolve/runs/w11/20261130T151957-Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1/proof-after-codex.lean`，长度 2585
- 缩短候选：`/workspace/handover/lts_shorten/cand/Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.lean`，长度 **2311**（**未编译，待 Codex 编译验证**）
- 结论：满足 5%/20 字符规则，比 main 短 246 字符（9.6%）

## 依据与删减说明

- main 上的文件自己重写了 `prod_eq_two_mul`，而它与 reduction R1 里已合并的 `OMA.R_Erdos1052_erdos_1052_R1.prod_eq_two_mul` 逐字相同（reductions/Erdos1052.erdos_1052.R1.lean:266）。候选删掉这份重复定理，并 `open OMA.R_Erdos1052_erdos_1052_R1`，省去三处长前缀。
- 没有改 lemma 名，长 2311，门槛是 ≤2429。若再把 namespace 和 lemma 名缩短，可到 2195。

## 风险

- `open` 了 R1 的命名空间，里面有 H1、H2、main 等名字，与我们的 padic_pos 等不冲突。

## 给 Codex 的验证步骤（只建议，未执行）

1. 把 `/workspace/handover/lts_shorten/cand/Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.lean` 放到某个 worker 的 `proofs/Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.lean`（基于最新的 upstream/main）。
2. 运行 `python3 tools/prooflen.py <main 上的文件> proofs/Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1.lean`，应输出 `shorter`。
3. 用 `oma-check` 做官方检查（要拿锁，约 7.6GiB 内存）。只有 ACCEPTED 且公理只含 propext、Classical.choice、Quot.sound 才继续。
4. 过 Gatekeeper 清关并取得用户批准后，用当前客户端运行 `tools/oma.sh submit Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1`；已有 PR 的会更新原 PR。

## 候选全文

```lean
import OMAReductions.R_Erdos1052_erdos_1052_R1_H2_R1_H1_R2_H1_R1_H1_R1_H2_R1
import Mathlib
-- Step Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1.H1: hypothesis H1 of reduction Erdos1052.erdos_1052.R1.H2.R1.H1.R2.H1.R1.H1.R1.H2.R1
-- Credit: @brandgoett2001
-- The two lemmas below are the proof of Erdos1052.erdos_1052.R2.H1.R1.H1.R1.H2.R1.H1.R2.H1 by @weed1231,
-- reused verbatim (namespace renamed), on the merged unitary divisor-sum lemmas of reduction Erdos1052.erdos_1052.R1 (credit: adammcarter).

open OMA.R_Erdos1052_erdos_1052_R1
namespace OMA.KrabSeed23807

-- A unitary perfect number is even.
theorem padic_pos {n : ℕ} (hn : Erdos1052.IsUnitaryPerfect n) : 0 < padicValNat 2 n := by
  have hprod := prod_eq_two_mul hn
  have hn0 : n ≠ 0 := hn.2.ne'
  have hself := prod_primeFactors_pow_self hn0
  by_contra ha
  have hodd : ¬ 2 ∣ n := by
    intro h
    have := one_le_padicValNat_of_dvd hn0 h
    omega
  have hev : ∀ p ∈ n.primeFactors, 2 ∣ 1 + p ^ n.factorization p := by
    intro p hp
    have hp2 : ¬ 2 ∣ p := fun h => hodd (h.trans (Nat.dvd_of_mem_primeFactors hp))
    have hpo : Odd p := Nat.odd_iff.mpr (by omega)
    obtain ⟨k, hk⟩ := hpo.pow (n := n.factorization p)
    exact ⟨k + 1, by omega⟩
  have hconst : ∏ _p ∈ n.primeFactors, (2 : ℕ) = 2 ^ n.primeFactors.card := Finset.prod_const 2
  have hdvd : 2 ^ n.primeFactors.card ∣ 2 * n := by
    rw [← hconst, ← hprod]
    exact Finset.prod_dvd_prod_of_dvd _ _ hev
  rcases Nat.lt_or_ge n.primeFactors.card 2 with hc | hc
  · rcases (show n.primeFactors.card = 0 ∨ n.primeFactors.card = 1 by omega) with hc0 | hc1
    · rw [Finset.card_eq_zero.mp hc0, Finset.prod_empty] at hprod
      omega
    · obtain ⟨p, hp⟩ := Finset.card_eq_one.mp hc1
      rw [hp, Finset.prod_singleton] at hprod hself
      rw [hself] at hprod
      have h1 : n = 1 := by omega
      rw [h1, Nat.primeFactors_one] at hp
      exact (Finset.singleton_ne_empty p) hp.symm
  · have h4 : 2 ^ 2 ∣ 2 * n := (pow_dvd_pow 2 hc).trans hdvd
    norm_num at h4
    omega

-- The factor 1 + 2^a of the prime 2 is odd and divides 2^(a+1) * (odd part), so it divides
-- the odd part.
theorem two_pow_add_one_dvd {n : ℕ} (hn : Erdos1052.IsUnitaryPerfect n)
    (ha : 0 < padicValNat 2 n) :
    2 ^ padicValNat 2 n + 1 ∣ n / 2 ^ padicValNat 2 n := by
  have hprod := prod_eq_two_mul hn
  have hn0 : n ≠ 0 := hn.2.ne'
  have h2mem : 2 ∈ n.primeFactors :=
    Nat.mem_primeFactors.mpr ⟨Nat.prime_two, dvd_of_one_le_padicValNat ha, hn0⟩
  have hf : n.factorization 2 = padicValNat 2 n := Nat.factorization_def n Nat.prime_two
  rw [← Finset.mul_prod_erase _ _ h2mem, hf] at hprod
  have hsplit : n = 2 ^ padicValNat 2 n * (n / 2 ^ padicValNat 2 n) :=
    (Nat.mul_div_cancel' pow_padicValNat_dvd).symm
  have hdvd : 2 ^ padicValNat 2 n + 1 ∣ 2 ^ (padicValNat 2 n + 1) * (n / 2 ^ padicValNat 2 n) := by
    refine ⟨∏ x ∈ n.primeFactors.erase 2, (1 + x ^ n.factorization x), ?_⟩
    rw [pow_succ, mul_comm (2 ^ padicValNat 2 n) 2, mul_assoc, ← hsplit, ← hprod, add_comm]
  have hodd : Odd (2 ^ padicValNat 2 n + 1) :=
    (Nat.even_pow.mpr ⟨even_two, ha.ne'⟩).add_one
  have hcop : Nat.Coprime (2 ^ padicValNat 2 n + 1) (2 ^ (padicValNat 2 n + 1)) :=
    Nat.Coprime.pow_right _ (Nat.coprime_two_right.mpr hodd)
  exact hcop.dvd_of_dvd_mul_left hdvd

end OMA.KrabSeed23807
theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R1_H2_R1_H1_R2_H1_R1_H1_R1_H2_R1.H1 := by
  intro n hn
  have ha := OMA.KrabSeed23807.padic_pos hn
  exact ⟨ha, OMA.KrabSeed23807.two_pow_add_one_dvd hn ha⟩
```
