# 06 · Erdos1052：两个祖先链上**没有**可用引理的单位完全数乘积公式步骤（复制 KIT）

**未编译。**

## 步骤
| # | 步骤 ID | 分 | open PR | 陈述 |
|---|---|---|---|---|
| a | `Erdos1052.erdos_1052.R3.H2.R1.H2.R3.H3.R2.H2.R2.H2` | 19 | 1 | `∀ n, IsUnitaryPerfect n → 0 < n ∧ ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) = 2 * n` |
| b | `Erdos1052.erdos_1052.R3.H2.R14.H3.R1.H1.R1.H1.R1.H1` | 39 | 1 | `∀ n, IsUnitaryPerfect n ↔ 0 < n ∧ ∏ … = 2 * n`（与 04 同一陈述） |

文件头和目标：
- a：`import OMAReductions.R_Erdos1052_erdos_1052_R3_H2_R1_H2_R3_H3_R2_H2_R2` / `OMA.R_Erdos1052_erdos_1052_R3_H2_R1_H2_R3_H3_R2_H2_R2.H2`。该 reduction 文件自己有 `open Finset` 和 `open scoped BigOperators`，但这些 open 不会传到我们的证明文件。
- b：`import OMAReductions.R_Erdos1052_erdos_1052_R3_H2_R14_H3_R1_H1_R1_H1_R1` / `OMA.R_Erdos1052_erdos_1052_R3_H2_R14_H3_R1_H1_R1_H1_R1.H1`

祖先引理情况（逐个文件 `rg "^(theorem|lemma) "` 核对过）：
- a 的链是 R3、R3.H2.R1、R3.H2.R1.H2.R3、…R3.H2.R1.H2.R3.H3.R2、…H2.R2，里面**没有**任何 udiv 或 prod 引理。
- b 的链上，R3.H2.R14.H3.R1 有 `mem_udiv`…`prod_eq_two_mul`，但第 39–134 行**全部是 `private theorem`**，不能引用。R3.H2.R14.H3.R1.H1.R1 有公开的 `one_add_pow_dvd_two_mul` 和 `odd_half_of_mod4_eq_two`，都用不上。

## 数学证明
同 04：先证 Σ_{U(n)} d = Π(1+p^e)，再用 Σ_U = Σ_P + n。a 是 04 中 (→) 的那一半。

## 路线 A：KIT-A（R1 已编译代码，见 `KIT1052.md` 第一段）
只保留下面 11 个 private 引理（删掉 `sum_udiv_of_isUnitaryPerfect` 和 `prod_primeFactors_pow_self`）：

> `mem_udiv`、`self_mem_udiv`、`proper_eq_erase`、`sum_udiv_eq_sum_proper_add`、`factorization_of_mem_udiv`、`ppart_ne_zero`、`factorization_ppart`、`primeFactors_ppart`、`ppart_mem_udiv`、`eq_ppart_of_mem_udiv`、`sum_udiv_eq_prod`

之后接：

```lean
-- a
theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R3_H2_R1_H2_R3_H3_R2_H2_R2.H2 := by
  intro n h
  obtain ⟨hs, hpos⟩ := h
  refine ⟨hpos, ?_⟩
  rw [← sum_udiv_eq_prod hpos.ne', sum_udiv_eq_sum_proper_add hpos.ne', hs]
  ring

-- b
theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R3_H2_R14_H3_R1_H1_R1_H1_R1.H1 := by
  intro n
  constructor
  · intro h
    obtain ⟨hs, hpos⟩ := h
    refine ⟨hpos, ?_⟩
    rw [← sum_udiv_eq_prod hpos.ne', sum_udiv_eq_sum_proper_add hpos.ne', hs]
    ring
  · rintro ⟨hpos, hprod⟩
    have hsum := sum_udiv_eq_sum_proper_add hpos.ne'
    rw [sum_udiv_eq_prod hpos.ne', hprod] at hsum
    refine ⟨?_, hpos⟩
    omega
```

