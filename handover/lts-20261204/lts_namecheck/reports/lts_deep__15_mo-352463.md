# lts_deep/15_mo-352463.md

- 状态：open; rewritten
- 首次编译通过概率（推荐版本）：0.7
- 修订版：revised/lts_deep__15_mo-352463.lean
- 问题数：C(确定错误)=2  M(大概率错误)=1  L(风险/需编译确认)=0

**备注**：quotientQuotientEquivQuotient 的显式参数是 (N)(M)(h)（变量块；φ 没用到所以不纳入），见 QuotientGroup/Basic.lean:344。所需 Normal 实例：map_normal (:317)、Subgroup.sup_normal (Pointwise.lean:369)。

## 人工发现

| 级别 | 问题 | 修正 / 依据 |
|---|---|---|
| C | `map_mono` 缺少 `Subgroup.` 前缀（MISSING） | — |
| C | `simpa [sup_comm] using ?_` 不是合法证明（占位） | 用通用引理 k 对称地应用 |
| M | comapMk'OrderIso 加 simp 那段很可能失败 | 改用 Subgroup.map_sup (Algebra/Group/Subgroup/Map.lean:204) + QuotientGroup.map_mk'_self (QuotientGroup/Defs.lean:181) + bot_sup_eq |

## 自动名字检查（check.py）

共解析标识符 26 个：LOCAL-DOT=6, MISSING=1, NS=1, OK=16, OK-module=1, OK-repo=1

非 OK 项（NS = 命名空间或局部；MISSING 可能是跨块局部名误报，见人工结论）：

| 名字 | 状态 | 解析到 | 位置 | 建议 |
|---|---|---|---|---|
| QuotientGroup | NS | QuotientGroup |  |  |
| map_mono | MISSING |  |  | Lean.Order.PreservesSup.map_mono, MeasureTheory.OuterMeasure.map_mono, Measurabl |

## 修订代码

```lean
import OMAStatements.S_mo_352463
-- source: lts_deep/15_mo-352463.md block @30 (rewritten)
-- fix: map_mono needs Subgroup. prefix; simpa ... using ?_ is not a valid proof; comapMk OrderIso detour removed.
--      Key equation B.map (mk A) = (A ⊔ B).map (mk A) from Subgroup.map_sup + QuotientGroup.map_mk_self (Defs.lean:181) + bot_sup_eq;
--      iso chain: quotientMulEquivOfEq (Basic.lean:162), quotientQuotientEquivQuotient N M h (Basic.lean:344), sup_comm. Hypothesis X ⊓ Y = ⊥ unused.

open QuotientGroup

theorem OMA.solution : type_of% @OMA.S_mo_352463.main := by
  intro Z _ X Y _ _ _
  have k : ∀ (A B : Subgroup Z) [A.Normal], B.map (mk' A) = (A ⊔ B).map (mk' A) := by
    intro A B _
    rw [Subgroup.map_sup, map_mk'_self, bot_sup_eq]
  exact ⟨((quotientMulEquivOfEq (k X Y)).trans
      (quotientQuotientEquivQuotient X (X ⊔ Y) le_sup_left)).trans
    ((quotientMulEquivOfEq (sup_comm X Y)).trans
      ((quotientMulEquivOfEq (k Y X)).trans
        (quotientQuotientEquivQuotient Y (Y ⊔ X) le_sup_left)).symm)⟩
```

## 残余风险

- 未编译；所有 L 级条目都需编译确认。
- 提交前要重新检查 upstream proofs/ 和 open PR（解题/抢题风险），并走用户批准 + Gatekeeper 流程。
