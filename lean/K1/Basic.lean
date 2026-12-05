import Mathlib
import Erdos307.Forcing
-- Claims: C38 (see CLAIMS.md and LEAN_COVERAGE.md)

/-!
# K1: the reciprocity sum rule as a reusable tool, and its corollaries

1. `recip_sum_rule`: odd, positive, pairwise coprime `x ∈ S` with
   `∏_{y ≠ x} y ≡ c x (mod x)` give `sgn4 (cnt3 S) = ∏_x J(c x | x)`,
   where `sgn4 a = (-1)^(a(a-1)/2)` and `cnt3 S = #{x ∈ S : x ≡ 3 mod 4}`.
   Special cases: `c ≡ 1` gives `a ≡ 0,1 (mod 4)`, `c ≡ -1` gives `a ≡ 0,3 (mod 4)`,
   `c x` a square coprime to `x` gives `a ≡ 0,1 (mod 4)`.
2. `card_mod8_general`: for odd `S` with `∑ N/x = v N + c` (in `ℤ`):
   `|S| ≡ v + (c-1) N + 2a + (-1)^a (mod 8)`; value theorems
   `ε = +1 : |S| ≡ v + 1`, `ε = -1 : |S| ≡ v - 1 (mod 8)`.
3. Odd Giuga numbers: `ω(n) ≡ v + 1 (mod 8)`; odd primary pseudoperfect numbers: `ω(n) ≡ 0 (mod 8)`.
4. All-odd coprime Erdős #307: `a ≡ 0,1 (mod 4)`, `∑_P x ≡ ∑_Q x ≡ M(P) M(Q) (mod 8)`,
   `|P| ≡ 2 a_P + (-1)^a + 4 b_Q (mod 8)` and symmetrically.
-/

open Finset

namespace Erdos307.K1

/-- Number of elements `≡ 3 (mod 4)`. -/
def cnt3 (S : Finset ℕ) : ℕ := (S.filter (fun x => x % 4 = 3)).card

/-- Number of elements `≡ 3` or `5 (mod 8)`. -/
def cnt35 (S : Finset ℕ) : ℕ := (S.filter (fun x => x % 8 = 3 ∨ x % 8 = 5)).card

/-- `(-1)^(a(a-1)/2)` written by cases on `a mod 4`. -/
def sgn4 (a : ℕ) : ℤ := if a % 4 < 2 then 1 else -1

lemma sgn4_eq (a : ℕ) : sgn4 a = (-1) ^ (a * (a - 1) / 2) := by
  obtain ⟨t, r, hr, rfl⟩ : ∃ t r, r < 4 ∧ a = 4 * t + r := ⟨a / 4, a % 4, Nat.mod_lt _ (by omega),
    (Nat.div_add_mod a 4).symm⟩
  interval_cases r
  · rcases t with _ | t
    · simp [sgn4]
    · rw [sgn4, if_pos (by omega), Even.neg_one_pow ⟨(t + 1) * (4 * (t + 1) - 1), by
        rw [show 4 * (t + 1) + 0 = 4 * (t + 1) by rfl]
        have : (4 * (t + 1)) * (4 * (t + 1) + 0 - 1) = 2 * (2 * (t + 1) * (4 * (t + 1) - 1)) := by
          simp only [add_zero]; ring
        rw [show 4 * (t + 1) + 0 - 1 = 4 * (t + 1) - 1 by omega] at this
        rw [this, Nat.mul_div_cancel_left _ (by norm_num)]; ring⟩]
  · rw [sgn4, if_pos (by omega), show (4 * t + 1) * (4 * t + 1 - 1) / 2 = 2 * (t * (4 * t + 1)) by
      rw [show 4 * t + 1 - 1 = 2 * (2 * t) by omega,
        show (4 * t + 1) * (2 * (2 * t)) = 2 * (2 * (t * (4 * t + 1))) by ring,
        Nat.mul_div_cancel_left _ (by norm_num)], pow_mul]; simp
  · rw [sgn4, if_neg (by omega), show (4 * t + 2) * (4 * t + 2 - 1) / 2 = 2 * (t * (4 * t + 3)) + 1 by
      rw [show 4 * t + 2 - 1 = 4 * t + 1 by omega,
        show (4 * t + 2) * (4 * t + 1) = 2 * (2 * (t * (4 * t + 3)) + 1) by ring,
        Nat.mul_div_cancel_left _ (by norm_num)], pow_succ, pow_mul]; simp
  · rw [sgn4, if_neg (by omega), show (4 * t + 3) * (4 * t + 3 - 1) / 2 = 2 * (4 * t * t + 5 * t + 1) + 1 by
      rw [show 4 * t + 3 - 1 = 4 * t + 2 by omega,
        show (4 * t + 3) * (4 * t + 2) = 2 * (2 * (4 * t * t + 5 * t + 1) + 1) by ring,
        Nat.mul_div_cancel_left _ (by norm_num)], pow_succ, pow_mul]; simp