a 中 `rw [← sum_udiv_eq_prod …]` 把目标里的 `∏ …` 换成 `∑_{udiv}`，接着换成 `∑_P + n`，再用 `hs : ∑_P = n` 得到 `n + n = 2 * n`，最后由 `ring` 关闭。这与 R1 第 72–77 行 `sum_udiv_of_isUnitaryPerfect` 的已编译写法相同。

## 路线 B：KIT-B（@quenzburn 已合并的自包含代码，见 `KIT1052.md` 第二段）
```lean
import OMAReductions.R_Erdos1052_erdos_1052_R3_H2_R1_H2_R3_H3_R2_H2_R2
import Mathlib

open Finset

namespace T3
-- 粘贴 KIT-B 的 7 个引理
end T3

theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R3_H2_R1_H2_R3_H3_R2_H2_R2.H2 :=
  fun n h => (T3.iup_iff n).1 h
```
b 用 `fun n => T3.iup_iff n`。

## 失败点预测
1. **名字冲突**：KIT-A 的引理放在根命名空间。祖先模块中如果在根命名空间有同名的 `mem_udiv` 等声明，就会报错。检查结果：a 链和 b 链的所有 `_work/red/*.lean` 都把引理放在 `namespace OMA.R_…` 里。R3.H2.R14.H3.R1 的 private 版本在自己的命名空间里，不会冲突。预防措施：如果编译时报 `already declared`，把 KIT 整段包进 `namespace UPK … end UPK`，调用改成 `UPK.sum_udiv_eq_prod`。
2. **`import Mathlib`**：KIT-A 用到 `Finset.prod_one_add`、`Finset.sum_nbij'`、`Nat.primeFactors_mono` 等，它们都在 Mathlib 里。reduction 模块已经传递 import 了 FormalConjectures（含 Mathlib），所以不另外写 `import Mathlib` 应该也能编译。保险起见第二行加 `import Mathlib`；deep4 的规则允许 Mathlib import。
3. **长度**：KIT-A 约 4.5 KB。对手只要不是用同一个 KIT，就很难比这个短 5%。反过来，如果对手已经用 KIT-A 提交，我们没有优势。

## 预估 prooflen
a ≈ 4300，b ≈ 4600（路线 A）；路线 B 约 5.2 KB。

## 信心
**B+**。两个 KIT 都是已编译代码，所以数学和代码本身都是 A。风险在于整段复制时的名字或 open 环境差异（第 1、2 点），可能要改一两次。

## 对抗式自审（B 档，必做）
- **反驳 1：“KIT-A 原文在 R1 的命名空间里编译，搬到根命名空间就变了。”** R1 文件没有任何 `open`（已核：R1 第 1–43 行只有 import、注释和 namespace），所有 Mathlib 名字都写成全名，所以搬到根命名空间后名字解析不变 ✓。KIT-A 引理之间的相互调用（如 `mem_udiv.mp hd`）在根命名空间同样解析到我们自己的 private 版本 ✓。
- **反驳 2：“private theorem 之间互相引用会不会出问题？”** 同一文件内的 private 声明可以互相引用 ✓。deep4 KIT142 已用这种方式编译通过。
- **反驳 3：“b 的祖先 R3.H2.R14.H3.R1 里的 private `mem_udiv` 会不会和根命名空间里的 `mem_udiv` 冲突？”** private 名字会被改写成 `_private.<Module>.0.OMA.R_….mem_udiv`，它属于 `OMA.R_…` 命名空间，和根命名空间的 `mem_udiv` 不是同一个名字 ✓。
- **反驳 4：“a 的陈述是 `→` 而不是 `↔`，有没有更短的证明？”** 有一个候选：`fun n h => ⟨h.2, …⟩`，但右边的乘积公式本身绕不开 sum_nbij'。目前没有比 KIT 更短的已知写法。可以考虑的替代是 Mathlib 的 `Nat.sum_divisors_eq_sum_properDivisors_add_self` 一类（普通因子，而非单位因子），不适用。结论：不能更短。
- **修订**：初稿把 `prod_primeFactors_pow_self` 也算进了 KIT，审查后删除（两个目标都没用到它），节省约 120 字符。
