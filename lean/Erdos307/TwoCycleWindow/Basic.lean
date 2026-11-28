import Mathlib

/-!
# Two-cycle window: basic definitions

* `sig n = ∑_{p ∣ n} 1/p` (over the prime factors of `n`), the function σ(n).
* `sigS S = ∑_{p ∈ S} 1/p` for a finset of primes.
* `ad n = ∑_{p ∣ n} v_p(n) · (n / p)`, the arithmetic derivative (closed formula).
-/

namespace Erdos307.TwoCycleWindow

open Finset

/-- `σ(n) = ∑_{p ∣ n prime} 1/p`. -/
noncomputable def sig (n : ℕ) : ℝ := ∑ p ∈ n.primeFactors, (1 / (p : ℝ))

/-- `σ` of a finset of primes. -/
noncomputable def sigS (S : Finset ℕ) : ℝ := ∑ p ∈ S, (1 / (p : ℝ))

/-- The arithmetic derivative, by its closed formula `n' = ∑_p v_p(n) n/p`
(so `p' = 1`, `1' = 0`, `0' = 0`). -/
def ad (n : ℕ) : ℕ := ∑ p ∈ n.primeFactors, n.factorization p * (n / p)

lemma sig_eq_sigS (n : ℕ) : sig n = sigS n.primeFactors := rfl

lemma sigS_nonneg (S : Finset ℕ) : 0 ≤ sigS S :=
  Finset.sum_nonneg (fun p _ => by positivity)

lemma sigS_mono {S T : Finset ℕ} (h : S ⊆ T) : sigS S ≤ sigS T :=
  Finset.sum_le_sum_of_subset_of_nonneg h (fun _ _ _ => by positivity)

/-- For squarefree `n`, `n' = n σ(n)`. -/
lemma ad_eq_mul_sig {n : ℕ} (hn : Squarefree n) : (ad n : ℝ) = n * sig n := by
  unfold ad sig
  rw [Finset.mul_sum]
  push_cast
  refine Finset.sum_congr rfl (fun p hp => ?_)
  have hpn : p ∣ n := Nat.dvd_of_mem_primeFactors hp
  have hp0 : (p : ℝ) ≠ 0 := by exact_mod_cast (Nat.prime_of_mem_primeFactors hp).ne_zero
  have h1 : n.factorization p = 1 := by
    have := hn.natFactorization_le_one p
    have h2 : 0 < n.factorization p := Nat.Prime.factorization_pos_of_dvd
      (Nat.prime_of_mem_primeFactors hp) (Nat.mem_primeFactors.1 hp).2.2 hpn
    omega
  rw [h1, Nat.cast_div hpn hp0]
  push_cast
  field_simp

/-- Integrality: `(∏ S) · σ(S)` is a natural number. -/
lemma prod_mul_sigS (S : Finset ℕ) (hS : ∀ p ∈ S, p.Prime) :
    ((∏ p ∈ S, p : ℕ) : ℝ) * sigS S = ((∑ p ∈ S, ∏ q ∈ S.erase p, q : ℕ) : ℝ) := by
  unfold sigS
  rw [Finset.mul_sum]
  push_cast
  refine Finset.sum_congr rfl (fun p hp => ?_)
  have hp0 : (p : ℝ) ≠ 0 := by exact_mod_cast (hS p hp).ne_zero
  rw [← Finset.mul_prod_erase S (fun q => (q : ℝ)) hp]
  field_simp

/-- If every element of `S` exceeds `T > 0`, then `σ(S) ≤ |S| / T`. -/
lemma sigS_le_card_div {S : Finset ℕ} {T : ℝ} (hT : 0 < T) (h : ∀ p ∈ S, T < p) :
    sigS S ≤ S.card / T := by
  unfold sigS
  calc ∑ p ∈ S, (1 / (p : ℝ)) ≤ ∑ _p ∈ S, 1 / T :=
        Finset.sum_le_sum (fun p hp => one_div_le_one_div_of_le hT (h p hp).le)
    _ = S.card / T := by rw [Finset.sum_const, nsmul_eq_mul]; ring

/-- Strict version for nonempty `S`. -/
lemma sigS_lt_card_div {S : Finset ℕ} {T : ℝ} (hT : 0 < T) (h : ∀ p ∈ S, T < p)
    (hne : S.Nonempty) : sigS S < S.card / T := by
  unfold sigS
  calc ∑ p ∈ S, (1 / (p : ℝ)) < ∑ _p ∈ S, 1 / T :=
        Finset.sum_lt_sum_of_nonempty hne (fun p hp => one_div_lt_one_div_of_lt hT (h p hp))
    _ = S.card / T := by rw [Finset.sum_const, nsmul_eq_mul]; ring

end Erdos307.TwoCycleWindow
