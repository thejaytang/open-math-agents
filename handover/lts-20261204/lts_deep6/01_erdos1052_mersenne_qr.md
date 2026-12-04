# 01 · Erdos1052：模 8 余 7 的素数不整除 2^a+1（5 个步骤共用一个核心）

**全部未编译。** Mathlib 引理名都用 `rg` 在本地 checker 的 Mathlib（`/opt/lefttosolve/cache/fc-slot2/.lake/packages/mathlib/Mathlib`）核过，下文写 `file:line`。

## 覆盖的步骤（每个 39 分，简报“Agents on it now: 0”，GitHub open PR 数是 18:4x 查的）

| # | 步骤 ID | 陈述 | open PR |
|---|---|---|---|
| a | `Erdos1052.erdos_1052.R2.H2.R11.H2.R2.H1.R1.H1` | `∀ a p : ℕ, p.Prime → p ∣ 2^a+1 → ¬ 8 ∣ 1+p` | 2 |
| b | `Erdos1052.erdos_1052.R2.H2.R10.H2.R3.H1.R1.H1` | `∀ a p : ℕ, p.Prime → p ∣ 2^a+1 → (1+p).factorization 2 ≤ 2` | 1（另有 merged #174628，但其合并提交里没有该文件，见自审） |
| c | `Erdos1052.erdos_1052.R2.H2.R10.H1.R2.H1.R2.H1` | `∀ q a : ℕ, q.Prime → 3 < q → ordCompl[2] (q+1) = 1 → ¬ q ∣ 2^a+1` | 2 |
| d | `Erdos1052.erdos_1052.R2.H2.R6.H1.R1.H1.R2.H1` | `∀ p a : ℕ, p.Prime → p % 3 = 1 → p + 1 = 2 ^ (p + 1).log2 → ¬ p ∣ 2 ^ a + 1` | 2 |
| e | `Erdos1052.erdos_1052.R2.H2.R9.H2.R2.H1.R2.H1` | `∀ p : ℕ, p.Prime → p % 3 = 1 → ordCompl[2] (1+p) = 1 → ∀ a : ℕ, ¬ p ∣ 2^a+1` | 2 |

文件头（`tools/lint.py` 的 `module_of`：stem 中点号换下划线）：

| # | 第一行 | 目标 |
|---|---|---|
| a | `import OMAReductions.R_Erdos1052_erdos_1052_R2_H2_R11_H2_R2_H1_R1` | `OMA.R_Erdos1052_erdos_1052_R2_H2_R11_H2_R2_H1_R1.H1` |
| b | `import OMAReductions.R_Erdos1052_erdos_1052_R2_H2_R10_H2_R3_H1_R1` | `OMA.R_Erdos1052_erdos_1052_R2_H2_R10_H2_R3_H1_R1.H1` |
| c | `import OMAReductions.R_Erdos1052_erdos_1052_R2_H2_R10_H1_R2_H1_R2` | `OMA.R_Erdos1052_erdos_1052_R2_H2_R10_H1_R2_H1_R2.H1` |
| d | `import OMAReductions.R_Erdos1052_erdos_1052_R2_H2_R6_H1_R1_H1_R2` | `OMA.R_Erdos1052_erdos_1052_R2_H2_R6_H1_R1_H1_R2.H1` |
| e | `import OMAReductions.R_Erdos1052_erdos_1052_R2_H2_R9_H2_R2_H1_R2` | `OMA.R_Erdos1052_erdos_1052_R2_H2_R9_H2_R2_H1_R2.H1` |

祖先链里**没有**可直接引用的“2 是二次剩余”类引理（`rg exists_sq_eq_two|euler_criterion|legendreSym` 在 R2、R2.H2.R6/R9/R10/R11 全无命中），所以每个文件都要自带核心引理。

## 数学证明

**核心引理.** 设 p 为素数，p ≡ 7 (mod 8)，则对任意 a，p ∤ 2^a + 1。

证明：p ≡ 7 (mod 8) 时 2 是模 p 的二次剩余（第二补充律）。由 Euler 判别法 2^((p−1)/2) ≡ 1 (mod p)。记 m = (p−1)/2 = ⌊p/2⌋；p = 8t+7 时 m = 4t+3 为奇数。若 2^a ≡ −1，则
  2^(am) = (2^a)^m ≡ (−1)^m = −1，同时 2^(am) = (2^m)^a ≡ 1。
于是 −1 ≡ 1 (mod p)，即 p | 2，与 p ≥ 7 矛盾。∎（不需要 orderOf。）

