import Erdos307.TwoCycleWindow.Basic

/-!
# Lemma 2.1 (divisor gap ⇒ `n = s · A`)

`two-cycles/WINDOW.md` §2. If a squarefree `n` has no divisor in `(D₁, D₂]` and `T · D₁ ≤ D₂`, then the primes of
`n` split at a threshold `c` into a small part `S` (primes `< c`) with `∏ S ≤ D₁` and a large part `L`
(primes `≥ c`), every prime of `L` exceeding `T`; `L ≠ ∅` when `n > D₁`.
-/

namespace Erdos307.TwoCycleWindow

open Finset

/-- No divisor of `n` lies in the real window `(lo, hi]`. -/
def NoDivIn (n : ℕ) (lo hi : ℝ) : Prop := ∀ d : ℕ, d ∣ n → ¬ (lo < d ∧ (d : ℝ) ≤ hi)

lemma prod_filter_dvd (n : ℕ) (q : ℕ → Prop) [DecidablePred q] :
    (∏ p ∈ n.primeFactors.filter q, p) ∣ n :=
  Finset.prod_primes_dvd n (fun p hp => (Nat.prime_of_mem_primeFactors (mem_filter.1 hp).1).prime)
    (fun p hp => Nat.dvd_of_mem_primeFactors (mem_filter.1 hp).1)

/-- **Lemma 2.1** (finset form). -/
theorem gap_split {n : ℕ} (hn : Squarefree n) {D₁ : ℕ} (hD₁ : 1 ≤ D₁) {D₂ T : ℝ}
    (hT : T * D₁ ≤ D₂)
    (hgap : NoDivIn n D₁ D₂) :
    ∃ c : ℕ, (∏ p ∈ n.primeFactors.filter (· < c), p) ≤ D₁ ∧
      (∀ p ∈ n.primeFactors.filter (c ≤ ·), T < p) ∧
      (D₁ < n → (n.primeFactors.filter (c ≤ ·)).Nonempty) := by
  classical
  set f : ℕ → ℕ := fun c => ∏ p ∈ n.primeFactors.filter (· < c), p with hf
  by_cases hsmall : n ≤ D₁
  · refine ⟨n + 1, ?_, ?_, fun h => absurd h (by omega)⟩
    · have : n.primeFactors.filter (· < n + 1) = n.primeFactors := by
        apply Finset.filter_true_of_mem
        intro p hp
        have := Nat.le_of_mem_primeFactors hp
        omega
      rw [this, Nat.prod_primeFactors_of_squarefree hn]; exact hsmall
    · intro p hp
      have h1 := Nat.le_of_mem_primeFactors (mem_filter.1 hp).1
      have h2 := (mem_filter.1 hp).2
      omega
  push Not at hsmall
  have hex : ∃ c, D₁ < f c := by
    refine ⟨n + 1, ?_⟩
    have : n.primeFactors.filter (· < n + 1) = n.primeFactors := by
      apply Finset.filter_true_of_mem
      intro p hp
      have := Nat.le_of_mem_primeFactors hp
      omega
    simp only [hf]; rw [this, Nat.prod_primeFactors_of_squarefree hn]; exact hsmall
  set c₁ := Nat.find hex with hc₁
  have hc₁spec : D₁ < f c₁ := Nat.find_spec hex
  have hf0 : f 0 = 1 := by
    simp only [hf]
    rw [Finset.filter_false_of_mem (fun p _ => Nat.not_lt_zero p)]; simp
  have hc₁pos : c₁ ≠ 0 := by
    intro h0
    rw [h0, hf0] at hc₁spec
    omega
  obtain ⟨c, hc⟩ : ∃ c, c₁ = c + 1 := ⟨c₁ - 1, by omega⟩
  rw [hc] at hc₁spec
  have hfc : f c ≤ D₁ := by
    have := Nat.find_min hex (show c < Nat.find hex by omega)
    push Not at this; exact this
  -- `c` must be a prime factor
  have hcmem : c ∈ n.primeFactors := by
    by_contra hc
    have : n.primeFactors.filter (· < c + 1) = n.primeFactors.filter (· < c) := by
      ext p; simp only [mem_filter]
      constructor
      · rintro ⟨h1, h2⟩
        refine ⟨h1, ?_⟩
        rcases Nat.lt_succ_iff_lt_or_eq.1 h2 with h | h
        · exact h
        · exact absurd (h ▸ h1) hc
      · rintro ⟨h1, h2⟩; exact ⟨h1, by omega⟩
    have : f (c + 1) = f c := by simp only [hf]; rw [this]
    omega
  have hins : n.primeFactors.filter (· < c + 1) = insert c (n.primeFactors.filter (· < c)) := by
    ext p; simp only [mem_filter, mem_insert]
    constructor
    · rintro ⟨h1, h2⟩
      rcases Nat.lt_succ_iff_lt_or_eq.1 h2 with h | h
      · exact Or.inr ⟨h1, h⟩
      · exact Or.inl h
    · rintro (h | ⟨h1, h2⟩)
      · exact ⟨h ▸ hcmem, by omega⟩
      · exact ⟨h1, by omega⟩
  have hfc1 : f (c + 1) = c * f c := by
    simp only [hf]; rw [hins, Finset.prod_insert (by simp)]
  -- `f (c+1)` is a divisor above `D₁`, hence above `D₂`
  have hdiv : f (c + 1) ∣ n := prod_filter_dvd n (· < c + 1)
  have hbig : D₂ < f (c + 1) := by
    by_contra h
    push Not at h
    exact hgap _ hdiv ⟨by exact_mod_cast hc₁spec, h⟩
  have hfcpos : 0 < f c := Finset.prod_pos (fun p hp =>
    Nat.pos_of_mem_primeFactors (mem_filter.1 hp).1)
  have hTc : T < c := by
    have h1 : (f (c + 1) : ℝ) = c * f c := by rw [hfc1]; push_cast; ring
    have h2 : (f c : ℝ) ≤ D₁ := by exact_mod_cast hfc
    have h3 : (0 : ℝ) < f c := by exact_mod_cast hfcpos
    by_contra hcT
    push Not at hcT
    have hT0 : 0 ≤ T := le_trans (by positivity) hcT
    have : (c : ℝ) * f c ≤ T * D₁ :=
      mul_le_mul hcT h2 h3.le hT0
    linarith
  refine ⟨c, hfc, ?_, fun _ => ⟨c, mem_filter.2 ⟨hcmem, le_refl c⟩⟩⟩
  intro p hp
  have : (c : ℝ) ≤ p := by exact_mod_cast (mem_filter.1 hp).2
  linarith

