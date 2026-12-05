import Erdos307.Forcing
-- Claims: C81 (divisibility and non-vanishing only; see CLAIMS.md and LEAN_COVERAGE.md)

/-!
# Erdős #307: comparing two solutions

Let `(P, Q)` and `(P', Q')` be solutions, and write `a = M P`, `b = M Q`, `a' = M P'`, `b' = M Q'`.

* `sq_dvd_det`: `(M (P ∩ P') * M (Q ∩ Q'))²` divides `a' * b - a * b'`. The sets only have to be
  admissible (positive and pairwise coprime).
* `det_ne_zero`: `a' * b - a * b' ≠ 0`, unless `a = a'` and `b = b'`.
* `sq_lt_max`: so if `(a, b) ≠ (a', b')`, then
  `(M (P ∩ P') * M (Q ∩ Q'))² < max (a' * b) (a * b')`.
* `two_solutions`: for different solutions in sets of primes, the same facts stated with
  `gcd a a' * gcd b b'`.

Splitting `S` into `S ∩ T` and `S \ T` gives `A S = A (S ∩ T) * M (S \ T) + M (S ∩ T) * A (S \ T)`.
In the determinant the `A (S ∩ T)` terms cancel, which leaves a factor of `M (S ∩ T)²`.
-/

namespace Erdos307

open Finset

variable {S T P Q P' Q' : Finset ℕ}

lemma M_split (S T : Finset ℕ) : M S = M (S ∩ T) * M (S \ T) := by
  unfold M
  exact (Finset.prod_inter_mul_prod_sdiff S T (fun a => a)).symm

lemma A_split (hS : ∀ a ∈ S, 0 < a) (T : Finset ℕ) :
    A S = A (S ∩ T) * M (S \ T) + M (S ∩ T) * A (S \ T) := by
  have h1 : ∀ a ∈ S ∩ T, 0 < a := fun a ha => hS a (Finset.mem_inter.1 ha).1
  have h2 : ∀ a ∈ S \ T, 0 < a := fun a ha => hS a (Finset.mem_sdiff.1 ha).1
  have hsum : (∑ a ∈ S, (a : ℚ)⁻¹) =
      (∑ a ∈ S ∩ T, (a : ℚ)⁻¹) + ∑ a ∈ S \ T, (a : ℚ)⁻¹ :=
    (Finset.sum_inter_add_sum_sdiff S T (fun a : ℕ => (a : ℚ)⁻¹)).symm
  rw [sum_inv_eq hS, sum_inv_eq h1, sum_inv_eq h2, M_split S T, Nat.cast_mul] at hsum
  have n1 : (M (S ∩ T) : ℚ) ≠ 0 := by exact_mod_cast (M_pos h1).ne'
  have n2 : (M (S \ T) : ℚ) ≠ 0 := by exact_mod_cast (M_pos h2).ne'
  have key : (A S : ℚ) = A (S ∩ T) * M (S \ T) + M (S ∩ T) * A (S \ T) := by
    field_simp at hsum
    linarith
  exact_mod_cast key

/-- For any two finite sets of positive integers, `M (S ∩ T)²` divides `A T * M S - A S * M T`. -/
theorem sq_inter_dvd (hS : ∀ a ∈ S, 0 < a) (hT : ∀ a ∈ T, 0 < a) :
    (M (S ∩ T) : ℤ) ^ 2 ∣ (A T : ℤ) * M S - A S * M T := by
  have e1 := A_split hS T
  have e2 := A_split hT S
  have m1 := M_split S T
  have m2 := M_split T S
  rw [Finset.inter_comm T S] at e2 m2
  refine ⟨(A (T \ S) : ℤ) * M (S \ T) - A (S \ T) * M (T \ S), ?_⟩
  rw [e1, e2, m1, m2]
  push_cast
  ring