**化归.**
- (a) 若 8 | 1+p 则 p ≡ 7 (mod 8)。
- (b) 若 (1+p) 的 2-进赋值 ≥ 3，则 8 | 1+p，回到 (a)。
- (c)(e) `ordCompl[2] (q+1) = 1` 即 q+1 = 2^f（`Nat.ordProj_mul_ordCompl_eq_self`）。q > 3 时 2^f ≥ 5，所以 f ≥ 3，8 | q+1。(e) 里 p % 3 = 1 且 p 素数 ⇒ p ≥ 7 > 3。
- (d) p+1 = 2^((p+1).log2) 直接给出 2 的幂形式；p % 3 = 1 且 p ≥ 2 ⇒ p ≥ 4 > 3。

注意 (d)(e) 里的 `p % 3 = 1` 是必要的：p = 3 时 3 | 2^1+1，但 3+1 = 4 = 2^2 不含 8。我们的化归只用它推出 p > 3。

## 用到的 Mathlib 引理（本地核对）

| 引理 | 位置 | 形状 |
|---|---|---|
| `ZMod.exists_sq_eq_two_iff` | `NumberTheory/LegendreSymbol/QuadraticReciprocity.lean:74` | `[Fact p.Prime] (hp : p ≠ 2) : IsSquare (2 : ZMod p) ↔ p % 8 = 1 ∨ p % 8 = 7`（p 隐式） |
| `ZMod.euler_criterion` | `NumberTheory/LegendreSymbol/Basic.lean:62` | `(p) [Fact p.Prime] {a : ZMod p} (ha : a ≠ 0) : IsSquare a ↔ a ^ (p / 2) = 1`（p **显式**，见同文件 `variable (p : ℕ) [Fact p.Prime]` 第 46 行） |
| `ZMod.pow_card_sub_one_eq_one` | `FieldTheory/Finite/Basic.lean:608` | `{a : ZMod p} (ha : a ≠ 0) : a ^ (p - 1) = 1` |
| `ZMod.natCast_eq_zero_iff` | `Data/ZMod/Basic.lean:519` | `(a b : ℕ) : (a : ZMod b) = 0 ↔ b ∣ a` |
| `ZMod.neg_one_ne_one` | `Data/ZMod/Basic.lean:953` | `{n} [Fact (2 < n)] : (-1 : ZMod n) ≠ 1` |
| `Odd.neg_one_pow` | `Algebra/Ring/Parity.lean:193` | `Odd n → (-1)^n = -1` |
| `eq_neg_of_add_eq_zero_left` | `Algebra/Group/Defs.lean:1207`（`eq_inv_of_mul_eq_one_left` 的 to_additive） | `a + b = 0 → a = -b` |
| `Nat.ordProj_mul_ordCompl_eq_self` | `Data/Nat/Factorization/Basic.lean:115` | `(n p : ℕ) : ordProj[p] n * ordCompl[p] n = n` |
| `ordCompl[p] n` 记号 | `Data/Nat/Factorization/Defs.lean:294` | `n / ordProj[p] n`（全局 notation，无需 open） |
| `Nat.Prime.pow_dvd_iff_le_factorization` | `Data/Nat/Factorization/Basic.lean:164` | `{p k n} (pp : p.Prime) (hn : n ≠ 0) : p ^ k ∣ n ↔ k ≤ n.factorization p` |
| `Nat.pow_le_pow_right` | qr7_core `Init/Data/Nat/Basic.lean:808` | `(hx : n > 0) {i j} : i ≤ j → n^i ≤ n^j` |
| `pow_dvd_pow` | `Algebra/Divisibility/Basic.lean:185` | `(a) (h : m ≤ n) : a ^ m ∣ a ^ n` |

## 路线 A（Euler 判别法，主推）

共享部分（五个文件都放在 `OMA.solution` 之前）：