lemma cnt3_insert {z : ℕ} {S : Finset ℕ} (hz : z ∉ S) :
    cnt3 (insert z S) = if z % 4 = 3 then cnt3 S + 1 else cnt3 S := by
  unfold cnt3
  rw [filter_insert]
  split_ifs with h
  · exact card_insert_of_notMem (fun hm => hz (mem_filter.mp hm).1)
  · rfl

lemma cnt35_insert {z : ℕ} {S : Finset ℕ} (hz : z ∉ S) :
    cnt35 (insert z S) = if (z % 8 = 3 ∨ z % 8 = 5) then cnt35 S + 1 else cnt35 S := by
  unfold cnt35
  rw [filter_insert]
  split_ifs with h
  · exact card_insert_of_notMem (fun hm => hz (mem_filter.mp hm).1)
  · rfl

lemma cnt3_union {P Q : Finset ℕ} (hd : Disjoint P Q) : cnt3 (P ∪ Q) = cnt3 P + cnt3 Q := by
  unfold cnt3
  rw [filter_union, card_union_of_disjoint (disjoint_filter_filter hd)]

lemma sgn4_succ (a : ℕ) : (-1 : ℤ) ^ a * sgn4 a = sgn4 (a + 1) := by
  have h4 : a % 4 = 0 ∨ a % 4 = 1 ∨ a % 4 = 2 ∨ a % 4 = 3 := by omega
  rcases h4 with h | h | h | h
  · rw [Even.neg_one_pow (Nat.even_iff.mpr (by omega)), sgn4, sgn4, if_pos (by omega),
      if_pos (by omega)]; norm_num
  · rw [Odd.neg_one_pow (Nat.odd_iff.mpr (by omega)), sgn4, sgn4, if_pos (by omega),
      if_neg (by omega)]; norm_num
  · rw [Even.neg_one_pow (Nat.even_iff.mpr (by omega)), sgn4, sgn4, if_neg (by omega),
      if_neg (by omega)]; norm_num
  · rw [Odd.neg_one_pow (Nat.odd_iff.mpr (by omega)), sgn4, sgn4, if_neg (by omega),
      if_pos (by omega)]; norm_num

/-! ## 1. The reciprocity sum rule -/

lemma jac_prod_left (s : Finset ℕ) (b : ℕ) :
    jacobiSym ((∏ y ∈ s, y : ℕ) : ℤ) b = ∏ y ∈ s, jacobiSym (y : ℤ) b := by
  induction s using Finset.induction_on with
  | empty => simp [jacobiSym.one_left]
  | insert z s hz ih =>
    rw [prod_insert hz, prod_insert hz, Nat.cast_mul, jacobiSym.mul_left, ih]

lemma chi4_prod (s : Finset ℕ) (hodd : ∀ x ∈ s, Odd x) :
    ∏ y ∈ s, ZMod.χ₄ (y : ZMod 4) = (-1) ^ cnt3 s := by
  induction s using Finset.induction_on with
  | empty => simp [cnt3]
  | insert z s hz ih =>
    rw [prod_insert hz, ih (fun x hx => hodd x (mem_insert_of_mem hx)), cnt3_insert hz]
    rcases Nat.odd_mod_four_iff.mp (Nat.odd_iff.mp (hodd z (mem_insert_self z s))) with h | h
    · rw [ZMod.χ₄_nat_one_mod_four h, if_neg (by omega), one_mul]
    · rw [ZMod.χ₄_nat_three_mod_four h, if_pos h, pow_succ, mul_comm]

