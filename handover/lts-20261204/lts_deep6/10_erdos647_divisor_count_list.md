# 10 · Erdos647：d(u · Π L) ≤ 2^{|L|} · d(u)（L 是素数列表，可重复）

**未编译。**

## 步骤
- ID：`Erdos647.erdos_647.R3.H1`（30 分，open PR 3 个）
- 文件头：`import OMAReductions.R_Erdos647_erdos_647_R3`
- 目标：`OMA.R_Erdos647_erdos_647_R3.H1`

```lean
def H1 : Prop :=
  ∀ (u : ℕ) (L : List ℕ), (∀ p ∈ L, p.Prime) →
    (u * L.prod).divisors.card ≤ 2 ^ L.length * u.divisors.card
```
父 reduction 只有公开引理 `two_mul_divisor_count_le`（2·d(j) ≤ j+2），用不上。

## 数学证明
**引理.** 对素数 p 和任意 m，d(mp) ≤ 2·d(m)。理由：mp 的每个因子都能写成 a·b，其中 a | m、b | p，而 b ∈ {1, p}；所以 divisors(mp) ⊆ divisors(m) ∪ p·divisors(m)。m = 0 时两边都是 0。
**主命题.** 对 L 归纳，并让 u 随归纳变化。L = [] 时两边相等。L = p :: L' 时，u·(p·ΠL') = (up)·ΠL'，于是 d(…) ≤ 2^{|L'|}·d(up) ≤ 2^{|L'|}·2·d(u) = 2^{|L|}·d(u)。∎

## 路线 A（点乘 Finset：`Nat.divisors_mul` + `Finset.card_mul_le`）
```lean
import OMAReductions.R_Erdos647_erdos_647_R3

private lemma dvc_mul_prime (m p : ℕ) (hp : p.Prime) :
    (m * p).divisors.card ≤ 2 * m.divisors.card := by
  rw [Nat.divisors_mul, hp.divisors]
  have h2 : ({1, p} : Finset ℕ).card ≤ 2 := Finset.card_le_two
  have h3 := Finset.card_mul_le (s := m.divisors) (t := ({1, p} : Finset ℕ))
  nlinarith

theorem OMA.solution : OMA.R_Erdos647_erdos_647_R3.H1 := by
  intro u L hL
  induction L generalizing u with
  | nil => simp
  | cons p L ih =>
    have hp : p.Prime := hL p (by simp)
    have ih' := ih (u * p) (fun q hq => hL q (by simp [hq]))
    rw [List.prod_cons, List.length_cons, pow_succ, ← Nat.mul_assoc]
    calc ((u * p) * L.prod).divisors.card ≤ 2 ^ L.length * (u * p).divisors.card := ih'
      _ ≤ 2 ^ L.length * (2 * u.divisors.card) := Nat.mul_le_mul_left _ (dvc_mul_prime u p hp)
      _ = 2 ^ L.length * 2 * u.divisors.card := by ring
```

## 路线 B（不用点乘实例：并集 + 像）
```lean
private lemma dvc_mul_prime (m p : ℕ) (hp : p.Prime) :
    (m * p).divisors.card ≤ 2 * m.divisors.card := by
  have hsub : (m * p).divisors ⊆ m.divisors ∪ m.divisors.image (· * p) := by
    intro d hd
    rw [Nat.mem_divisors] at hd
    have hm : m ≠ 0 := by rintro rfl; simp at hd
    obtain ⟨a, b, ha, hb, rfl⟩ := Nat.dvd_mul.1 hd.1
    have ha' : a ∈ m.divisors := Nat.mem_divisors.2 ⟨ha, hm⟩
    rcases (Nat.dvd_prime hp).1 hb with rfl | rfl
    · exact Finset.mem_union_left _ (by simpa using ha')
    · exact Finset.mem_union_right _ (Finset.mem_image_of_mem _ ha')
  calc (m * p).divisors.card ≤ (m.divisors ∪ m.divisors.image (· * p)).card :=
        Finset.card_le_card hsub
    _ ≤ m.divisors.card + (m.divisors.image (· * p)).card := Finset.card_union_le _ _
    _ ≤ m.divisors.card + m.divisors.card := Nat.add_le_add_left Finset.card_image_le _
    _ = 2 * m.divisors.card := by ring
```
主定理与路线 A 相同。

## Mathlib/core 引理（本地核对）
| 引理 | 位置 |
|---|---|
| `Nat.divisors_mul` | `Data/Finset/NatDivisors.lean:25`：`(m n : ℕ) : divisors (m * n) = divisors m * divisors n`（点乘，`open Pointwise` 作用域） |
| `Nat.Prime.divisors` | `NumberTheory/Divisors.lean:412`：`divisors p = {1, p}` |
| `Finset.card_mul_le` | `Algebra/Group/Pointwise/Finset/Basic.lean:348`：`#(s * t) ≤ #s * #t` |
| `Finset.card_le_two` | `Data/Finset/Card.lean:115`：`#{a, b} ≤ 2` |
| `Nat.dvd_mul` | core `Init/Data/Nat/Gcd.lean:385`：`k ∣ m * n ↔ ∃ k₁ k₂, k₁ ∣ m ∧ k₂ ∣ n ∧ k₁ * k₂ = k` |
| `Nat.dvd_prime` | `Data/Nat/Prime/Defs.lean:181` |
| `Finset.card_union_le` | `Data/Finset/Card.lean:576` |
| `Finset.card_image_le` | `Data/Finset/Card.lean:230` |
| `List.prod_cons` | core `Init/Data/List/Basic.lean:2087` |
| `List.length_cons` | core `Init/Data/List/Basic.lean:89` |

## 失败点预测
1. **路线 A 的点乘实例**：`rw [Nat.divisors_mul]` 之后，目标里出现 `Finset.mul` 实例。`Finset.card_mul_le (s := …) (t := …)` 是在定理内部已经 `open Pointwise` 的前提下陈述的，它的类型带着同一个实例，所以我们的文件不需要 `open Pointwise` 就能匹配 ✓。如果 `(t := ({1, p} : Finset ℕ))` 的花括号记法与 `hp.divisors` 生成的 `{1, p}`（`Insert.insert 1 {p}`）在语法上不一致（不会，两边是同一个记法），nlinarith 会把它们当成不同原子而失败；这时在文件头加 `open Pointwise in` 再用 `calc`。
2. **nlinarith**：需要从 `h3 : #X ≤ #A * #B` 和 `h2 : #B ≤ 2` 推出 `#X ≤ 2 * #A`，也就是用 `#A ≥ 0` 乘 h2。nlinarith 会自动把假设两两相乘，并把 ℕ 原子的非负性加进去 ✓。如果失败，改写成 `exact h3.trans (by rw [Nat.mul_comm 2]; exact Nat.mul_le_mul_left _ h2)`。
3. **归纳里的 `rw [… ← Nat.mul_assoc]`**：目标是 `(u * (p * L.prod)).divisors.card ≤ 2 ^ L.length * 2 * u.divisors.card`。注意 `pow_succ` 给出 `2^n * 2`，于是右边成为 `2 ^ L.length * 2 * #u.divisors`。`← Nat.mul_assoc` 可能先作用在**右边**的 `2 ^ L.length * 2 * …`（它已是左结合，`← mul_assoc` 需要 `a * (b * c)` 形式，右边不匹配），所以只会作用在左边的 `u * (p * L.prod)` ✓。
4. **nil 情形的 `simp`**：`List.prod_nil`、`mul_one`、`List.length_nil`、`pow_zero`、`one_mul` 化简后得到 `≤` 自反 ✓。
5. **路线 B 的 `by simpa using ha'`**：目标是 `a * 1 ∈ m.divisors`，simp 用 `mul_one` 化简后与 ha' 一致 ✓。

## 预估 prooflen
A ≈ 780，B ≈ 1150。

## 信心
**A−**。

## 对抗式自审
- **u = 0**：`0 * x = 0`，`divisors 0 = ∅`，0 ≤ 任何数 ✓。归纳中 u·p = 0 也一样。
- **重复素数**：L = [2, 2]、u = 1：d(4) = 3 ≤ 4 ✓。引理只要求 p 是素数，不要求 p ∤ m ✓。
- **反例搜索**：`_work/check647.py` 穷举 u ≤ 60、长度 ≤ 3、素数 ≤ 13 的列表，没有反例。
