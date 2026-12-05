import Erdos307.TwoCycleWindow.Core
-- Claims: C62 (squarefreeness as a hypothesis; see CLAIMS.md and LEAN_COVERAGE.md)

/-!
# Theorem 2 (structure of 2-cycles; deterministic)

`two-cycles/WINDOW.md` §0/§3. `{a, b}` a 2-cycle of the arithmetic derivative with `b < a`, both squarefree.
-/

namespace Erdos307.TwoCycleWindow

open Finset

/-- From the 2-cycle relations for squarefree `a, b`: `σ(a)σ(b) = 1`, `σ(a) < 1 < σ(b)`. -/
lemma cycle_sig {a b : ℕ} (ha : Squarefree a) (hb : Squarefree b) (hab : b < a)
    (hda : ad a = b) (hdb : ad b = a) :
    sig a * sig b = 1 ∧ sig a < 1 ∧ 1 < sig b := by
  have e1 := ad_eq_mul_sig ha
  have e2 := ad_eq_mul_sig hb
  rw [hda] at e1; rw [hdb] at e2
  have ha0 : (0 : ℝ) < a := by exact_mod_cast Nat.pos_of_ne_zero ha.ne_zero
  have hb0 : (0 : ℝ) < b := by exact_mod_cast Nat.pos_of_ne_zero hb.ne_zero
  have hlt : (b : ℝ) < a := by exact_mod_cast hab
  have sa : sig a = b / a := by field_simp; linarith
  have sb : sig b = a / b := by field_simp; linarith
  refine ⟨?_, ?_, ?_⟩
  · rw [sa, sb]; field_simp
  · rw [sa, div_lt_one ha0]; exact hlt
  · rw [sb, one_lt_div hb0]; exact hlt

/-- Number of prime factors of `n ≥ 1` above `T > 1` is at most `log n / log T`. -/
lemma card_large_primes_le {n : ℕ} (hn : n ≠ 0) {T : ℝ} (hT : 1 < T) :
    ((n.primeFactors.filter (fun q : ℕ => T < q)).card : ℝ) ≤ Real.log n / Real.log T := by
  classical
  set L := n.primeFactors.filter (fun q : ℕ => T < q)
  have hlogT : 0 < Real.log T := Real.log_pos hT
  rw [le_div_iff₀ hlogT]
  have hdvd : (∏ p ∈ L, p) ∣ n := prod_filter_dvd n _
  have hle : ((∏ p ∈ L, p : ℕ) : ℝ) ≤ n := by exact_mod_cast Nat.le_of_dvd (Nat.pos_of_ne_zero hn) hdvd
  have hpow : T ^ L.card ≤ ((∏ p ∈ L, p : ℕ) : ℝ) := by
    push_cast
    rw [← Finset.prod_const]
    exact Finset.prod_le_prod₀ (fun _ _ => by linarith) (fun p hp => (mem_filter.1 hp).2.le)
  have hTpow : 0 < T ^ L.card := by positivity
  have := Real.log_le_log hTpow (hpow.trans hle)
  rw [Real.log_pow] at this
  exact this