```lean
private lemma qr7_core {p a : ℕ} (hp : p.Prime) (h7 : p % 8 = 7) (hd : p ∣ 2 ^ a + 1) : False := by
  haveI := Fact.mk hp
  have h2 : (2 : ZMod p) ≠ 0 := by
    intro h
    have h' : ((2 : ℕ) : ZMod p) = 0 := by exact_mod_cast h
    rw [ZMod.natCast_eq_zero_iff] at h'
    have := Nat.le_of_dvd two_pos h'
    omega
  have he : (2 : ZMod p) ^ (p / 2) = 1 :=
    (ZMod.euler_criterion p h2).1 ((ZMod.exists_sq_eq_two_iff (by omega)).2 (Or.inr h7))
  rw [← ZMod.natCast_eq_zero_iff] at hd
  push_cast at hd
  have ha : (2 : ZMod p) ^ a = -1 := eq_neg_of_add_eq_zero_left hd
  have hodd : Odd (p / 2) := ⟨p / 8 * 2 + 1, by omega⟩
  have h1 : ((2 : ZMod p) ^ a) ^ (p / 2) = ((2 : ZMod p) ^ (p / 2)) ^ a := by
    rw [← pow_mul, ← pow_mul, Nat.mul_comm]
  rw [ha, he, hodd.neg_one_pow, one_pow] at h1
  haveI : Fact (2 < p) := ⟨by omega⟩
  exact ZMod.neg_one_ne_one h1

-- 仅 (c)(d)(e) 需要：q + 1 = 2 ^ f 且 q > 3 推出 q % 8 = 7
private lemma qr7_mod8 {q f : ℕ} (h : q + 1 = 2 ^ f) (hq : 3 < q) : q % 8 = 7 := by
  rcases Nat.lt_or_ge f 3 with hf | hf
  · have : 2 ^ f ≤ 4 := (Nat.pow_le_pow_right (by norm_num) (by omega : f ≤ 2)).trans (by norm_num)
    omega
  · have h8 : 8 ∣ 2 ^ f := by simpa using pow_dvd_pow 2 hf
    omega
```

各步骤的 `OMA.solution`：

```lean
-- (a)
theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R2_H2_R11_H2_R2_H1_R1.H1 := by
  intro a p hp hd h8
  exact qr7_core hp (by omega) hd

-- (b)
theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R2_H2_R10_H2_R3_H1_R1.H1 := by
  intro a p hp hd
  by_contra h
  have h8 : 8 ∣ 1 + p := by
    simpa using (Nat.Prime.pow_dvd_iff_le_factorization (k := 3) Nat.prime_two
      (by omega : 1 + p ≠ 0)).2 (by omega)
  exact qr7_core hp (by omega) hd

-- (c)
theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R2_H2_R10_H1_R2_H1_R2.H1 := by
  intro q a hq h3 ho hd
  have e := Nat.ordProj_mul_ordCompl_eq_self (q + 1) 2
  rw [ho, mul_one] at e
  exact qr7_core hq (qr7_mod8 e.symm h3) hd

-- (d)
theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R2_H2_R6_H1_R1_H1_R2.H1 := by
  intro p a hp h3 hpow hd
  exact qr7_core hp (qr7_mod8 hpow (by have := hp.two_le; omega)) hd

-- (e)
theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R2_H2_R9_H2_R2_H1_R2.H1 := by
  intro p hp h3 ho a hd
  have e := Nat.ordProj_mul_ordCompl_eq_self (1 + p) 2
  rw [ho, mul_one] at e
  exact qr7_core hp (qr7_mod8 (by omega) (by have := hp.two_le; omega)) hd
```

(a)(b) 不需要 `qr7_mod8`，复制时删掉，能缩短约 230 字符。(e) 里 `e : 2 ^ (1+p).factorization 2 = 1 + p`，`qr7_mod8` 要 `p + 1 = 2 ^ f`，`by omega` 负责把 `1 + p` 换成 `p + 1`（`2 ^ …` 被 omega 当作原子，两边同一原子）。

## 路线 B（显式平方根 + Fermat，不用 Euler 判别法）

只替换 `qr7_core` 里 `he` 的来源：

```lean
  have he : (2 : ZMod p) ^ (p / 2) = 1 := by
    obtain ⟨y, hy⟩ := (ZMod.exists_sq_eq_two_iff (by omega)).2 (Or.inr h7)
    have hy0 : y ≠ 0 := by rintro rfl; simp at hy; exact h2 hy
    rw [hy, ← sq, ← pow_mul]
    have : 2 * (p / 2) = p - 1 := by omega
    rw [this]
    exact ZMod.pow_card_sub_one_eq_one hy0
```

`IsSquare r` 展开为 `∃ y, r = y * y`，所以 `hy : 2 = y * y`。`rw [hy]` 会把目标里**所有** `(2 : ZMod p)` 换掉，包括指数里吗？不会：指数 `p / 2` 是 ℕ 里的 2，类型不同，不会被改写。`hy0` 那一行：y = 0 时 `hy : 2 = 0 * 0`，`simp at hy` 变成 `hy : (2 : ZMod p) = 0`（也可能直接被 simp 用 `two_ne_zero` 之类关闭——若关闭则 `exact h2 hy` 报 no goals，届时删掉 `; exact h2 hy`）。

