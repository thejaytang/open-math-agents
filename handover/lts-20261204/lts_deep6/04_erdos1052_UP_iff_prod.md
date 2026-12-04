# 04 · Erdos1052：IsUnitaryPerfect n ↔ 0 < n ∧ ∏(1+p^e) = 2n（8 个步骤，同一陈述，不同祖先）

**未编译**，但本组有**已合并、已编译的同陈述证明**作为模板，信心最高。

## 陈述（8 个步骤的 `def H1` 完全相同）
```lean
def H1 : Prop :=
  ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n ↔
    0 < n ∧ ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) = 2 * n
```
其中 `Erdos1052.IsUnitaryPerfect n := ∑ i ∈ properUnitaryDivisors n, i = n ∧ 0 < n`（FormalConjectures `ErdosProblems/1052.lean:36`）。

在 upstream/main 上，`git grep "IsUnitaryPerfect n ↔"` 在 reductions/ 里命中 **166** 个文件。这是 Erdos1052 各分支反复出现的“胶水”步骤，已经有许多已合并的证明，例如：
- `proofs/Erdos1052.erdos_1052.R1.H2.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R3.H1.R1.H2.R1.H2.R1.H1.lean`（971 字节，用 R1 公开引理）
- `proofs/Erdos1052.erdos_1052.R1.H2.R1.H1.R3.H2.R2.H3.R2.H2.lean`（自包含 KIT-B，见 `KIT1052.md`）

## 覆盖的步骤
| # | 步骤 ID | 分 | open PR | 祖先里可用的公开引理 | 路线 A 模板 |
|---|---|---|---|---|---|
| a | `Erdos1052.erdos_1052.R13.H3.R1.H1` | **69** | 2 | R13：`prod_eq_two_mul`、`sum_udiv_eq_prod`、`self_mem_udiv`、`proper_eq_erase`（均为 `lemma`，非 private） | T13 |
| b | `Erdos1052.erdos_1052.R10.H2.R1.H1.R1.H1` | **69** | 3 | R10.H2.R1：`prod_eq_two_mul`、`mem_udiv`、`self_mem_udiv`、`proper_eq_erase`、`ppart_mem_udiv`、`eq_ppart_of_mem_udiv`、`primeFactors_ppart`（**没有** `sum_udiv_eq_prod`） | T10 |
| c | `Erdos1052.erdos_1052.R1.H2.R4.H1.R2.H2.R1.H1` | 39 | 2 | R1 全套 | T1 |
| d | `Erdos1052.erdos_1052.R1.H2.R5.H3.R1.H1.R1.H1.R1.H1` | 39 | 1 | R1 全套 | T1 |
| e | `Erdos1052.erdos_1052.R1.H2.R6.H3.R3.H2.R1.H1` | 39 | 1 | R1 全套 | T1 |
| f | `Erdos1052.erdos_1052.R3.H2.R14.H2.R2.H1.R1.H1.R1.H1` | 39 | 1 | R3.H2.R14.H2.R2：`ucnt1052_formula`、`ucnt1052_sum_eq_prod`、`ucnt1052_sum_all` | T3 |
| g | `Erdos1052.erdos_1052.R3.H2.R14.H2.R2.H1.R1.H2.R1.H1` | 39 | 2 | 同 f | T3 |
| h | `Erdos1052.erdos_1052.R3.H2.R14.H3.R1.H1.R1.H1.R1.H1` | 39 | 1 | **无**（R3.H2.R14.H3.R1 的同类引理全是 `private`） | 见 `06_…md` |

文件头 = `import OMAReductions.R_<父 reduction stem，点换下划线>`，目标 = `OMA.R_<同>.H1`：
- a：`R_Erdos1052_erdos_1052_R13_H3_R1`
- b：`R_Erdos1052_erdos_1052_R10_H2_R1_H1_R1`
- c：`R_Erdos1052_erdos_1052_R1_H2_R4_H1_R2_H2_R1`
- d：`R_Erdos1052_erdos_1052_R1_H2_R5_H3_R1_H1_R1_H1_R1`
- e：`R_Erdos1052_erdos_1052_R1_H2_R6_H3_R3_H2_R1`
- f：`R_Erdos1052_erdos_1052_R3_H2_R14_H2_R2_H1_R1_H1_R1`
- g：`R_Erdos1052_erdos_1052_R3_H2_R14_H2_R2_H1_R1_H2_R1`

祖先模块是否被传递 import：每个 reduction 文件第一行都 import 其父 reduction（已对 a–g 逐一核对 `_work/red/*.lean` 第 1 行），所以 R1/R10.H2.R1/R13/R3.H2.R14.H2.R2 的公开引理都可见。证明文件在根命名空间，必须写全名。

