# 02 · Erdos1052：v₂(p^e + 1) ≤ (e 奇 ? v₂(p+1) : 1)

**未编译。**

## 步骤
- ID：`Erdos1052.erdos_1052.R3.H2.R14.H2.R3.H3.R2.H3`（39 分，0 agent，GitHub open PR 1 个）
- 文件头：`import OMAReductions.R_Erdos1052_erdos_1052_R3_H2_R14_H2_R3_H3_R2`
- 目标：`OMA.R_Erdos1052_erdos_1052_R3_H2_R14_H2_R3_H3_R2.H3`

```lean
def H3 : Prop :=
  ∀ p e : ℕ, 0 < e → padicValNat 2 (p ^ e + 1) ≤
    if Odd e then padicValNat 2 (p + 1) else 1
```

祖先链 R3 → R3.H2.R14 → R3.H2.R14.H2.R3 → …R3.H3.R2 都没有可用引理（`anc.py` 输出为空），自带全部证明。注意：p 没有假设是素数，也没有假设是奇数。

## 数学证明
1. **p 偶**：e > 0，p^e 偶，p^e+1 奇，v₂ = 0 ≤ 右边。
2. **p 奇，e 偶**：e = 2j，p^e = (p^j)²，p^j = 2s+1，平方 +1 = 4(s²+s) + 2，不被 4 整除，所以 v₂ ≤ 1。
3. **p 奇，e = 2k+1 奇**：记 v = v₂(p+1)。p = 2t+1。
   p^e + 1 − (p+1) = p·((p²)^k − 1)，而 (p² − 1) | ((p²)^k − 1)，p² − 1 = (p+1)(p−1) = (p+1)·2t。
   2^v | p+1、2 | 2t ⇒ 2^(v+1) | p² − 1 ⇒ 2^(v+1) | p^e + 1 − (p+1)。
   若 2^(v+1) | p^e + 1，则 2^(v+1) | p+1，与 v 的定义矛盾。所以 v₂(p^e+1) ≤ v。∎

（只需要不等式，不必证等式，避免了 LTE。）

## Mathlib 引理（本地核对）
| 引理 | 位置 |
|---|---|
| `padicValNat.eq_zero_of_not_dvd` | `NumberTheory/Padics/PadicVal/Basic.lean:80`：`(h : ¬p ∣ n) : padicValNat p n = 0` |
| `padicValNat_dvd_iff_le` | 同文件 `:427`：`[Fact p.Prime] {a n} (ha : a ≠ 0) : p ^ n ∣ a ↔ n ≤ padicValNat p a` |
| `pow_succ_padicValNat_not_dvd` | 同文件 `:441`：`[Fact p.Prime] (hn : n ≠ 0) : ¬p ^ (padicValNat p n + 1) ∣ n` |
| `pow_padicValNat_dvd` | `Data/Nat/MaxPowDiv.lean:136`：`p ^ padicValNat p n ∣ n` |
| `sub_dvd_pow_sub_pow` | `Algebra/Ring/GeomSum.lean:310`：`(x y : R) (n : ℕ) : x - y ∣ x ^ n - y ^ n`（交换环，用在 ℤ） |
| `Even.pow_of_ne_zero` | `Algebra/Ring/Parity.lean:97` |
| `Odd.pow` | `Algebra/Ring/Parity.lean:148` |
| `Nat.even_add_one` | `Algebra/Group/Nat/Even.lean:47`：`Even (n + 1) ↔ ¬Even n` |
| `Nat.even_or_odd` | core/Mathlib 标准 |

## 路线 A（ℤ 中做整除，再转回 ℕ）

