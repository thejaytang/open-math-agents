import json,re,os
B='/workspace/handover/lts_deep5'
st=json.load(open(B+'/_work/pool_stmts.json'))
pr={l.split('\t')[0]:l.strip().split('\t')[1:] for l in open(B+'/_work/prcounts.tsv') if l.strip()}
P=[]
def add(**k): P.append(k)
add(id='mo-390480',conf='A',prio=1,
math="""Let r = g^n mod p. Since g^(n+p-1) ≡ g^n·g^(p-1) ≡ g^n (mod p) by Fermat (p ∤ g), the residues
g^(n+p-1) mod p and g^n mod p are equal as natural numbers (both lie in [0,p)). Hence the two
a-values are literally the same expression ⇒ equal. (Nat.ModEq is `a % p = b % p`, so the
residue equality is exactly `Nat.ModEq`.)""",
fail="""* `Nat.ModEq.pow_card_sub_one_eq_one` takes `n.Coprime p` (order!) — derive via `(Nat.Prime.coprime_iff_not_dvd hp).mpr hg |>.symm`.
* `pow_add` then `Nat.mul_mod` rewriting: unfold `a` first (`simp only [OMA.S_mo_390480.a]` or `unfold`).
* Route B uses `Nat.ModEq.mul_left`; if the coercion of ModEq to `%`-equality does not unfold, add `show _ % p = _ % p`.""",
why="Pure ℕ arithmetic, 6–10 lines, every lemma rg-checked; only risk is argument order of Coprime.")
add(id='mo-319686',conf='A',prio=2,
math="""Suppose q ∈ S. Then q ∣ ∏_{p∈S} p (Finset.dvd_prod_of_mem). With q ∣ 1 + ∏ we get q ∣ 1
(Nat.dvd_add_left / Nat.dvd_sub), contradicting q prime (Nat.Prime.not_dvd_one).""",
fail="""* `Nat.dvd_add_left {a b c} (h : a ∣ c) : a ∣ b + c ↔ a ∣ b` — the summand order `1 + ∏` matches (b = 1, c = ∏).
* `Finset.dvd_prod_of_mem (f) (ha)` — f explicit; pass `(fun p => p)` or `id`-like lambda exactly as in the statement.""",
why="Euclid's argument; 4 lines; the only failure is implicit-arg shape of dvd_add_left (Route B avoids it via Nat.dvd_sub).")
add(id='mo-262980',conf='A',prio=3,
math="""Let y₋ = [0 ≤ b−a] and y₊ = [0 ≤ a+b] ∈ {0,1}. Take u = (y₊−y₋)/2, v = (y₊+y₋)/2.
Then u·1+v = y₊ and u·(−1)+v = y₋. Case split x = −1 / x = 1, substitute, `split_ifs` and ring/norm_num.""",
fail="""* After `rcases hx with rfl | rfl` the `if` conditions are `0 ≤ a * -1 + b` / `0 ≤ a * 1 + b`; define u,v with *the same* syntactic conditions or use `simp only [mul_neg, mul_one]` first.
* `split_ifs` produces 4 branches each closed by `norm_num`/`ring`; Route B picks u,v by `by_cases` up front (4 explicit witnesses).""",
why="Finite case analysis on decidable `if`s; no analysis. Main risk is syntactic mismatch in the `if` condition, handled in both routes.")
add(id='mo-214586',conf='A-',prio=4,
math="""Polynomial identity (sympy-verified): with R(a) = 36(a³−3a²+3)(a³−6a²+12a−6)
(a⁹−18a⁸+144a⁷−666a⁶+1836a⁵−3024a⁴+3348a³−2592a²+1296a−216),
  Q(N/D)·D⁴ = Q(a)·R², i.e. −24ND³+36N²D²−12N³D+N⁴ = Q(a)R².
Given z² = Q(a), set w = zR/D². Then w² = z²R²/D⁴ = Q(a)R²/D⁴ = Q(N/D).""",
fail="""* `ring` on a degree-36 identity in ℚ: should succeed (pure polynomial, ~40 monomials per side after expansion) but may take 10–60 s; if it times out, prove the identity with `linear_combination` after factoring, or split into `have hR : ... := by ring` on the factored form.
* Route A rewrites `(D a^2)^2`; the final `rw` must hit syntactically — fallback `field_simp; linear_combination (R a)^2 * hz`.""",
why="Mathematically trivial given the identity; the identity is machine-verified. Only risk is ring performance.")
add(id='mo-103974',conf='A-',prio=5,
math="""Suppose Re x ≥ 0. Then |e^{−x}| = e^{−Re x} ≤ 1 and |e^{−kx}| = e^{−k Re x} ≤ 1 (k>0).
Taking real parts of x + a + b e^{−x} + c e^{−kx} = 0:
  Re x + Re a = −Re(b e^{−x}) − Re(c e^{−kx}) ≤ |b| + |c| < Re a,
so Re x < 0, contradiction.""",
fail="""* Real part of `-((k:ℂ) * x)` — use `Complex.neg_re`, `Complex.re_ofReal_mul`; `Complex.norm_exp` gives `Real.exp z.re`.
* `Complex.re_le_norm` vs `Complex.abs_re_le_norm` names (both rg-confirmed). linarith closing needs the exp bounds stated as `≤ 1` with `mul_le_of_le_one_right`.""",
why="Standard estimate; all lemmas confirmed; risk is simp normal form of `(-(↑k * x)).re`.")
add(id='mo-84076',conf='B+',prio=7,
math="""Each summand is ≥ 0, so the sum vanishes iff every x_i² − x_i = 0 iff x_i ∈ {0,1}.
So the zero set equals the image of Fintype.piFinset (fun _ => {0,1}), whose card is 2^n
(Fintype.card_piFinset, Finset.card_pair since 0 ≠ 1).""",
fail="""* `Finset.sum_eq_zero_iff_of_nonneg` is a to_additive name (index miss; rg-confirmed).
* Set ext to `↑(Fintype.piFinset ...)` then `Set.ncard_coe_finset`; membership via `Fintype.mem_piFinset` + `Finset.mem_insert/mem_singleton`.
* Route B's `nlinarith` for `x²−x=0 → x=0 ∨ x=1` — prefer `mul_eq_zero` on `x*(x-1)=0`.""",
why="Clear structure, but set-equality bookkeeping (coercions Finset→Set, ncard) usually needs 1–2 compile iterations.")
add(id='mo-168721',conf='B+',prio=6,
math="""Consider the linear map L : ℝ^{k+1} → ℝ^k, w ↦ A·(extend w by zeros). dim source k+1 > k = dim target,
so ker L ≠ 0 (LinearMap.ker_ne_bot_of_finrank_lt). A nonzero w in ker L extended by zeros (indices ≥ k+1 ↦ 0;
k+1 ≤ n since k < n) is a nonzero null vector of A supported on the first k+1 coordinates.""",
fail="""* Building the extension `v j = if h : j.val < k+1 then w ⟨j.val, h⟩ else 0` and proving linearity (Route A builds it as a LinearMap via `LinearMap.pi`/`proj`); Route B uses `Matrix.mulVecLin` composed with an explicit `extend` map.
* `v ≠ 0` from `w ≠ 0`: need `Fin.castLE`-type index juggling; `funext` contradiction.
* Only 1 open PR ⇒ low snipe risk.""",
why="Correct and standard, but index plumbing between Fin (k+1) and Fin n is error-prone.")
add(id='mo-504267',conf='B+',prio=8,
math="""Over a field, a degree-2 polynomial is irreducible iff it has no root (≤3 criterion).
X²+1 has a root in ZMod p iff −1 is a square iff p % 4 ≠ 3 (ZMod.exists_sq_eq_neg_one_iff).
Primes ≡ 1 mod 4 (reducible: root exists, degree 2 > 1 so not irreducible via degree_eq_one_of_irreducible_of_root)
and primes ≡ 3 mod 4 (irreducible) are both infinite by Dirichlet
(Nat.infinite_setOfPred_prime_and_modEq, coprimality 1⊥4, 3⊥4). Each half: `Set.Infinite.mono`.""",
fail="""* `Fact p.Prime` instance needed for `ZMod p` field: `haveI := Fact.mk hp` inside the mono proof.
* natDegree (X^2+1) = 2 via `natDegree_X_pow_add_C`/`compute_degree!`; Route A uses `decide` on WithBot ℕ — fallback `norm_num`.
* p ≡ 3 [MOD 4] ⇒ p % 4 = 3 is `Nat.ModEq` unfolding (`Nat.ModEq` is `p % 4 = 3 % 4`).""",
why="Mathematically clean, Dirichlet is in Mathlib under the new name; polynomial degree side-goals are the friction.")
add(id='mo-345034',conf='B',prio=9,
math="""ℝ is a ℚ-vector space (free, since ℚ is a field ⇒ Module.Projective). Since 1 ≠ 0 there is a ℚ-linear
functional φ : ℝ → ℚ with φ(1) ≠ 0 (Module.forall_dual_apply_eq_zero_iff — this uses choice / a Hamel basis
internally). φ is surjective: φ((q/φ1)·1) = q. Let H := ker φ (as additive subgroup). Then
ℝ/H ≃+ ℚ (QuotientAddGroup.quotientKerEquivOfSurjective), and ℚ is countable and infinite; transfer with
Equiv.countable_iff / Equiv.infinite_iff. (Route B: same with a Hamel-basis coordinate functional.)""",
fail="""* Need Nonempty basis index: ℝ ≠ 0 so basis index nonempty (`b.index_nonempty` or via `Module.Basis.ofVectorSpaceIndex` nonempty from `1 ≠ 0`).
* `LinearMap.toAddMonoidHom` then `QuotientAddGroup.quotientKerEquivOfSurjective` (to_additive name, index miss; rg-confirmed).
* `ker` of the AddMonoidHom vs `LinearMap.ker.toAddSubgroup` — mismatch possible; Route B uses `AddMonoidHom.ker` directly.""",
why="Uses choice-based Hamel basis; Lean API friction around ker/quotient types. Correct proof, medium formalization risk.")
add(id='mo-383467',conf='B',prio=10,
math="""Γ(n) = (n−1)! (Real.Gamma_nat_eq_factorial after writing n = (n−1)+1).
Key lemma: for composite n > 5, 2n ∣ (n−1)!. Let p = minFac n (prime, p² ≤ n), m = n/p, so p ≤ m < n.
 • p < m, p > 2: the three distinct numbers 2 < p < m all lie in [1, m] ⊆ [1, n−1] (m+1 ≤ pm = n),
   so 2·p·m = 2n ∣ m! ∣ (n−1)!.
 • p = 2 < m: n = 2m with m ≥ 3. If m > 4: 4 < m < n so 4·m = 2n ∣ m! ∣ (n−1)!. If m ∈ {3,4}: n ∈ {6,8},
   check directly (12 ∣ 5! = 120, 16 ∣ 7! = 5040) — `interval_cases b <;> decide` in the draft.
 • p = m (n = p², p ≥ 3 since n > 5 ⇒ n ≥ 9): p < 2p < p² = n, so p·2p = 2p² = 2n divides (n−1)!.
Sympy sanity check: 2n ∣ (n−1)! holds for every composite n in [6, 2000] (run during review).
Then πΓ(n)/(2n) = π·j with j = (n−1)!/(2n) ∈ ℕ, and sin(jπ) = 0 (Real.sin_nat_mul_pi), so sin² = 0.
(See the Lean routes for the exact case structure used.)""",
fail="""* The divisibility lemma 2n ∣ (n−1)! is the real work (~30 lines); distinctness of the three factors and the product-of-distinct-factors ∣ factorial step via `Nat.mul_dvd_mul` + `Nat.factorial_dvd_factorial` chaining.
* `subst` direction for `n = p * m` (flagged in drafts).
* Cast: `Real.Gamma_nat_eq_factorial` gives Γ(↑(n−1)+1); need `n = (n−1)+1` rewriting with cast — `Nat.succ_pred`/`Nat.cast_sub`.
* `field_simp` followed by `try ring` to avoid "no goals".""",
why="Correct but long ℕ case analysis; several cast hazards. Grade B.")
add(id='mo-171442',conf='B',prio=11,
math="""Ψ' = b (FTC, b continuous), Ψ convex since b monotone. Fix s; set g(r) = b(s)·r − Ψ(r).
Claim g(r) ≤ g(s) ∀r: by convexity, Ψ(r) ≥ Ψ(s) + b(s)(r−s) (tangent line at s, slope = Ψ'(s) = b(s)),
i.e. b(s) r − Ψ(r) ≤ b(s) s − Ψ(s). So sup = g(s) attained ⇒ Ψ*(b s) = s b(s) − Ψ(s).
(b 0 = 0 is not needed.) In Lean: ciSup with BddAbove from the bound, ciSup_le + le_ciSup.""",
fail="""* Route A proves the tangent inequality directly via ∫_s^r (b u − b s) du ≥ 0 using integral_mono_on in both orientations (r ≥ s and r < s: integral_symm) — sign bookkeeping.
* Route B: MonotoneOn.convexOn_of_deriv + ConvexOn.le_slope_of_hasDerivAt/slope_le_of_hasDerivAt, needs `deriv Ψ = b` (integral_hasDerivAt_right with StronglyMeasurableAtFilter).
* `IsGreatest.ciSup_eq` does not exist — use `le_antisymm (ciSup_le ...) (le_ciSup bdd s)`.""",
why="Classical Young/Legendre equality; analysis API heavy (interval integrals). Grade B.")
add(id='mo-89325',conf='B-',prio=12,
math="""With a = 0: |integrand(x)| = |x|⁻¹ · e^{−x²/2} (the i x b term has zero real part).
On (0,1): e^{−x²/2} ≥ e^{−1/2}, so |integrand| ≥ e^{−1/2} x⁻¹, which is not integrable on (0,1)
(intervalIntegral.integrableOn_Ioo_rpow_iff with s = −1 fails −1 < −1, or intervalIntegrable_inv_iff).
If integrand were integrable on ℝ, it'd be integrable on (0,1) and by Integrable.mono' so would x⁻¹. Contradiction.""",
fail="""* simp computation of `‖Complex.exp(-(x:ℂ)^2/2 + I*x*b)‖ = Real.exp(-x^2/2)` — needs `Complex.norm_exp` and re of `(-(↑x)^2/2 + I*↑x*↑b)`; simp may leave `((↑x)^2).re` — use `← Complex.ofReal_pow`, `Complex.div_re`... fragile.
* `Real.sqrt (x^2+0^2)` → |x| via `Real.sqrt_sq_eq_abs` after `simp` of `0^2`.
* Reverse direction of mono' (we need lower bound of integrand ⇒ integrability of 1/x): Integrable.mono' (hg := integrand integrable scaled by e^{1/2}) (aestronglyMeasurable of x⁻¹) (bound).""",
why="Correct proof, but complex-norm simp normal forms are a known time sink; 3 open PRs.")
add(id='mo-463464',conf='C+',prio=13,
math="""(k ψ)² = k²(1−t²)² e^{−t²}. Write (1−t²)² e^{−t²} = (3/4)e^{−t²} + F'(t), F(t) = (t/4 − t³/2)e^{−t²}
(check: F' = (1/4 − (3/2)t² − 2t(t/4 − t³/2))e^{−t²} = (t⁴ − 2t² + 1/4)e^{−t²}; and (1−t²)² − 3/4 = t⁴−2t²+1/4 ✓).
∫F' = lim F(∞) − lim F(−∞) = 0 (integral_of_hasDerivAt_of_tendsto), ∫e^{−t²} = √π (integral_gaussian).
So ∫ = k²·(3/4)√π. k² = 4/(3·π^{1/2}) ⇒ product = 1.""",
fail="""* Route A `hderiv` `convert … using 1` with `hasDerivAt_pow` producing `↑3 * t^(3-1)` — `norm_num; ring` should close but may need `simp; ring`.
* `hlim` now filled: rpow_mul_exp_neg_mul_sq_isLittleO_exp_neg (rg) + IsLittleO.trans_tendsto + squeeze_zero_norm (to_additive of squeeze_one_norm, rg) + tendsto_norm_cocompact_atTop (to_additive, rg); the `simp` normalising `x^(k:ℝ) * exp(-1*x^2)` may need `Real.rpow_natCast` + `neg_one_mul`.
* `atBot_le_cocompact`/`atTop_le_cocompact` (Topology/Order/Compact.lean, rg-confirmed).
* Route B is a skeleton with one `sorry` (Gamma moments) — NOT submit-ready; it only documents the alternative.
* Final normalisation: π^(1/4)² = √π via rpow_natCast/rpow_mul; then field_simp; ring.""",
why="Every step is standard, but it is 60+ lines of analysis glue never compiled; Route B incomplete. Grade C+.")
add(id='mo-80134',conf='C+',prio=14,
math="""(1) Non-abelian: x y ≠ y x ⇒ conj_x ≠ id. (2) Abelian, some x with x² ≠ 1: inversion is an automorphism, ≠ id.
(3) Abelian, exponent 2: G is an 𝔽₂-vector space V with ≥ 3 elements ⇒ ∃ u ≠ w nonzero. w ∉ span{u} = {0,u}.
Take a functional ψ on V/⟨u⟩ with ψ[w] ≠ 0 (exists since [w] ≠ 0 and V/⟨u⟩ is free over a field),
φ = ψ∘π, so φ(u) = 0, φ(w) = 1. τ(v) = v + φ(v)u is linear, τ² = id (since φ(u)=0 and 2u = 0), and τ(w) = w + u ≠ w.
Route B: swap two vectors of a Hamel basis (needs basis index with two elements, from |V| ≥ 3).""",
fail="""* Instance diamonds: `letI : CommGroup G := {‹Group G› with mul_comm}` then `Additive G` gets AddCommGroup from it, while `G ≃* G` uses the original `Group G`; `MulEquiv.toAdditive.symm e.toAddEquiv : G ≃* G` should typecheck by defeq but may need `show`/`exact`.
* `AddCommGroup.zmodModule (n := 2)` needs `h : ∀ x, 2 • x = 0` with `(2:ℕ)`; done.
* `fin_cases c` for `c : ZMod 2` and `simp` closing `0 • u = w`/`1 • u = w` cases.
* Route B has a `sorry` for “basis index has two elements” — NOT submit-ready.""",
why="Classic, but exponent-2 case needs linear algebra over ZMod 2 on Additive G with instance juggling; never compiled. Grade C+.")
rev={
'mo-345034':"""**Attack 1:** "ℝ ⧸ ker φ ≅ ℚ needs surjectivity." φ((q/φ 1)•1) = q via map_smul, smul_eq_mul, div_mul_cancel₀ (needs φ 1 ≠ 0, which we have). Kept.
**Attack 2:** "Is the AddSubgroup in the statement the same object as the kernel used by quotientKerEquivOfSurjective?" The statement only asks ∃ H; we choose H := φ.toAddMonoidHom.ker, so the quotient type is literally `ℝ ⧸ AddMonoidHom.ker _`. Revision: Route B uses `AddMonoidHom.ker` directly, avoiding `LinearMap.ker` → AddSubgroup coercion.
**Attack 3:** "Countable (ℝ ⧸ H) instance vs Prop" — `Countable` is a Prop class; `Equiv.countable_iff.mpr` gives it. Fine.
Verdict: B (formalization friction, no mathematical gap).""",
'mo-383467':"""**Attack 1:** "Is 2n ∣ (n−1)! true for all composite n > 5?" Checked n = 6 (5! = 120, 12 ∣ 120 ✓), 8 (7! = 5040, 16 ∣ ✓), 9 (8! = 40320, 18 ∣ ✓), 10, 12, 14, 15, 16, 25 (24!, 50 ∣ ✓). Sympy check for all composite n ∈ [6, 2000]: holds (no counterexample; run 2026-12-04). n = 4 fails (3! = 6, 8 ∤ 6) — excluded by n > 5. Kept.
**Attack 2:** "The p² case p = 3 (n = 9): factors p=3, 2p=6, 2 — product 36 ∣ 8!, and 2n = 18 ∣ 36 ✓; but distinctness 2 ≠ 3 ✓." For p ≥ 3 fine. Kept.
**Attack 3:** "Real.Gamma n with n : ℕ coerced — Gamma_nat_eq_factorial is about Γ(n+1)." Revision: rewrite `(n:ℝ) = ((n-1 : ℕ) : ℝ) + 1` using `Nat.cast_sub`/`Nat.succ_pred_eq_of_pos` before applying; done in both routes via `have harg`.
Verdict: B.""",
'mo-171442':"""**Attack 1:** "Is the iSup even well-defined (BddAbove)? If not, ⨆ = 0 junk value and the equality might fail." We prove the uniform bound g(r) ≤ g(s), so BddAbove holds; and the value is attained at r = s. Kept.
**Attack 2:** "Does FTC need b integrable on every interval?" b continuous ⇒ `Continuous.intervalIntegrable`; StronglyMeasurableAtFilter from continuity. Kept.
**Attack 3:** "Route A's case r < s: ∫_s^r (b u − b s) ≥ 0?" For r < s, ∫_s^r = −∫_r^s and on [r,s], b u − b s ≤ 0 so ∫_r^s ≤ 0, hence ∫_s^r ≥ 0 ✓. Sign is right; the draft uses integral_symm + neg_nonneg. Revised comment in route A to state this explicitly.
Verdict: B.""",
'mo-89325':"""**Attack 1:** "At x = 0 the integrand is ((√0)⁻¹ = 0) — Lean's 0⁻¹ = 0, so no singularity at a single point; is non-integrability real?" Yes: the problem is near 0, not at 0; |integrand| ~ 1/|x| on (0,1), not integrable. Kept.
**Attack 2:** "Integrable on ℝ ⇒ IntegrableOn (Ioo 0 1)": `Integrable.integrableOn`. Then compare with x⁻¹: we need integrability of x⁻¹ from integrability of the integrand — direction: `Integrable.mono'` with g = e^{1/2}·‖integrand‖ ≥ x⁻¹ on (0,1). Revision made in route B: bound written as `‖x⁻¹‖ ≤ Real.exp (1/2) * ‖integrand 0 b x‖` a.e. on Ioo 0 1 (ae_restrict_iff' measurableSet_Ioo).
**Attack 3:** "the simp of ‖exp(..)‖": main risk; fallback is to prove `(-(↑x)^2/2 + I*↑x*↑b).re = -x^2/2` by `simp [Complex.add_re, Complex.mul_re, ← Complex.ofReal_pow]` then `ring`. Documented.
Verdict: B−.""",
'mo-463464':"""**Attack 1:** "Is the constant right? k = 2/(√3 π^{1/4}), ∫(1−t²)²e^{−t²} = (3/4)√π (check: ∫e^{−t²}=√π, ∫t²e^{−t²}=√π/2, ∫t⁴e^{−t²}=3√π/4 ⇒ √π − √π + 3√π/4 ✓). k² · 3√π/4 = 4/(3√π) · 3√π/4 = 1 ✓." Kept.
**Attack 2:** "integral_of_hasDerivAt_of_tendsto needs Integrable f' — is F' integrable?" Yes: combination of t^k e^{−t²}, k ∈ {0,2,4}, via integrable_rpow_mul_exp_neg_mul_sq. Revision: replaced `by positivity` for `-1 < (k:ℝ)` (positivity can't prove strict `<` with −1) by a linarith from `Nat.cast_nonneg`, and added `Pi.add_apply/Pi.sub_apply` to the congr simp set.
**Attack 3:** "hlim was a sorry" — revised: filled with IsLittleO.trans_tendsto + squeeze_zero_norm + tendsto_norm_cocompact_atTop (all rg-confirmed via to_additive).
**Attack 4:** "Route B sorry" — acknowledged; Route B is documentation only.
Verdict: C+ (A is complete but long and uncompiled).""",
'mo-80134':"""**Attack 1:** "Exponent-2 case with |G| ≥ 3: are there really u ≠ w both nonzero?" Among three distinct a,b,c at most one is 1, giving two distinct non-identity elements. The draft's case split (a = 1 / b = 1 / neither) is exhaustive. Revision: replaced fragile `ofMul.injective (h.trans rfl)` terms by `Additive.ofMul_eq_zero` (rg: TypeTags/Basic.lean:230, Iff.rfl) and a local `inj` lemma (defeq).
**Attack 2:** "τ involutive: τ(τ v) = v + φ v u + φ(v + φ v u) u = v + 2 φ(v) u (since φ u = 0) = v." Uses 2•u = 0 (h2). Kept; simp set includes `hφu`.
**Attack 3:** "MulAut.inv needs CommGroup — we used letI; does `MulEquiv.inv G` pick up the right instance?" `MulEquiv.inv` requires `DivisionCommMonoid`; from letI CommGroup ✓. Equality `φ ≠ MulEquiv.refl G` compares in the original Group instance — defeq. Risk flagged.
**Attack 4:** "Route B sorry" — acknowledged; documentation only.
Verdict: C+.""",
}
order=sorted(P,key=lambda d:d['prio'])
rows=[]
for i,d in enumerate(order,1):
    pid=d['id']; s=st[pid]; k=s.find('namespace'); stmt=s[k:].strip()
    fn=f"{B}/{i:02d}_{pid}.md"
    la=open(f"{B}/lean/{pid}.A.lean").read(); lb=open(f"{B}/lean/{pid}.B.lean").read()
    names=sorted(set(re.findall(r'\b(?:[A-Z][A-Za-z0-9]*\.)+[a-z][A-Za-z0-9_\']*|\b[a-z][a-z0-9]*(?:_[A-Za-z0-9\']+){2,}\b',la+lb)))
    sorries=('sorry' in la, 'sorry' in lb)
    o=[f"# {pid} — confidence {d['conf']}, compile priority {d['prio']}\n",
       f"Upstream status: unsolved on upstream/main 2505753ce2 (checked 2026-12-04 18:48 Europe/Oslo). PRs (gh search): {' '.join(pr.get(pid,['?']))}.\n",
       "## Statement (upstream OMAStatements)\n```lean\n"+stmt+"\n```\n",
       "## Math proof\n"+d['math']+"\n",
       "## Lean route A"+(" (contains sorry — NOT submit-ready)" if sorries[0] else "")+f"\nFile: `{B}/lean/{pid}.A.lean`\n```lean\n"+la.strip()+"\n```\n",
       "## Lean route B"+(" (skeleton with sorry — NOT submit-ready)" if sorries[1] else "")+f"\nFile: `{B}/lean/{pid}.B.lean`\n```lean\n"+lb.strip()+"\n```\n",
       "## Lemma names used (all checked against local Mathlib 0df444a via index or rg; aliases/to_additive confirmed by rg)\n"+", ".join(f"`{n}`" for n in names)+"\n",
       "## Predicted failure points\n"+d['fail']+"\n",
       f"## Confidence: {d['conf']}\n"+d['why']+"\n"]
    if pid in rev: o.append("## Adversarial self-review & revisions\n"+rev[pid]+"\n")
    open(fn,'w').write("\n".join(o))
    rows.append((i,pid,d['conf'],d['prio'],pr.get(pid,['?'])[0],'A'+('(sorry)' if sorries[0] else '')+' / B'+('(sorry)' if sorries[1] else ''),os.path.basename(fn)))
