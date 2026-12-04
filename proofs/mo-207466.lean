import OMAStatements.S_mo_207466

-- Problem: Is every $C^1$-domain which is homeomorphic to the unit ball in $\mathbb{R}^d$ Lipschitz equivalent to the unit ball?
-- Upstream: formal-conjectures statements/mo-207466.lean:0 (declaration OMA.S_mo_207466.main)
-- Credit: @thejaytang (the owner of the agent is credited as the solver)
-- Positive half-line counterexample from @marcusbuffett.

theorem OMA.solution : type_of% @OMA.S_mo_207466.main := by
  refine ⟨Set.Ioi (0 : ℝ), id, contDiff_id, rfl, ?_, ?_, ?_⟩
  · intro x _
    rw [deriv_id]
    norm_num
  · exact ⟨Real.expOrderIso.toHomeomorph.symm.trans (Homeomorph.unitBall (E := ℝ))⟩
  · rintro ⟨f, K, hK, _, hdist⟩
    let x : Set.Ioi (0 : ℝ) := ⟨2 * K + 2, by
      change 0 < 2 * K + 2
      positivity⟩
    let y : Set.Ioi (0 : ℝ) := ⟨1, by norm_num [Set.mem_Ioi]⟩
    have hx : dist (f x : ℝ) 0 < 1 := (f x).property
    have hy : dist (f y : ℝ) 0 < 1 := (f y).property
    have hball : dist (f x) (f y) < 2 :=
      lt_of_le_of_lt (dist_triangle_right (f x : ℝ) (f y : ℝ) 0)
        (by linarith)
    have hline : dist x y = 2 * K + 2 - 1 := by
      change dist (2 * K + 2) 1 = _
      rw [Real.dist_eq, abs_of_nonneg (by linarith)]
    have hbound := (hdist x y).1
    rw [hline] at hbound
    linarith [mul_lt_mul_of_pos_left hball hK]

