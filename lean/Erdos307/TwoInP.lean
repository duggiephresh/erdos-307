import Erdos307.Forcing
import K1.Basic
-- Claims: C82 (the seven laws; see CLAIMS.md and LEAN_COVERAGE.md)

/-!
# Erdős #307: the laws for solutions with `2 ∈ P`

Let `(P, Q)` be a solution in pairwise coprime positive integers with `2 ∈ P`. Put
`P' = P \ {2}` and `U' = (P ∪ Q) \ {2}`; every element of `U'` is odd. Write
`a' = #{x ∈ U' : x ≡ 3 mod 4}`, `b' = #{x ∈ U' : x ≡ 3, 5 mod 8}`, `b_Q` for the same count on `Q`,
`T(S) = ∑_{x ∈ S} x`. The seven laws (items 1–7 of T6 in `reciprocity/REPORT.md`) are:

1. `|Q|` is even;
2. `(-1)^(a'(a'-1)/2) = (-1)^b'`;
3. `M(Q) ≡ M(P')·(1 + 2·T(P')) (mod 16)`;
4. `|P'| ≡ a' (mod 2)`;
5. `T(Q) ≡ 2·(-1)^a' + 8·(b' + b_Q) (mod 16)`;
6. `T(P') ≡ -a' (mod 4)`;
7. `#{x ∈ U' : x ≡ 1 mod 4} ≡ 2 (mod 4)`.

Items 1, 3, 4 and 5 use only the forcing identities `A P = M Q`, `A Q = M P` modulo 16
(`t6_coprime_pure_2adic`). Item 2 is quadratic reciprocity, taken here from the reciprocity sum rule
of `K1.Basic` (`K1.recip_sum_rule'`). Items 6 and 7 combine item 2 with the forcing identities
modulo 8. No parity assumption on `|P|` is made.

* `two_mem_reciprocity`: items 7 and 2, for `2 ∈ P ∪ Q`.
* `t6_coprime_pure_2adic`: items 1, 3, 4, 5.
* `t6_coprime_all`: all seven items, pairwise coprime integers.
* `t6_prime_all`: all seven items, sets of primes.
-/

namespace Erdos307.TwoInP

open Finset

/-! ## Counting and small arithmetic -/

/-- Count of elements `x ∈ S` with `x ≡ 3 (mod 4)`. -/
def cnt3mod4 (S : Finset ℕ) : ℕ := (S.filter (fun x => x % 4 = 3)).card

/-- Count of elements `x ∈ S` with `x ≡ 1 (mod 4)`. -/
def cnt1mod4 (S : Finset ℕ) : ℕ := (S.filter (fun x => x % 4 = 1)).card

/-- Count of elements `x ∈ S` with `x ≡ 3` or `5 (mod 8)`. -/
def cnt35mod8 (S : Finset ℕ) : ℕ := (S.filter (fun x => x % 8 = 3 ∨ x % 8 = 5)).card

/-- Count of elements `x ∈ S` with `x ≡ 5` or `7 (mod 8)`. -/
def cnt57mod8 (S : Finset ℕ) : ℕ := (S.filter (fun x => x % 8 = 5 ∨ x % 8 = 7)).card

lemma cnt3mod4_insert {u : ℕ} {s : Finset ℕ} (hu : u ∉ s) :
    cnt3mod4 (insert u s) = cnt3mod4 s + if u % 4 = 3 then 1 else 0 := by
  unfold cnt3mod4
  rw [Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp [hu])]
  · omega

lemma cnt1mod4_insert {u : ℕ} {s : Finset ℕ} (hu : u ∉ s) :
    cnt1mod4 (insert u s) = cnt1mod4 s + if u % 4 = 1 then 1 else 0 := by
  unfold cnt1mod4
  rw [Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp [hu])]
  · omega

lemma cnt35mod8_insert {u : ℕ} {s : Finset ℕ} (hu : u ∉ s) :
    cnt35mod8 (insert u s) = cnt35mod8 s + if u % 8 = 3 ∨ u % 8 = 5 then 1 else 0 := by
  unfold cnt35mod8
  rw [Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp [hu])]
  · omega

lemma cnt57mod8_insert {u : ℕ} {s : Finset ℕ} (hu : u ∉ s) :
    cnt57mod8 (insert u s) = cnt57mod8 s + if u % 8 = 5 ∨ u % 8 = 7 then 1 else 0 := by
  unfold cnt57mod8
  rw [Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp [hu])]
  · omega

lemma half_mul_pred_mod_two (a : ℕ) :
    (a * (a - 1) / 2) % 2 = if a % 4 = 2 ∨ a % 4 = 3 then 1 else 0 := by
  have div2 : ∀ k : ℕ, 2 * k / 2 = k := fun k => Nat.mul_div_cancel_left k (by omega)
  set q := a / 4
  set r := a % 4
  have hr : r < 4 := Nat.mod_lt a (by omega)
  have ha : a = 4 * q + r := (Nat.div_add_mod a 4).symm
  interval_cases r
  · rcases q with _ | q
    · have : a = 0 := by omega
      subst this; simp
    · have h1 : a = 4 * (q + 1) := by omega
      rw [h1, show 4 * (q + 1) - 1 = 4 * q + 3 by omega,
        show 4 * (q + 1) * (4 * q + 3) = 2 * (2 * (q + 1) * (4 * q + 3)) by ring, div2]
      simp [Nat.mul_mod]
  · have h1 : a = 4 * q + 1 := by omega
    rw [h1, show 4 * q + 1 - 1 = 4 * q by omega,
      show (4 * q + 1) * (4 * q) = 2 * ((4 * q + 1) * (2 * q)) by ring, div2]
    simp [Nat.mul_mod]
  · have h1 : a = 4 * q + 2 := by omega
    rw [h1, show 4 * q + 2 - 1 = 4 * q + 1 by omega,
      show (4 * q + 2) * (4 * q + 1) = 2 * ((2 * q + 1) * (4 * q + 1)) by ring, div2]
    have hm1 : (2 * q + 1) % 2 = 1 := by omega
    have hm2 : (4 * q + 1) % 2 = 1 := by omega
    rw [Nat.mul_mod, hm1, hm2]; decide
  · have h1 : a = 4 * q + 3 := by omega
    rw [h1, show 4 * q + 3 - 1 = 4 * q + 2 by omega,
      show (4 * q + 3) * (4 * q + 2) = 2 * ((4 * q + 3) * (2 * q + 1)) by ring, div2]
    have hm1 : (4 * q + 3) % 2 = 1 := by omega
    have hm2 : (2 * q + 1) % 2 = 1 := by omega
    rw [Nat.mul_mod, hm1, hm2]; decide

lemma neg_one_pow_eq_one_iff (n : ℕ) : (-1 : ℤ) ^ n = 1 ↔ n % 2 = 0 := by
  rcases Nat.even_or_odd n with ⟨k, rfl⟩ | ⟨k, rfl⟩
  · rw [show k + k = 2 * k by ring, pow_mul]
    simp [show (2 * k) % 2 = 0 by omega]
  · rw [pow_add, pow_mul]
    simp

lemma neg_one_pow_eq_neg_one_pow_iff (m n : ℕ) :
    (-1 : ℤ) ^ m = (-1 : ℤ) ^ n ↔ m % 2 = n % 2 := by
  rcases Nat.mod_two_eq_zero_or_one m with hm | hm <;>
    rcases Nat.mod_two_eq_zero_or_one n with hn | hn
  · have em : Even m := Nat.even_iff.mpr hm
    have en : Even n := Nat.even_iff.mpr hn
    simp [em.neg_one_pow, en.neg_one_pow, hm, hn]
  · have em : Even m := Nat.even_iff.mpr hm
    have on_ : Odd n := Nat.odd_iff.mpr hn
    simp [em.neg_one_pow, on_.neg_one_pow, hm, hn]
  · have om : Odd m := Nat.odd_iff.mpr hm
    have en : Even n := Nat.even_iff.mpr hn
    simp [om.neg_one_pow, en.neg_one_pow, hm, hn]
  · have om : Odd m := Nat.odd_iff.mpr hm
    have on_ : Odd n := Nat.odd_iff.mpr hn
    simp [om.neg_one_pow, on_.neg_one_pow, hm, hn]

lemma odd_of_coprime_two {x : ℕ} (h : Nat.Coprime x 2) : Odd x := by
  by_contra hne
  rw [Nat.not_odd_iff_even] at hne
  obtain ⟨k, rfl⟩ := hne
  have hd : 2 ∣ Nat.gcd (k + k) 2 := Nat.dvd_gcd ⟨k, by ring⟩ (dvd_refl 2)
  have hg : Nat.gcd (k + k) 2 = 1 := h
  omega

lemma cnt3mod4_eq_cnt3 (S : Finset ℕ) : cnt3mod4 S = K1.cnt3 S := rfl