/-- **Theorem 2, σ-form** (no arithmetic derivative): `a, b` squarefree with `σ(a)σ(b) = 1`,
`σ(a) < 1` and `b ≤ a`, and let `Δ ≥ 1` be an integer with `Δ < a`. Put
`K = max(1, log a / log(2Δ²))`. Then `a` has a divisor in `(Δ, 2σ(b)KΔ³]` or `b` has a divisor in
`(Δ, 2KΔ³]`. -/
theorem theorem2_sig {a b : ℕ} (ha : Squarefree a) (hb : Squarefree b) (hba : b ≤ a)
    (hsig : sig a * sig b = 1) (hsa : sig a < 1) {Δ : ℕ} (hΔ : 1 ≤ Δ) (hΔa : Δ < a) :
    let K : ℝ := max 1 (Real.log a / Real.log (2 * (Δ : ℝ) ^ 2))
    (∃ d : ℕ, d ∣ a ∧ (Δ : ℝ) < d ∧ (d : ℝ) ≤ 2 * sig b * K * (Δ : ℝ) ^ 3) ∨
    (∃ d : ℕ, d ∣ b ∧ (Δ : ℝ) < d ∧ (d : ℝ) ≤ 2 * K * (Δ : ℝ) ^ 3) := by
  intro K
  have hsa0 : 0 ≤ sig a := by unfold sig; exact Finset.sum_nonneg (fun _ _ => by positivity)
  have hsb : 1 < sig b := by
    by_contra h; push Not at h
    have : sig a * sig b < 1 := by
      calc sig a * sig b ≤ sig a * 1 := mul_le_mul_of_nonneg_left h hsa0
        _ < 1 := by linarith
    linarith
  have hΔr : (1 : ℝ) ≤ Δ := by exact_mod_cast hΔ
  have hK1 : 1 ≤ K := le_max_left _ _
  have h2Δ : 1 < 2 * (Δ : ℝ) ^ 2 := by nlinarith
  set Ta : ℝ := 2 * sig b * K * (Δ : ℝ) ^ 2
  set Tb : ℝ := 2 * K * (Δ : ℝ) ^ 2
  have hTa2 : 2 * (Δ : ℝ) ^ 2 ≤ Ta := by
    have : 1 ≤ sig b * K := by nlinarith
    have h0 : 0 ≤ 2 * (Δ : ℝ) ^ 2 := by positivity
    calc 2 * (Δ : ℝ) ^ 2 = 2 * (Δ : ℝ) ^ 2 * 1 := by ring
      _ ≤ 2 * (Δ : ℝ) ^ 2 * (sig b * K) := mul_le_mul_of_nonneg_left this h0
      _ = Ta := by simp only [Ta]; ring
  have hTb2 : 2 * (Δ : ℝ) ^ 2 ≤ Tb := by
    have h0 : 0 ≤ 2 * (Δ : ℝ) ^ 2 := by positivity
    calc 2 * (Δ : ℝ) ^ 2 = 2 * (Δ : ℝ) ^ 2 * 1 := by ring
      _ ≤ 2 * (Δ : ℝ) ^ 2 * K := mul_le_mul_of_nonneg_left hK1 h0
      _ = Tb := by simp only [Tb]; ring
  have hTa1 : 1 < Ta := lt_of_lt_of_le h2Δ hTa2
  have hTb1 : 1 < Tb := lt_of_lt_of_le h2Δ hTb2
  have hlog2 : 0 < Real.log (2 * (Δ : ℝ) ^ 2) := Real.log_pos h2Δ
  -- count of large primes ≤ K
  have kbound : ∀ {n : ℕ} {T : ℝ}, n ≠ 0 → n ≤ a → 2 * (Δ : ℝ) ^ 2 ≤ T →
      ((n.primeFactors.filter (fun q : ℕ => T < q)).card : ℝ) ≤ K := by
    intro n T hn hna hT
    have hT1 : 1 < T := lt_of_lt_of_le h2Δ hT
    refine (card_large_primes_le hn hT1).trans ?_
    have hn1 : (1 : ℝ) ≤ n := by exact_mod_cast Nat.one_le_iff_ne_zero.2 hn
    have hlogn : 0 ≤ Real.log n := Real.log_nonneg hn1
    have hna' : Real.log n ≤ Real.log a :=
      Real.log_le_log (by linarith) (by exact_mod_cast hna)
    calc Real.log n / Real.log T ≤ Real.log n / Real.log (2 * (Δ : ℝ) ^ 2) :=
          div_le_div_of_nonneg_left hlogn hlog2 (Real.log_le_log (by linarith) hT)
      _ ≤ Real.log a / Real.log (2 * (Δ : ℝ) ^ 2) :=
          div_le_div_of_nonneg_right hna' hlog2.le
      _ ≤ K := le_max_right _ _
  have hka := kbound (n := a) ha.ne_zero le_rfl hTa2
  have hkb := kbound (n := b) hb.ne_zero hba hTb2
  have h31 : sig b * K / Ta + K / Tb ≤ 1 / ((Δ : ℝ) * Δ) := by
    have hsb0 : 0 < sig b := by linarith
    have hΔ0 : (0 : ℝ) < Δ := by linarith
    have hK0 : 0 < K := by linarith
    simp only [Ta, Tb]
    apply le_of_eq
    field_simp
    ring
  have := prop31 ha hb hsig hsa hΔ hΔ hΔa (by linarith) (by linarith) hka hkb le_rfl h31
  have e1 : Ta * (Δ : ℝ) = 2 * sig b * K * (Δ : ℝ) ^ 3 := by simp only [Ta]; ring
  have e2 : Tb * (Δ : ℝ) = 2 * K * (Δ : ℝ) ^ 3 := by simp only [Tb]; ring
  rw [e1, e2] at this
  exact this

/-- **Theorem 2.** Let `{a, b}` be a 2-cycle of the arithmetic derivative (`a' = b`, `b' = a`) with
`b < a`, `a` and `b` squarefree, and let `Δ ≥ 1` be an integer with `Δ < a`. Put
`K = max(1, log a / log(2Δ²))`. Then `a` has a divisor in `(Δ, 2σ(b)KΔ³]` or `b` has a divisor in
`(Δ, 2KΔ³]`. -/
theorem theorem2 {a b : ℕ} (ha : Squarefree a) (hb : Squarefree b) (hab : b < a)
    (hda : ad a = b) (hdb : ad b = a) {Δ : ℕ} (hΔ : 1 ≤ Δ) (hΔa : Δ < a) :
    let K : ℝ := max 1 (Real.log a / Real.log (2 * (Δ : ℝ) ^ 2))
    (∃ d : ℕ, d ∣ a ∧ (Δ : ℝ) < d ∧ (d : ℝ) ≤ 2 * sig b * K * (Δ : ℝ) ^ 3) ∨
    (∃ d : ℕ, d ∣ b ∧ (Δ : ℝ) < d ∧ (d : ℝ) ≤ 2 * K * (Δ : ℝ) ^ 3) := by
  obtain ⟨hsig, hsa, -⟩ := cycle_sig ha hb hab hda hdb
  exact theorem2_sig ha hb hab.le hsig hsa hΔ hΔa

end Erdos307.TwoCycleWindow