```lean
import OMAReductions.R_Erdos1052_erdos_1052_R3_H2_R14_H2_R3_H3_R2

theorem OMA.solution : OMA.R_Erdos1052_erdos_1052_R3_H2_R14_H2_R3_H3_R2.H3 := by
  intro p e he
  haveI : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  rcases Nat.even_or_odd p with hp | hp
  · have hnd : ¬ 2 ∣ p ^ e + 1 := by
      rw [← even_iff_two_dvd, Nat.even_add_one, not_not]
      exact hp.pow_of_ne_zero (by omega)
    rw [padicValNat.eq_zero_of_not_dvd hnd]
    exact Nat.zero_le _
  split_ifs with ho
  · obtain ⟨k, rfl⟩ := ho
    obtain ⟨t, rfl⟩ := hp
    by_contra hlt
    push_neg at hlt
    have h1 : 2 ^ (padicValNat 2 (2 * t + 1 + 1) + 1) ∣ (2 * t + 1) ^ (2 * k + 1) + 1 :=
      (padicValNat_dvd_iff_le (by positivity)).2 hlt
    have h2 : 2 ^ padicValNat 2 (2 * t + 1 + 1) ∣ 2 * t + 1 + 1 := pow_padicValNat_dvd
    have h3 : (2 : ℤ) ^ (padicValNat 2 (2 * t + 1 + 1) + 1) ∣
        ((2 * t + 1 : ℤ)) ^ (2 * k + 1) + 1 - (2 * t + 1 + 1) := by
      have hA : (2 * t + 1 : ℤ) ^ 2 - 1 ∣ ((2 * t + 1 : ℤ) ^ 2) ^ k - 1 := by
        simpa using sub_dvd_pow_sub_pow ((2 * t + 1 : ℤ) ^ 2) 1 k
      have hB : (2 : ℤ) ^ (padicValNat 2 (2 * t + 1 + 1) + 1) ∣ (2 * t + 1 : ℤ) ^ 2 - 1 := by
        have e1 : (2 * t + 1 : ℤ) ^ 2 - 1 = (2 * t + 1 + 1) * (2 * t) := by ring
        rw [e1, pow_succ]
        exact mul_dvd_mul (by exact_mod_cast h2) (dvd_mul_right 2 _)
      have e2 : ((2 * t + 1 : ℤ)) ^ (2 * k + 1) + 1 - (2 * t + 1 + 1) =
          (2 * t + 1) * (((2 * t + 1 : ℤ) ^ 2) ^ k - 1) := by ring
      rw [e2]
      exact dvd_mul_of_dvd_right (hB.trans hA) _
    have h4 : (2 : ℤ) ^ (padicValNat 2 (2 * t + 1 + 1) + 1) ∣ 2 * t + 1 + 1 := by
      have h1' : (2 : ℤ) ^ (padicValNat 2 (2 * t + 1 + 1) + 1) ∣
          ((2 * t + 1 : ℤ)) ^ (2 * k + 1) + 1 := by exact_mod_cast h1
      have := dvd_sub h1' h3
      rwa [sub_sub_cancel] at this
    have h5 : 2 ^ (padicValNat 2 (2 * t + 1 + 1) + 1) ∣ 2 * t + 1 + 1 := by exact_mod_cast h4
    exact pow_succ_padicValNat_not_dvd (by omega) h5
  · have hE : Even e := Nat.not_odd_iff_even.1 ho
    obtain ⟨j, rfl⟩ := hE
    obtain ⟨s, hs⟩ : Odd (p ^ j) := hp.pow
    by_contra hlt
    push_neg at hlt
    have h1 : 2 ^ 2 ∣ p ^ (j + j) + 1 := (padicValNat_dvd_iff_le (by positivity)).2 hlt
    rw [pow_add, hs] at h1
    have e3 : (2 * s + 1) * (2 * s + 1) + 1 = 2 ^ 2 * (s * s + s) + 2 := by ring
    rw [e3] at h1
    have := (Nat.dvd_add_right (dvd_mul_right (2 ^ 2) (s * s + s))).1 h1
    norm_num at this
```

要点：
- `hlt : padicValNat 2 (2*t+1+1) < padicValNat 2 (…^(2k+1)+1)` 即 `… + 1 ≤ …`（`Nat.lt` 定义上就是 `succ ≤`），可以直接喂给 `padicValNat_dvd_iff_le … .2`。偶数分支同理 `1 < v` 即 `2 ≤ v`。
- `hp : Even p` 在第一分支用完；第二、三分支里 `hp : Odd p`。`split_ifs` 在第一个 `rcases` 分支**之后**做（第一分支直接证 `0 ≤ if …`）。

## 路线 B（对 k 归纳，不用 `sub_dvd_pow_sub_pow`）

只替换奇数分支里 `h3` 的证明（其余同路线 A）。记 `x = (2*t+1 : ℤ)`，`D = 2^(v+1)`。关键恒等式
x^(2(k+1)+1) − x = x²·(x^(2k+1) − x) + x·(x² − 1)。