lemma qr_prod (z : ℕ) (hz : Odd z) (s : Finset ℕ) (hodd : ∀ x ∈ s, Odd x) :
    ∏ y ∈ s, qrSign z y = if z % 4 = 3 then (-1) ^ cnt3 s else 1 := by
  rcases Nat.odd_mod_four_iff.mp (Nat.odd_iff.mp hz) with h | h
  · rw [if_neg (by omega)]
    refine prod_eq_one (fun y _ => ?_)
    rw [qrSign, ZMod.χ₄_nat_one_mod_four h, jacobiSym.one_left]
  · rw [if_pos h, ← chi4_prod s hodd]
    refine prod_congr rfl (fun y hy => ?_)
    rw [qrSign, ZMod.χ₄_nat_three_mod_four h, jacobiSym.at_neg_one (hodd y hy)]

/-- The double product of Jacobi symbols over ordered pairs of distinct elements equals
`(-1)^(a(a-1)/2)`. -/
theorem pair_prod (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x)
    (hcop : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → Nat.Coprime x y) :
    ∏ x ∈ S, ∏ y ∈ S.erase x, jacobiSym (y : ℤ) x = sgn4 (cnt3 S) := by
  induction S using Finset.induction_on with
  | empty => simp [sgn4, cnt3]
  | insert z S hz ih =>
    have hoddS : ∀ x ∈ S, Odd x := fun x hx => hodd x (mem_insert_of_mem hx)
    have hcopS : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → Nat.Coprime x y := fun x hx y hy hxy =>
      hcop x (mem_insert_of_mem hx) y (mem_insert_of_mem hy) hxy
    have hzo : Odd z := hodd z (mem_insert_self z S)
    have h1 : ∏ x ∈ insert z S, ∏ y ∈ (insert z S).erase x, jacobiSym (y : ℤ) x =
        (∏ y ∈ S, qrSign z y) * ∏ x ∈ S, ∏ y ∈ S.erase x, jacobiSym (y : ℤ) x := by
      rw [prod_insert hz, erase_insert hz]
      have h2 : ∀ x ∈ S, ∏ y ∈ (insert z S).erase x, jacobiSym (y : ℤ) x =
          jacobiSym (z : ℤ) x * ∏ y ∈ S.erase x, jacobiSym (y : ℤ) x := by
        intro x hx
        have hne : z ≠ x := fun h => hz (h ▸ hx)
        rw [erase_insert_of_ne hne, prod_insert (fun h => hz (mem_of_mem_erase h))]
      rw [prod_congr rfl h2, prod_mul_distrib, ← mul_assoc, ← prod_mul_distrib]
      congr 1
      refine prod_congr rfl (fun y hy => ?_)
      have hne : z ≠ y := fun h => hz (h ▸ hy)
      have hc : Int.gcd (z : ℤ) (y : ℤ) = 1 := by
        rw [Int.gcd_natCast_natCast]
        exact hcop z (mem_insert_self z S) y (mem_insert_of_mem hy) hne
      rw [jacobiSym.quadratic_reciprocity' (hoddS y hy) hzo, mul_assoc, ← sq,
        jacobiSym.sq_one hc, mul_one]
    rw [h1, ih hoddS hcopS, qr_prod z hzo S hoddS, cnt3_insert hz]
    split_ifs
    · exact sgn4_succ _
    · exact one_mul _

/-- **Reciprocity sum rule (general form).** Let `S` be a finite set of odd, pairwise coprime
naturals, and for each `x ∈ S` let `c x` be an integer with `∏_{y ∈ S, y ≠ x} y ≡ c x (mod x)`.
Then `(-1)^(a(a-1)/2) = ∏_{x ∈ S} J(c x | x)` where `a = #{x ∈ S : x ≡ 3 mod 4}`. -/
theorem recip_sum_rule (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x)
    (hcop : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → Nat.Coprime x y) (c : ℕ → ℤ)
    (hres : ∀ x ∈ S, ((∏ y ∈ S.erase x, y : ℕ) : ℤ) ≡ c x [ZMOD x]) :
    sgn4 (cnt3 S) = ∏ x ∈ S, jacobiSym (c x) x := by
  rw [← pair_prod S hodd hcop]
  refine prod_congr rfl (fun x hx => ?_)
  rw [← jac_prod_left]
  exact jacobiSym.mod_left' (hres x hx)