## 数学证明
记 U(n) = n 的单位因子集合（d | n，gcd(d, n/d) = 1），P(n) = 真单位因子集合 = U(n) \ {n}（n > 0）。
1. n > 0 时 Σ_{d∈U(n)} d = Π_{p|n} (1 + p^{v_p(n)})：d ↦ d 的素因子集合是 U(n) 到 n 素因子集合幂集的双射，逆映射 S ↦ Π_{p∈S} p^{v_p(n)}；展开乘积即得。
2. Σ_{U(n)} = Σ_{P(n)} + n。
3. (→) IsUnitaryPerfect：Σ_P = n、n > 0，所以 Π = Σ_U = 2n。
   (←) Π = 2n、n > 0，所以 Σ_P + n = 2n，Σ_P = n。∎

## 路线 A：引用祖先公开引理

### T1（c、d、e）——与已合并的 971 字节证明逐字同构
```lean
import OMAReductions.R_Erdos1052_erdos_1052_R1_H2_R4_H1_R2_H2_R1

theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R1_H2_R4_H1_R2_H2_R1.H1 := by
  intro n
  constructor
  · intro h
    exact ⟨h.2, OMA.R_Erdos1052_erdos_1052_R1.prod_eq_two_mul h⟩
  · rintro ⟨hpos, hprod⟩
    have hsum := OMA.R_Erdos1052_erdos_1052_R1.sum_udiv_eq_sum_proper_add hpos.ne'
    rw [OMA.R_Erdos1052_erdos_1052_R1.sum_udiv_eq_prod hpos.ne', hprod] at hsum
    refine ⟨?_, hpos⟩
    omega
```
d、e 只改第一行和目标名。`h.2` 用在 `IsUnitaryPerfect` 上：R1 第 274 行 `have hpos : 0 < n := h.2` 已编译 ✓。`refine ⟨?_, hpos⟩` 对 `IsUnitaryPerfect n` 目标：已合并的 971 字节证明里完全相同的写法 ✓。

### T13（a）
```lean
import OMAReductions.R_Erdos1052_erdos_1052_R13_H3_R1

theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R13_H3_R1.H1 := by
  intro n
  constructor
  · intro h
    exact ⟨h.2, OMA.R_Erdos1052_erdos_1052_R13.prod_eq_two_mul h⟩
  · rintro ⟨hpos, hprod⟩
    have hsum : ∑ d ∈ Finset.filter (fun d => Nat.Coprime d (n / d)) n.divisors, d = 2 * n := by
      rw [OMA.R_Erdos1052_erdos_1052_R13.sum_udiv_eq_prod hpos.ne', hprod]
    rw [← Finset.sum_erase_add _ _ (OMA.R_Erdos1052_erdos_1052_R13.self_mem_udiv hpos.ne'),
      ← OMA.R_Erdos1052_erdos_1052_R13.proper_eq_erase] at hsum
    refine ⟨?_, hpos⟩
    omega
```
`rw [← Finset.sum_erase_add _ _ (self_mem_udiv …)]` 的写法与 R13 第 96 行（`sum_udiv_of_isUnitaryPerfect` 里）已编译代码相同，只是作用在假设上。更短的替代：R13 有公开的 `sum_udiv_of_isUnitaryPerfect`，但它是 → 方向，帮不了 ←。

### T10（b）——没有 `sum_udiv_eq_prod`，内联 `sum_nbij'`（逐字取自 R10.H2.R1 第 177–184 行的已编译代码）
```lean
import OMAReductions.R_Erdos1052_erdos_1052_R10_H2_R1_H1_R1

theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R10_H2_R1_H1_R1.H1 := by
  intro n
  constructor
  · intro h
    exact ⟨h.2, OMA.R_Erdos1052_erdos_1052_R10_H2_R1.prod_eq_two_mul h⟩
  · rintro ⟨hpos, hprod⟩
    have hs : ∑ d ∈ n.divisors.filter (fun d => Nat.Coprime d (n / d)), d =
        ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) := by
      rw [Finset.prod_one_add]
      exact Finset.sum_nbij' (fun d => d.primeFactors) (fun S => ∏ p ∈ S, p ^ n.factorization p)
        (fun d hd => Finset.mem_powerset.mpr
          (Nat.primeFactors_mono (OMA.R_Erdos1052_erdos_1052_R10_H2_R1.mem_udiv.mp hd).1 hpos.ne'))
        (fun S hS => OMA.R_Erdos1052_erdos_1052_R10_H2_R1.ppart_mem_udiv hpos.ne'
          (Finset.mem_powerset.mp hS))
        (fun d hd => (OMA.R_Erdos1052_erdos_1052_R10_H2_R1.eq_ppart_of_mem_udiv hd).symm)
        (fun S hS => OMA.R_Erdos1052_erdos_1052_R10_H2_R1.primeFactors_ppart
          (Finset.mem_powerset.mp hS))
        (fun d hd => OMA.R_Erdos1052_erdos_1052_R10_H2_R1.eq_ppart_of_mem_udiv hd)
    rw [hprod, ← Finset.sum_erase_add _ _ (OMA.R_Erdos1052_erdos_1052_R10_H2_R1.self_mem_udiv hpos.ne'),
      ← OMA.R_Erdos1052_erdos_1052_R10_H2_R1.proper_eq_erase] at hs
    refine ⟨?_, hpos⟩
    omega
```
注意 R10.H2.R1 文件有 `open Finset`，但它的引理陈述里只用全名 `Finset.prod_one_add` 等；我们的证明文件没有 open，也全部写全名 ✓。