```lean
    have hB : (2 : ℤ) ^ (padicValNat 2 (2 * t + 1 + 1) + 1) ∣ (2 * t + 1 : ℤ) ^ 2 - 1 := by
      have e1 : (2 * t + 1 : ℤ) ^ 2 - 1 = (2 * t + 1 + 1) * (2 * t) := by ring
      rw [e1, pow_succ]
      exact mul_dvd_mul (by exact_mod_cast h2) (dvd_mul_right 2 _)
    have hI : ∀ m : ℕ, (2 : ℤ) ^ (padicValNat 2 (2 * t + 1 + 1) + 1) ∣
        (2 * t + 1 : ℤ) ^ (2 * m + 1) - (2 * t + 1) := by
      intro m
      induction m with
      | zero => simp
      | succ m ih =>
        have e4 : (2 * t + 1 : ℤ) ^ (2 * (m + 1) + 1) - (2 * t + 1) =
            (2 * t + 1) ^ 2 * ((2 * t + 1) ^ (2 * m + 1) - (2 * t + 1)) +
            (2 * t + 1) * ((2 * t + 1) ^ 2 - 1) := by ring
        rw [e4]
        exact dvd_add (dvd_mul_of_dvd_right ih _) (dvd_mul_of_dvd_right hB _)
    have h3 : (2 : ℤ) ^ (padicValNat 2 (2 * t + 1 + 1) + 1) ∣
        ((2 * t + 1 : ℤ)) ^ (2 * k + 1) + 1 - (2 * t + 1 + 1) := by
      have e5 : ((2 * t + 1 : ℤ)) ^ (2 * k + 1) + 1 - (2 * t + 1 + 1) =
          (2 * t + 1 : ℤ) ^ (2 * k + 1) - (2 * t + 1) := by ring
      rw [e5]; exact hI k
```

路线 B 完全避开 `sub_dvd_pow_sub_pow` 的 simpa 形状问题，代价是多约 250 字符。`zero` 分支：目标 `D ∣ x^(2*0+1) - x`，simp 化为 `D ∣ 0` ✓（`pow_one`、`sub_self`、`dvd_zero`）。

**另一个想到但放弃的思路**：`Odd.nat_add_dvd_pow_add_pow`（`Algebra/Ring/GeomSum.lean:347`）给出 p+1 | p^e+1，但商 S 的奇偶性要回到 `geom_sum₂` 才能确定，比 A/B 都长，不推荐。

## 失败点预测
1. `simpa using sub_dvd_pow_sub_pow ((2*t+1:ℤ)^2) 1 k`：simp 会把 `1 ^ k` 化为 1 ✓，但也可能把 `((2t+1)^2)^k` 改写成 `(2t+1)^(2*k)`（`← pow_mul` 不是 simp 引理，应不会）。若 simpa 改形导致不匹配，改为 `have := sub_dvd_pow_sub_pow ((2*t+1:ℤ)^2) 1 k; rwa [one_pow] at this`。
2. `exact_mod_cast h2`（ℕ 的 `2 ^ v ∣ 2*t+1+1` → ℤ 的同式）：需要 `Nat.cast_pow`、`Nat.cast_add`、`Int.natCast_dvd_natCast`，都是 norm_cast 引理 ✓。目标在 ℤ 里写的是 `(2:ℤ)^v ∣ 2*t+1+1`，其中 t 被自动 cast ✓。
3. `ring` 证 `e2`：指数含变量 k（`(…)^(2*k+1)` 与 `((…)^2)^k`），Mathlib 的 `ring` 支持变量指数的 `pow_add`/`pow_mul` 归一化 ✓。
4. 偶数分支最后 `norm_num at this`：`this : 2 ^ 2 ∣ 2`，norm_num 用 `Nat.dvd_iff_mod_eq_zero` 判定为 False 并关闭目标 ✓（若不行用 `omega`，因为 `2^2` 已是字面量可能需先 `norm_num`）。
5. `positivity` 证 `(2*t+1)^(2*k+1)+1 ≠ 0`：positivity 支持 `≠ 0` 目标 ✓。

## 预估 prooflen
≈ 1500–1700（路线 A）。

## 信心
**B+**（数学 A；Lean 有 5 个中等风险点，都给了替代写法）。

## 对抗式自审（B 档，必做）
- **反例搜索**：用脚本穷举 p ≤ 200、e ≤ 12 检查 `v2(p^e+1) ≤ (odd e ? v2(p+1) : 1)`，**无反例**（见 `_work/check_v2.py` 输出）。p = 0：`0^e + 1 = 1`，v₂ = 0 ✓；p = 1：2，v₂ = 1，e 奇时右边 v₂(2) = 1 ✓。
- **奇数分支的 t**：`obtain ⟨t, rfl⟩ := hp` 之后 p 被替换成 `2*t+1`，目标里 `padicValNat 2 (p+1)` 变成 `padicValNat 2 (2*t+1+1)` ✓，所以 h1/h2/h5 的写法与目标字面一致。
- **`pow_succ_padicValNat_not_dvd (by omega)`**：需要 `2*t+1+1 ≠ 0` ✓。
- 发现并修正的问题：初稿在偶数分支用 `omega` 直接处理 `2 ^ 2 ∣ 4*(s*s+s)+2`，omega 对 `s*s` 非线性项不可靠，已改成 `Nat.dvd_add_right` + `norm_num`。
