import Nearmiss.StepModel
import Nearmiss.L2_TauStar
import Nearmiss.L3_Cycle

/-!
# L5. The cycle closes at every τ > τ* (NOTE-3 §6.2), and a conditional wrapper for Theorem 6

Part 1 (no hypotheses). `cycle_exists_below`: for every τ > τ* there are exponents
(x, e = 3x − 1, β_A = 41/50, y, β_B = 1, r_A, s_A, r_B, s_B) such that the clustered step A satisfies every
condition of NOTE-3 (5.2) mapping (r_A, s_A) ↦ (r_B, s_B), the ordinary step B satisfies every condition of
NOTE-2 (1.2) mapping (r_B, s_B) ↦ (r_A, s_A), the seed conditions of NOTE-3 §6.5 hold, and τ(x, y) < τ.
This is the perturbation of NOTE-3 §6.2 made explicit: x ∈ [843/2500, x*), and with one η > 0,
  r_B = 2x/(2 − x) − η, y = (1 − r_B)/2 + η, r_A = 2y/(2 − y) − η, s_A = 1/(2 − y) − η, s_B = β_A/(2 − x) − η,
where η < (4x² − 31x + 10)/(6 − x) (= F(x) of §6.2) makes r_c = r_A − e > x.

Part 2 (conditional). `GapLadderInputs` packages, as explicit hypotheses, what the analytic lemmas supply in
exponent form (seed via von Koch + Brun–Titchmarsh; the clustered step via Lemma 3.1 = Lemma A, Proposition C2,
Lemma 4.2, Caro–Wei; the ordinary step via Lemma A, Corollary 5.3, Caro–Wei; and NOTE-2 (1.1)/§7 turning an
infinite tower of generations with fixed exponents into G(τ(x, y))). From these, `gap_above_tauStar` derives
G(τ) for every τ > τ* (which is G(τ*) in the note's ∀ε formulation). No axioms are added; the dependence on
the analytic inputs is only through the structure's fields.
-/

namespace Nearmiss

/-! ## Part 1: a box around the limit point where all non-active constraints hold -/

/-- If the six state exponents lie in a fixed box around the limit point of NOTE-3 §6.1 and the six
"active" inequalities hold strictly, then step A satisfies (5.2) and step B satisfies (1.2). -/
theorem feasible_of_box (x y rA sA rB sB : ℝ)
    (hx : 0.3371 ≤ x ∧ x ≤ 0.3374) (hy : 0.2970 ≤ y ∧ y ≤ 0.2974)
    (hrA : 0.3489 ≤ rA ∧ rA ≤ 0.3492) (hsA : 0.5871 ≤ sA ∧ sA ≤ 0.5875)
    (hrB : 0.4055 ≤ rB ∧ rB ≤ 0.4058) (hsB : 0.4930 ≤ sB ∧ sB ≤ 0.4934)
    (actA_r : rB < 2 * x / (2 - x)) (actA_s : sB < (41 / 50) / (2 - x))
    (actA_c : x < rA - (3 * x - 1))
    (actB_lemA : 1 - 2 * y < rB) (actB_r : rA < 2 * y / (2 - y)) (actB_s : sA < 1 / (2 - y)) :
    ClusteredOK x (41 / 50) (3 * x - 1) rA sA rB sB ∧ OrdinaryOK y 1 rB sB rA sA := by
  obtain ⟨hx1, hx2⟩ := hx; obtain ⟨hy1, hy2⟩ := hy; obtain ⟨hrA1, hrA2⟩ := hrA
  obtain ⟨hsA1, hsA2⟩ := hsA; obtain ⟨hrB1, hrB2⟩ := hrB; obtain ⟨hsB1, hsB2⟩ := hsB
  have h2x : 0 < 2 - x := by linarith
  have h2y : 0 < 2 - y := by linarith
  -- C_cl ≤ 2 r_c at step A
  have hC : Ccl rA sA x (41 / 50) (3 * x - 1) ≤ 2 * (rA - (3 * x - 1)) := by
    unfold Ccl
    refine max_le (max_le (max_le (max_le ?_ ?_) ?_) ?_) ?_ <;> linarith
  -- C ≤ 2 r_B at step B
  have hCB : Cord rB sB y 1 ≤ 2 * rB := by
    unfold Cord
    refine max_le (max_le ?_ ?_) ?_ <;> linarith
  refine ⟨⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, actA_s⟩,
          ⟨?_, ?_, actB_lemA, ?_, le_refl _, ?_, ?_, ?_, ?_⟩⟩
  all_goals try linarith
  · -- output of A ≥ 2x/(2 − x) > r_B
    refine lt_of_lt_of_le actA_r ?_
    exact div_le_div_of_nonneg_right (by linarith) h2x.le
  · refine lt_of_lt_of_le actB_r ?_
    exact div_le_div_of_nonneg_right (by linarith) h2y.le

/-- F(x) of NOTE-3 §6.2 in closed form: 2y₀/(2 − y₀) − (4x − 1) = (4x² − 31x + 10)/(6 − x),
with y₀ = (2 − 3x)/(2(2 − x)). -/
noncomputable def Fgap (x : ℝ) : ℝ := (4 * x ^ 2 - 31 * x + 10) / (6 - x)

lemma Fgap_pos (x : ℝ) (hx : x < xStar) : 0 < Fgap x := by
  have h := sqrt801_sq
  have hb := sqrt801_tight
  have hfac : 4 * x ^ 2 - 31 * x + 10 = 4 * (x - xStar) * (x - (31 + Real.sqrt 801) / 8) := by
    unfold xStar; ring_nf; rw [h]; ring
  have hxs := xStar_bounds
  unfold Fgap
  apply div_pos _ (by linarith)
  rw [hfac]
  have h1 : x - xStar < 0 := by linarith
  have h2 : x - (31 + Real.sqrt 801) / 8 < 0 := by linarith [hb.1]
  nlinarith

/-- The explicit perturbed cycle of NOTE-3 §6.2 (β_A = 41/50, β_B = 1, e = 3x − 1). -/
noncomputable def cyc_rB (x η : ℝ) : ℝ := 2 * x / (2 - x) - η
noncomputable def cyc_y (x η : ℝ) : ℝ := (1 - cyc_rB x η) / 2 + η
noncomputable def cyc_rA (x η : ℝ) : ℝ := 2 * cyc_y x η / (2 - cyc_y x η) - η
noncomputable def cyc_sA (x η : ℝ) : ℝ := 1 / (2 - cyc_y x η) - η
noncomputable def cyc_sB (x η : ℝ) : ℝ := (41 / 50) / (2 - x) - η

/-- The perturbed cycle is feasible for x ∈ [843/2500, x*) and 0 < η ≤ 10⁻⁵ with η < F(x), and its
state (r_A, s_A) meets the seed conditions of NOTE-3 §6.5. -/
theorem cyc_feasible (x η : ℝ) (hx1 : 843 / 2500 ≤ x) (hx2 : x < xStar)
    (hη0 : 0 < η) (hη1 : η ≤ 1e-5) (hηF : η < Fgap x) :
    (ClusteredOK x (41 / 50) (3 * x - 1) (cyc_rA x η) (cyc_sA x η) (cyc_rB x η) (cyc_sB x η) ∧
    OrdinaryOK (cyc_y x η) 1 (cyc_rB x η) (cyc_sB x η) (cyc_rA x η) (cyc_sA x η)) ∧
    (0 < cyc_rA x η ∧ 0 < cyc_sA x η ∧ 0 < (7 / 5) * cyc_sA x η - 4 / 5 ∧
      0 < 1 - cyc_sA x η - cyc_rA x η) := by
  have hxs := xStar_bounds
  have hx2' : x < 0.33726 := by linarith [hxs.2]
  have h2x : 0 < 2 - x := by linarith
  -- P = 2x/(2 − x)
  have hP1 : 0.40558 ≤ 2 * x / (2 - x) := by rw [le_div_iff₀ h2x]; linarith
  have hP2 : 2 * x / (2 - x) ≤ 0.40567 := by rw [div_le_iff₀ h2x]; linarith
  have hrB1 : 0.40557 ≤ cyc_rB x η := by unfold cyc_rB; linarith
  have hrB2 : cyc_rB x η ≤ 0.40567 := by unfold cyc_rB; linarith
  have hy1 : 0.297165 ≤ cyc_y x η := by unfold cyc_y; linarith
  have hy2 : cyc_y x η ≤ 0.297225 := by unfold cyc_y; linarith
  set y := cyc_y x η with hydef
  have h2y : 0 < 2 - y := by linarith
  have hQ1 : 0.34902 ≤ 2 * y / (2 - y) := by rw [le_div_iff₀ h2y]; linarith
  have hQ2 : 2 * y / (2 - y) ≤ 0.34911 := by rw [div_le_iff₀ h2y]; linarith
  have hR1 : 0.58725 ≤ 1 / (2 - y) := by rw [le_div_iff₀ h2y]; linarith
  have hR2 : 1 / (2 - y) ≤ 0.58728 := by rw [div_le_iff₀ h2y]; linarith
  have hS1 : 0.49314 ≤ (41 / 50) / (2 - x) := by rw [le_div_iff₀ h2x]; linarith
  have hS2 : (41 / 50) / (2 - x) ≤ 0.49317 := by rw [div_le_iff₀ h2x]; linarith
  -- r_c > x: y ≥ y₀ and t ↦ 2t/(2 − t) is increasing
  have hy0 : (2 - 3 * x) / (2 * (2 - x)) ≤ y := by
    have : y = (2 - 3 * x) / (2 * (2 - x)) + 3 * η / 2 := by
      rw [hydef]; unfold cyc_y cyc_rB; field_simp; ring
    rw [this]; linarith
  set y0 := (2 - 3 * x) / (2 * (2 - x)) with hy0def
  have hy0lt : y0 < 2 := by
    rw [hy0def, div_lt_iff₀ (by linarith)]; nlinarith
  have hmono : 2 * y0 / (2 - y0) ≤ 2 * y / (2 - y) := by
    rw [div_le_div_iff₀ (by linarith) h2y]; nlinarith
  have hclosed : 2 * y0 / (2 - y0) = 2 * (2 - 3 * x) / (6 - x) := by
    have h6 : (6 - x) ≠ 0 := by intro h; linarith
    have hne : 2 - y0 ≠ 0 := by linarith
    rw [div_eq_div_iff hne h6, hy0def]
    field_simp
    ring
  have hF : 2 * (2 - 3 * x) / (6 - x) - (4 * x - 1) = Fgap x := by
    unfold Fgap
    have h6 : (6 - x) ≠ 0 := by intro h; linarith
    field_simp
    ring
  have eA : cyc_rA x η = 2 * y / (2 - y) - η := by rw [hydef]; rfl
  have esA : cyc_sA x η = 1 / (2 - y) - η := by rw [hydef]; rfl
  have eB : cyc_rB x η = 2 * x / (2 - x) - η := rfl
  have esB : cyc_sB x η = (41 / 50) / (2 - x) - η := rfl
  have ey : 1 - 2 * y = cyc_rB x η - 2 * η := by rw [hydef]; unfold cyc_y; ring
  clear_value y y0
  refine ⟨?_, ?_⟩
  swap
  · rw [eA, esA]
    refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith
  refine feasible_of_box x y _ _ _ _ ⟨by linarith, by linarith⟩ ⟨by linarith, by linarith⟩
    ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_
  · rw [eA]; constructor <;> linarith
  · rw [esA]; constructor <;> linarith
  · rw [eB]; constructor <;> linarith
  · rw [esB]; constructor <;> linarith
  · rw [eB]; linarith
  · rw [esB]; linarith
  · rw [eA]; linarith
  · linarith
  · rw [eA]; linarith
  · rw [esA]; linarith

/-- The τ of the perturbed cycle: τ(x, y) ≤ τ* + (x* − x) + η. -/
theorem cyc_tau_le (x η : ℝ) (hx1 : 843 / 2500 ≤ x) (hx2 : x ≤ xStar) (hη0 : 0 ≤ η) :
    tau x (cyc_y x η) ≤ tauStar + (xStar - x) + η := by
  have hxs := xStar_bounds
  have h2x : 0 < 2 - x := by linarith
  have h3x : 0 < 3 - x := by linarith
  have h3s : 0 < 3 - xStar := by linarith [hxs.2]
  have e1 : tau x (cyc_y x η) = (2 - x) / (2 * (3 - x)) + 3 * η * (2 - x) / (2 * (3 - x)) := by
    unfold tau cyc_y cyc_rB; field_simp; ring
  have e2 : (2 - x) / (2 * (3 - x)) - tauStar
      = (xStar - x) / (2 * (3 - x) * (3 - xStar)) := by
    rw [← tauStar_eq_xStar]; field_simp; ring
  have b1 : (xStar - x) / (2 * (3 - x) * (3 - xStar)) ≤ xStar - x := by
    apply div_le_self (by linarith)
    nlinarith
  have b2 : 3 * η * (2 - x) / (2 * (3 - x)) ≤ η := by
    rw [div_le_iff₀ (by positivity)]; nlinarith
  linarith

/-- **The cycle closes at every τ > τ*** (NOTE-3 §6.2, exponent form, no hypotheses): there are exponents
for which step A meets (5.2), step B meets (1.2) of NOTE-2, the seed conditions of §6.5 hold, and
τ(x, y) < τ. -/
theorem cycle_exists_below (τ : ℝ) (hτ : tauStar < τ) :
    ∃ x y rA sA rB sB : ℝ,
      ClusteredOK x (41 / 50) (3 * x - 1) rA sA rB sB ∧ OrdinaryOK y 1 rB sB rA sA ∧
      (0 < rA ∧ 0 < sA ∧ 0 < (7 / 5) * sA - 4 / 5 ∧ 0 < 1 - sA - rA) ∧ tau x y < τ := by
  have hxs := xStar_bounds
  set ε := τ - tauStar with hε
  have hεpos : 0 < ε := by linarith
  set x := max (843 / 2500 : ℝ) (xStar - ε / 3) with hxdef
  have hx1 : (843 / 2500 : ℝ) ≤ x := le_max_left _ _
  have hx2 : x < xStar := max_lt (by linarith [hxs.1]) (by linarith)
  have hxε : xStar - x ≤ ε / 3 := by have := le_max_right (843 / 2500 : ℝ) (xStar - ε / 3); linarith
  have hF := Fgap_pos x hx2
  set η := min (min (Fgap x / 2) 1e-5) (ε / 3) with hηdef
  have hη0 : 0 < η := lt_min (lt_min (by linarith) (by norm_num)) (by linarith)
  have hη1 : η ≤ 1e-5 := le_trans (min_le_left _ _) (min_le_right _ _)
  have hηF : η < Fgap x := lt_of_le_of_lt (le_trans (min_le_left _ _) (min_le_left _ _)) (by linarith)
  have hηε : η ≤ ε / 3 := min_le_right _ _
  obtain ⟨⟨hA, hB⟩, hseed⟩ := cyc_feasible x η hx1 hx2 hη0 hη1 hηF
  refine ⟨x, cyc_y x η, cyc_rA x η, cyc_sA x η, cyc_rB x η, cyc_sB x η, hA, hB, hseed, ?_⟩
  have := cyc_tau_le x η hx1 hx2.le hη0.le
  linarith

/-! ## Part 2: the conditional wrapper -/

/-- The analytic inputs of NOTE-3 Theorem 6, as explicit hypotheses in exponent form.

`GenA n r s` (resp. `GenB n r s`) reads: "the n-th cycle of the construction has, before step A (resp. B),
a generation of ⌈V^r⌉ clean targets in [V, 2V] pairwise ≥ V^s apart, at a scale V that tends to ∞ with n".
`Gap τ` is G(τ) of NOTE-3 §0. Nothing about these predicates is assumed beyond the fields below. -/
structure GapLadderInputs where
  GenA : ℕ → ℝ → ℝ → Prop
  GenB : ℕ → ℝ → ℝ → Prop
  Gap : ℝ → Prop
  /-- NOTE-3 §6.5 (seed): von Koch (R1, RH) at h₀ = 3/5 and Brun–Titchmarsh (U4) give a first generation
  with exponents (r, s) whenever (7/5)s − 4/5 > 0 and 1 − s − r > 0. -/
  seed : ∀ r s : ℝ, 0 < r → 0 < s → 0 < (7 / 5) * s - 4 / 5 → 0 < 1 - s - r → GenA 0 r s
  /-- NOTE-3 §5 (clustered step): Lemma 3.1 (Lemma A, RH), the clustering pigeonhole, Proposition C2 (RH:
  Lemma C, Corollary C1, Lemma 4.2, Montgomery–Vaughan, Lindelöf) and Caro–Wei turn a generation (r, s)
  into one with exponents (r′, s′) whenever (5.2) holds. -/
  stepA : ∀ (n : ℕ) (x βA e r s r' s' : ℝ),
    ClusteredOK x βA e r s r' s' → GenA n r s → GenB n r' s'
  /-- NOTE-2 §1 (ordinary step, β ≥ 1): Lemma A, Corollary 5.3 (RH) and Caro–Wei, whenever (1.2) holds. -/
  stepB : ∀ (n : ℕ) (y βB r s r' s' : ℝ),
    OrdinaryOK y βB r s r' s' → GenB n r s → GenA (n + 1) r' s'
  /-- NOTE-2 (1.1) and §7, NOTE-3 §6.2 "Invariance and losses" and the end of the proof of Theorem 6: an
  infinite tower of generations of the period-2 cycle with windows (x, y) and fixed exponents gives
  infinitely many (P, Q) with 0 < D ≤ S^{τ(x,y) + o(1)}, i.e. G(τ(x, y)). -/
  ratio : ∀ x y βA e βB rA sA rB sB : ℝ,
    ClusteredOK x βA e rA sA rB sB → OrdinaryOK y βB rB sB rA sA →
    (∀ n, GenA n rA sA) → Gap (tau x y)
  /-- G is monotone: G(τ) and τ ≤ τ′ give G(τ′) (immediate from the definition). -/
  mono : ∀ τ τ' : ℝ, Gap τ → τ ≤ τ' → Gap τ'

/-- The exponent recursion closes: a closed cycle plus the seed gives a generation before every step A. -/
theorem GapLadderInputs.tower (I : GapLadderInputs) (x y βA e βB rA sA rB sB : ℝ)
    (hA : ClusteredOK x βA e rA sA rB sB) (hB : OrdinaryOK y βB rB sB rA sA)
    (h0 : I.GenA 0 rA sA) : ∀ n, I.GenA n rA sA := by
  intro n
  induction n with
  | zero => exact h0
  | succ k ih => exact I.stepB k y βB rB sB rA sA hB (I.stepA k x βA e rA sA rB sB hA ih)

/-- Conditional Theorem 6 at the rational instance: the inputs give G(1039284241/3328500000), an exponent
in (τ*, 5/16). -/
theorem gap_rational_instance (I : GapLadderInputs) : I.Gap (1039284241 / 3328500000) := by
  have h0 : I.GenA 0 RI.rA RI.sA :=
    I.seed _ _ (by norm_num [RI.rA]) (by norm_num [RI.sA]) (by norm_num [RI.sA])
      (by norm_num [RI.sA, RI.rA])
  have hg := I.ratio _ _ _ _ _ _ _ _ _ ri_stepA ri_stepB
    (I.tower _ _ _ _ _ _ _ _ _ ri_stepA ri_stepB h0)
  rwa [ri_tau] at hg

/-- **Conditional Theorem 6** (NOTE-3 §6, exponent form): the analytic inputs, packaged as
`GapLadderInputs`, give G(τ) for every τ > τ* = (87 − √801)/188. -/
theorem gap_above_tauStar (I : GapLadderInputs) (τ : ℝ) (hτ : tauStar < τ) : I.Gap τ := by
  obtain ⟨x, y, rA, sA, rB, sB, hA, hB, ⟨s1, s2, s3, s4⟩, hlt⟩ := cycle_exists_below τ hτ
  have h0 := I.seed rA sA s1 s2 s3 s4
  have hg := I.ratio _ _ _ _ _ _ _ _ _ hA hB (I.tower _ _ _ _ _ _ _ _ _ hA hB h0)
  exact I.mono _ _ hg hlt.le

end Nearmiss
