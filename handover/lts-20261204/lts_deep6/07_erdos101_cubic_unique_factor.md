# 07 · Erdos101：次数 ≤ 3 的多项式最多只有一个（相伴意义下的）非线性不可约因子

**未编译。**

## 步骤
- ID：`Erdos101.erdos_101.R1.H2.R4.H2.R2.H2.R1.H3`（45 分，open PR 2 个）
- 文件头：`import OMAReductions.R_Erdos101_erdos_101_R1_H2_R4_H2_R2_H2_R1`
- 目标：`OMA.R_Erdos101_erdos_101_R1_H2_R4_H2_R2_H2_R1.H3`

```lean
def H3 : Prop :=
  ∀ F G C : MvPolynomial (Fin 2) ℝ, Irreducible F → Irreducible G →
    2 ≤ F.totalDegree → 2 ≤ G.totalDegree → C ≠ 0 → C.totalDegree ≤ 3 →
    F ∣ C → G ∣ C → Associated G F
```
reduction 文件开头有 `open EuclideanGeometry MvPolynomial` 和 `open scoped Classical`，但 H3 的陈述里没有 Decidable 实例，所以 `open scoped Classical` 不会影响 H3 的项。证明文件里一律写全名 `MvPolynomial.…`。

## 数学证明
写 C = F·K。MvPolynomial (Fin 2) ℝ 是 UFD，不可约元就是素元，所以 G | F 或 G | K。
- G | F：两个都是不可约元，所以 G ~ F（相伴），得证。
- G | K：K ≠ 0（因为 C ≠ 0），所以 deg K ≥ deg G ≥ 2。整环上 deg(FK) = deg F + deg K ≥ 4 > 3，矛盾。∎

（G | F 时不需要次数条件；次数条件只用来排除 F、G 是两个不同二次因子的情况。如果去掉条件 2 ≤ deg G，命题会失败：线性 G 可以是 C 的另一个因子。）

## Mathlib 引理（本地核对）
| 引理 | 位置 | 说明 |
|---|---|---|
| `Irreducible.prime` | `Algebra/Prime/Defs.lean:143` | 要求 `[DecompositionMonoid M]` |
| `DecompositionMonoid` 由 UFM 得到 | `RingTheory/UniqueFactorizationDomain/Defs.lean:169` | `instance : DecompositionMonoid α`，前提 `[UniqueFactorizationMonoid α]` |
| `MvPolynomial.uniqueFactorizationMonoid` | `RingTheory/Polynomial/UniqueFactorization.lean:131` | 实例，前提 `[UniqueFactorizationMonoid D]`（ℝ 是域，所以满足） |
| `UniqueFactorizationMonoid.irreducible_iff_prime` | `RingTheory/UniqueFactorizationDomain/Defs.lean:137` | 结构体字段，`protected` |
| `Prime.dvd_or_dvd` | `Algebra/Prime/Defs.lean:65` | |
| `Irreducible.associated_of_dvd` | `Algebra/GroupWithZero/Associated.lean:272` | `(p_irr) (q_irr) (dvd : p ∣ q) : Associated p q` |
| `MvPolynomial.totalDegree_mul_of_isDomain` | `Algebra/MvPolynomial/NoZeroDivisors.lean:80` | `(hf : f ≠ 0) (hg : g ≠ 0) : totalDegree (f * g) = totalDegree f + totalDegree g` |
| `MvPolynomial.totalDegree_le_of_dvd_of_isDomain` | 同文件 `:86` | `(h : f ∣ g) (hg : g ≠ 0) : f.totalDegree ≤ g.totalDegree`；父 reduction 的 `main` 已经用过它（不带前缀，因为父文件 `open MvPolynomial`） |
| `right_ne_zero_of_mul` | `Algebra/GroupWithZero/Basic.lean:57` | `a * b ≠ 0 → b ≠ 0` |
| `Irreducible.ne_zero` | 标准 | |

## 路线 A（`Irreducible.prime` + 两次 `totalDegree_mul`）
```lean
import OMAReductions.R_Erdos101_erdos_101_R1_H2_R4_H2_R2_H2_R1

theorem OMA.solution : OMA.R_Erdos101_erdos_101_R1_H2_R4_H2_R2_H2_R1.H3 := by
  intro F G C hF hG hF2 hG2 hC hC3 hFC hGC
  obtain ⟨K, rfl⟩ := hFC
  rcases hG.prime.dvd_or_dvd hGC with hGF | hGK
  · exact hG.associated_of_dvd hF hGF
  · exfalso
    obtain ⟨L, rfl⟩ := hGK
    have hL0 : L ≠ 0 := by rintro rfl; simp at hC
    rw [MvPolynomial.totalDegree_mul_of_isDomain hF.ne_zero (mul_ne_zero hG.ne_zero hL0),
      MvPolynomial.totalDegree_mul_of_isDomain hG.ne_zero hL0] at hC3
    omega
```