/-- **Two solutions.** The squared product of both overlaps divides the determinant. -/
theorem sq_dvd_det (hP : Admissible P) (hQ : Admissible Q) (hP' : Admissible P')
    (hQ' : Admissible Q')
    (h : (∑ a ∈ P, (a : ℚ)⁻¹) * (∑ b ∈ Q, (b : ℚ)⁻¹) = 1)
    (h' : (∑ a ∈ P', (a : ℚ)⁻¹) * (∑ b ∈ Q', (b : ℚ)⁻¹) = 1) :
    ((M (P ∩ P') * M (Q ∩ Q') : ℕ) : ℤ) ^ 2 ∣ (M P' : ℤ) * M Q - M P * M Q' := by
  obtain ⟨e1, e2⟩ := (forcing hP hQ).1 h
  obtain ⟨e1', e2'⟩ := (forcing hP' hQ').1 h'
  have dQ : (M (Q ∩ Q') : ℤ) ^ 2 ∣ (M P' : ℤ) * M Q - M P * M Q' := by
    have := sq_inter_dvd hQ.1 hQ'.1
    rwa [e2, e2'] at this
  have dP : (M (P ∩ P') : ℤ) ^ 2 ∣ (M P' : ℤ) * M Q - M P * M Q' := by
    have := sq_inter_dvd hP.1 hP'.1
    rw [e1, e1'] at this
    have e : (M P' : ℤ) * M Q - M P * M Q' = -((M Q' : ℤ) * M P - M Q * M P') := by ring
    rw [e]
    exact (dvd_neg).2 this
  have cPQ : Nat.Coprime (M P) (M Q) := by
    have := coprime_A_M hP
    rw [e1] at this
    exact this.symm
  have c : Nat.Coprime (M (P ∩ P')) (M (Q ∩ Q')) :=
    Nat.Coprime.of_dvd ⟨_, M_split P P'⟩ ⟨_, M_split Q Q'⟩ cPQ
  have cz : IsCoprime ((M (P ∩ P') : ℤ) ^ 2) ((M (Q ∩ Q') : ℤ) ^ 2) :=
    (Nat.isCoprime_iff_coprime.2 c).pow
  rw [Nat.cast_mul, mul_pow]
  exact cz.mul_dvd dP dQ

/-- The determinant is zero only when the two solutions have the same products. -/
theorem det_ne_zero (hP : Admissible P) (hQ : Admissible Q) (hP' : Admissible P')
    (hQ' : Admissible Q')
    (h : (∑ a ∈ P, (a : ℚ)⁻¹) * (∑ b ∈ Q, (b : ℚ)⁻¹) = 1)
    (h' : (∑ a ∈ P', (a : ℚ)⁻¹) * (∑ b ∈ Q', (b : ℚ)⁻¹) = 1)
    (hne : ¬ (M P = M P' ∧ M Q = M Q')) :
    (M P' : ℤ) * M Q - M P * M Q' ≠ 0 := by
  obtain ⟨e1, _⟩ := (forcing hP hQ).1 h
  obtain ⟨e1', _⟩ := (forcing hP' hQ').1 h'
  have c : Nat.Coprime (M P) (M Q) := by
    have := coprime_A_M hP
    rw [e1] at this
    exact this.symm
  have c' : Nat.Coprime (M P') (M Q') := by
    have := coprime_A_M hP'
    rw [e1'] at this
    exact this.symm
  intro h0
  have hn : M P' * M Q = M P * M Q' := by
    have : (M P' : ℤ) * M Q = M P * M Q' := by linarith
    exact_mod_cast this
  have d1 : M P ∣ M P' := c.dvd_of_dvd_mul_right ⟨M Q', hn⟩
  have d2 : M P' ∣ M P := c'.dvd_of_dvd_mul_right ⟨M Q, hn.symm⟩
  have ea : M P = M P' := Nat.dvd_antisymm d1 d2
  refine hne ⟨ea, ?_⟩
  rw [← ea] at hn
  exact Nat.eq_of_mul_eq_mul_left (M_pos hP.1) hn

/-- Two solutions with different products can't overlap too much. -/
theorem sq_lt_max (hP : Admissible P) (hQ : Admissible Q) (hP' : Admissible P')
    (hQ' : Admissible Q')
    (h : (∑ a ∈ P, (a : ℚ)⁻¹) * (∑ b ∈ Q, (b : ℚ)⁻¹) = 1)
    (h' : (∑ a ∈ P', (a : ℚ)⁻¹) * (∑ b ∈ Q', (b : ℚ)⁻¹) = 1)
    (hne : ¬ (M P = M P' ∧ M Q = M Q')) :
    (M (P ∩ P') * M (Q ∩ Q')) ^ 2 < max (M P' * M Q) (M P * M Q') := by
  have hd := sq_dvd_det hP hQ hP' hQ' h h'
  have h0 := det_ne_zero hP hQ hP' hQ' h h' hne
  have hle := Int.le_of_dvd (abs_pos.2 h0) ((dvd_abs _ _).2 hd)
  have p1 : (0 : ℤ) < (M P' : ℤ) * M Q := by
    exact_mod_cast Nat.mul_pos (M_pos hP'.1) (M_pos hQ.1)
  have p2 : (0 : ℤ) < (M P : ℤ) * M Q' := by
    exact_mod_cast Nat.mul_pos (M_pos hP.1) (M_pos hQ'.1)
  have hlt : |(M P' : ℤ) * M Q - M P * M Q'| < max ((M P' : ℤ) * M Q) (M P * M Q') := by
    rw [abs_lt]
    constructor
    · have := le_max_right ((M P' : ℤ) * M Q) (M P * M Q')
      linarith
    · have := le_max_left ((M P' : ℤ) * M Q) (M P * M Q')
      linarith
  exact_mod_cast lt_of_le_of_lt hle hlt

lemma admissible_of_prime (hS : ∀ p ∈ S, p.Prime) : Admissible S :=
  ⟨fun p hp => (hS p hp).pos, fun p hp q hq hpq =>
    (Nat.coprime_primes (hS p hp) (hS q hq)).2 hpq⟩

/-- For sets of primes, `gcd (M S) (M T) = M (S ∩ T)`. -/
lemma gcd_M_eq (hS : ∀ p ∈ S, p.Prime) (hT : ∀ p ∈ T, p.Prime) :
    Nat.gcd (M S) (M T) = M (S ∩ T) := by
  have c : Nat.Coprime (M (S \ T)) (M (T \ S)) := by
    refine Nat.Coprime.prod_left fun p hp => Nat.Coprime.prod_right fun q hq => ?_
    obtain ⟨hp1, hp2⟩ := Finset.mem_sdiff.1 hp
    obtain ⟨hq1, _⟩ := Finset.mem_sdiff.1 hq
    exact (Nat.coprime_primes (hS p hp1) (hT q hq1)).2 fun e => hp2 (e ▸ hq1)
  have m2 := M_split T S
  rw [Finset.inter_comm T S] at m2
  rw [M_split S T, m2, Nat.gcd_mul_left, c, mul_one]

/-- A set of primes is determined by its product. -/
lemma eq_of_M_eq (hS : ∀ p ∈ S, p.Prime) (hT : ∀ p ∈ T, p.Prime) (h : M S = M T) : S = T := by
  rw [← Nat.primeFactors_prod hS, ← Nat.primeFactors_prod hT]
  exact congrArg Nat.primeFactors h

/-- **Two different prime solutions of #307.** Put `a = M P`, `b = M Q`, `a' = M P'`, `b' = M Q'`.
Then `(gcd a a' * gcd b b')²` divides `a' * b - a * b'`, which isn't zero, so it is less than
`max (a' * b) (a * b')`. -/
theorem two_solutions (hP : ∀ p ∈ P, p.Prime) (hQ : ∀ p ∈ Q, p.Prime)
    (hP' : ∀ p ∈ P', p.Prime) (hQ' : ∀ p ∈ Q', p.Prime)
    (h : (∑ a ∈ P, (a : ℚ)⁻¹) * (∑ b ∈ Q, (b : ℚ)⁻¹) = 1)
    (h' : (∑ a ∈ P', (a : ℚ)⁻¹) * (∑ b ∈ Q', (b : ℚ)⁻¹) = 1)
    (hne : (P, Q) ≠ (P', Q')) :
    ((Nat.gcd (M P) (M P') * Nat.gcd (M Q) (M Q') : ℕ) : ℤ) ^ 2 ∣
        (M P' : ℤ) * M Q - M P * M Q' ∧
      (M P' : ℤ) * M Q - M P * M Q' ≠ 0 ∧
      (Nat.gcd (M P) (M P') * Nat.gcd (M Q) (M Q')) ^ 2 < max (M P' * M Q) (M P * M Q') := by
  have aP := admissible_of_prime hP
  have aQ := admissible_of_prime hQ
  have aP' := admissible_of_prime hP'
  have aQ' := admissible_of_prime hQ'
  have hne' : ¬ (M P = M P' ∧ M Q = M Q') := fun ⟨e1, e2⟩ =>
    hne (by rw [eq_of_M_eq hP hP' e1, eq_of_M_eq hQ hQ' e2])
  rw [gcd_M_eq hP hP', gcd_M_eq hQ hQ']
  exact ⟨sq_dvd_det aP aQ aP' aQ' h h', det_ne_zero aP aQ aP' aQ' h h' hne',
    sq_lt_max aP aQ aP' aQ' h h' hne'⟩

end Erdos307