lemma M_insert {S : Finset ℕ} {x : ℕ} (hxS : x ∉ S) : M (insert x S) = x * M S := by
  unfold M
  rw [Finset.prod_insert hxS]

lemma A_insert {S : Finset ℕ} {x : ℕ} (hS : ∀ a ∈ S, 0 < a) (hx : 0 < x) (hxS : x ∉ S) :
    A (insert x S) = x * A S + M S := by
  have hpos : ∀ a ∈ insert x S, 0 < a := by
    intro a ha
    rcases Finset.mem_insert.1 ha with rfl | h
    · exact hx
    · exact hS a h
  have e := sum_inv_eq hpos
  rw [Finset.sum_insert hxS, sum_inv_eq hS, M_insert hxS] at e
  have hMS : (M S : ℚ) ≠ 0 := by exact_mod_cast (M_pos hS).ne'
  have hx0 : (x : ℚ) ≠ 0 := by exact_mod_cast hx.ne'
  have key : (A (insert x S) : ℚ) = x * A S + M S := by
    rw [Nat.cast_mul] at e
    field_simp at e
    linarith
  exact_mod_cast key

lemma prod_odd_of_odd {S : Finset ℕ} (hodd : ∀ x ∈ S, Odd x) : Odd (M S) :=
  Nat.odd_iff.mpr (by
    induction S using Finset.induction_on with
    | empty => simp [M]
    | insert a s ha ih =>
      rw [M_insert ha, Nat.mul_mod]
      have ha1 := Nat.odd_iff.mp (hodd a (mem_insert_self a s))
      have hs1 := ih (fun z hz => hodd z (mem_insert_of_mem hz))
      rw [ha1, hs1])

lemma odd_sq_mod_eight {m : ℕ} (hm : Odd m) : m ^ 2 % 8 = 1 := by
  obtain ⟨k, rfl⟩ := hm
  have : (2 * k + 1) ^ 2 = 4 * (k * (k + 1)) + 1 := by ring
  rw [this]
  rcases Nat.even_or_odd k with ⟨t, rfl⟩ | ⟨t, rfl⟩
  · have : (t + t) * (t + t + 1) = 2 * (t * (2 * t + 1)) := by ring
    omega
  · have : (2 * t + 1) * (2 * t + 1 + 1) = 2 * ((2 * t + 1) * (t + 1)) := by ring
    omega

lemma M_union {P Q : Finset ℕ} (h : Disjoint P Q) : M (P ∪ Q) = M P * M Q := Finset.prod_union h

lemma pos_union {P Q : Finset ℕ} (hP : ∀ a ∈ P, 0 < a) (hQ : ∀ b ∈ Q, 0 < b) :
    ∀ x ∈ P ∪ Q, 0 < x := by
  intro x hx
  rcases Finset.mem_union.1 hx with h | h
  · exact hP x h
  · exact hQ x h

lemma A_union {P Q : Finset ℕ} (hP : ∀ a ∈ P, 0 < a) (hQ : ∀ b ∈ Q, 0 < b) (h : Disjoint P Q) :
    A (P ∪ Q) = A P * M Q + A Q * M P := by
  have e := sum_inv_eq (pos_union hP hQ)
  rw [Finset.sum_union h, sum_inv_eq hP, sum_inv_eq hQ, M_union h] at e
  have hMP : (M P : ℚ) ≠ 0 := by exact_mod_cast (M_pos hP).ne'
  have hMQ : (M Q : ℚ) ≠ 0 := by exact_mod_cast (M_pos hQ).ne'
  have key : (A (P ∪ Q) : ℚ) = A P * M Q + A Q * M P := by
    rw [Nat.cast_mul] at e
    field_simp at e
    linarith
  exact_mod_cast key

/-- In a solution with `P`, `Q` disjoint, `A (P ∪ Q) = M P ^ 2 + M Q ^ 2`. -/
lemma A_union_eq_sq {P Q : Finset ℕ} (hP : Admissible P) (hQ : Admissible Q) (hd : Disjoint P Q)
    (heq : (∑ a ∈ P, (a : ℚ)⁻¹) * (∑ b ∈ Q, (b : ℚ)⁻¹) = 1) :
    A (P ∪ Q) = M P ^ 2 + M Q ^ 2 := by
  obtain ⟨e1, e2⟩ := (forcing hP hQ).1 heq
  rw [A_union hP.1 hQ.1 hd, e1, e2]
  ring

/-! ## Quadratic reciprocity for the cofactors, from the K1 sum rule -/

theorem prod_jacobiSym_two {S' : Finset ℕ} (hodd : ∀ x ∈ S', Odd x) :
    ∏ x ∈ S', jacobiSym (2 : ℤ) x = (-1 : ℤ) ^ (cnt35mod8 S') := by
  induction S' using Finset.induction_on with
  | empty => simp [cnt35mod8]
  | insert u s hu ih =>
    have hu_odd : Odd u := hodd u (mem_insert_self u s)
    have hs_odd : ∀ x ∈ s, Odd x := fun x hx => hodd x (mem_insert_of_mem hx)
    rw [Finset.prod_insert hu, ih hs_odd, cnt35mod8_insert hu, jacobiSym.at_two hu_odd,
      ZMod.χ₈_nat_eq_if_mod_eight, ite_eq_right (Nat.mod_two_ne_zero.mpr (Nat.odd_iff.mp hu_odd))]
    have hu8 : u % 8 = 1 ∨ u % 8 = 3 ∨ u % 8 = 5 ∨ u % 8 = 7 := by
      have := Nat.odd_iff.mp hu_odd; omega
    rcases hu8 with h | h | h | h
    · simp [h]
    · simp [h, pow_add, mul_comm]
    · simp [h, pow_add, mul_comm]
    · simp [h]