`rw [hprod, …] at hs`：`hprod` 改写 hs 右边；`← sum_erase_add` 改写左边的 `∑ d ∈ filter …, d`。若 rw 因 `hprod` 的左边（∏…）在 `rw [Finset.prod_one_add]` 之后已不是原样——不会，`prod_one_add` 只在 `hs` 的**证明内部**用，`hs` 的陈述保持 ∏ 形式 ✓。

### T3（f、g）
```lean
import OMAReductions.R_Erdos1052_erdos_1052_R3_H2_R14_H2_R2_H1_R1_H1_R1

theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R3_H2_R14_H2_R2_H1_R1_H1_R1.H1 := by
  intro n
  constructor
  · intro h
    exact ⟨h.2, OMA.R_Erdos1052_erdos_1052_R3_H2_R14_H2_R2.ucnt1052_formula n h⟩
  · rintro ⟨hpos, hprod⟩
    have hsum := OMA.R_Erdos1052_erdos_1052_R3_H2_R14_H2_R2.ucnt1052_sum_all n hpos
    rw [OMA.R_Erdos1052_erdos_1052_R3_H2_R14_H2_R2.ucnt1052_sum_eq_prod n hpos, hprod] at hsum
    refine ⟨?_, hpos⟩
    omega
```
g 只改第一行和目标名。签名核对（`_work/red/Erdos1052.erdos_1052.R3.H2.R14.H2.R2.lean`）：
- `ucnt1052_sum_all (n : ℕ) (hn : 0 < n) : ∑ d ∈ n.divisors.filter (fun d => d.Coprime (n / d)), d = (∑ i ∈ Erdos1052.properUnitaryDivisors n, i) + n`（第 25 行）
- `ucnt1052_sum_eq_prod (n : ℕ) (hn : 0 < n) : <同一 ∑> = ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p)`（第 119 行）
- `ucnt1052_formula (n : ℕ) (h : Erdos1052.IsUnitaryPerfect n) : ∏ … = 2 * n`（第 140 行）

## 路线 B：自包含 KIT-B（不依赖任何祖先引理）
对 a–h 全部适用（h 的主路线，见 06）。文件 = 第一行 import + `import Mathlib` + `KIT1052.md` 的 KIT-B 段（`open Finset`、`namespace T3 … end T3`）+
```lean
theorem OMA.solution : OMA.R_<…>.H1 := fun n => T3.iup_iff n
```
KIT-B 原文已在已合并 proof 中编译过；它对祖先没有任何假设，因此对任意 import 都成立（唯一风险：祖先模块里如果有根命名空间的 `T3.*` 同名声明会冲突——`rg "namespace T3"` 在 a–h 的祖先 `_work/red/` 中无命中 ✓）。长度约 5 KB，比路线 A 长很多，**只在路线 A 失败时用**；而且如果别人已经用短证明提交，长证明在“短 5% 规则”下没有竞争力。

## 失败点预测
1. T1/T13/T3 的 `omega`：假设是 `2 * n = (∑ …) + n`（或 `∑ (erase) + n = 2 * n`），目标 `∑ i ∈ properUnitaryDivisors n, i = n`。T1/T3 的 ∑ 项语法完全相同（都是 `Erdos1052.properUnitaryDivisors n` 上的 `fun i => i`）✓；T13/T10 的 ∑ 来自 `← proper_eq_erase` 改写，改写后就是 `∑ x ∈ Erdos1052.properUnitaryDivisors n, x`，绑定变量名不同不影响 omega 的原子识别（alpha 等价）✓。
2. T10 的 `rw [← Finset.sum_erase_add _ _ (… self_mem_udiv …)]`：在 hs 里，求和集合写作 `n.divisors.filter …`，`self_mem_udiv` 的集合也是 `n.divisors.filter …`（R10 第 83 行）✓。
3. 若 PR 合并顺序导致祖先被修改（极少见），全名引用会失败 → 改用路线 B。

## 预估 prooflen（路线 A）
T1 ≈ 470；T13 ≈ 640；T3 ≈ 560；T10 ≈ 1250。

## 信心
- a、c、d、e、f、g：**A**（与已合并证明同构，引理签名逐一核对）。
- b：**A−**（内联的 `sum_nbij'` 逐字来自已编译代码，只是加了全名前缀）。
- h：见 06。

## 抢先风险
每个都已有 1–3 个 open PR；按规则先合并者得分，后来者必须短 ≥5% 且 ≥20 字符。T1 版本已是最短形态之一（971 字节文件中去掉注释后约 470 字符），**很难再短 5%**；提交前先 `gh pr list --search <id>` 看已有 PR 的长度，若已有同构 PR 就不必再提。