路线 B 比 A 长约 150 字符，只在 `euler_criterion` 的参数显式/隐式和预期不符时备用。

## 失败点预测

1. `ZMod.euler_criterion p h2`：p 显式（已核 `variable (p : ℕ)`）。若 checker 的 Mathlib 把它改成隐式，删掉 `p`。
2. `push_cast at hd`：期望得到 `(2 : ZMod p) ^ a + 1 = 0`。若得到 `1 + 2 ^ a = 0` 的顺序（不会，`Nat.cast_add` 保持顺序），改用 `eq_neg_of_add_eq_zero_right`。
3. `h1` 的 `rw [← pow_mul, ← pow_mul, Nat.mul_comm]`：第二次 `← pow_mul` 若因第一次已把两边都改写而失败，改成 `by rw [← pow_mul, ← pow_mul, mul_comm]` 或 `by ring`。
4. `qr7_mod8` 里 `omega` 处理 `2 ^ f`：作为原子处理，没问题；`by norm_num : 2 ^ 2 ≤ 4` 若 `Nat.pow_le_pow_right` 的结果是 `2 ^ f ≤ 2 ^ 2`，`.trans (by norm_num)` 的目标是 `2 ^ 2 ≤ 4`，norm_num 可证。
5. (b) 里 `simpa using …`：simp 把 `2 ^ 3` 化成 `8` ✓；`by omega` 要证 `3 ≤ (1 + p).factorization 2`，来自 `h : ¬ (1+p).factorization 2 ≤ 2` ✓。
6. (c) `rw [ho, mul_one] at e`：`e : 2 ^ (q+1).factorization 2 * ordCompl[2] (q+1) = q + 1`，`ordCompl[2] (q+1)` 与 `ho` 左边语法一致（都是记号展开 `(q+1) / 2 ^ (q+1).factorization 2`）✓。

## 预估 prooflen
(a) ≈ 520，(b) ≈ 640，(c)(d)(e) ≈ 760–820（含 `qr7_mod8`）。

## 信心
- 数学：A（经典的二次剩余第二补充律论证）。
- Lean：**A−**（核心 15 行，所有引理名已核；风险集中在第 3 点的改写细节，都有一行替代）。

## 对抗式自审（本组虽是 A−，因为 5 个步骤共用，额外做一次）
- **会不会 `p / 2` 不是 (p−1)/2？** ℕ 除法向下取整，p 奇数时 p/2 = (p−1)/2 ✓。`hodd` 的见证 `p/8*2+1`：p = 8t+7 时 p/2 = 4t+3 = 2(2t+1)+1，p/8 = t ✓，omega 可证。
- **Fact 实例冲突？** `haveI := Fact.mk hp` 之后再 `haveI : Fact (2 < p)` 是不同的类，不冲突 ✓。
- **p = 2 的边界**：h7 排除 ✓；`exists_sq_eq_two_iff` 需要 `p ≠ 2`，`by omega` 由 h7 给出 ✓。
- **(d) 的 `(p + 1).log2`**：`Nat.log2`，我们完全不展开它，只把 `hpow : p + 1 = 2 ^ (p+1).log2` 当作 `q + 1 = 2 ^ f` 用（f := (p+1).log2）✓。
- **(b) 的 merged 命中（19:0x 已复查）**：`gh pr view 174628` 显示这是一个 9 文件的 batch PR，2026-12-03 01:36（Oslo 时间）合并。PR 文件列表里有 `proofs/Erdos1052.erdos_1052.R2.H2.R10.H2.R3.H1.R1.H1.lean`，但合并提交 `fb88ce80` 的树里**没有**这个文件（`git ls-tree fb88ce80` 为空），而该提交是 upstream/main 的祖先。由此推断：合并机器人在批处理时把这个文件过滤掉了（可能是编译、lint 或重复检查没通过），所以该步骤仍未解决（upstream/main 上没有 proof 文件，`steps_unsolved` 也把它列为未解决）。**风险**：这说明已经有人写过这一步的证明，只是没进主干；如果对方修好后重提，会和我们直接竞争。
## 命名说明（自审补充）
私有引理用 `qr7_core` / `qr7_mod8` 这类不常见的名字。原因：(c)(d)(e) 的祖先 R2.H2.R9/R10/R11 都是几千行的大文件，还在根命名空间里开了 `Core19181…` 一类命名空间。根命名空间里如果已有同名的公开声明，再声明同名 private 引理会报 “already declared”。已用 `rg` 在 `_work/red/Erdos1052.erdos_1052.R2*.lean` 中检查，没有名为 `qr7_core` 或 `qr7_mod8` 的声明。
