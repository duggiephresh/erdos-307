import Erdos307.TwoCycleWindow.Gap

/-!
# Proposition 3.1 (doubly exceptional 2-cycles do not exist)

`two-cycles/WINDOW.md` §3. `core` is the denominator argument for an arbitrary split of the primes of `a` and `b`;
`prop31` is Proposition 3.1.
-/

namespace Erdos307.TwoCycleWindow

open Finset

/-- **Core of Proposition 3.1.** Split the primes of `a` as `Sa ∪ La` and of `b` as `Sb ∪ Lb`
(disjoint). Put `s_a = ∏ Sa`, `s_b = ∏ Sb`, `δ₀ = 1 - σ(Sa)σ(Sb)`. If `σ(a)σ(b) = 1`, `σ(a) < 1`,
`La ≠ ∅`, primes of `La` exceed `Ta > 0`, primes of `Lb` exceed `Tb > 0`, then
* `0 < δ₀`;
* `δ₀ · s_a · s_b` is the positive integer `s_a s_b - s_a' s_b'` (so `δ₀ · s_a · s_b ≥ 1`);
* `δ₀ < σ(b) |La| / Ta + |Lb| / Tb`. -/
theorem core {a b : ℕ} (Sa La Sb Lb : Finset ℕ)
    (hSa : Sa ∪ La = a.primeFactors) (hda : Disjoint Sa La)
    (hSb : Sb ∪ Lb = b.primeFactors) (hdb : Disjoint Sb Lb)
    (hab : sig a * sig b = 1) (hsa : sig a < 1)
    {Ta Tb : ℝ} (hTa : 0 < Ta) (hTb : 0 < Tb)
    (hLa : ∀ p ∈ La, Ta < p) (hLb : ∀ p ∈ Lb, Tb < p) (hne : La.Nonempty) :
    let δ₀ := 1 - sigS Sa * sigS Sb
    0 < δ₀ ∧
    (∃ N : ℕ, 0 < N ∧ δ₀ * (∏ p ∈ Sa, p : ℕ) * (∏ p ∈ Sb, p : ℕ) = N) ∧
    δ₀ < sig b * La.card / Ta + Lb.card / Tb := by
  intro δ₀
  have hsigA : sig a = sigS Sa + sigS La := by
    rw [sig_eq_sigS, ← hSa]; unfold sigS; exact Finset.sum_union hda
  have hsigB : sig b = sigS Sb + sigS Lb := by
    rw [sig_eq_sigS, ← hSb]; unfold sigS; exact Finset.sum_union hdb
  have hδ : δ₀ = sigS La * sig b + sigS Sa * sigS Lb := by
    simp only [δ₀]; rw [← hab, hsigA, hsigB]; ring
  have hLa0 : 0 < sigS La := by
    unfold sigS
    obtain ⟨q, hq⟩ := hne
    have hq0 : (0 : ℝ) < q := lt_trans hTa (hLa q hq)
    exact Finset.sum_pos (fun p hp => by
      have : (0 : ℝ) < p := lt_trans hTa (hLa p hp)
      positivity) ⟨q, hq⟩
  have hb0 : 0 < sig b := by
    by_contra h; push Not at h
    have : sig a * sig b ≤ 0 := by
      have : 0 ≤ sig a := by rw [hsigA]; linarith [sigS_nonneg Sa]
      nlinarith
    linarith
  have hδpos : 0 < δ₀ := by
    rw [hδ]
    have := mul_pos hLa0 hb0
    have := mul_nonneg (sigS_nonneg Sa) (sigS_nonneg Lb)
    linarith
  refine ⟨hδpos, ?_, ?_⟩
  · -- integrality
    have pSa : ∀ p ∈ Sa, p.Prime := fun p hp =>
      Nat.prime_of_mem_primeFactors (hSa ▸ mem_union_left _ hp)
    have pSb : ∀ p ∈ Sb, p.Prime := fun p hp =>
      Nat.prime_of_mem_primeFactors (hSb ▸ mem_union_left _ hp)
    set sa := ∏ p ∈ Sa, p
    set sb := ∏ p ∈ Sb, p
    set Na := ∑ p ∈ Sa, ∏ q ∈ Sa.erase p, q
    set Nb := ∑ p ∈ Sb, ∏ q ∈ Sb.erase p, q
    have ea := prod_mul_sigS Sa pSa
    have eb := prod_mul_sigS Sb pSb
    have hexp : δ₀ * sa * sb = (sa : ℝ) * sb - (Na : ℝ) * Nb := by
      simp only [δ₀]; rw [← ea, ← eb]; ring
    have hsa0 : (0 : ℝ) < sa := by
      exact_mod_cast Finset.prod_pos (fun p hp => (pSa p hp).pos)
    have hsb0 : (0 : ℝ) < sb := by
      exact_mod_cast Finset.prod_pos (fun p hp => (pSb p hp).pos)
    have hpos : (0 : ℝ) < δ₀ * sa * sb := by positivity
    have hlt : Na * Nb < sa * sb := by
      have : (Na : ℝ) * Nb < sa * sb := by linarith
      exact_mod_cast this
    refine ⟨sa * sb - Na * Nb, by omega, ?_⟩
    rw [hexp, Nat.cast_sub hlt.le]; push_cast; ring
  · -- upper bound
    have h1 : sigS La < La.card / Ta := sigS_lt_card_div hTa hLa hne
    have h2 : sigS Lb ≤ Lb.card / Tb := sigS_le_card_div hTb hLb
    have h3 : sigS Sa < 1 := by rw [hsigA] at hsa; linarith [sigS_nonneg La]
    have h4 : sigS Sa * sigS Lb ≤ sigS Lb := by
      have := sigS_nonneg Lb; have := sigS_nonneg Sa; nlinarith
    have h5 : sigS La * sig b < La.card / Ta * sig b := mul_lt_mul_of_pos_right h1 hb0
    rw [hδ]
    have : sig b * La.card / Ta = La.card / Ta * sig b := by ring
    linarith