## 路线 B（UFM 字段 + `totalDegree_le_of_dvd`，不展开 K）
```lean
theorem OMA.solution : OMA.R_Erdos101_erdos_101_R1_H2_R4_H2_R2_H2_R1.H3 := by
  intro F G C hF hG hF2 hG2 hC hC3 hFC hGC
  obtain ⟨K, rfl⟩ := hFC
  have hGp : Prime G := UniqueFactorizationMonoid.irreducible_iff_prime.mp hG
  rcases hGp.dvd_or_dvd hGC with hGF | hGK
  · exact hG.associated_of_dvd hF hGF
  · have hK0 : K ≠ 0 := right_ne_zero_of_mul hC
    have h1 := MvPolynomial.totalDegree_le_of_dvd_of_isDomain hGK hK0
    rw [MvPolynomial.totalDegree_mul_of_isDomain hF.ne_zero hK0] at hC3
    omega
```
最后的 `omega` 用到：hC3 : `F.totalDegree + K.totalDegree ≤ 3`，h1 : `G.totalDegree ≤ K.totalDegree`，hF2、hG2。目标是 `Associated G F`，它不是算术命题，但 omega 会先从假设里推出 False，所以能关闭。如果 omega 拒绝非算术目标，改成 `exfalso; omega` 或 `exact absurd hC3 (by omega)`。

## 失败点预测
1. **实例搜索**：`hG.prime` 需要 `DecompositionMonoid (MvPolynomial (Fin 2) ℝ)`，推导路径是 UFM 实例 → `UniqueFactorizationMonoid.instDecompositionMonoid`，依赖 `uniqueFactorizationMonoid (σ := Fin 2) (D := ℝ)` 和 ℝ 的 UFM 实例（Field → EuclideanDomain → PID → UFD）。路径较长，但这是 Mathlib 标准用法，预计没有问题。如果实例超时，用路线 B（直接用字段 `.mp`，同样需要 UFM 实例，但少一层）。
2. `simp at hC`（hC : `F * (G * 0) ≠ 0`）：用 `mul_zero`、`ne_eq`、`not_true` 化成 False ✓。
3. `obtain ⟨L, rfl⟩ := hGK`：hGK : `G ∣ K`，K 是局部变量，可以被替换 ✓。
4. `rcases` 之前的 `obtain ⟨K, rfl⟩ := hFC`：C 是 intro 进来的局部变量，可以替换。但 hC、hC3、hGC 都依赖 C，`rfl` 会一并改写它们 ✓。

## 预估 prooflen
A ≈ 560，B ≈ 590。

## 信心
**B+**。数学是 A。Lean 上唯一不确定的是 MvPolynomial UFD 实例链在 checker 环境下的解析和性能：本地无法编译，只能根据 Mathlib 源码推断。

## 对抗式自审（B 档，必做）
- **反驳 1：“totalDegree_mul_of_isDomain 是否真的要求 IsDomain，而 ℝ 不自动满足？”** 源码中定理在 `variable [CommRing R] [NoZeroDivisors R]`（第 137 行附近）或 `[IsDomain R]` 段落下。ℝ 是域，两者都满足 ✓。父 reduction 的 `main`（已合并编译）就在同样的环境里用了同文件的 `totalDegree_le_of_dvd_of_isDomain` ✓。
- **反驳 2：“Associated G F 的方向对吗？”** `Irreducible.associated_of_dvd (p_irr : Irreducible p) (q_irr : Irreducible q) (dvd : p ∣ q) : Associated p q`。取 p = G、q = F，hGF : G ∣ F，所以 `hG.associated_of_dvd hF hGF : Associated G F` ✓。
- **反驳 3：“命题是真的吗？”** 例子：C = F² 且 deg F = 2 会使 deg C = 4 > 3，被条件排除。C = F·ℓ（ℓ 线性）时，G 必须 ~ F ✓。找不到反例。
- **修订**：初稿在 G | K 分支里用了 `hF.ne_zero` 和 `hG.ne_zero` 来构造 `G * L ≠ 0`，路线 B 改用 `right_ne_zero_of_mul hC`，更短，也不需要展开 L。