/-- Same, with the sign written as `(-1)^(a(a-1)/2)`. -/
theorem recip_sum_rule' (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x)
    (hcop : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → Nat.Coprime x y) (c : ℕ → ℤ)
    (hres : ∀ x ∈ S, ((∏ y ∈ S.erase x, y : ℕ) : ℤ) ≡ c x [ZMOD x]) :
    (-1 : ℤ) ^ (cnt3 S * (cnt3 S - 1) / 2) = ∏ x ∈ S, jacobiSym (c x) x := by
  rw [← sgn4_eq]; exact recip_sum_rule S hodd hcop c hres

/-- Special case `c x = 1` for all `x`: `a ≡ 0, 1 (mod 4)`. -/
theorem recip_one (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x)
    (hcop : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → Nat.Coprime x y)
    (hres : ∀ x ∈ S, ((∏ y ∈ S.erase x, y : ℕ) : ℤ) ≡ 1 [ZMOD x]) :
    cnt3 S % 4 = 0 ∨ cnt3 S % 4 = 1 := by
  have h := recip_sum_rule S hodd hcop (fun _ => 1) hres
  simp only [jacobiSym.one_left, prod_const_one] at h
  by_contra hc
  rw [sgn4, if_neg (by omega)] at h
  norm_num at h

/-- Special case `c x = -1` for all `x`: `a ≡ 0, 3 (mod 4)`. -/
theorem recip_neg_one (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x)
    (hcop : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → Nat.Coprime x y)
    (hres : ∀ x ∈ S, ((∏ y ∈ S.erase x, y : ℕ) : ℤ) ≡ -1 [ZMOD x]) :
    cnt3 S % 4 = 0 ∨ cnt3 S % 4 = 3 := by
  have h := recip_sum_rule S hodd hcop (fun _ => -1) hres
  rw [prod_congr rfl (fun x hx => jacobiSym.at_neg_one (hodd x hx)), chi4_prod S hodd] at h
  have h4 : cnt3 S % 4 = 0 ∨ cnt3 S % 4 = 1 ∨ cnt3 S % 4 = 2 ∨ cnt3 S % 4 = 3 := by omega
  rcases h4 with h' | h' | h' | h'
  · exact Or.inl h'
  · rw [sgn4, if_pos (by omega), Odd.neg_one_pow (Nat.odd_iff.mpr (by omega))] at h
    norm_num at h
  · rw [sgn4, if_neg (by omega), Even.neg_one_pow (Nat.even_iff.mpr (by omega))] at h
    norm_num at h
  · exact Or.inr h'

