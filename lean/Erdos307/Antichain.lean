import Mathlib

/-!
# Antichain / no-family theorem for the coprime variant of Erdős #307

Extracted verbatim (statement and proof) from the working development's `Round10NoGo.lean`
(theorem `no_unbounded_family_coprime307`), so that it builds on Mathlib alone.

No fixed-size parametric family `(P(t), Q(t))` of positive integers, each component either
constant or tending to infinity (at least one tending to infinity), satisfies
`(∑ 1/p)(∑ 1/q) = 1` for infinitely many `t`.

The prime-variant statement ("no polynomial families", and its any-shape strengthening) is
V. Bonfioli's (`prop:nofamily`, github.com/ElVec1o/erdos307). This file is a Lean proof of a
version for arbitrary positive integers, i.e. for the coprime variant.
-/

namespace Erdos307

open Finset

/-- **Option (b) Fixed-Size Parametric Family No-Go:**
For any fixed sizes `k₁, k₂ : ℕ`, there is NO parametric family `(f, g)` (`f : Fin k₁ → ℕ → ℕ`,
`g : Fin k₂ → ℕ → ℕ`) of positive functions (each either constant or tending to `∞`, with at
least one component tending to `∞`) satisfying
`(∑ i, 1 / f i t) * (∑ j, 1 / g j t) = 1` for infinitely many `t : ℕ`. -/
theorem no_unbounded_family_coprime307 {k₁ k₂ : ℕ}
    (f : Fin k₁ → ℕ → ℕ) (g : Fin k₂ → ℕ → ℕ)
    (hfpos : ∀ i t, 0 < f i t) (hgpos : ∀ j t, 0 < g j t)
    (hfclass : ∀ i, (∃ c, ∀ t, f i t = c) ∨ Filter.Tendsto (f i) Filter.atTop Filter.atTop)
    (hgclass : ∀ j, (∃ c, ∀ t, g j t = c) ∨ Filter.Tendsto (g j) Filter.atTop Filter.atTop)
    (hunb : (∃ i, Filter.Tendsto (f i) Filter.atTop Filter.atTop) ∨
      (∃ j, Filter.Tendsto (g j) Filter.atTop Filter.atTop))
    (hinf : ∀ N : ℕ, ∃ t ≥ N,
      (∑ i : Fin k₁, (f i t : ℚ)⁻¹) * (∑ j : Fin k₂, (g j t : ℚ)⁻¹) = 1) : False := by
  classical
  let C₁ : Finset (Fin k₁) := Finset.univ.filter fun i => ∃ c, ∀ t, f i t = c
  let V₁ : Finset (Fin k₁) := Finset.univ.filter fun i => ¬ ∃ c, ∀ t, f i t = c
  let C₂ : Finset (Fin k₂) := Finset.univ.filter fun j => ∃ c, ∀ t, g j t = c
  let V₂ : Finset (Fin k₂) := Finset.univ.filter fun j => ¬ ∃ c, ∀ t, g j t = c
  have hCV1_disj : Disjoint C₁ V₁ := by
    rw [Finset.disjoint_left]; intro i h1 h2
    exact (Finset.mem_filter.1 h2).2 (Finset.mem_filter.1 h1).2
  have hCV1_union : C₁ ∪ V₁ = Finset.univ := by
    ext i; simp only [C₁, V₁, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and]; tauto
  have hCV2_disj : Disjoint C₂ V₂ := by
    rw [Finset.disjoint_left]; intro j h1 h2
    exact (Finset.mem_filter.1 h2).2 (Finset.mem_filter.1 h1).2
  have hCV2_union : C₂ ∪ V₂ = Finset.univ := by
    ext j; simp only [C₂, V₂, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and]; tauto
  have hC1_const : ∀ i ∈ C₁, ∀ t, f i t = f i 0 := fun i hi t => by
    obtain ⟨c, hc⟩ := (Finset.mem_filter.1 hi).2; rw [hc t, hc 0]
  have hC2_const : ∀ j ∈ C₂, ∀ t, g j t = g j 0 := fun j hj t => by
    obtain ⟨c, hc⟩ := (Finset.mem_filter.1 hj).2; rw [hc t, hc 0]
  have hV1_tend : ∀ i ∈ V₁, Filter.Tendsto (f i) Filter.atTop Filter.atTop := fun i hi => by
    rcases hfclass i with hc | ht
    · exact absurd hc (Finset.mem_filter.1 hi).2
    · exact ht
  have hV2_tend : ∀ j ∈ V₂, Filter.Tendsto (g j) Filter.atTop Filter.atTop := fun j hj => by
    rcases hgclass j with hc | ht
    · exact absurd hc (Finset.mem_filter.1 hj).2
    · exact ht
  have hV_ne : V₁.Nonempty ∨ V₂.Nonempty := by
    rcases hunb with ⟨i0, hi0⟩ | ⟨j0, hj0⟩
    · left
      refine ⟨i0, Finset.mem_filter.2 ⟨Finset.mem_univ _, ?_⟩⟩
      rintro ⟨c, hc⟩
      obtain ⟨t, ht⟩ := (Filter.tendsto_atTop.1 hi0 (c + 1)).exists
      have := hc t; omega
    · right
      refine ⟨j0, Finset.mem_filter.2 ⟨Finset.mem_univ _, ?_⟩⟩
      rintro ⟨c, hc⟩
      obtain ⟨t, ht⟩ := (Filter.tendsto_atTop.1 hj0 (c + 1)).exists
      have := hc t; omega
  set S₁ : ℚ := ∑ i ∈ C₁, (f i 0 : ℚ)⁻¹
  set S₂ : ℚ := ∑ j ∈ C₂, (g j 0 : ℚ)⁻¹
  have hS1_nn : 0 ≤ S₁ := Finset.sum_nonneg fun _ _ => by positivity
  have hS2_nn : 0 ≤ S₂ := Finset.sum_nonneg fun _ _ => by positivity
  have hsplit : ∀ t,
      (∑ i : Fin k₁, (f i t : ℚ)⁻¹) = S₁ + ∑ i ∈ V₁, (f i t : ℚ)⁻¹ ∧
      (∑ j : Fin k₂, (g j t : ℚ)⁻¹) = S₂ + ∑ j ∈ V₂, (g j t : ℚ)⁻¹ := by
    intro t
    refine ⟨?_, ?_⟩
    · rw [← hCV1_union, Finset.sum_union hCV1_disj]
      congr 1; exact Finset.sum_congr rfl fun i hi => by rw [hC1_const i hi t]
    · rw [← hCV2_union, Finset.sum_union hCV2_disj]
      congr 1; exact Finset.sum_congr rfl fun j hj => by rw [hC2_const j hj t]
  -- Prove S₁ * S₂ < 1 using one witness t0
  obtain ⟨t0, _, ht0⟩ := hinf 0
  have hS12_lt : S₁ * S₂ < 1 := by
    obtain ⟨hs1, hs2⟩ := hsplit t0
    set P0 := ∑ i : Fin k₁, (f i t0 : ℚ)⁻¹
    set Q0 := ∑ j : Fin k₂, (g j t0 : ℚ)⁻¹
    have hP0_pos : 0 < P0 := by
      by_contra hle; push Not at hle
      have hP0_nn : 0 ≤ P0 := Finset.sum_nonneg fun _ _ => by positivity
      have hP0_z : P0 = 0 := le_antisymm hle hP0_nn
      rw [hP0_z, zero_mul] at ht0; norm_num at ht0
    have hQ0_pos : 0 < Q0 := by
      by_contra hle; push Not at hle
      have hQ0_nn : 0 ≤ Q0 := Finset.sum_nonneg fun _ _ => by positivity
      have hQ0_z : Q0 = 0 := le_antisymm hle hQ0_nn
      rw [hQ0_z, mul_zero] at ht0; norm_num at ht0
    have he1_nn : 0 ≤ ∑ i ∈ V₁, (f i t0 : ℚ)⁻¹ := Finset.sum_nonneg fun _ _ => by positivity
    have he2_nn : 0 ≤ ∑ j ∈ V₂, (g j t0 : ℚ)⁻¹ := Finset.sum_nonneg fun _ _ => by positivity
    rcases hV_ne with hV1 | hV2
    · have he1_pos : 0 < ∑ i ∈ V₁, (f i t0 : ℚ)⁻¹ :=
        Finset.sum_pos (fun i _ => inv_pos.2 (by exact_mod_cast hfpos i t0)) hV1
      have h1 : S₁ < P0 := by linarith
      have h2 : S₂ ≤ Q0 := by linarith
      calc S₁ * S₂ ≤ S₁ * Q0 := mul_le_mul_of_nonneg_left h2 hS1_nn
        _ < P0 * Q0 := mul_lt_mul_of_pos_right h1 hQ0_pos
        _ = 1 := ht0
    · have he2_pos : 0 < ∑ j ∈ V₂, (g j t0 : ℚ)⁻¹ :=
        Finset.sum_pos (fun j _ => inv_pos.2 (by exact_mod_cast hgpos j t0)) hV2
      have h1 : S₁ ≤ P0 := by linarith
      have h2 : S₂ < Q0 := by linarith
      calc S₁ * S₂ ≤ P0 * S₂ := mul_le_mul_of_nonneg_right h1 hS2_nn
        _ < P0 * Q0 := mul_lt_mul_of_pos_left h2 hP0_pos
        _ = 1 := ht0
  set gap : ℚ := 1 - S₁ * S₂
  have hgap : 0 < gap := by linarith
  obtain ⟨B, hB⟩ := exists_nat_gt ((S₁ * (k₂ : ℚ) + S₂ * (k₁ : ℚ) + (k₁ : ℚ) * (k₂ : ℚ) + 1) / gap + 1)
  have hB_pos : 0 < B := by
    have : (0 : ℚ) < (S₁ * (k₂ : ℚ) + S₂ * (k₁ : ℚ) + (k₁ : ℚ) * (k₂ : ℚ) + 1) / gap + 1 := by
      positivity
    exact_mod_cast lt_trans this hB
  have hex1 : ∃ T₁ : ℕ, ∀ t ≥ T₁, ∀ i ∈ V₁, B ≤ f i t := by
    have hfa : ∀ i ∈ V₁, ∃ N_i : ℕ, ∀ t ≥ N_i, B ≤ f i t := fun i hi =>
      Filter.eventually_atTop.1 (Filter.tendsto_atTop.1 (hV1_tend i hi) B)
    choose N hN using hfa
    refine ⟨V₁.sup (fun i => if hi : i ∈ V₁ then N i hi else 0), fun t ht i hi => ?_⟩
    apply hN i hi
    have hle := Finset.le_sup (f := fun i => if hi : i ∈ V₁ then N i hi else 0) hi
    simpa [hi] using le_trans hle ht
  have hex2 : ∃ T₂ : ℕ, ∀ t ≥ T₂, ∀ j ∈ V₂, B ≤ g j t := by
    have hfa : ∀ j ∈ V₂, ∃ N_j : ℕ, ∀ t ≥ N_j, B ≤ g j t := fun j hj =>
      Filter.eventually_atTop.1 (Filter.tendsto_atTop.1 (hV2_tend j hj) B)
    choose N hN using hfa
    refine ⟨V₂.sup (fun j => if hj : j ∈ V₂ then N j hj else 0), fun t ht j hj => ?_⟩
    apply hN j hj
    have hle := Finset.le_sup (f := fun j => if hj : j ∈ V₂ then N j hj else 0) hj
    simpa [hj] using le_trans hle ht
  obtain ⟨T₁, hT₁⟩ := hex1
  obtain ⟨T₂, hT₂⟩ := hex2
  obtain ⟨t, ht, hteq⟩ := hinf (max T₁ T₂)
  have ht1 : T₁ ≤ t := le_trans (le_max_left _ _) ht
  have ht2 : T₂ ≤ t := le_trans (le_max_right _ _) ht
  have he1_ub : ∑ i ∈ V₁, (f i t : ℚ)⁻¹ ≤ (k₁ : ℚ) / B := by
    have h1 : ∑ i ∈ V₁, (f i t : ℚ)⁻¹ ≤ ∑ _i ∈ V₁, (B : ℚ)⁻¹ :=
      Finset.sum_le_sum fun i hi => inv_anti₀ (by exact_mod_cast hB_pos) (by exact_mod_cast hT₁ t ht1 i hi)
    rw [Finset.sum_const, nsmul_eq_mul] at h1
    have hVc : (V₁.card : ℚ) ≤ k₁ := by
      have : V₁.card ≤ (Finset.univ : Finset (Fin k₁)).card := Finset.card_le_card (Finset.subset_univ _)
      simpa using (show (V₁.card : ℚ) ≤ (Finset.univ : Finset (Fin k₁)).card by exact_mod_cast this)
    calc ∑ i ∈ V₁, (f i t : ℚ)⁻¹ ≤ (V₁.card : ℚ) * (B : ℚ)⁻¹ := h1
      _ ≤ (k₁ : ℚ) * (B : ℚ)⁻¹ := mul_le_mul_of_nonneg_right hVc (by positivity)
      _ = (k₁ : ℚ) / B := by rw [div_eq_mul_inv]
  have he2_ub : ∑ j ∈ V₂, (g j t : ℚ)⁻¹ ≤ (k₂ : ℚ) / B := by
    have h1 : ∑ j ∈ V₂, (g j t : ℚ)⁻¹ ≤ ∑ _j ∈ V₂, (B : ℚ)⁻¹ :=
      Finset.sum_le_sum fun j hj => inv_anti₀ (by exact_mod_cast hB_pos) (by exact_mod_cast hT₂ t ht2 j hj)
    rw [Finset.sum_const, nsmul_eq_mul] at h1
    have hVc : (V₂.card : ℚ) ≤ k₂ := by
      have : V₂.card ≤ (Finset.univ : Finset (Fin k₂)).card := Finset.card_le_card (Finset.subset_univ _)
      simpa using (show (V₂.card : ℚ) ≤ (Finset.univ : Finset (Fin k₂)).card by exact_mod_cast this)
    calc ∑ j ∈ V₂, (g j t : ℚ)⁻¹ ≤ (V₂.card : ℚ) * (B : ℚ)⁻¹ := h1
      _ ≤ (k₂ : ℚ) * (B : ℚ)⁻¹ := mul_le_mul_of_nonneg_right hVc (by positivity)
      _ = (k₂ : ℚ) / B := by rw [div_eq_mul_inv]
  obtain ⟨hs1, hs2⟩ := hsplit t
  have hP_ub : (∑ i : Fin k₁, (f i t : ℚ)⁻¹) ≤ S₁ + (k₁ : ℚ) / B := by linarith
  have hQ_ub : (∑ j : Fin k₂, (g j t : ℚ)⁻¹) ≤ S₂ + (k₂ : ℚ) / B := by linarith
  have hprod_ub : (∑ i : Fin k₁, (f i t : ℚ)⁻¹) * (∑ j : Fin k₂, (g j t : ℚ)⁻¹) ≤
      (S₁ + (k₁ : ℚ) / B) * (S₂ + (k₂ : ℚ) / B) :=
    mul_le_mul hP_ub hQ_ub (Finset.sum_nonneg fun _ _ => by positivity) (by positivity)
  have hBq : (0 : ℚ) < B := by exact_mod_cast hB_pos
  have hB_ge1 : (1 : ℚ) ≤ B := by exact_mod_cast hB_pos
  have hinvB_sq : (1 : ℚ) / B ^ 2 ≤ 1 / B := by
    rw [div_le_div_iff₀ (by positivity) hBq]
    nlinarith
  have hdiff_lt : (S₁ * (k₂ : ℚ) + S₂ * (k₁ : ℚ) + (k₁ : ℚ) * (k₂ : ℚ)) / B < gap := by
    have h1 : (S₁ * (k₂ : ℚ) + S₂ * (k₁ : ℚ) + (k₁ : ℚ) * (k₂ : ℚ) + 1) / gap < B := by linarith
    have h2 := (div_lt_iff₀ hgap).1 h1
    rw [div_lt_iff₀ hBq]
    linarith
  have hprod_lt : (S₁ + (k₁ : ℚ) / B) * (S₂ + (k₂ : ℚ) / B) < 1 := by
    have hexp : (S₁ + (k₁ : ℚ) / B) * (S₂ + (k₂ : ℚ) / B) =
        S₁ * S₂ + (S₁ * (k₂ : ℚ) + S₂ * (k₁ : ℚ)) / B + ((k₁ : ℚ) * (k₂ : ℚ)) * (1 / B ^ 2) := by
      field_simp; ring
    have hkk : ((k₁ : ℚ) * (k₂ : ℚ)) * (1 / B ^ 2) ≤ ((k₁ : ℚ) * (k₂ : ℚ)) / B := by
      have : ((k₁ : ℚ) * (k₂ : ℚ)) * (1 / B) = ((k₁ : ℚ) * (k₂ : ℚ)) / B := by ring
      rw [← this]
      exact mul_le_mul_of_nonneg_left hinvB_sq (by positivity)
    rw [hexp]
    have hsum_div : (S₁ * (k₂ : ℚ) + S₂ * (k₁ : ℚ)) / B + ((k₁ : ℚ) * (k₂ : ℚ)) / B =
        (S₁ * (k₂ : ℚ) + S₂ * (k₁ : ℚ) + (k₁ : ℚ) * (k₂ : ℚ)) / B := by ring
    linarith
  linarith

end Erdos307
