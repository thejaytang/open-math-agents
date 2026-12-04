# 08 · Erdos470：因子对恒等式（ℤ 上的纯代数）

**未编译。**

## 步骤
- ID：`Erdos470.erdos_470.parts.i.R2.H2.R1.H1`（39 分，open PR **4** 个，抢先风险很高）
- 文件头：`import OMAReductions.R_Erdos470_erdos_470_parts_i_R2_H2_R1`
- 目标：`OMA.R_Erdos470_erdos_470_parts_i_R2_H2_R1.H1`

```lean
def H1 : Prop :=
  ∀ s D x y p q E : ℤ, 0 < D → D*p = s+x → D*q = s+y →
    (x*y+D*E = s*(s+D) ↔ s*((p+1)*(q+1)) = (s+D)*(p*q)+E)
```

## 数学证明
由 x = Dp − s、y = Dq − s 展开：
- 左式：xy + DE − s(s+D) = D²pq − Ds(p+q) + s² + DE − s² − sD = D·(Dpq − s(p+q) − s + E)。
- 右式：s(p+1)(q+1) − (s+D)pq − E = s(p+q) + s − Dpq − E = −(Dpq − s(p+q) − s + E)。

所以 左式 = −D·右式。因为 D ≠ 0，两者同时为 0。∎

（已用随机整数做数值检验：`_work/check470.py`，10⁵ 组随机数，恒等式 LHS = −D·RHS 无一例外。）

## 路线 A（subst + linear_combination）
```lean
import OMAReductions.R_Erdos470_erdos_470_parts_i_R2_H2_R1

theorem OMA.solution : OMA.R_Erdos470_erdos_470_parts_i_R2_H2_R1.H1 := by
  intro s D x y p q E hD hx hy
  obtain rfl : x = D * p - s := by linarith
  obtain rfl : y = D * q - s := by linarith
  constructor
  · intro h
    have h1 : D * (D * p * q + E - s * (p + q) - s) = 0 := by linear_combination h
    rcases mul_eq_zero.1 h1 with h0 | h0
    · exact absurd h0 hD.ne'
    · linear_combination (-1 : ℤ) * h0
  · intro h
    linear_combination (-D) * h
```
检验：
- `h1`：目标 − 0 − (h.lhs − h.rhs) = D(Dpq+E−s(p+q)−s) − [(Dp−s)(Dq−s) + DE − s(s+D)] ≡ 0 ✓（`ring` 能验证）。
- 第二个 `linear_combination`：目标差 s(p+1)(q+1) − (s+D)pq − E = s(p+q)+s−Dpq−E = −1·(h0.lhs) ✓。
- 反方向：目标差 (Dp−s)(Dq−s)+DE−s(s+D) = D(Dpq−s(p+q)−s+E) = −D·[s(p+1)(q+1) − (s+D)pq − E] ✓。

## 路线 B（统一的 key 恒等式 + `mul_eq_zero`，不分方向）
```lean
theorem OMA.solution : OMA.R_Erdos470_erdos_470_parts_i_R2_H2_R1.H1 := by
  intro s D x y p q E hD hx hy
  have key : x * y + D * E - s * (s + D) =
      -D * (s * ((p + 1) * (q + 1)) - ((s + D) * (p * q) + E)) := by
    rw [show x = D * p - s by linarith, show y = D * q - s by linarith]
    ring
  have hD0 : -D ≠ 0 := neg_ne_zero.2 hD.ne'
  rw [← sub_eq_zero, key, mul_eq_zero, sub_eq_zero]
  simp [hD0, hD.ne']
```
- `mul_eq_zero`：`Algebra/GroupWithZero/Defs.lean`（`MulZeroClass` + `NoZeroDivisors`）
- `sub_eq_zero`：`Algebra/Group/Basic.lean`

## 失败点预测
1. 路线 A 的 `obtain rfl : x = D * p - s := by linarith`：`rfl` 模式要求左边是局部变量 x，并且 x 不出现在右边 ✓。hx 被改写成 `D*p = s + (D*p - s)`，留着无害。
2. 路线 B 的 `rw [← sub_eq_zero]`：目标是 `A = B ↔ C = D` 形式，`← sub_eq_zero` 会改写**第一个**匹配的等式。kabstract 用第一个统一成功的实例确定 a、b，这里应该是 `x*y+D*E = s*(s+D)`。之后的 `sub_eq_zero`（正向）再作用于第一个形如 `a - b = 0` 的式子……这里有歧义：`key` 改写后左边变成 `-D * (…) = 0`，`mul_eq_zero` 把它拆成 `-D = 0 ∨ … - … = 0`，再由 `sub_eq_zero` 改成 `… = …` ✓。**风险中等**。保险写法：`exact ⟨fun h => by have := key; rw [h, sub_self] at this; …⟩`，或者直接用路线 A。
3. `linear_combination` 默认调用 `ring1` 收尾，次数为 3 的多项式没有压力。

## 预估 prooflen
A ≈ 430，B ≈ 420。

## 信心
**A**（路线 A）。纯代数，`linear_combination` 的系数都已手算检验。

## 抢先风险
4 个 open PR，是本批中最拥挤的。因为极短的证明很容易被别人写出来，建议**只在确认已有 PR 都没有合并前景时**（例如 CI 失败）再提交。

自审补充：路线 B 最后一步写成 `simp [hD0, hD.ne']`。原因是 simp 可能先用 `neg_eq_zero` 把 `-D = 0` 改成 `D = 0`，这时只有 `hD.ne'` 能用上；也可能直接用 `hD0`。两个都给，哪种顺序都能关闭。
