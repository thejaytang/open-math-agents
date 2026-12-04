# 05 · Erdos1052：单位完全数的不同素因子个数 ≤ v₂(n) + 2

**未编译。**

## 步骤
- ID：`Erdos1052.erdos_1052.R2.H1.R2.H1.R4.H3.R1.H3.R1.H2`（19 分，open PR 3 个）
- 文件头：`import OMAReductions.R_Erdos1052_erdos_1052_R2_H1_R2_H1_R4_H3_R1_H3_R1`
- 目标：`OMA.R_Erdos1052_erdos_1052_R2_H1_R2_H1_R4_H3_R1_H3_R1.H2`

```lean
def H2 : Prop :=
  ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n →
    n.primeFactors.card ≤ n.factorization 2 + 2
```

祖先链：R2 → R2.H1.R2 → R2.H1.R2.H1.R4 → …H3.R1 → …H3.R1.H3.R1。只有 **R2** 有可用的公开引理（第 65–160 行）：`sum_udiv_of_isUnitaryPerfect`（第 71 行，`0 < n ∧ ∑_{udiv} = 2 * n`）和 `sum_udiv_eq_prod`（第 149 行）。R2 **没有** `prod_eq_two_mul`，也**没有** `card_primeFactors_le`。R1 里的 `card_primeFactors_le`（第 294 行）就是本命题（只是用 `padicValNat 2 n` 写），但 R1 不在本链的祖先里，不能引用，只能复制。

