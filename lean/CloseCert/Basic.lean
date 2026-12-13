/-
Kernel checker for explicit prime-reciprocal product solutions.

`IsSolution a b P Q` : P, Q finite sets of primes, disjoint, and
  (Σ_{p∈P} 1/p) · (Σ_{q∈Q} 1/q) = a / b   in ℚ.

`check a b P Q : Bool` works on ℕ only: with M = ∏ P, N = ∏ Q, A = Σ M/p, B = Σ N/q
it tests  b ≠ 0,  0 ∉ P ∪ Q,  P, Q disjoint,  b·A·B = a·M·N.
`isSolution_of_check` is the soundness theorem.

The clearing-denominators step is the identity Σ 1/a = A S / M S with M = product,
A = Σ M/a, as in `Erdos307.forcing` (`lean/Erdos307/Forcing.lean`). It is re-proved here in
self-contained form (for Finsets of nonzero naturals, no coprimality needed).
-/
import Mathlib

namespace CloseCert

open Finset

/-- The target statement: `P`, `Q` disjoint finite sets of primes whose reciprocal sums
multiply to `a / b`. -/
def IsSolution (a b : ℕ) (P Q : Finset ℕ) : Prop :=
  (∀ p ∈ P, p.Prime) ∧ (∀ q ∈ Q, q.Prime) ∧ Disjoint P Q ∧
    (∑ p ∈ P, (1 : ℚ) / p) * (∑ q ∈ Q, (1 : ℚ) / q) = a / b

/-- Product of a finite set (`M` in the notation of `CLAIMS.md`). -/
def M (S : Finset ℕ) : ℕ := ∏ s ∈ S, s

/-- Numerator of the reciprocal sum: `A S = Σ_{s∈S} M S / s`. -/
def A (S : Finset ℕ) : ℕ := ∑ s ∈ S, M S / s

/-- The ℕ-only checker. -/
def check (a b : ℕ) (P Q : Finset ℕ) : Bool :=
  b != 0 && !(decide (0 ∈ P)) && !(decide (0 ∈ Q)) && decide (Disjoint P Q) &&
    b * A P * A Q == a * M P * M Q

theorem cast_ne_zero_of_mem {S : Finset ℕ} (h0 : (0 : ℕ) ∉ S) {s : ℕ} (hs : s ∈ S) :
    (s : ℚ) ≠ 0 := by
  have : s ≠ 0 := fun h => h0 (h ▸ hs)
  exact_mod_cast this

theorem castM_ne_zero {S : Finset ℕ} (h0 : (0 : ℕ) ∉ S) : (M S : ℚ) ≠ 0 := by
  unfold M; rw [Nat.cast_prod]
  exact Finset.prod_ne_zero_iff.mpr fun s hs => cast_ne_zero_of_mem h0 hs

/-- Σ 1/s = A S / M S for a finite set of nonzero naturals (as in `Erdos307.forcing`). -/
theorem sum_inv_eq (S : Finset ℕ) (h0 : (0 : ℕ) ∉ S) :
    (∑ s ∈ S, (1 : ℚ) / s) = (A S : ℚ) / (M S : ℚ) := by
  have hM : (M S : ℚ) ≠ 0 := castM_ne_zero h0
  rw [eq_div_iff hM, Finset.sum_mul]
  unfold A; rw [Nat.cast_sum]
  refine Finset.sum_congr rfl fun s hs => ?_
  have hs0 : (s : ℚ) ≠ 0 := cast_ne_zero_of_mem h0 hs
  have hdvd : s ∣ M S := Finset.dvd_prod_of_mem _ hs
  rw [Nat.cast_div hdvd hs0]
  field_simp

/-- Soundness of the checker. -/
theorem isSolution_of_check {a b : ℕ} {P Q : Finset ℕ} (hc : check a b P Q = true)
    (hP : ∀ p ∈ P, p.Prime) (hQ : ∀ q ∈ Q, q.Prime) : IsSolution a b P Q := by
  simp only [check, Bool.and_eq_true, bne_iff_ne, ne_eq, Bool.not_eq_true',
    decide_eq_false_iff_not, decide_eq_true_eq, beq_iff_eq] at hc
  obtain ⟨⟨⟨⟨hb, h0P⟩, h0Q⟩, hdisj⟩, heq⟩ := hc
  refine ⟨hP, hQ, hdisj, ?_⟩
  rw [sum_inv_eq P h0P, sum_inv_eq Q h0Q]
  have hMP : (M P : ℚ) ≠ 0 := castM_ne_zero h0P
  have hMQ : (M Q : ℚ) ≠ 0 := castM_ne_zero h0Q
  have hb' : (b : ℚ) ≠ 0 := by exact_mod_cast hb
  have heq' : (b : ℚ) * A P * A Q = a * M P * M Q := by exact_mod_cast heq
  rw [div_mul_div_comm, div_eq_div_iff (mul_ne_zero hMP hMQ) hb']
  linear_combination heq'

end CloseCert
