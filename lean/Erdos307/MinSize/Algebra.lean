import Erdos307.Forcing
import Erdos307.MinSize.Compute

/-!
# Theorem A: the algebraic ingredients

Throughout, `P Q` are finite sets of primes with `(∑_P 1/p)(∑_Q 1/q) = 1`, so by
`Erdos307.forcing` we have the rigidity identities `A P = M Q`, `A Q = M P`
(`M S = ∏ S`, `A S = ∑_{a ∈ S} M S / a`).

* `odd_card_of_rigid` : **parity.** If `2 ∉ P ∪ Q` then `|P|` is odd (`A P ≡ |P| mod 2`, and
  `A P = M Q` is odd).
* `frame_identity` : `N' = ∑_{u ∈ P ∪ Q} N/u = (M P)² + (M Q)²`, `N = M P · M Q`.
* `legendre_rigid` : for `ℓ ∈ P ∪ Q`, `(N/ℓ | ℓ) = 1` (Mathlib `legendreSym`).
* `even_nr_card` : the same condition in Euler-criterion form, as used by the certificate:
  the number of `u ∈ (P ∪ Q) \ {ℓ}` with `u^((ℓ-1)/2) ≡ -1 (mod ℓ)` is even.
-/

namespace Erdos307.MinSize

open Finset

variable {P Q : Finset ℕ}

/-! ## Parity -/

lemma natCast_zmod2_of_odd {n : ℕ} (h : n % 2 = 1) : (n : ZMod 2) = 1 := by
  rw [← ZMod.natCast_mod, h, Nat.cast_one]

lemma odd_of_prime_ne_two {p : ℕ} (hp : p.Prime) (h2 : p ≠ 2) : p % 2 = 1 :=
  (hp.eq_two_or_odd).resolve_left h2