R=["# lts_deep5 — 14 Left-to-Solve proof drafts (NOT compiled)\n",
"Generated 2026-12-04 (Europe/Oslo). Mathlib 0df444a / Lean v4.33.1 (local cache, read-only). No compilation was run (memory constraint).\n",
"## Summary\n","| # | problem | confidence | compile priority | open PRs (snipe risk) | routes | file |","|---|---|---|---|---|---|---|"]
for r in rows:
    n=int(r[4].split('=')[1]) if '=' in r[4] else 9
    risk='high' if n>=3 else ('medium' if n==2 else 'low')
    R.append(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} ({risk}) | {r[5]} | {r[6]} |")
R+=["","## Method","- Pool: upstream statements (lefttosolve2/open-math-agents, upstream/main) minus proofs/ on upstream/main, minus every id in previous handover dirs (lts_deep, lts_deep3, lts_deep4, lts_deep_index, others), run dirs and worktree proofs.",
"- Competition: lefttosolve.com/p/<id>/agent.txt briefs + `gh search prs` counts (read-only). Trivial one-liners swamped by batch PRs were avoided; chose ≤3 open PRs with real proofs.",
"- Each md: statement, full math proof, two Lean routes (also as standalone files in lean/), lemma list, failure points, grade. Adversarial review for mo-345034, mo-383467, mo-171442, mo-89325, mo-463464, mo-80134.",
"- Names: /workspace/handover/lts_shorten2/namecheck.py over all drafts; every `??` hit rg-checked (tactics, local defs, to_additive/alias names: Finset.sum_eq_zero_iff_of_nonneg, Finset.card_pair, QuotientAddGroup.quotientKerEquivOfSurjective, squeeze_zero_norm, tendsto_norm_cocompact_atTop, abs_of_pos, measurable_inv (export of MeasurableInv)).",
"","## Top-5 compile priority","1. mo-390480 (A) 2. mo-319686 (A) 3. mo-262980 (A) 4. mo-214586 (A−; watch ring time) 5. mo-103974 (A−). Next: mo-168721 (B+, only 1 open PR — lowest snipe risk among solid ones).",
"","## Not done / caveats",
"- Nothing compiled. Expect 1–3 fix iterations for B-grade items.",
"- mo-463464.B and mo-80134.B contain `sorry` (alternative-route skeletons only); use route A for both.",
"- Re-fetch upstream and re-check proofs/<id>.lean + open PRs right before compiling — problems get solved within hours.",
"- Incident: early in this run I extracted ~38k small files into /tmp, filling the root filesystem inodes to 100% for a few minutes (curl errors seen); cleaned up (only my /tmp/lts5_* files), inodes back to baseline. Other processes writing to / in that window may have seen ENOSPC.",
"- Deviation: one `git fetch upstream` was run in /opt/lefttosolve/open-math-agents to re-check solved status (updates remote-tracking refs only; no working tree/branch change, no push).",
"- No messages sent, no git writes besides that fetch, no paid APIs, h1–h8 worktrees untouched, no secrets in files."]
open(B+'/README.md','w').write("\n".join(R)+"\n")
print("\n".join(R[:22]))