/-- The bound `δ₀ ≥ 1/(s_a s_b)` from integrality. -/
lemma one_le_of_nat_eq {δ x y : ℝ} {N : ℕ} (hN : 0 < N) (h : δ * x * y = N) : 1 ≤ δ * x * y := by
  rw [h]; exact_mod_cast hN

/-- **Proposition 3.1.** `a, b` squarefree with `σ(a)σ(b) = 1` and `σ(a) < 1` (i.e. `b < a` in a
2-cycle); integers `D₁, E₁ ≥ 1` with `D₁ < a`; reals `Ta, Tb > 0`; `ka, kb` bound the number of prime
factors of `a` above `Ta` and of `b` above `Tb`; `X ≥ σ(b)`. If
`X ka / Ta + kb / Tb ≤ 1 / (D₁ E₁)`, then `a` has a divisor in `(D₁, Ta D₁]` or `b` has a divisor in
`(E₁, Tb E₁]`. -/
theorem prop31 {a b : ℕ} (ha : Squarefree a) (hb : Squarefree b)
    (hab : sig a * sig b = 1) (hsa : sig a < 1)
    {D₁ E₁ : ℕ} (hD₁ : 1 ≤ D₁) (hE₁ : 1 ≤ E₁) (hDa : D₁ < a)
    {Ta Tb ka kb X : ℝ} (hTa : 0 < Ta) (hTb : 0 < Tb)
    (hka : ((a.primeFactors.filter (fun q : ℕ => Ta < q)).card : ℝ) ≤ ka)
    (hkb : ((b.primeFactors.filter (fun q : ℕ => Tb < q)).card : ℝ) ≤ kb)
    (hX : sig b ≤ X)
    (h31 : X * ka / Ta + kb / Tb ≤ 1 / ((D₁ : ℝ) * E₁)) :
    (∃ d : ℕ, d ∣ a ∧ (D₁ : ℝ) < d ∧ (d : ℝ) ≤ Ta * D₁) ∨
    (∃ d : ℕ, d ∣ b ∧ (E₁ : ℝ) < d ∧ (d : ℝ) ≤ Tb * E₁) := by
  classical
  by_contra hcon
  push Not at hcon
  obtain ⟨hA, hB⟩ := hcon
  have gA : NoDivIn a D₁ (Ta * D₁) := fun d hd h => absurd h.2 (not_le.2 (hA d hd h.1))
  have gB : NoDivIn b E₁ (Tb * E₁) := fun d hd h => absurd h.2 (not_le.2 (hB d hd h.1))
  obtain ⟨ca, hsA, hLA, hneA⟩ := gap_split ha hD₁ le_rfl gA
  obtain ⟨cb, hsB, hLB, -⟩ := gap_split hb hE₁ le_rfl gB
  set Sa := a.primeFactors.filter (· < ca)
  set La := a.primeFactors.filter (ca ≤ ·)
  set Sb := b.primeFactors.filter (· < cb)
  set Lb := b.primeFactors.filter (cb ≤ ·)
  have uA : Sa ∪ La = a.primeFactors := by
    ext p; simp only [Sa, La, mem_union, mem_filter]; constructor
    · rintro (h | h) <;> exact h.1
    · intro h; by_cases hp : p < ca
      · exact Or.inl ⟨h, hp⟩
      · exact Or.inr ⟨h, by omega⟩
  have uB : Sb ∪ Lb = b.primeFactors := by
    ext p; simp only [Sb, Lb, mem_union, mem_filter]; constructor
    · rintro (h | h) <;> exact h.1
    · intro h; by_cases hp : p < cb
      · exact Or.inl ⟨h, hp⟩
      · exact Or.inr ⟨h, by omega⟩
  have dA : Disjoint Sa La := by
    rw [Finset.disjoint_left]; intro p h1 h2
    simp only [Sa, La, mem_filter] at h1 h2; omega
  have dB : Disjoint Sb Lb := by
    rw [Finset.disjoint_left]; intro p h1 h2
    simp only [Sb, Lb, mem_filter] at h1 h2; omega
  obtain ⟨_, ⟨N, hN, hNeq⟩, hup⟩ :=
    core Sa La Sb Lb uA dA uB dB hab hsa hTa hTb hLA hLB (hneA hDa)
  set δ₀ := 1 - sigS Sa * sigS Sb
  -- card bounds
  have cA : (La.card : ℝ) ≤ ka := by
    refine le_trans ?_ hka
    exact_mod_cast Finset.card_le_card (fun p hp => mem_filter.2 ⟨(mem_filter.1 hp).1, hLA p hp⟩)
  have cB : (Lb.card : ℝ) ≤ kb := by
    refine le_trans ?_ hkb
    exact_mod_cast Finset.card_le_card (fun p hp => mem_filter.2 ⟨(mem_filter.1 hp).1, hLB p hp⟩)
  have hb0 : 0 ≤ sig b := by unfold sig; exact Finset.sum_nonneg (fun _ _ => by positivity)
  have hup' : δ₀ < X * ka / Ta + kb / Tb := by
    have e1 : sig b * La.card / Ta ≤ X * ka / Ta := by
      apply div_le_div_of_nonneg_right _ hTa.le
      exact mul_le_mul hX cA (by positivity) (le_trans hb0 hX)
    have e2 : (Lb.card : ℝ) / Tb ≤ kb / Tb := div_le_div_of_nonneg_right cB hTb.le
    linarith
  -- lower bound: δ₀ ≥ 1/(s_a s_b) ≥ 1/(D₁E₁)
  have hsa0 : (0 : ℝ) < (∏ p ∈ Sa, p : ℕ) := by
    exact_mod_cast Finset.prod_pos (fun p hp => Nat.pos_of_mem_primeFactors (mem_filter.1 hp).1)
  have hsb0 : (0 : ℝ) < (∏ p ∈ Sb, p : ℕ) := by
    exact_mod_cast Finset.prod_pos (fun p hp => Nat.pos_of_mem_primeFactors (mem_filter.1 hp).1)
  have hsA' : ((∏ p ∈ Sa, p : ℕ) : ℝ) ≤ D₁ := by exact_mod_cast hsA
  have hsB' : ((∏ p ∈ Sb, p : ℕ) : ℝ) ≤ E₁ := by exact_mod_cast hsB
  have h1 := one_le_of_nat_eq hN hNeq
  have hDE : (0 : ℝ) < (D₁ : ℝ) * E₁ := by
    have : (1 : ℝ) ≤ D₁ := by exact_mod_cast hD₁
    have : (1 : ℝ) ≤ E₁ := by exact_mod_cast hE₁
    positivity
  have hδ0 : 0 < δ₀ := by
    by_contra h; push Not at h
    have : δ₀ * (∏ p ∈ Sa, p : ℕ) * (∏ p ∈ Sb, p : ℕ) ≤ 0 := by
      have := mul_pos hsa0 hsb0
      nlinarith
    linarith
  have key : 1 ≤ δ₀ * ((D₁ : ℝ) * E₁) := by
    calc (1 : ℝ) ≤ δ₀ * (∏ p ∈ Sa, p : ℕ) * (∏ p ∈ Sb, p : ℕ) := h1
      _ = δ₀ * (((∏ p ∈ Sa, p : ℕ) : ℝ) * (∏ p ∈ Sb, p : ℕ)) := by ring
      _ ≤ δ₀ * ((D₁ : ℝ) * E₁) := by
        apply mul_le_mul_of_nonneg_left _ hδ0.le
        exact mul_le_mul hsA' hsB' hsb0.le (by positivity)
  have : δ₀ * ((D₁ : ℝ) * E₁) < 1 := by
    have := mul_lt_mul_of_pos_right (lt_of_lt_of_le hup' h31) hDE
    rwa [one_div, inv_mul_cancel₀ hDE.ne'] at this
  linarith

end Erdos307.TwoCycleWindow