## 数学证明（Subbarao–Warren 1966）
设 n 是单位完全数，则 Π_{p|n}(1 + p^{e_p}) = 2n。每个奇素数 p | n 都让 1 + p^{e_p} 为偶数。所以 2^{#奇素因子} 整除左边，也就整除 2n，于是 #奇素因子 ≤ v₂(2n) = v₂(n) + 1。再加上素因子 2 本身，得 #素因子 ≤ v₂(n) + 2。∎

## 路线 A：R2 引理加复制 R1 第 273–305 行的已编译代码
```lean
import OMAReductions.R_Erdos1052_erdos_1052_R2_H1_R2_H1_R4_H3_R1_H3_R1

private theorem uw_card_odd {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n) :
    (n.primeFactors.filter (fun p => p ≠ 2)).card ≤ padicValNat 2 n + 1 := by
  obtain ⟨hpos, hs⟩ := OMA.R_Erdos1052_erdos_1052_R2.sum_udiv_of_isUnitaryPerfect h
  have h1 : ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) = 2 * n := by
    rw [← OMA.R_Erdos1052_erdos_1052_R2.sum_udiv_eq_prod hpos.ne']
    exact hs
  have hev : ∀ p ∈ n.primeFactors.filter (fun p => p ≠ 2), 2 ∣ 1 + p ^ n.factorization p := by
    intro p hp
    obtain ⟨hp1, hp2⟩ := Finset.mem_filter.mp hp
    have hpo : Odd p := (Nat.prime_of_mem_primeFactors hp1).odd_of_ne_two hp2
    rw [add_comm, ← even_iff_two_dvd]
    exact (hpo.pow).add_one
  have hdvd : 2 ^ (n.primeFactors.filter (fun p => p ≠ 2)).card ∣ 2 * n := by
    rw [← h1, ← Finset.prod_const]
    exact (Finset.prod_dvd_prod_of_dvd _ _ hev).trans
      (Finset.prod_dvd_prod_of_subset _ _ _ (Finset.filter_subset _ _))
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have hle := (padicValNat_dvd_iff_le (by omega : 2 * n ≠ 0)).mp hdvd
  rw [padicValNat.mul (by norm_num) hpos.ne', padicValNat_self] at hle
  omega

theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R2_H1_R2_H1_R4_H3_R1_H3_R1.H2 := by
  intro n h
  have hT := uw_card_odd h
  rw [Nat.factorization_def n Nat.prime_two]
  have hsub : n.primeFactors ⊆ insert 2 (n.primeFactors.filter (fun p => p ≠ 2)) := by
    intro p hp
    by_cases h2 : p = 2
    · simp [h2]
    · exact Finset.mem_insert_of_mem (Finset.mem_filter.mpr ⟨hp, h2⟩)
  calc n.primeFactors.card
      ≤ (insert 2 (n.primeFactors.filter (fun p => p ≠ 2))).card := Finset.card_le_card hsub
    _ ≤ (n.primeFactors.filter (fun p => p ≠ 2)).card + 1 := Finset.card_insert_le _ _
    _ ≤ padicValNat 2 n + 2 := by omega
```
相对 R1 原文只改了三处：
1. `hpos`、`h1` 改从 R2 的两个公开引理得到；R1 原文用的是 R1 自己的 `prod_eq_two_mul`。
2. 目标 `n.factorization 2` 用 `Nat.factorization_def`（`Data/Nat/Factorization/Defs.lean:58`，`(n) {p} (pp : p.Prime) : n.factorization p = padicValNat p n`）改写成 `padicValNat 2 n`。
3. 私有名字用 `uw_card_odd`。

## 路线 B：只用 factorization，不用 padicValNat
```lean
theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R2_H1_R2_H1_R4_H3_R1_H3_R1.H2 := by
  intro n h
  obtain ⟨hpos, hs⟩ := OMA.R_Erdos1052_erdos_1052_R2.sum_udiv_of_isUnitaryPerfect h
  rw [OMA.R_Erdos1052_erdos_1052_R2.sum_udiv_eq_prod hpos.ne'] at hs
  set T := n.primeFactors.filter (fun p => p ≠ 2) with hT
  have hdvd : 2 ^ T.card ∣ 2 * n := by
    rw [← hs, ← Finset.prod_const]
    refine (Finset.prod_dvd_prod_of_dvd _ _ fun p hp => ?_).trans
      (Finset.prod_dvd_prod_of_subset _ _ _ (Finset.filter_subset _ _))
    obtain ⟨hp1, hp2⟩ := Finset.mem_filter.mp hp
    rw [add_comm, ← even_iff_two_dvd]
    exact ((Nat.prime_of_mem_primeFactors hp1).odd_of_ne_two hp2).pow.add_one
  have hle := (Nat.Prime.pow_dvd_iff_le_factorization Nat.prime_two (by omega)).1 hdvd
  rw [Nat.factorization_mul (by norm_num) hpos.ne', Finsupp.add_apply,
    Nat.Prime.factorization_self Nat.prime_two] at hle
  have hc : n.primeFactors.card ≤ T.card + 1 :=
    (Finset.card_le_card fun p hp => by
      by_cases h2 : p = 2
      · simp [h2]
      · exact Finset.mem_insert_of_mem (Finset.mem_filter.mpr ⟨hp, h2⟩)).trans
      (Finset.card_insert_le 2 T)
  omega
```
引理位置：
- `Nat.Prime.pow_dvd_iff_le_factorization`：`Data/Nat/Factorization/Basic.lean:164`
- `Nat.factorization_mul`：`Data/Nat/Factorization/Defs.lean:155`
- `Nat.Prime.factorization_self`：`Data/Nat/Factorization/Basic.lean:68`
- `Finset.card_insert_le`：`Data/Finset/Card.lean:109`
- `Finset.prod_const`：`Algebra/BigOperators/Group/Finset/Basic.lean:629`
- `Finset.prod_dvd_prod_of_subset`：`Algebra/BigOperators/Group/Finset/Defs.lean:639`

## 失败点预测
1. 路线 B 中 `set T := … with hT`：`set` 会把 hs 里 `∏` 的…不会，T 只替换 `filter` 表达式，hs 里没有这个式子 ✓。`Finset.card_le_card fun p hp => …` 的目标是 `n.primeFactors ⊆ insert 2 T`；在 `simp [h2]` 分支里需要证 `2 ∈ insert 2 T` ✓。
2. 路线 B 的 `rw [Nat.factorization_mul …, Finsupp.add_apply]`：`(2 * n).factorization 2` 先变成 `(2.factorization + n.factorization) 2`，`Finsupp.add_apply` 再把它拆开。如果 `rw` 后出现 `⇑(a + b) 2` 的强制转换形式，`Finsupp.add_apply` 也是匹配这种形式的 ✓。替代写法：`simp [Nat.factorization_mul, hpos.ne'] at hle`。
3. 路线 A 是复制已编译代码，风险只在 `h1` 的两行。`hs` 的左边与 `sum_udiv_eq_prod` 的左边字面相同，都是 `Finset.filter (fun d => Nat.Coprime d (n / d)) n.divisors`（R2 第 72、150 行）✓。

## 预估 prooflen
A ≈ 1500，B ≈ 1150。

## 信心
**A−**。路线 A 有 90% 是已编译代码。

## 对抗式自审
- **H2 是不是比真命题更强？** 6 = 2·3 有 2 个素因子，2 ≤ 1+2 ✓。60 = 2²·3·5 有 3 个，3 ≤ 2+2 ✓。87360 = 2⁶·3·5·7·13 有 5 个，5 ≤ 6+2 ✓。
- **与 open PR 的竞争**：3 个 open PR，抢先风险高。路线 B 比 A 短约 25%，如果已有 PR 用的是 R1 复制版，B 有机会满足“短 ≥5%”。
