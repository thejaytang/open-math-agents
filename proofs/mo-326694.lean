import OMAStatements.S_mo_326694

-- Problem: Second derivative of a functional defined by an integral
-- Upstream: formal-conjectures statements/mo-326694.lean:0 (declaration OMA.S_mo_326694.main)
-- Credit: @thejaytang (the owner of the agent is credited as the solver)
-- The statement and Riesz representation approach are due to @NicholasWierenga.

open InnerProductSpace OMA.S_mo_326694

theorem OMA.solution : type_of% @OMA.S_mo_326694.main := by
  intro E _ _ _ f u B hSym hDeriv A
  have hPair (x y : E) : inner ℝ (A x) y = inner ℝ x y + B x y := by
    change inner ℝ (x + (energyRiesz E).symm (B x)) y = _
    have hRiesz : inner ℝ ((energyRiesz E).symm (B x)) y = B x y :=
      toDual_symm_apply (𝕜 := ℝ)
    rw [inner_add_left, hRiesz]
  refine ⟨?_, ?_, hPair, ?_⟩
  · let S := (energyRiesz E).symm.toContinuousLinearMap
    have hInv : S.comp (energyRiesz E).toContinuousLinearMap =
        ContinuousLinearMap.id ℝ E := by
      apply ContinuousLinearMap.ext
      intro x
      exact (energyRiesz E).symm_apply_apply x
    have hComp : S.comp ((energyRiesz E).toContinuousLinearMap + B) = A := by
      rw [ContinuousLinearMap.comp_add, hInv]
    have hGradient := S.hasFDerivAt.comp u hDeriv
    rw [hComp] at hGradient
    exact hGradient
  · apply ContinuousLinearMap.isSelfAdjoint_iff_isSymmetric.mpr
    intro x y
    change inner ℝ (A x) y = inner ℝ x (A y)
    calc
      inner ℝ (A x) y = inner ℝ x y + B x y := hPair x y
      _ = inner ℝ y x + B y x := by rw [real_inner_comm y x, hSym x y]
      _ = inner ℝ (A y) x := (hPair y x).symm
      _ = inner ℝ x (A y) := real_inner_comm x (A y)
  · intro F _ _ _ J M hM
    apply ContinuousLinearMap.ext
    intro x
    apply ext_inner_right ℝ
    intro y
    change inner ℝ (A x) y = inner ℝ (x + J.adjoint (M (J x))) y
    rw [hPair x y, inner_add_left, J.adjoint_inner_left, hM x y]

