import OMAStatements.S_mo_285993

-- Problem: About the eigenvectors of a matrix related to a Cayley graph
-- Upstream: formal-conjectures statements/mo-285993.lean:0 (declaration OMA.S_mo_285993.main)
-- Credit: @thejaytang

open scoped BigOperators Classical
open OMA.S_mo_285993 (phi)

private theorem phi_eq_sum {G : Type*} [Group G] [Fintype G]
    (f : G → ℂ) (x : G) : phi G f x = ∑ g : G, f g := by
  change (∑ g : G, f (g⁻¹ * x)) = _
  exact ((Equiv.inv G).trans (Equiv.mulRight x)).sum_comp f

section

variable {G V : Type*} [Group G] [Fintype G] [AddCommGroup V] [Module ℂ V]
  (ρ : Representation ℂ G V)

private theorem sum_character_classes (rep : (K : ConjClasses G) → K.carrier) :
    (∑ g : G, ρ.character g) =
      ∑ K : ConjClasses G, (Fintype.card K.carrier : ℂ) * ρ.character (rep K) := by
  let classes : (Σ K : ConjClasses G, K.carrier) ≃ G :=
    (Equiv.sigmaCongrRight fun K =>
      Equiv.subtypeEquivRight fun g => ConjClasses.mem_carrier_iff_mk_eq).trans
      (Equiv.sigmaFiberEquiv ConjClasses.mk)
  calc
    (∑ g : G, ρ.character g) =
        ∑ a : (Σ K : ConjClasses G, K.carrier), ρ.character a.2 :=
      (classes.sum_comp ρ.character).symm
    _ = ∑ K : ConjClasses G, ∑ g : K.carrier, ρ.character g := Fintype.sum_sigma _
    _ = _ := by
      apply Finset.sum_congr rfl
      intro K _
      have h (g : K.carrier) : ρ.character g = ρ.character (rep K) := by
        have hg := ConjClasses.mem_carrier_iff_mk_eq.mp g.property
        have hr := ConjClasses.mem_carrier_iff_mk_eq.mp (rep K).property
        obtain ⟨t, ht⟩ := isConj_iff.mp (ConjClasses.mk_eq_mk_iff_isConj.mp (hg.trans hr.symm))
        rw [← ht, ρ.char_conj]
      simp only [h, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]

private theorem sum_character_mul [ρ.IsIrreducible] (x : G) :
    (∑ g : G, ρ.character g) * ρ.character x =
      (∑ g : G, ρ.character g) * ρ.character 1 := by
  let fixed : Subrepresentation ρ :=
    ⟨ρ.invariants, fun g _ hv => (hv g).symm ▸ hv⟩
  rcases eq_bot_or_eq_top fixed with h | h
  · have hsum : (∑ g : G, ρ g) = 0 := by
      ext v
      have hv : (∑ g : G, ρ g) v ∈ fixed := by
        change ∀ t : G, ρ t ((∑ g : G, ρ g) v) = (∑ g : G, ρ g) v
        intro t
        simp only [LinearMap.sum_apply, map_sum]
        simp_rw [← Module.End.mul_apply, ← map_mul]
        exact Equiv.sum_comp (Equiv.mulLeft t) (fun g : G => ρ g v)
      rw [h] at hv
      change (∑ g : G, ρ g) v ∈ (⊥ : Submodule ℂ V) at hv
      exact (Submodule.mem_bot ℂ).mp hv
    have htrace : (∑ g : G, ρ.character g) = 0 := by
      simp only [Representation.character, ← map_sum, hsum, map_zero]
    rw [htrace, zero_mul, zero_mul]
  · have hx : ρ x = 1 := by
      ext v
      have hv : v ∈ fixed := by
        rw [h]
        exact Submodule.mem_top
      exact hv x
    rw [Representation.character, hx, ← map_one ρ, ← Representation.character]

end

theorem OMA.solution : type_of% @OMA.S_mo_285993.main := by
  intro G V _ _ _ _ _ ρ _ rep
  dsimp only
  have : Nontrivial V := IsSimpleModule.nontrivial (MonoidAlgebra ℂ G) ρ.asModule
  have hχ : ρ.character 1 ≠ 0 := by
    rw [ρ.char_one]
    exact_mod_cast (Module.finrank_pos : 0 < Module.finrank ℂ V).ne'
  refine ⟨fun h => hχ (congrFun h 1), ?_, ?_⟩
  · have hcoeff :
        (∑ K : ConjClasses G, (Fintype.card K.carrier : ℂ) *
          ρ.character (rep K) / ρ.character 1) =
        (∑ g : G, ρ.character g) / ρ.character 1 := by
      rw [← Finset.sum_div, sum_character_classes ρ rep]
    funext x
    rw [hcoeff, phi_eq_sum, Pi.smul_apply, smul_eq_mul, div_mul_eq_mul_div]
    exact (eq_div_iff hχ).2 (sum_character_mul ρ x).symm
  · intro g h
    simp only [phi_eq_sum, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
    have hcard : (Fintype.card G : ℂ) ≠ 0 := by
      exact_mod_cast (Fintype.card_pos : 0 < Fintype.card G).ne'
    rw [← mul_assoc, div_mul_cancel₀ _ hcard]