/-- Special case `c x = (d x)^2` with `d x` coprime to `x`: `a ≡ 0, 1 (mod 4)`. -/
theorem recip_sq (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x)
    (hcop : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → Nat.Coprime x y) (d : ℕ → ℤ)
    (hd : ∀ x ∈ S, Int.gcd (d x) x = 1)
    (hres : ∀ x ∈ S, ((∏ y ∈ S.erase x, y : ℕ) : ℤ) ≡ d x ^ 2 [ZMOD x]) :
    cnt3 S % 4 = 0 ∨ cnt3 S % 4 = 1 := by
  have h := recip_sum_rule S hodd hcop (fun x => d x ^ 2) hres
  rw [prod_eq_one (fun x hx => jacobiSym.sq_one' (hd x hx))] at h
  by_contra hc
  rw [sgn4, if_neg (by omega)] at h
  norm_num at h

/-! ## 2. The mod-8 step and the general value theorem -/

lemma sq_mod8 (x : ℕ) (hx : Odd x) : (x : ZMod 8) * x = 1 := by
  have h : x % 8 = 1 ∨ x % 8 = 3 ∨ x % 8 = 5 ∨ x % 8 = 7 := by
    have := Nat.odd_iff.mp hx; omega
  rw [← ZMod.natCast_mod x 8]
  rcases h with h | h | h | h <;> rw [h] <;> decide

lemma prod_sq_mod8 (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x) :
    (∏ x ∈ S, (x : ZMod 8)) * (∏ x ∈ S, (x : ZMod 8)) = 1 := by
  rw [← prod_mul_distrib]
  exact prod_eq_one (fun x hx => sq_mod8 x (hodd x hx))

/-- Invariant: `N ≡ (-1)^a + 4b` and `T ≡ |S| + 6a + 4b (mod 8)`, `a = cnt3`, `b = cnt35`. -/
theorem mod8_inv (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x) :
    ∏ x ∈ S, (x : ZMod 8) = (-1) ^ cnt3 S + 4 * (cnt35 S : ZMod 8) ∧
    ∑ x ∈ S, (x : ZMod 8) = S.card + 6 * (cnt3 S : ZMod 8) + 4 * (cnt35 S : ZMod 8) := by
  induction S using Finset.induction_on with
  | empty => simp [cnt3, cnt35]
  | insert z S hz ih =>
    obtain ⟨hM, hT⟩ := ih (fun x hx => hodd x (mem_insert_of_mem hx))
    have hzo := Nat.odd_iff.mp (hodd z (mem_insert_self z S))
    rw [prod_insert hz, sum_insert hz, card_insert_of_notMem hz, cnt3_insert hz, cnt35_insert hz,
      hM, hT]
    have hs := neg_one_pow_eq_or (ZMod 8) (cnt3 S)
    have h8 : (8 : ZMod 8) = 0 := by decide
    have hr : z % 8 = 1 ∨ z % 8 = 3 ∨ z % 8 = 5 ∨ z % 8 = 7 := by omega
    obtain ⟨j, hj⟩ : ∃ j, z = 8 * j + z % 8 := ⟨z / 8, (Nat.div_add_mod z 8).symm⟩
    generalize cnt35 S = b
    generalize S.card = m
    rcases hr with h | h | h | h
    · rw [if_neg (by omega), if_neg (by omega), hj, h]
      push_cast
      generalize ((-1 : ZMod 8)) ^ cnt3 S = s at hs ⊢
      refine ⟨by linear_combination (j : ZMod 8) * (s + 4 * b) * h8, by
        linear_combination (j : ZMod 8) * h8⟩
    · rw [if_pos (by omega), if_pos (by omega), hj, h, pow_succ]
      push_cast
      generalize ((-1 : ZMod 8)) ^ cnt3 S = s at hs ⊢
      refine ⟨?_, by linear_combination ((j : ZMod 8) - 1) * h8⟩
      generalize (j : ZMod 8) = J
      generalize (b : ZMod 8) = B
      rcases hs with rfl | rfl <;> revert J B <;> decide
    · rw [if_neg (by omega), if_pos (by omega), hj, h]
      push_cast
      generalize ((-1 : ZMod 8)) ^ cnt3 S = s at hs ⊢
      refine ⟨?_, by linear_combination (j : ZMod 8) * h8⟩
      generalize (j : ZMod 8) = J
      generalize (b : ZMod 8) = B
      rcases hs with rfl | rfl <;> revert J B <;> decide
    · rw [if_pos (by omega), if_neg (by omega), hj, h, pow_succ]
      push_cast
      generalize ((-1 : ZMod 8)) ^ cnt3 S = s at hs ⊢
      refine ⟨?_, by linear_combination (j : ZMod 8) * h8⟩
      generalize (j : ZMod 8) = J
      generalize (b : ZMod 8) = B
      rcases hs with rfl | rfl <;> revert J B <;> decide

/-- `A(S) ≡ M(S) T(S) (mod 8)` for odd `S` (uses `x⁻¹ ≡ x mod 8`). -/
lemma sum_erase_mod8 (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x) :
    ∑ y ∈ S, ∏ w ∈ S.erase y, (w : ZMod 8) = (∏ w ∈ S, (w : ZMod 8)) * ∑ w ∈ S, (w : ZMod 8) := by
  rw [mul_sum]
  refine sum_congr rfl (fun y hy => ?_)
  have hsq := sq_mod8 y (hodd y hy)
  rw [← mul_prod_erase S (fun w => (w : ZMod 8)) hy]
  linear_combination (-(∏ w ∈ S.erase y, (w : ZMod 8))) * hsq

/-- **General mod-8 law.** For odd `S` with `∑_x ∏_{y≠x} y = v N + c` in `ℤ` (`N = ∏ S`):
`|S| ≡ v + (c - 1) N + 2a + (-1)^a (mod 8)`. No coprimality needed. -/
theorem card_mod8_general (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x) (v c : ℤ)
    (hE : ((∑ x ∈ S, ∏ y ∈ S.erase x, y : ℕ) : ℤ) = v * (∏ y ∈ S, y : ℕ) + c) :
    (S.card : ZMod 8) = v + (c - 1) * ∏ y ∈ S, (y : ZMod 8) + 2 * cnt3 S + (-1) ^ cnt3 S := by
  obtain ⟨hM, hT⟩ := mod8_inv S hodd
  have hNT := sum_erase_mod8 S hodd
  have hc := congrArg (Int.cast : ℤ → ZMod 8) hE
  push_cast at hc
  rw [hc] at hNT
  have hN2 := prod_sq_mod8 S hodd
  have h8 : (8 : ZMod 8) = 0 := by decide
  generalize ∏ w ∈ S, (w : ZMod 8) = N at hM hNT hN2 ⊢
  generalize ∑ w ∈ S, (w : ZMod 8) = T at hT hNT
  have hT1 : T = v + c * N := by linear_combination N * hNT.symm - (T - v) * hN2
  linear_combination hT1 - hT + hM - (cnt3 S : ZMod 8) * h8

lemma prod_eq_mul_erase {S : Finset ℕ} {x : ℕ} (hx : x ∈ S) :
    ∏ y ∈ S, y = x * ∏ y ∈ S.erase x, y := (mul_prod_erase S (fun y => y) hx).symm

lemma sum_split {S : Finset ℕ} {x : ℕ} (hx : x ∈ S) :
    ∃ k, ∑ y ∈ S, ∏ w ∈ S.erase y, w = (∏ w ∈ S.erase x, w) + x * k := by
  rw [← add_sum_erase S _ hx]
  obtain ⟨k, hk⟩ : x ∣ ∑ y ∈ S.erase x, ∏ w ∈ S.erase y, w := by
    refine dvd_sum (fun y hy => ?_)
    exact dvd_prod_of_mem (fun w => w) (mem_erase.mpr ⟨fun h => (ne_of_mem_erase hy) h.symm, hx⟩)
  exact ⟨k, by rw [hk]⟩

/-- Pairwise coprimality follows from `∏_{y≠x} y ≡ ±1 (mod x)`. -/
lemma cop_of_res (r : ℤ) (hr : r = 1 ∨ r = -1) {S : Finset ℕ}
    (hres : ∀ x ∈ S, ((∏ w ∈ S.erase x, w : ℕ) : ℤ) ≡ r [ZMOD x]) :
    ∀ x ∈ S, ∀ y ∈ S, x ≠ y → Nat.Coprime x y := by
  intro x hx y hy hxy
  obtain ⟨c, hc⟩ := (Int.ModEq.dvd (hres x hx).symm)
  have hr2 : r * r = 1 := by rcases hr with rfl | rfl <;> norm_num
  have hcp : Nat.Coprime x (∏ w ∈ S.erase x, w) := by
    rw [← Nat.isCoprime_iff_coprime]
    exact ⟨-c * r, r, by linear_combination r * hc + hr2⟩
  exact hcp.coprime_dvd_right (dvd_prod_of_mem (fun w => w) (mem_erase.mpr ⟨fun h => hxy h.symm, hy⟩))

lemma res_of_eq {S : Finset ℕ} {v c : ℤ}
    (hE : ((∑ x ∈ S, ∏ y ∈ S.erase x, y : ℕ) : ℤ) = v * (∏ y ∈ S, y : ℕ) + c) {x : ℕ} (hx : x ∈ S) :
    ((∏ w ∈ S.erase x, w : ℕ) : ℤ) ≡ c [ZMOD x] := by
  obtain ⟨k, hk⟩ := sum_split hx
  rw [hk, prod_eq_mul_erase hx] at hE
  push_cast at hE
  refine (Int.modEq_iff_dvd.mpr ⟨v * (∏ w ∈ S.erase x, (w : ℤ)) - k, ?_⟩).symm
  push_cast
  linear_combination hE

/-- **Value theorem, `ε = +1`.** Odd `S`, `∑ N/x = v N + 1` ⟹ `|S| ≡ v + 1 (mod 8)`. -/
theorem value_card_pos (S : Finset ℕ) (v : ℕ) (hodd : ∀ x ∈ S, Odd x)
    (hE : ∑ x ∈ S, ∏ y ∈ S.erase x, y = v * ∏ y ∈ S, y + 1) :
    S.card % 8 = (v + 1) % 8 := by
  have hEz : ((∑ x ∈ S, ∏ y ∈ S.erase x, y : ℕ) : ℤ) = (v : ℤ) * (∏ y ∈ S, y : ℕ) + 1 := by
    exact_mod_cast hE
  have hres := fun x hx => res_of_eq hEz (x := x) hx
  have ha := recip_one S hodd (cop_of_res 1 (Or.inl rfl) hres) hres
  have h := card_mod8_general S hodd v 1 hEz
  have h8 : (8 : ZMod 8) = 0 := by decide
  have hm : (S.card : ZMod 8) = ((v + 1 : ℕ) : ZMod 8) := by
    rw [h]; push_cast
    rcases ha with h' | h'
    · obtain ⟨t, ht⟩ : ∃ t, cnt3 S = 4 * t := ⟨cnt3 S / 4, by omega⟩
      rw [ht, Even.neg_one_pow ⟨2 * t, by ring⟩]; push_cast
      linear_combination (t : ZMod 8) * h8
    · obtain ⟨t, ht⟩ : ∃ t, cnt3 S = 4 * t + 1 := ⟨cnt3 S / 4, by omega⟩
      rw [ht, Odd.neg_one_pow ⟨2 * t, by ring⟩]; push_cast
      linear_combination (t : ZMod 8) * h8
  exact (ZMod.natCast_eq_natCast_iff' _ _ 8).mp hm

/-- **Value theorem, `ε = -1`.** Odd `S`, `∑ N/x + 1 = v N` ⟹ `|S| ≡ v - 1 (mod 8)`.
(Znám / primary pseudoperfect: `v = 1`, `|S| ≡ 0`.) -/
theorem value_card_neg (S : Finset ℕ) (v : ℕ) (hodd : ∀ x ∈ S, Odd x)
    (hE : ∑ x ∈ S, ∏ y ∈ S.erase x, y + 1 = v * ∏ y ∈ S, y) :
    S.card % 8 = (v + 7) % 8 := by
  have hEz : ((∑ x ∈ S, ∏ y ∈ S.erase x, y : ℕ) : ℤ) = (v : ℤ) * (∏ y ∈ S, y : ℕ) + (-1) := by
    have : ((∑ x ∈ S, ∏ y ∈ S.erase x, y : ℕ) : ℤ) + 1 = (v : ℤ) * (∏ y ∈ S, y : ℕ) := by
      exact_mod_cast hE
    linear_combination this
  have hres := fun x hx => res_of_eq hEz (x := x) hx
  have ha := recip_neg_one S hodd (cop_of_res (-1) (Or.inr rfl) hres) hres
  have h := card_mod8_general S hodd v (-1) hEz
  obtain ⟨hM, -⟩ := mod8_inv S hodd
  rw [hM] at h
  have h8 : (8 : ZMod 8) = 0 := by decide
  have hm : (S.card : ZMod 8) = ((v + 7 : ℕ) : ZMod 8) := by
    rw [h]; push_cast
    rcases ha with h' | h'
    · obtain ⟨t, ht⟩ : ∃ t, cnt3 S = 4 * t := ⟨cnt3 S / 4, by omega⟩
      rw [ht, Even.neg_one_pow ⟨2 * t, by ring⟩]; push_cast
      linear_combination ((t : ZMod 8) - 1 - (cnt35 S : ZMod 8)) * h8
    · obtain ⟨t, ht⟩ : ∃ t, cnt3 S = 4 * t + 3 := ⟨cnt3 S / 4, by omega⟩
      rw [ht, Odd.neg_one_pow ⟨2 * t + 1, by ring⟩]; push_cast
      linear_combination ((t : ZMod 8) - (cnt35 S : ZMod 8)) * h8
  exact (ZMod.natCast_eq_natCast_iff' _ _ 8).mp hm

end Erdos307.K1