/-- If `J(2·∏_{y ≠ x} y | x) = 1` for every `x` in a pairwise coprime set `S'` of odd numbers, then
`b + a(a-1)/2` is even (`a`, `b` the counts of `x ≡ 3 mod 4` and of `x ≡ 3, 5 mod 8`). The sign of the
cofactor product comes from `K1.recip_sum_rule'`. -/
theorem two_mem_reciprocity_pos {S' : Finset ℕ} (hodd : ∀ x ∈ S', Odd x)
    (hcop : (S' : Set ℕ).Pairwise Nat.Coprime)
    (hjac : ∀ x ∈ S', jacobiSym (2 * ∏ y ∈ S'.erase x, (y : ℤ)) x = 1) :
    (cnt35mod8 S' + cnt3mod4 S' * (cnt3mod4 S' - 1) / 2) % 2 = 0 := by
  have hcop' : ∀ x ∈ S', ∀ y ∈ S', x ≠ y → Nat.Coprime x y :=
    fun x hx y hy hxy => hcop hx hy hxy
  have hrule := K1.recip_sum_rule' S' hodd hcop' (fun x => ∏ y ∈ S'.erase x, (y : ℤ))
    (fun x _ => by push_cast; exact Int.ModEq.refl _)
  have h1 : ∏ x ∈ S', jacobiSym (2 * ∏ y ∈ S'.erase x, (y : ℤ)) x = 1 := Finset.prod_eq_one hjac
  have hsplit : (∏ x ∈ S', jacobiSym (2 * ∏ y ∈ S'.erase x, (y : ℤ)) x) =
      (∏ x ∈ S', jacobiSym (2 : ℤ) x) * ∏ x ∈ S', jacobiSym (∏ y ∈ S'.erase x, (y : ℤ)) x := by
    rw [← Finset.prod_mul_distrib]
    exact Finset.prod_congr rfl fun x _ => jacobiSym.mul_left 2 _ x
  rw [hsplit, prod_jacobiSym_two hodd, ← hrule, ← cnt3mod4_eq_cnt3, ← pow_add,
    neg_one_pow_eq_one_iff] at h1
  exact h1

/-! ## The mod-8 collapse -/

private lemma mul_mod_eight_reduce (a b d : ℕ) (hb : b % 8 = d % 8) :
    (a * b) % 8 = ((a % 8) * d) % 8 := by
  rw [Nat.mul_mod a b 8, hb, Nat.mul_mod (a % 8) d 8, Nat.mod_mod]

private lemma odd_M_step_arith (u m a b : ℕ) (hm : m < 8) (ha : a < 2) (hb : b < 2)
    (hm_eq : m = ((if a = 0 then 1 else 7) * (if b = 0 then 1 else 5)) % 8)
    (hu : u % 8 = 1 ∨ u % 8 = 3 ∨ u % 8 = 5 ∨ u % 8 = 7) :
    (u * m) % 8 =
      ((if (a + if u % 4 = 3 then 1 else 0) % 2 = 0 then 1 else 7) *
        (if (b + if u % 8 = 3 ∨ u % 8 = 5 then 1 else 0) % 2 = 0 then 1 else 5)) % 8 := by
  rw [show (u * m) % 8 = ((u % 8) * m) % 8 by rw [Nat.mul_mod]; simp [Nat.mod_eq_of_lt hm]]
  subst hm_eq
  rcases hu with hu | hu | hu | hu <;>
    (have hu4 : u % 4 = (u % 8) % 4 := by omega) <;>
    interval_cases ha_v : a <;>
    interval_cases hb_v : b <;>
    simp [hu, hu4]

lemma odd_M_mod_eight {S' : Finset ℕ} (hodd : ∀ x ∈ S', Odd x) :
    M S' % 8 =
      ((if cnt3mod4 S' % 2 = 0 then 1 else 7) * (if cnt35mod8 S' % 2 = 0 then 1 else 5)) % 8 := by
  induction S' using Finset.induction_on with
  | empty => simp [M, cnt3mod4, cnt35mod8]
  | insert u s hu ih =>
    have hu_odd : Odd u := hodd u (mem_insert_self u s)
    have hs_odd : ∀ x ∈ s, Odd x := fun x hx => hodd x (mem_insert_of_mem hx)
    have hstep := odd_M_step_arith u (M s % 8) (cnt3mod4 s % 2) (cnt35mod8 s % 2)
      (Nat.mod_lt _ (by omega)) (Nat.mod_lt _ (by omega)) (Nat.mod_lt _ (by omega))
      (ih hs_odd) (by have := Nat.odd_iff.mp hu_odd; omega)
    rw [M_insert hu]
    have hred : (u * M s) % 8 = (u * (M s % 8)) % 8 := by
      rw [Nat.mul_mod u (M s) 8, Nat.mul_mod u (M s % 8) 8, Nat.mod_mod]
    simp only [cnt3mod4_insert hu, cnt35mod8_insert hu]
    have h1 : (cnt3mod4 s + if u % 4 = 3 then 1 else 0) % 2 =
        (cnt3mod4 s % 2 + if u % 4 = 3 then 1 else 0) % 2 := by omega
    have h2 : (cnt35mod8 s + if u % 8 = 3 ∨ u % 8 = 5 then 1 else 0) % 2 =
        (cnt35mod8 s % 2 + if u % 8 = 3 ∨ u % 8 = 5 then 1 else 0) % 2 := by omega
    rw [hred, h1, h2]
    exact hstep

private lemma odd_M_mod_four_arith (m a b : ℕ)
    (hm : m % 8 = ((if a = 0 then 1 else 7) * (if b = 0 then 1 else 5)) % 8)
    (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1) :
    m % 4 = if a = 0 then 1 else 3 := by
  have hm4 : m % 4 = (m % 8) % 4 := by omega
  rw [hm4, hm]
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> decide

lemma odd_M_mod_four {S' : Finset ℕ} (hodd : ∀ x ∈ S', Odd x) :
    M S' % 4 = if cnt3mod4 S' % 2 = 0 then 1 else 3 :=
  odd_M_mod_four_arith (M S') (cnt3mod4 S' % 2) (cnt35mod8 S' % 2) (odd_M_mod_eight hodd)
    (Nat.mod_two_eq_zero_or_one _) (Nat.mod_two_eq_zero_or_one _)

lemma odd_A_mod_eight {S' : Finset ℕ} (hodd : ∀ x ∈ S', Odd x) :
    A S' % 8 = (M S' * ∑ x ∈ S', x) % 8 := by
  have hpos : ∀ x ∈ S', 0 < x := fun x hx => (hodd x hx).pos
  rw [A_eq hpos, Finset.mul_sum, Finset.sum_nat_mod]
  conv_rhs => rw [Finset.sum_nat_mod]
  congr 1
  refine Finset.sum_congr rfl fun x hx => ?_
  have hx_odd : Odd x := hodd x hx
  have hxsq : x * x % 8 = 1 := by
    have := odd_sq_mod_eight hx_odd
    rwa [sq] at this
  have hprod : M S' = x * ∏ y ∈ S'.erase x, y := by
    unfold M
    exact (Finset.mul_prod_erase S' (fun y => y) hx).symm
  rw [hprod, show x * (∏ y ∈ S'.erase x, y) * x = (x * x) * ∏ y ∈ S'.erase x, y by ring,
    Nat.mul_mod (x * x), hxsq, one_mul, Nat.mod_mod]

lemma odd_sum_mod_four {S' : Finset ℕ} (hodd : ∀ x ∈ S', Odd x) :
    (∑ x ∈ S', x) % 4 = (cnt1mod4 S' + 3 * cnt3mod4 S') % 4 := by
  induction S' using Finset.induction_on with
  | empty => simp [cnt1mod4, cnt3mod4]
  | insert u s hu ih =>
    have hu_odd : Odd u := hodd u (mem_insert_self u s)
    have hs_odd : ∀ x ∈ s, Odd x := fun x hx => hodd x (mem_insert_of_mem hx)
    rw [Finset.sum_insert hu, Nat.add_mod, ih hs_odd, cnt1mod4_insert hu, cnt3mod4_insert hu]
    rcases Nat.odd_mod_four_iff.mp (Nat.odd_iff.mp hu_odd) with h | h <;> simp [h] <;> omega

lemma odd_sum_mod_eight {S' : Finset ℕ} (hodd : ∀ x ∈ S', Odd x) :
    (∑ x ∈ S', x) % 8 = (S'.card + 2 * cnt3mod4 S' + 4 * cnt57mod8 S') % 8 := by
  induction S' using Finset.induction_on with
  | empty => simp [cnt3mod4, cnt57mod8]
  | insert u s hu ih =>
    have hu_odd : Odd u := hodd u (mem_insert_self u s)
    have hs_odd : ∀ x ∈ s, Odd x := fun x hx => hodd x (mem_insert_of_mem hx)
    rw [Finset.sum_insert hu, Nat.add_mod, ih hs_odd, Finset.card_insert_of_notMem hu,
      cnt3mod4_insert hu, cnt57mod8_insert hu]
    have hu8 : u % 8 = 1 ∨ u % 8 = 3 ∨ u % 8 = 5 ∨ u % 8 = 7 := by
      have := Nat.odd_iff.mp hu_odd; omega
    rcases hu8 with h | h | h | h <;> simp [h, (by omega : u % 4 = (u % 8) % 4)] <;> omega

lemma two_mul_A_mod_eight {S' : Finset ℕ} (hodd : ∀ x ∈ S', Odd x) :
    (M S' + 2 * A S') % 8 = (M S' * (1 + 2 * (cnt1mod4 S' + 3 * cnt3mod4 S'))) % 8 := by
  have hA := odd_A_mod_eight hodd
  have hS := odd_sum_mod_four hodd
  have h1 : 2 * A S' % 8 = (2 * (M S' * ∑ x ∈ S', x)) % 8 := by
    rw [Nat.mul_mod 2 (A S'), hA, ← Nat.mul_mod]
  have h2 : (2 * (M S' * ∑ x ∈ S', x)) % 8 = (2 * (M S' * (cnt1mod4 S' + 3 * cnt3mod4 S'))) % 8 := by
    have hs1 : (2 * ∑ x ∈ S', x) % 8 = (2 * ((∑ x ∈ S', x) % 4)) % 8 := by omega
    have hs2 : (2 * (cnt1mod4 S' + 3 * cnt3mod4 S')) % 8 =
        (2 * ((cnt1mod4 S' + 3 * cnt3mod4 S') % 4)) % 8 := by omega
    have hs3 : (2 * ∑ x ∈ S', x) % 8 = (2 * (cnt1mod4 S' + 3 * cnt3mod4 S')) % 8 := by
      rw [hs1, hS, ← hs2]
    rw [show 2 * (M S' * ∑ x ∈ S', x) = M S' * (2 * ∑ x ∈ S', x) by ring,
      show 2 * (M S' * (cnt1mod4 S' + 3 * cnt3mod4 S')) =
        M S' * (2 * (cnt1mod4 S' + 3 * cnt3mod4 S')) by ring,
      Nat.mul_mod (M S'), hs3, ← Nat.mul_mod]
  rw [Nat.add_mod, h1, h2, ← Nat.add_mod,
    show M S' + 2 * (M S' * (cnt1mod4 S' + 3 * cnt3mod4 S')) =
      M S' * (1 + 2 * (cnt1mod4 S' + 3 * cnt3mod4 S')) by ring]

private lemma collapse_pos_arith (a4 b2 c4 v4 : ℕ) (ha : a4 < 4) (hb : b2 < 2) (hc : c4 < 4)
    (hv : v4 < 4) (hqr : (b2 + if a4 = 2 ∨ a4 = 3 then 1 else 0) % 2 = 0)
    (heq : (((if a4 % 2 = 0 then 1 else 7) * (if b2 = 0 then 1 else 5) % 8) *
        (1 + 2 * (c4 + 3 * a4))) % 8 =
      (2 * v4 * ((if a4 % 2 = 0 then 1 else 7) * (if b2 = 0 then 1 else 5) % 8) + 1) % 8) :
    c4 = v4 := by
  interval_cases a4 <;> interval_cases b2 <;> interval_cases c4 <;> interval_cases v4 <;>
    simp_all

/-- **Master Collapse (`ε = +1` / Jacobi = `+1`):**
With `b + a(a−1)/2` even and `M(S') + 2A(S') ≡ 2v·M(S') + 1 (mod 8)`, we get `cnt1mod4 S' ≡ v (mod 4)`. -/
theorem master_collapse_two_pos {S' : Finset ℕ} {v : ℕ} (hodd : ∀ x ∈ S', Odd x)
    (hqr : (cnt35mod8 S' + cnt3mod4 S' * (cnt3mod4 S' - 1) / 2) % 2 = 0)
    (hmod8 : (M S' + 2 * A S') % 8 = (2 * v * M S' + 1) % 8) :
    cnt1mod4 S' % 4 = v % 4 := by
  have hM := odd_M_mod_eight hodd
  have hL := two_mul_A_mod_eight hodd
  have hhalf := half_mul_pred_mod_two (cnt3mod4 S')
  set a := cnt3mod4 S'
  set c := cnt1mod4 S'
  set b := cnt35mod8 S'
  have ha2_eq : a % 2 = (a % 4) % 2 := by omega
  have hM_val : M S' % 8 =
      ((if a % 4 % 2 = 0 then 1 else 7) * (if b % 2 = 0 then 1 else 5)) % 8 := by
    rw [hM, ← ha2_eq]
  have hL1 : (M S' * (1 + 2 * (c + 3 * a))) % 8 =
      ((M S' % 8) * (1 + 2 * (c % 4 + 3 * (a % 4)))) % 8 :=
    mul_mod_eight_reduce (M S') (1 + 2 * (c + 3 * a)) (1 + 2 * (c % 4 + 3 * (a % 4))) (by omega)
  have hR1 : (2 * v * M S' + 1) % 8 = (2 * (v % 4) * (M S' % 8) + 1) % 8 := by
    have hm : ((2 * v) * M S') % 8 = (((2 * v) % 8) * (M S' % 8)) % 8 := Nat.mul_mod _ _ 8
    have hv2 : (2 * v) % 8 = (2 * (v % 4)) % 8 := by omega
    have hm2 : (2 * (v % 4) * (M S' % 8)) % 8 = (((2 * (v % 4)) % 8) * (M S' % 8)) % 8 := by
      rw [Nat.mul_mod, Nat.mod_mod]
    rw [hv2, ← hm2] at hm
    omega
  have hEq : ((M S' % 8) * (1 + 2 * (c % 4 + 3 * (a % 4)))) % 8 =
      (2 * (v % 4) * (M S' % 8) + 1) % 8 := by
    rw [← hL1, ← hL, hmod8, hR1]
  rw [hM_val] at hEq
  exact collapse_pos_arith (a % 4) (b % 2) (c % 4) (v % 4)
    (Nat.mod_lt _ (by omega)) (Nat.mod_lt _ (by omega)) (Nat.mod_lt _ (by omega))
    (Nat.mod_lt _ (by omega)) (by omega) hEq

/-! ## Items 2 and 7 -/

/-- For any coprime solution `(P, Q)` of Erdős #307 and any odd `x ∈ P ∪ Q`,
`J(∏_{y ≠ x} y | x) = 1`. -/
lemma jacobi_cofactor_eq_one {P Q : Finset ℕ} (hP : Admissible P) (hQ : Admissible Q)
    (hd : Disjoint P Q) (hcopU : ((P ∪ Q : Finset ℕ) : Set ℕ).Pairwise Nat.Coprime)
    (heq : (∑ a ∈ P, (a : ℚ)⁻¹) * (∑ b ∈ Q, (b : ℚ)⁻¹) = 1)
    {x : ℕ} (hxU : x ∈ P ∪ Q) (_hxodd : Odd x) :
    jacobiSym (∏ y ∈ (P ∪ Q).erase x, (y : ℤ)) x = 1 := by
  set U := P ∪ Q
  have hUpos : ∀ z ∈ U, 0 < z := pos_union hP.1 hQ.1
  have hAU_mod : (A U : ℤ) % x = (∏ y ∈ U.erase x, (y : ℤ)) % x := by
    have h1 : A U = (∏ y ∈ U.erase x, y) + ∑ z ∈ U.erase x, ∏ w ∈ U.erase z, w := by
      rw [A_eq hUpos, ← Finset.add_sum_erase U _ hxU]
    have hx_dvd : x ∣ ∑ z ∈ U.erase x, ∏ w ∈ U.erase z, w := by
      refine Finset.dvd_sum fun z hz => ?_
      exact Finset.dvd_prod_of_mem (fun w => w)
        (Finset.mem_erase.2 ⟨(Finset.ne_of_mem_erase hz).symm, hxU⟩)
    obtain ⟨k, hk⟩ := hx_dvd
    have h1z : (A U : ℤ) = (∏ y ∈ U.erase x, (y : ℤ)) + (x : ℤ) * k := by
      have : A U = (∏ y ∈ U.erase x, y) + x * k := by rw [h1, hk]
      rw [this, Nat.cast_add, Nat.cast_prod, Nat.cast_mul]
    rw [h1z, Int.add_mul_emod_self_left]
  have hsc := A_union_eq_sq hP hQ hd heq
  rcases Finset.mem_union.1 hxU with hxP | hxQ
  · have hxMP : x ∣ M P := Finset.dvd_prod_of_mem _ hxP
    have hsq : (A U : ℤ) % x = ((M Q : ℤ) ^ 2) % x := by
      rw [hsc]
      obtain ⟨k, hk⟩ := hxMP
      have h1 : M P ^ 2 + M Q ^ 2 = M Q ^ 2 + x * (x * k ^ 2) := by rw [hk]; ring
      have h1z : ((M P ^ 2 + M Q ^ 2 : ℕ) : ℤ) = (M Q : ℤ) ^ 2 + (x : ℤ) * (x * (k : ℤ) ^ 2) := by
        exact_mod_cast h1
      rw [h1z, Int.add_mul_emod_self_left]
    have hcop_x : Nat.Coprime (M Q) x :=
      Nat.Coprime.prod_left fun q hq =>
        hcopU (Finset.mem_union_right _ hq) hxU (fun h => Finset.disjoint_left.1 hd hxP (h ▸ hq))
    rw [← jacobiSym.mod_left' hAU_mod, jacobiSym.mod_left' hsq]
    exact jacobiSym.sq_one' (by exact_mod_cast hcop_x)
  · have hxMQ : x ∣ M Q := Finset.dvd_prod_of_mem _ hxQ
    have hsq : (A U : ℤ) % x = ((M P : ℤ) ^ 2) % x := by
      rw [hsc]
      obtain ⟨k, hk⟩ := hxMQ
      have h1 : M P ^ 2 + M Q ^ 2 = M P ^ 2 + x * (x * k ^ 2) := by rw [hk]; ring
      have h1z : ((M P ^ 2 + M Q ^ 2 : ℕ) : ℤ) = (M P : ℤ) ^ 2 + (x : ℤ) * (x * (k : ℤ) ^ 2) := by
        exact_mod_cast h1
      rw [h1z, Int.add_mul_emod_self_left]
    have hcop_x : Nat.Coprime (M P) x :=
      Nat.Coprime.prod_left fun p hp =>
        hcopU (Finset.mem_union_left _ hp) hxU (fun h => Finset.disjoint_left.1 hd (h ▸ hp) hxQ)
    rw [← jacobiSym.mod_left' hAU_mod, jacobiSym.mod_left' hsq]
    exact jacobiSym.sq_one' (by exact_mod_cast hcop_x)

/-- **Erdős #307 Even (`2 ∈ P ∪ Q`) Mod-4 & Quadratic Reciprocity Law:**
For ANY coprime solution `(P, Q)` with `2 ∈ P ∪ Q`, setting `U' := (P ∪ Q).erase 2`:
`cnt1mod4 U' % 4 = 2` AND `(cnt35mod8 U' + cnt3mod4 U' * (cnt3mod4 U' - 1) / 2) % 2 = 0`. -/
theorem two_mem_reciprocity {P Q : Finset ℕ} (hP : Admissible P) (hQ : Admissible Q)
    (hd : Disjoint P Q) (hcopU : ((P ∪ Q : Finset ℕ) : Set ℕ).Pairwise Nat.Coprime)
    (heq : (∑ a ∈ P, (a : ℚ)⁻¹) * (∑ b ∈ Q, (b : ℚ)⁻¹) = 1) (h2 : 2 ∈ P ∪ Q) :
    cnt1mod4 ((P ∪ Q).erase 2) % 4 = 2 ∧
      (cnt35mod8 ((P ∪ Q).erase 2) +
        cnt3mod4 ((P ∪ Q).erase 2) * (cnt3mod4 ((P ∪ Q).erase 2) - 1) / 2) % 2 = 0 := by
  set U := P ∪ Q
  set U' := U.erase 2
  have hU'_odd : ∀ x ∈ U', Odd x := fun x hx =>
    odd_of_coprime_two (hcopU (Finset.mem_of_mem_erase hx) h2 (Finset.ne_of_mem_erase hx))
  have hU'_pos : ∀ x ∈ U', 0 < x := fun x hx => (hU'_odd x hx).pos
  have hU'_cop : (U' : Set ℕ).Pairwise Nat.Coprime :=
    hcopU.mono (by intro x hx; exact Finset.mem_of_mem_erase hx)
  have hU_eq : U = insert 2 U' := (Finset.insert_erase h2).symm
  have h2U' : 2 ∉ U' := Finset.notMem_erase 2 U
  have hA_split : A U = M U' + 2 * A U' := by
    rw [hU_eq, A_insert hU'_pos (by omega) h2U']; ring
  have hsc := A_union_eq_sq hP hQ hd heq
  have h_even_sq : ∀ R : Finset ℕ, 2 ∈ R → (∀ x ∈ R.erase 2, Odd x) → M R ^ 2 % 8 = 4 := by
    intro R h2R hR_odd
    have hMR_odd : Odd (M (R.erase 2)) := prod_odd_of_odd hR_odd
    have hMR_eq : M R = 2 * M (R.erase 2) := by
      unfold M; exact (Finset.mul_prod_erase R (fun z => z) h2R).symm
    obtain ⟨k, hk⟩ := hMR_odd
    rw [hMR_eq, hk]
    have : (2 * (2 * k + 1)) ^ 2 = 8 * (2 * k ^ 2 + 2 * k) + 4 := by ring
    omega
  have hA_mod8 : A U % 8 = 5 := by
    rw [hsc]
    rcases Finset.mem_union.1 h2 with h2P | h2Q
    · have h2nQ : 2 ∉ Q := Finset.disjoint_left.1 hd h2P
      have hP'_odd : ∀ x ∈ P.erase 2, Odd x := fun x hx =>
        hU'_odd x (Finset.mem_erase.2 ⟨Finset.ne_of_mem_erase hx, Finset.mem_union_left _ (Finset.mem_of_mem_erase hx)⟩)
      have hQ_odd : ∀ x ∈ Q, Odd x := fun x hx =>
        hU'_odd x (Finset.mem_erase.2 ⟨fun h => h2nQ (h ▸ hx), Finset.mem_union_right _ hx⟩)
      rw [Nat.add_mod, h_even_sq P h2P hP'_odd, odd_sq_mod_eight (prod_odd_of_odd hQ_odd)]
    · have h2nP : 2 ∉ P := fun h => Finset.disjoint_left.1 hd h h2Q
      have hQ'_odd : ∀ x ∈ Q.erase 2, Odd x := fun x hx =>
        hU'_odd x (Finset.mem_erase.2 ⟨Finset.ne_of_mem_erase hx, Finset.mem_union_right _ (Finset.mem_of_mem_erase hx)⟩)
      have hP_odd : ∀ x ∈ P, Odd x := fun x hx =>
        hU'_odd x (Finset.mem_erase.2 ⟨fun h => h2nP (h ▸ hx), Finset.mem_union_left _ hx⟩)
      rw [Nat.add_mod, odd_sq_mod_eight (prod_odd_of_odd hP_odd), h_even_sq Q h2Q hQ'_odd]
  have hjac : ∀ x ∈ U', jacobiSym (2 * ∏ y ∈ U'.erase x, (y : ℤ)) x = 1 := by
    intro x hx
    have hxU : x ∈ U := Finset.mem_of_mem_erase hx
    have hx_ne2 : x ≠ 2 := Finset.ne_of_mem_erase hx
    have he : U.erase x = insert 2 (U'.erase x) := by
      ext z
      simp only [U', Finset.mem_erase, Finset.mem_insert]
      constructor
      · rintro ⟨hzx, hzu⟩
        rcases eq_or_ne z 2 with rfl | hz2
        · exact Or.inl rfl
        · exact Or.inr ⟨hzx, hz2, hzu⟩
      · rintro (rfl | ⟨hzx, _, hzu⟩)
        · exact ⟨hx_ne2.symm, h2⟩
        · exact ⟨hzx, hzu⟩
    have h2e : 2 ∉ U'.erase x := fun h => h2U' (Finset.mem_of_mem_erase h)
    have hprod_eq : (∏ y ∈ U.erase x, (y : ℤ)) = 2 * ∏ y ∈ U'.erase x, (y : ℤ) := by
      rw [he, Finset.prod_insert h2e]; norm_cast
    rw [← hprod_eq]
    exact jacobi_cofactor_eq_one hP hQ hd hcopU heq hxU (hU'_odd x hx)
  have hqr := two_mem_reciprocity_pos hU'_odd hU'_cop hjac
  have hMU'_odd : Odd (M U') := prod_odd_of_odd hU'_odd
  have hmod8 : (M U' + 2 * A U') % 8 = (2 * 2 * M U' + 1) % 8 := by
    rw [← hA_split, hA_mod8]
    obtain ⟨k, hk⟩ := hMU'_odd
    rw [hk]; omega
  exact ⟨master_collapse_two_pos hU'_odd hqr hmod8, hqr⟩

/-! ## The seven laws -/

/-- Sum of elements of a finite set of naturals (`T(S) = ∑_{x ∈ S} x`). -/
def T (S : Finset ℕ) : ℕ := ∑ x ∈ S, x

/-! ### Mod-16 helpers -/

private lemma odd_sq_plus_eight_mod_sixteen (u : ℕ) (hu : Odd u) :
    (u ^ 2 + 8 * u * (if u % 8 = 3 ∨ u % 8 = 5 then 1 else 0)) % 16 = 1 := by
  have hodd : u % 2 = 1 := Nat.odd_iff.1 hu
  have hred : (u ^ 2 + 8 * u * (if u % 8 = 3 ∨ u % 8 = 5 then 1 else 0)) % 16 =
      ((u % 16) ^ 2 + 8 * (u % 16) * (if (u % 16) % 8 = 3 ∨ (u % 16) % 8 = 5 then 1 else 0)) % 16 := by
    have h8 : u % 8 = (u % 16) % 8 := by omega
    have h8u : (8 * u) % 16 = (8 * (u % 16)) % 16 := by omega
    rw [h8, Nat.add_mod (u ^ 2), Nat.pow_mod u 2 16, Nat.mul_mod (8 * u), h8u, ← Nat.mul_mod,
      ← Nat.add_mod ((u % 16) ^ 2)]
  rw [hred]
  have h16 : u % 16 < 16 := Nat.mod_lt u (by omega)
  have ho16 : (u % 16) % 2 = 1 := by omega
  generalize u % 16 = r at h16 ho16 ⊢
  interval_cases r <;> first | omega | decide

/-- Exact odd cofactor identity modulo 16:
`A S ≡ M S * (T S + 8 * cnt35mod8 S) (mod 16)`. -/
lemma odd_A_mod_sixteen_t6 {S : Finset ℕ} (hodd : ∀ x ∈ S, Odd x) :
    A S % 16 = (M S * (T S + 8 * cnt35mod8 S)) % 16 := by
  unfold T
  induction S using Finset.induction_on with
  | empty => simp [A, M, cnt35mod8]
  | insert u s hu ih =>
    have hu_odd : Odd u := hodd u (mem_insert_self u s)
    have hs_odd : ∀ x ∈ s, Odd x := fun x hx => hodd x (mem_insert_of_mem hx)
    have hs_pos : ∀ x ∈ s, 0 < x := fun x hx => (hs_odd x hx).pos
    have ih' := ih hs_odd
    rw [A_insert hs_pos hu_odd.pos hu, M_insert hu, Finset.sum_insert hu, cnt35mod8_insert hu]
    set m := M s
    set sum_s := ∑ x ∈ s, x
    set b_s := cnt35mod8 s
    set d := if u % 8 = 3 ∨ u % 8 = 5 then 1 else 0
    have hAs16 : (u * A s) % 16 = (u * (m * (sum_s + 8 * b_s))) % 16 := by
      rw [Nat.mul_mod u (A s) 16, ih', ← Nat.mul_mod]
    have hLHS : (u * A s + m) % 16 = (m * (1 + u * (sum_s + 8 * b_s))) % 16 := by
      rw [Nat.add_mod, hAs16, ← Nat.add_mod]
      congr 1; ring
    have hRHS : (u * m * (u + sum_s + 8 * (b_s + d))) % 16 =
        (m * ((u ^ 2 + 8 * u * d) + u * (sum_s + 8 * b_s))) % 16 := by
      congr 1; ring
    rw [hLHS, hRHS, Nat.mul_mod m _ 16, Nat.mul_mod m _ 16]
    have hud := odd_sq_plus_eight_mod_sixteen u hu_odd
    have hsum_mod : (1 + u * (sum_s + 8 * b_s)) % 16 =
        ((u ^ 2 + 8 * u * d) + u * (sum_s + 8 * b_s)) % 16 := by
      rw [Nat.add_mod 1, Nat.add_mod (u ^ 2 + 8 * u * d), hud, show (1 : ℕ) % 16 = 1 from rfl]
    rw [hsum_mod]

private lemma odd_inv_mod_sixteen (m : ℕ) (hm : Odd m) :
    ∃ inv : ℕ, (inv * m) % 16 = 1 := by
  have h16 : m % 16 < 16 := Nat.mod_lt m (by omega)
  have ho : (m % 16) % 2 = 1 := by have := Nat.odd_iff.1 hm; omega
  have hred : ∀ inv : ℕ, (inv * m) % 16 = (inv * (m % 16)) % 16 := fun inv => by
    rw [Nat.mul_mod, Nat.mul_mod inv (m % 16) 16, Nat.mod_mod]
  simp_rw [hred]
  generalize m % 16 = r at h16 ho ⊢
  interval_cases r <;>
    first | omega | exact ⟨1, by decide⟩ | exact ⟨11, by decide⟩ | exact ⟨13, by decide⟩ |
      exact ⟨7, by decide⟩ | exact ⟨9, by decide⟩ | exact ⟨3, by decide⟩ |
      exact ⟨5, by decide⟩ | exact ⟨15, by decide⟩

private lemma two_mul_odd_M_mod_sixteen {S : Finset ℕ} (hodd : ∀ x ∈ S, Odd x) :
    ((2 * M S : ℕ) : ℤ) ≡ 2 * (-1 : ℤ) ^ cnt3mod4 S + 8 * (cnt35mod8 S : ℤ) [ZMOD 16] := by
  have hM8 := odd_M_mod_eight hodd
  set a := cnt3mod4 S
  set b := cnt35mod8 S
  have h2M_z : ((2 * M S : ℕ) : ℤ) % 16 = ((2 * (M S % 8) : ℕ) : ℤ) := by omega
  have hneg : (-1 : ℤ) ^ a = if a % 2 = 0 then 1 else -1 := by
    rcases Nat.mod_two_eq_zero_or_one a with ha | ha
    · simp [ha, (Nat.even_iff.mpr ha).neg_one_pow]
    · simp [ha, (Nat.odd_iff.mpr ha).neg_one_pow]
  rw [Int.ModEq, h2M_z, hM8, hneg]
  rcases Nat.mod_two_eq_zero_or_one a with ha | ha <;>
    rcases Nat.mod_two_eq_zero_or_one b with hb | hb <;>
    simp [ha, hb] <;> omega

private lemma odd_M_mod_eight_of_qr {S : Finset ℕ} (hodd : ∀ x ∈ S, Odd x)
    (hqr : (cnt35mod8 S + cnt3mod4 S * (cnt3mod4 S - 1) / 2) % 2 = 0) :
    (M S : ℤ) ≡ 1 - 2 * (cnt3mod4 S : ℤ) [ZMOD 8] := by
  have hM8 := odd_M_mod_eight hodd
  have hhalf := half_mul_pred_mod_two (cnt3mod4 S)
  set a := cnt3mod4 S
  set b := cnt35mod8 S
  have ha4 : a % 4 < 4 := Nat.mod_lt a (by omega)
  have ha2 : a % 2 = (a % 4) % 2 := by omega
  have hb2 : b % 2 = if a % 4 = 2 ∨ a % 4 = 3 then 1 else 0 := by omega
  have hM_z : (M S : ℤ) % 8 = ((M S % 8 : ℕ) : ℤ) := by omega
  rw [Int.ModEq, hM_z, hM8, ha2, hb2]
  have h1 : (1 - 2 * (a : ℤ)) % 8 = (1 - 2 * ((a % 4 : ℕ) : ℤ)) % 8 := by omega
  rw [h1]
  generalize a % 4 = r at ha4 ⊢
  interval_cases r <;> decide

/-! ### Items 1, 3, 4, 5 (forcing only, no reciprocity) -/

/-- **Pure 2-adic T6 laws (coprime-integer form):**
For ANY pairwise-coprime solution `(P, Q)` of Erdős #307 with `2 ∈ P`, setting `P' := P.erase 2`
and `U' := (P ∪ Q).erase 2`, forcing alone (without quadratic reciprocity) yields:
- (1) `Even Q.card`
- (3) `M Q % 16 = (M P' * (1 + 2 * T P')) % 16`
- (4) `P'.card % 2 = cnt3mod4 U' % 2`
- (5) `(T Q : ℤ) ≡ 2 * (-1 : ℤ) ^ cnt3mod4 U' + 8 * ((cnt35mod8 U' : ℤ) + cnt35mod8 Q) [ZMOD 16]`. -/
theorem t6_coprime_pure_2adic {P Q : Finset ℕ}
    (hP : Admissible P) (hQ : Admissible Q) (hd : Disjoint P Q)
    (hcopU : ((P ∪ Q : Finset ℕ) : Set ℕ).Pairwise Nat.Coprime)
    (heq : (∑ a ∈ P, (a : ℚ)⁻¹) * (∑ b ∈ Q, (b : ℚ)⁻¹) = 1)
    (h2P : 2 ∈ P) :
    let P' := P.erase 2
    let U' := (P ∪ Q).erase 2
    Even Q.card ∧
      M Q % 16 = (M P' * (1 + 2 * T P')) % 16 ∧
      P'.card % 2 = cnt3mod4 U' % 2 ∧
      (T Q : ℤ) ≡ 2 * (-1 : ℤ) ^ cnt3mod4 U' +
        8 * ((cnt35mod8 U' : ℤ) + cnt35mod8 Q) [ZMOD 16] := by
  intro P' U'
  have h2U : 2 ∈ P ∪ Q := mem_union_left Q h2P
  have h2nQ : 2 ∉ Q := Finset.disjoint_left.1 hd h2P
  have hP'_odd : ∀ x ∈ P', Odd x := fun x hx =>
    odd_of_coprime_two
      (hcopU (mem_union_left Q (Finset.mem_of_mem_erase hx)) h2U (Finset.ne_of_mem_erase hx))
  have hQ_odd : ∀ x ∈ Q, Odd x := fun x hx =>
    odd_of_coprime_two (hcopU (mem_union_right P hx) h2U (fun h => h2nQ (h ▸ hx)))
  have hU'_odd : ∀ x ∈ U', Odd x := fun x hx =>
    odd_of_coprime_two (hcopU (Finset.mem_of_mem_erase hx) h2U (Finset.ne_of_mem_erase hx))
  have hP'_pos : ∀ x ∈ P', 0 < x := fun x hx => (hP'_odd x hx).pos
  obtain ⟨hAP_eq, hAQ_eq⟩ := (forcing hP hQ).1 heq
  have hMP : M P = 2 * M P' := by
    have : P = insert 2 P' := (Finset.insert_erase h2P).symm
    conv_lhs => rw [this]
    exact M_insert (Finset.notMem_erase 2 P)
  have hAP : A P = M P' + 2 * A P' := by
    have : P = insert 2 P' := (Finset.insert_erase h2P).symm
    conv_lhs => rw [this]
    rw [A_insert hP'_pos (by omega) (Finset.notMem_erase 2 P)]; ring
  -- Item 1: |Q| is even
  have hAQ8 : (2 * M P') % 8 = (M Q * T Q) % 8 := by
    rw [← hMP, ← hAQ_eq, odd_A_mod_eight hQ_odd]; rfl
  have hTQ_even : T Q % 2 = 0 := by
    have hMQ_odd := Nat.odd_iff.1 (prod_odd_of_odd hQ_odd)
    have hmul : (M Q * T Q) % 2 = ((M Q * T Q) % 8) % 2 := by omega
    have h20 : ((2 * M P') % 8) % 2 = 0 := by omega
    rw [← hAQ8, h20, Nat.mul_mod, hMQ_odd] at hmul
    omega
  have hQ_even : Even Q.card := by
    have hS8 := odd_sum_mod_eight hQ_odd
    have hS2 : T Q % 2 = (T Q % 8) % 2 := by omega
    unfold T at hS2
    rw [hS8] at hS2
    exact Nat.even_iff.2 (by unfold T at hTQ_even; omega)
  -- Item 3: M Q ≡ M P' * (1 + 2 * T P') (mod 16)
  have hMQ16 : M Q % 16 = (M P' * (1 + 2 * T P')) % 16 := by
    rw [← hAP_eq, hAP]
    have hA8 : A P' % 8 = (M P' * T P') % 8 := odd_A_mod_eight hP'_odd
    have h2A : (2 * A P') % 16 = (2 * (M P' * T P')) % 16 := by
      have h1' : (2 * A P') % 16 = 2 * (A P' % 8) := by omega
      have h2' : (2 * (M P' * T P')) % 16 = 2 * ((M P' * T P') % 8) := by omega
      rw [h1', hA8, ← h2']
    rw [Nat.add_mod, h2A, ← Nat.add_mod]
    congr 1; ring
  -- U' = P' ⊔ Q and M U' = M P' * M Q
  have hdisj' : Disjoint P' Q := Finset.disjoint_of_subset_left (Finset.erase_subset 2 P) hd
  have hU'_eq : U' = P' ∪ Q := by
    ext x
    simp only [U', P', Finset.mem_erase, Finset.mem_union]
    constructor
    · rintro ⟨hx2, hxP | hxQ⟩
      · exact Or.inl ⟨hx2, hxP⟩
      · exact Or.inr hxQ
    · rintro (⟨hx2, hxP⟩ | hxQ)
      · exact ⟨hx2, Or.inl hxP⟩
      · exact ⟨fun h => h2nQ (h ▸ hxQ), Or.inr hxQ⟩
  have hMU'_split : M U' = M P' * M Q := by rw [hU'_eq, M_union hdisj']
  -- M U' ≡ 1 + 2 * T P' (mod 8)
  have hMU'_mod8 : M U' % 8 = (1 + 2 * T P') % 8 := by
    have hMP'_sq : M P' ^ 2 % 8 = 1 := odd_sq_mod_eight (prod_odd_of_odd hP'_odd)
    have hMQ8 : M Q % 8 = (M P' * (1 + 2 * T P')) % 8 := by
      have : M Q % 8 = (M Q % 16) % 8 := by omega
      rw [this, hMQ16]; omega
    rw [hMU'_split, Nat.mul_mod, hMQ8, ← Nat.mul_mod, ← mul_assoc,
      show M P' * M P' = M P' ^ 2 by ring, Nat.mul_mod (M P' ^ 2), hMP'_sq, one_mul, Nat.mod_mod]
  -- Item 4: |P'| ≡ a' (mod 2) (from M U' ≡ 1 + 2 * T P' (mod 4))
  have hP'_par : P'.card % 2 = cnt3mod4 U' % 2 := by
    have hMU'_mod4 := odd_M_mod_four hU'_odd
    have h4 : M U' % 4 = (1 + 2 * T P') % 4 := by
      have : M U' % 4 = (M U' % 8) % 4 := by omega
      rw [this, hMU'_mod8]; omega
    rw [hMU'_mod4] at h4
    have hTP_par : T P' % 2 = P'.card % 2 := by
      have hS8 := odd_sum_mod_eight hP'_odd
      have : T P' % 2 = (T P' % 8) % 2 := by omega
      unfold T at this ⊢; rw [hS8] at this; omega
    split_ifs at h4 with ha <;> omega
  -- Item 5: T Q ≡ 2 * (-1)^a' + 8 * (b' + b_Q) (mod 16)
  have hTQ16 : (T Q : ℤ) ≡ 2 * (-1 : ℤ) ^ cnt3mod4 U' +
      8 * ((cnt35mod8 U' : ℤ) + cnt35mod8 Q) [ZMOD 16] := by
    have hAQ16 : (2 * M P') % 16 = (M Q * (T Q + 8 * cnt35mod8 Q)) % 16 := by
      rw [← hMP, ← hAQ_eq, odd_A_mod_sixteen_t6 hQ_odd]
    have hprod16 : (2 * M P') % 16 = (M P' * ((1 + 2 * T P') * (T Q + 8 * cnt35mod8 Q))) % 16 := by
      rw [hAQ16, Nat.mul_mod (M Q), hMQ16, ← Nat.mul_mod, mul_assoc]
    obtain ⟨inv, hinv16⟩ := odd_inv_mod_sixteen (M P') (prod_odd_of_odd hP'_odd)
    have hcancel : ((1 + 2 * T P') * (T Q + 8 * cnt35mod8 Q)) % 16 = 2 := by
      have h1 := congrArg (fun x => (inv * x) % 16) hprod16
      have hL : (inv * ((2 * M P') % 16)) % 16 = 2 := by
        rw [Nat.mul_mod inv _ 16, Nat.mod_mod, ← Nat.mul_mod, mul_comm 2 (M P'), ← mul_assoc,
          Nat.mul_mod (inv * M P'), hinv16, one_mul]
      have hR : (inv * ((M P' * ((1 + 2 * T P') * (T Q + 8 * cnt35mod8 Q))) % 16)) % 16 =
          ((1 + 2 * T P') * (T Q + 8 * cnt35mod8 Q)) % 16 := by
        rw [Nat.mul_mod inv _ 16, Nat.mod_mod, ← Nat.mul_mod, ← mul_assoc,
          Nat.mul_mod (inv * M P'), hinv16, one_mul, Nat.mod_mod]
      rw [hL, hR] at h1
      exact h1.symm
    set w := T Q / 2 + 4 * cnt35mod8 Q
    have hw_eq : T Q + 8 * cnt35mod8 Q = 2 * w := by omega
    rw [hw_eq, show (1 + 2 * T P') * (2 * w) = 2 * ((1 + 2 * T P') * w) by ring] at hcancel
    have hw8 : ((1 + 2 * T P') * w) % 8 = 1 := by omega
    have hodd_fac : Odd (1 + 2 * T P') := ⟨T P', by ring⟩
    have hfac_sq : (1 + 2 * T P') ^ 2 % 8 = 1 := odd_sq_mod_eight hodd_fac
    have hw_val : w % 8 = (1 + 2 * T P') % 8 := by
      have h1 := congrArg (fun x => ((1 + 2 * T P') * x) % 8) hw8
      have hL : ((1 + 2 * T P') * (((1 + 2 * T P') * w) % 8)) % 8 = w % 8 := by
        rw [Nat.mul_mod (1 + 2 * T P') _ 8, Nat.mod_mod, ← Nat.mul_mod, ← mul_assoc,
          show (1 + 2 * T P') * (1 + 2 * T P') = (1 + 2 * T P') ^ 2 by ring,
          Nat.mul_mod _ w 8, hfac_sq, one_mul, Nat.mod_mod]
      rw [hL, mul_one] at h1
      exact h1
    have h2w : (T Q + 8 * cnt35mod8 Q) % 16 = (2 * M U') % 16 := by
      have h1 : (2 * w) % 16 = 2 * (w % 8) := by omega
      have h2 : (2 * M U') % 16 = 2 * (M U' % 8) := by omega
      rw [hw_eq, h1, hw_val, ← hMU'_mod8, ← h2]
    have h2w_z : ((T Q : ℤ) + 8 * (cnt35mod8 Q : ℤ)) % 16 = ((2 * M U' : ℕ) : ℤ) % 16 := by
      omega
    have h2M_z := two_mul_odd_M_mod_sixteen hU'_odd
    rw [Int.ModEq] at h2M_z ⊢
    rw [h2M_z] at h2w_z
    omega
  exact ⟨hQ_even, hMQ16, hP'_par, hTQ16⟩

/-! ### All seven items -/

/-- **All seven `2 ∈ P` laws (T6), coprime-integer form:**
For ANY pairwise-coprime solution `(P, Q)` of Erdős #307 with `2 ∈ P`, setting `P' := P.erase 2`
and `U' := (P ∪ Q).erase 2`:
1. `Even Q.card`
2. `(-1 : ℤ) ^ (cnt3mod4 U' * (cnt3mod4 U' - 1) / 2) = (-1 : ℤ) ^ cnt35mod8 U'`
3. `M Q % 16 = (M P' * (1 + 2 * T P')) % 16`
4. `P'.card % 2 = cnt3mod4 U' % 2`
5. `(T Q : ℤ) ≡ 2 * (-1 : ℤ) ^ cnt3mod4 U' + 8 * ((cnt35mod8 U' : ℤ) + cnt35mod8 Q) [ZMOD 16]`
6. `(T P' : ℤ) ≡ -(cnt3mod4 U' : ℤ) [ZMOD 4]`
7. `cnt1mod4 U' % 4 = 2`. -/
theorem t6_coprime_all {P Q : Finset ℕ}
    (hP : Admissible P) (hQ : Admissible Q) (hd : Disjoint P Q)
    (hcopU : ((P ∪ Q : Finset ℕ) : Set ℕ).Pairwise Nat.Coprime)
    (heq : (∑ a ∈ P, (a : ℚ)⁻¹) * (∑ b ∈ Q, (b : ℚ)⁻¹) = 1)
    (h2P : 2 ∈ P) :
    let P' := P.erase 2
    let U' := (P ∪ Q).erase 2
    Even Q.card ∧
      (-1 : ℤ) ^ (cnt3mod4 U' * (cnt3mod4 U' - 1) / 2) = (-1 : ℤ) ^ cnt35mod8 U' ∧
      M Q % 16 = (M P' * (1 + 2 * T P')) % 16 ∧
      P'.card % 2 = cnt3mod4 U' % 2 ∧
      (T Q : ℤ) ≡ 2 * (-1 : ℤ) ^ cnt3mod4 U' +
        8 * ((cnt35mod8 U' : ℤ) + cnt35mod8 Q) [ZMOD 16] ∧
      (T P' : ℤ) ≡ -(cnt3mod4 U' : ℤ) [ZMOD 4] ∧
      cnt1mod4 U' % 4 = 2 := by
  intro P' U'
  have h2U : 2 ∈ P ∪ Q := mem_union_left Q h2P
  have h2nQ : 2 ∉ Q := Finset.disjoint_left.1 hd h2P
  have hP'_odd : ∀ x ∈ P', Odd x := fun x hx =>
    odd_of_coprime_two
      (hcopU (mem_union_left Q (Finset.mem_of_mem_erase hx)) h2U (Finset.ne_of_mem_erase hx))
  have hU'_odd : ∀ x ∈ U', Odd x := fun x hx =>
    odd_of_coprime_two (hcopU (Finset.mem_of_mem_erase hx) h2U (Finset.ne_of_mem_erase hx))
  have hpure := t6_coprime_pure_2adic hP hQ hd hcopU heq h2P
  have hQ_even : Even Q.card := hpure.1
  have hMQ16 : M Q % 16 = (M P' * (1 + 2 * T P')) % 16 := hpure.2.1
  have hP'_par : P'.card % 2 = cnt3mod4 U' % 2 := hpure.2.2.1
  have hTQ16 : (T Q : ℤ) ≡ 2 * (-1 : ℤ) ^ cnt3mod4 U' +
      8 * ((cnt35mod8 U' : ℤ) + cnt35mod8 Q) [ZMOD 16] := hpure.2.2.2
  have hrec := two_mem_reciprocity hP hQ hd hcopU heq h2U
  have hcnt1 : cnt1mod4 U' % 4 = 2 := hrec.1
  have hqr : (cnt35mod8 U' + cnt3mod4 U' * (cnt3mod4 U' - 1) / 2) % 2 = 0 := hrec.2
  -- Item 2: (-1)^{a'(a'-1)/2} = (-1)^{b'}
  have hQR_sign : (-1 : ℤ) ^ (cnt3mod4 U' * (cnt3mod4 U' - 1) / 2) = (-1 : ℤ) ^ cnt35mod8 U' :=
    (neg_one_pow_eq_neg_one_pow_iff _ _).2 (by omega)
  -- Item 6: T P' ≡ -a' (mod 4)
  have hdisj' : Disjoint P' Q := Finset.disjoint_of_subset_left (Finset.erase_subset 2 P) hd
  have hU'_eq : U' = P' ∪ Q := by
    ext x
    simp only [U', P', Finset.mem_erase, Finset.mem_union]
    constructor
    · rintro ⟨hx2, hxP | hxQ⟩
      · exact Or.inl ⟨hx2, hxP⟩
      · exact Or.inr hxQ
    · rintro (⟨hx2, hxP⟩ | hxQ)
      · exact ⟨hx2, Or.inl hxP⟩
      · exact ⟨fun h => h2nQ (h ▸ hxQ), Or.inr hxQ⟩
  have hMU'_split : M U' = M P' * M Q := by rw [hU'_eq, M_union hdisj']
  have hMU'_mod8 : M U' % 8 = (1 + 2 * T P') % 8 := by
    have hMP'_sq : M P' ^ 2 % 8 = 1 := odd_sq_mod_eight (prod_odd_of_odd hP'_odd)
    have hMQ8 : M Q % 8 = (M P' * (1 + 2 * T P')) % 8 := by
      have h1 : M Q % 8 = (M Q % 16) % 8 := by omega
      have h2 : ((M P' * (1 + 2 * T P')) % 16) % 8 = (M P' * (1 + 2 * T P')) % 8 := by omega
      rw [h1, hMQ16, h2]
    rw [hMU'_split, Nat.mul_mod, hMQ8, ← Nat.mul_mod, ← mul_assoc,
      show M P' * M P' = M P' ^ 2 by ring, Nat.mul_mod (M P' ^ 2), hMP'_sq, one_mul, Nat.mod_mod]
  have hMU'_qr := odd_M_mod_eight_of_qr hU'_odd hqr
  have hTP'_mod4 : (T P' : ℤ) ≡ -(cnt3mod4 U' : ℤ) [ZMOD 4] := by
    have h1 : ((1 + 2 * T P' : ℕ) : ℤ) % 8 = (M U' : ℤ) % 8 := by
      exact_mod_cast hMU'_mod8.symm
    have h2 : (M U' : ℤ) % 8 = (1 - 2 * (cnt3mod4 U' : ℤ)) % 8 := hMU'_qr
    rw [h2] at h1
    rw [Int.ModEq]
    push_cast at h1
    omega
  exact ⟨hQ_even, hQR_sign, hMQ16, hP'_par, hTQ16, hTP'_mod4, hcnt1⟩

/-- **All seven `2 ∈ P` laws (T6), prime-solution form (in the frame of `Erdos307.forcing`):**
For any finite sets of primes `P, Q` with `2 ∈ P` and `(∑_{p ∈ P} 1/p) * (∑_{q ∈ Q} 1/q) = 1`,
setting `P' := P.erase 2` and `U' := (P ∪ Q).erase 2`:
1. `Even Q.card`
2. `(-1 : ℤ) ^ (cnt3mod4 U' * (cnt3mod4 U' - 1) / 2) = (-1 : ℤ) ^ cnt35mod8 U'`
3. `M Q % 16 = (M P' * (1 + 2 * T P')) % 16`
4. `P'.card % 2 = cnt3mod4 U' % 2`
5. `(T Q : ℤ) ≡ 2 * (-1 : ℤ) ^ cnt3mod4 U' + 8 * ((cnt35mod8 U' : ℤ) + cnt35mod8 Q) [ZMOD 16]`
6. `(T P' : ℤ) ≡ -(cnt3mod4 U' : ℤ) [ZMOD 4]`
7. `cnt1mod4 U' % 4 = 2`. -/
theorem t6_prime_all {P Q : Finset ℕ}
    (hP : ∀ p ∈ P, p.Prime) (hQ : ∀ q ∈ Q, q.Prime)
    (heq : (∑ a ∈ P, (a : ℚ)⁻¹) * (∑ b ∈ Q, (b : ℚ)⁻¹) = 1)
    (h2P : 2 ∈ P) :
    let P' := P.erase 2
    let U' := (P ∪ Q).erase 2
    Even Q.card ∧
      (-1 : ℤ) ^ (cnt3mod4 U' * (cnt3mod4 U' - 1) / 2) = (-1 : ℤ) ^ cnt35mod8 U' ∧
      M Q % 16 = (M P' * (1 + 2 * T P')) % 16 ∧
      P'.card % 2 = cnt3mod4 U' % 2 ∧
      (T Q : ℤ) ≡ 2 * (-1 : ℤ) ^ cnt3mod4 U' +
        8 * ((cnt35mod8 U' : ℤ) + cnt35mod8 Q) [ZMOD 16] ∧
      (T P' : ℤ) ≡ -(cnt3mod4 U' : ℤ) [ZMOD 4] ∧
      cnt1mod4 U' % 4 = 2 := by
  have hPa := admissible_of_primes hP
  have hQa := admissible_of_primes hQ
  have hUprime : ∀ x ∈ P ∪ Q, x.Prime := fun x hx => by
    rcases mem_union.1 hx with h | h
    · exact hP x h
    · exact hQ x h
  have h1 : 1 ∉ P ∪ Q := fun hm => Nat.not_prime_one (hUprime 1 hm)
  have hd := disjoint_of_solution hPa hQa h1 heq
  have hcopU : ((P ∪ Q : Finset ℕ) : Set ℕ).Pairwise Nat.Coprime := fun x hx y hy hne =>
    (Nat.coprime_primes (hUprime x hx) (hUprime y hy)).2 hne
  exact t6_coprime_all hPa hQa hd hcopU heq h2P

end Erdos307.TwoInP