end Erdos307.TwoCycleWindow

namespace Erdos307.TwoCycleWindow

open Finset

/-- **Lemma 2.1** (number form, as in `two-cycles/WINDOW.md`): `n = s · A` with `s ≤ D₁`, every prime factor of `A`
greater than `T` (`= D₂/D₁` when `T · D₁ = D₂`), and `A > 1` if `n > D₁`. -/
theorem gap_split_mul {n : ℕ} (hn : Squarefree n) {D₁ : ℕ} (hD₁ : 1 ≤ D₁) {D₂ T : ℝ}
    (hT : T * D₁ ≤ D₂) (hgap : NoDivIn n D₁ D₂) :
    ∃ s A : ℕ, n = s * A ∧ s ≤ D₁ ∧ (∀ p ∈ A.primeFactors, T < p) ∧ (D₁ < n → 1 < A) := by
  classical
  obtain ⟨c, hs, hL, hne⟩ := gap_split hn hD₁ hT hgap
  set S := n.primeFactors.filter (· < c)
  set L := n.primeFactors.filter (c ≤ ·)
  have hLprime : ∀ p ∈ L, p.Prime := fun p hp => Nat.prime_of_mem_primeFactors (mem_filter.1 hp).1
  have hAsq : (∏ p ∈ L, p).primeFactors = L := Nat.primeFactors_prod hLprime
  refine ⟨∏ p ∈ S, p, ∏ p ∈ L, p, ?_, hs, ?_, ?_⟩
  · rw [← Nat.prod_primeFactors_of_squarefree hn]
    have := Finset.prod_filter_mul_prod_filter_not n.primeFactors (· < c) (fun p => p)
    rw [← this]
    congr 1
    apply Finset.prod_congr _ (fun _ _ => rfl)
    ext p; simp [L]
  · rw [hAsq]; exact hL
  · intro h
    obtain ⟨q, hq⟩ := hne h
    have h1 : q ∣ ∏ p ∈ L, p := Finset.dvd_prod_of_mem _ hq
    have h2 := (hLprime q hq).two_le
    have h3 : 0 < ∏ p ∈ L, p := Finset.prod_pos (fun p hp => (hLprime p hp).pos)
    have := Nat.le_of_dvd h3 h1
    omega

end Erdos307.TwoCycleWindow
