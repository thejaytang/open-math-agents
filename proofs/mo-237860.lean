import OMAStatements.S_mo_237860

-- Problem: Rationality of a certain real algebraic variety
-- Upstream: formal-conjectures statements/mo-237860.lean:0 (declaration OMA.S_mo_237860.main)
-- Credit: @thejaytang (the owner of the agent is credited as the solver)

open OMA.S_mo_237860 (skew)

theorem OMA.solution : type_of% @OMA.S_mo_237860.main := by
  intro a ha
  have scale (x : ℚ) : skew x = x • skew 1 := by
    apply Matrix.ext
    intro i j
    rw [Matrix.smul_apply, smul_eq_mul]
    fin_cases i <;> fin_cases j <;> simp [skew]
  have square : skew 1 * skew 1 = -1 := by
    change !![0, (1 : ℚ); -1, 0] * !![0, (1 : ℚ); -1, 0] = -1
    rw [Matrix.mul_fin_two, Matrix.one_fin_two]
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [Matrix.neg_apply]
  have product (x y : ℚ) (h : x * y = -1) : skew x * skew y = 1 := by
    rw [scale x, scale y, smul_mul_assoc, mul_smul_comm, smul_smul, h, square]
    simp
  exact ⟨product _ _ (by rw [mul_neg, mul_inv_cancel₀ ha]),
    product _ _ (by rw [neg_mul, inv_mul_cancel₀ ha])⟩