/-- **Parity.** For sets of odd primes with `A P = M Q`, `|P|` is odd. -/
theorem odd_card_of_rigid (hP : ∀ p ∈ P, p.Prime) (hQ : ∀ q ∈ Q, q.Prime)
    (h2P : 2 ∉ P) (h2Q : 2 ∉ Q) (hAP : A P = M Q) : P.card % 2 = 1 := by
  have hodd : ∀ S : Finset ℕ, (∀ p ∈ S, p.Prime) → 2 ∉ S → ∀ p ∈ S, p % 2 = 1 :=
    fun S hS h2 p hp => odd_of_prime_ne_two (hS p hp) (fun h => h2 (h ▸ hp))
  have hMQ : (M Q : ZMod 2) = 1 := by
    unfold M
    rw [Nat.cast_prod]
    exact Finset.prod_eq_one fun q hq => natCast_zmod2_of_odd (hodd Q hQ h2Q q hq)
  have hAPc : (A P : ZMod 2) = (P.card : ZMod 2) := by
    rw [A_eq (fun p hp => (hP p hp).pos), Nat.cast_sum]
    rw [Finset.card_eq_sum_ones, Nat.cast_sum]
    refine Finset.sum_congr rfl fun p hp => ?_
    rw [Nat.cast_prod, Nat.cast_one]
    exact Finset.prod_eq_one fun q hq =>
      natCast_zmod2_of_odd (hodd P hP h2P q (Finset.mem_of_mem_erase hq))
  have : (P.card : ZMod 2) = 1 := by rw [← hAPc, hAP, hMQ]
  rw [← ZMod.natCast_mod, ← Nat.cast_one (R := ZMod 2), ZMod.natCast_eq_natCast_iff'] at this
  simpa using this

/-! ## The frame identity and the Legendre condition -/

/-- `A P ≡ M P / ℓ = ∏_{P \ ℓ} (mod ℓ)` for `ℓ ∈ P`. -/
lemma A_cast_zmod (hP : ∀ p ∈ P, p.Prime) {l : ℕ} (hl : l ∈ P) :
    (A P : ZMod l) = ((∏ b ∈ P.erase l, b : ℕ) : ZMod l) := by
  rw [A_eq (fun p hp => (hP p hp).pos), ← Finset.add_sum_erase P _ hl, Nat.cast_add]
  have : ((∑ x ∈ P.erase l, ∏ b ∈ P.erase x, b : ℕ) : ZMod l) = 0 := by
    rw [ZMod.natCast_eq_zero_iff]
    refine Finset.dvd_sum fun c hc => ?_
    exact Finset.dvd_prod_of_mem (fun b => b)
      (Finset.mem_erase.2 ⟨(Finset.ne_of_mem_erase hc).symm, hl⟩)
  rw [this, add_zero]

/-- **Frame identity.** `N' = ∑_{u ∈ P ∪ Q} N/u = (M P)² + (M Q)²` where `N = M P · M Q`. -/
theorem frame_identity (hdisj : Disjoint P Q) (hAP : A P = M Q) (hAQ : A Q = M P) :
    ∑ u ∈ P ∪ Q, (M P * M Q) / u = M P ^ 2 + M Q ^ 2 := by
  rw [Finset.sum_union hdisj]
  have h1 : ∑ u ∈ P, (M P * M Q) / u = M Q ^ 2 := by
    have : ∀ u ∈ P, (M P * M Q) / u = M P / u * M Q := fun u hu =>
      (Nat.div_mul_right_comm (Finset.dvd_prod_of_mem (fun b => b) hu) _).symm
    rw [Finset.sum_congr rfl this, ← Finset.sum_mul]
    change A P * M Q = _
    rw [hAP, sq]
  have h2 : ∑ u ∈ Q, (M P * M Q) / u = M P ^ 2 := by
    have : ∀ u ∈ Q, (M P * M Q) / u = M P * (M Q / u) := fun u hu =>
      Nat.mul_div_assoc _ (Finset.dvd_prod_of_mem (fun b => b) hu)
    rw [Finset.sum_congr rfl this, ← Finset.mul_sum]
    change M P * A Q = _
    rw [hAQ, sq]
  rw [h1, h2, add_comm]

lemma not_dvd_M (hQ : ∀ q ∈ Q, q.Prime) {l : ℕ} (hl : l.Prime) (hlQ : l ∉ Q) : ¬ l ∣ M Q := by
  intro h
  obtain ⟨q, hq, hdq⟩ := (hl.prime.dvd_finsetProd_iff (fun b => b)).1 h
  exact hlQ (((Nat.prime_dvd_prime_iff_eq hl (hQ q hq)).1 hdq) ▸ hq)

/-- For `ℓ ∈ P`: `N/ℓ = ∏_{(P ∪ Q) \ ℓ} u ≡ (M Q)² (mod ℓ)`, with `M Q ≢ 0`. -/
lemma prod_erase_sq_left (hP : ∀ p ∈ P, p.Prime) (hQ : ∀ q ∈ Q, q.Prime) (hdisj : Disjoint P Q)
    (hAP : A P = M Q) {l : ℕ} (hl : l ∈ P) :
    ((∏ u ∈ (P ∪ Q).erase l, u : ℕ) : ZMod l) = ((M Q : ℕ) : ZMod l) ^ 2 ∧
      ((M Q : ℕ) : ZMod l) ≠ 0 := by
  have hlQ : l ∉ Q := Finset.disjoint_left.1 hdisj hl
  refine ⟨?_, ?_⟩
  · rw [Finset.erase_union_distrib, Finset.erase_eq_of_notMem hlQ,
      Finset.prod_union (Finset.disjoint_of_subset_left (Finset.erase_subset _ _) hdisj),
      Nat.cast_mul, ← A_cast_zmod hP hl, hAP, sq]
    rfl
  · rw [Ne, ZMod.natCast_eq_zero_iff]
    exact not_dvd_M hQ (hP l hl) hlQ

lemma exists_sq (hP : ∀ p ∈ P, p.Prime) (hQ : ∀ q ∈ Q, q.Prime) (hdisj : Disjoint P Q)
    (hAP : A P = M Q) (hAQ : A Q = M P) {l : ℕ} (hl : l ∈ P ∪ Q) :
    ∃ Y : ZMod l, Y ≠ 0 ∧ ((∏ u ∈ (P ∪ Q).erase l, u : ℕ) : ZMod l) = Y ^ 2 := by
  rcases Finset.mem_union.1 hl with h | h
  · obtain ⟨h1, h2⟩ := prod_erase_sq_left hP hQ hdisj hAP h
    exact ⟨_, h2, h1⟩
  · obtain ⟨h1, h2⟩ := prod_erase_sq_left hQ hP hdisj.symm hAQ h
    rw [Finset.union_comm] at h1
    exact ⟨_, h2, h1⟩

lemma prime_of_mem (hP : ∀ p ∈ P, p.Prime) (hQ : ∀ q ∈ Q, q.Prime) {u : ℕ} (hu : u ∈ P ∪ Q) :
    u.Prime := by
  rcases Finset.mem_union.1 hu with h | h
  · exact hP u h
  · exact hQ u h

/-- `N / ℓ = ∏_{(P ∪ Q) \ ℓ} u`. -/
lemma N_div_eq (hP : ∀ p ∈ P, p.Prime) (hQ : ∀ q ∈ Q, q.Prime) (hdisj : Disjoint P Q)
    {l : ℕ} (hl : l ∈ P ∪ Q) : M P * M Q / l = ∏ u ∈ (P ∪ Q).erase l, u := by
  have hN : M P * M Q = l * ∏ u ∈ (P ∪ Q).erase l, u := by
    unfold M
    rw [← Finset.prod_union hdisj, Finset.mul_prod_erase _ (fun b => b) hl]
  rw [hN, Nat.mul_div_cancel_left _ (prime_of_mem hP hQ hl).pos]

/-- **Legendre condition.** For every `ℓ ∈ P ∪ Q` (`ℓ` odd), `(N/ℓ | ℓ) = 1`, `N = ∏ (P ∪ Q)`. -/
theorem legendre_rigid (hP : ∀ p ∈ P, p.Prime) (hQ : ∀ q ∈ Q, q.Prime) (hdisj : Disjoint P Q)
    (hAP : A P = M Q) (hAQ : A Q = M P) {l : ℕ} (hl : l ∈ P ∪ Q) :
    haveI := Fact.mk (prime_of_mem hP hQ hl)
    legendreSym l ((M P * M Q / l : ℕ) : ℤ) = 1 := by
  have := Fact.mk (prime_of_mem hP hQ hl)
  obtain ⟨Y, hY, hsq⟩ := exists_sq hP hQ hdisj hAP hAQ hl
  rw [N_div_eq hP hQ hdisj hl, legendreSym.eq_one_iff' l (by rw [hsq]; exact pow_ne_zero 2 hY), hsq]
  exact ⟨Y, sq Y⟩

/-- Euler's criterion read off a computed residue. For a prime `ℓ > 2` and `ℓ ∤ u`,
`(u : ZMod ℓ) ^ (ℓ/2)` is `-1` if `nr u ℓ` and `1` otherwise. -/
lemma pow_half_eq {l u : ℕ} [hl : Fact l.Prime] (hl2 : l ≠ 2) (hu : (u : ZMod l) ≠ 0) :
    (u : ZMod l) ^ (l / 2) = if nr u l = true then -1 else 1 := by
  have hodd : l % 2 = 1 := odd_of_prime_ne_two hl.out hl2
  have h1 : 1 ≤ l := hl.out.one_lt.le
  have hz : ((u : ZMod l) ^ (l / 2)) * ((u : ZMod l) ^ (l / 2)) = 1 := by
    rw [← pow_add, show l / 2 + l / 2 = l - 1 by omega]
    exact ZMod.pow_card_sub_one_eq_one hu
  have hcast : (u : ZMod l) ^ (l / 2) = ((u ^ (l / 2) % l : ℕ) : ZMod l) := by
    rw [ZMod.natCast_mod, Nat.cast_pow]
  have hm1 : ((l - 1 : ℕ) : ZMod l) = -1 := by
    rw [Nat.cast_sub h1, ZMod.natCast_self, Nat.cast_one, zero_sub]
  unfold nr
  by_cases h : u ^ (l / 2) % l = l - 1
  · rw [ite_eq_left_of_eq_true _ _ (by simp [h]), hcast, h, hm1]
  · rw [ite_eq_right_of_eq_false _ _ (by simp [h])]
    rcases mul_self_eq_one_iff.1 hz with h' | h'
    · exact h'
    · exfalso
      rw [hcast, ← hm1, ZMod.natCast_eq_natCast_iff', Nat.mod_mod,
        Nat.mod_eq_of_lt (show l - 1 < l by omega)] at h'
      exact h h'

/-- **Legendre condition, Euler form** (the shape used by the certificate). -/
theorem even_nr_card (hP : ∀ p ∈ P, p.Prime) (hQ : ∀ q ∈ Q, q.Prime) (hdisj : Disjoint P Q)
    (hAP : A P = M Q) (hAQ : A Q = M P) {l : ℕ} (hl : l ∈ P ∪ Q) (hl2 : l ≠ 2) :
    Even (((P ∪ Q).erase l).filter (fun u => nr u l = true)).card := by
  have hlp := prime_of_mem hP hQ hl
  have := Fact.mk hlp
  have : Fact (2 < l) := ⟨by have := hlp.two_le; omega⟩
  obtain ⟨Y, hY, hsq⟩ := exists_sq hP hQ hdisj hAP hAQ hl
  have hodd : l % 2 = 1 := odd_of_prime_ne_two hlp hl2
  have hprod : ∏ u ∈ (P ∪ Q).erase l, (u : ZMod l) ^ (l / 2) = 1 := by
    rw [Finset.prod_pow, ← Nat.cast_prod, hsq, ← pow_mul,
      show 2 * (l / 2) = l - 1 by omega]
    exact ZMod.pow_card_sub_one_eq_one hY
  have hfac : ∀ u ∈ (P ∪ Q).erase l,
      (u : ZMod l) ^ (l / 2) = if nr u l = true then -1 else 1 := by
    intro u hu
    refine pow_half_eq hl2 ?_
    rw [Ne, ZMod.natCast_eq_zero_iff]
    intro hdvd
    have hup := prime_of_mem hP hQ (Finset.mem_of_mem_erase hu)
    exact Finset.ne_of_mem_erase hu ((Nat.prime_dvd_prime_iff_eq hlp hup).1 hdvd).symm
  rw [Finset.prod_congr rfl hfac, Finset.prod_ite, Finset.prod_const, Finset.prod_const_one,
    mul_one] at hprod
  exact (neg_one_pow_eq_one_iff_even ZMod.neg_one_ne_one).1 hprod

end Erdos307.MinSize
