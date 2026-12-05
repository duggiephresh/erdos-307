import K1.Basic
-- Claims: C39, C40, C41 (see CLAIMS.md and LEAN_COVERAGE.md)

/-!
# K1 corollaries: rational forms, Giuga numbers, primary pseudoperfect numbers,
# and the all-odd coprime Erdős #307 side laws
-/

open Finset

namespace Erdos307.K1

/-! ## Rational forms -/

lemma div_eq_erase {S : Finset ℕ} (hpos : ∀ x ∈ S, 0 < x) {x : ℕ} (hx : x ∈ S) :
    (∏ y ∈ S, y) / x = ∏ y ∈ S.erase x, y := by
  rw [prod_eq_mul_erase hx, Nat.mul_div_cancel_left _ (hpos x hx)]

lemma inv_mul_prod {S : Finset ℕ} (hpos : ∀ x ∈ S, 0 < x) {x : ℕ} (hx : x ∈ S) :
    (x : ℚ)⁻¹ * ∏ y ∈ S, (y : ℚ) = ∏ y ∈ S.erase x, (y : ℚ) := by
  have hx0 : (x : ℚ) ≠ 0 := by exact_mod_cast (hpos x hx).ne'
  rw [← mul_prod_erase S (fun y => (y : ℚ)) hx, ← mul_assoc, inv_mul_cancel₀ hx0, one_mul]

lemma prod_ne_zero_q {S : Finset ℕ} (hpos : ∀ x ∈ S, 0 < x) : ∏ y ∈ S, (y : ℚ) ≠ 0 :=
  prod_ne_zero_iff.mpr (fun x hx => by exact_mod_cast (hpos x hx).ne')

lemma rat_giuga (S : Finset ℕ) (hpos : ∀ x ∈ S, 0 < x) (v : ℕ)
    (h : (∑ x ∈ S, (x : ℚ)⁻¹) - (∏ x ∈ S, (x : ℚ))⁻¹ = v) :
    ∑ x ∈ S, ∏ y ∈ S.erase x, y = v * ∏ y ∈ S, y + 1 := by
  have hN0 := prod_ne_zero_q hpos
  have hq : ∑ x ∈ S, ∏ y ∈ S.erase x, (y : ℚ) = v * ∏ y ∈ S, (y : ℚ) + 1 := by
    calc ∑ x ∈ S, ∏ y ∈ S.erase x, (y : ℚ)
        = ∑ x ∈ S, (x : ℚ)⁻¹ * ∏ y ∈ S, (y : ℚ) :=
          sum_congr rfl (fun x hx => (inv_mul_prod hpos hx).symm)
      _ = ((∑ x ∈ S, (x : ℚ)⁻¹ - (∏ y ∈ S, (y : ℚ))⁻¹) + (∏ y ∈ S, (y : ℚ))⁻¹) *
            ∏ y ∈ S, (y : ℚ) := by rw [← sum_mul]; ring
      _ = v * ∏ y ∈ S, (y : ℚ) + 1 := by rw [h, add_mul, inv_mul_cancel₀ hN0]
  apply Nat.cast_injective (R := ℚ); push_cast; exact hq

lemma rat_znam (S : Finset ℕ) (hpos : ∀ x ∈ S, 0 < x) (v : ℕ)
    (h : (∑ x ∈ S, (x : ℚ)⁻¹) + (∏ x ∈ S, (x : ℚ))⁻¹ = v) :
    ∑ x ∈ S, ∏ y ∈ S.erase x, y + 1 = v * ∏ y ∈ S, y := by
  have hN0 := prod_ne_zero_q hpos
  have hq : ∑ x ∈ S, ∏ y ∈ S.erase x, (y : ℚ) + 1 = v * ∏ y ∈ S, (y : ℚ) := by
    calc ∑ x ∈ S, ∏ y ∈ S.erase x, (y : ℚ) + 1
        = ∑ x ∈ S, (x : ℚ)⁻¹ * ∏ y ∈ S, (y : ℚ) + 1 := by
          rw [sum_congr rfl (fun x hx => (inv_mul_prod hpos hx).symm)]
      _ = ((∑ x ∈ S, (x : ℚ)⁻¹) + (∏ y ∈ S, (y : ℚ))⁻¹) * ∏ y ∈ S, (y : ℚ) := by
          rw [add_mul, sum_mul, inv_mul_cancel₀ hN0]
      _ = v * ∏ y ∈ S, (y : ℚ) := by rw [h]
  apply Nat.cast_injective (R := ℚ); push_cast; exact hq

/-- Giuga sequence of value `v`, copied verbatim from formal-conjectures
`FormalConjectures/Paper/GiugaSequences.lean` (`GiugaSequences.IsGiugaSequence`). -/
def IsGiugaSequence (S : Finset ℕ) (v : ℕ) : Prop :=
  0 < v ∧ (∀ x ∈ S, 1 < x) ∧ (∑ x ∈ S, (x : ℚ)⁻¹) - (∏ x ∈ S, (x : ℚ))⁻¹ = v

/-- **All-odd Giuga sequences of value `v`**: `|S| ≡ v + 1 (mod 8)`. -/
theorem giugaSequence_odd_card (S : Finset ℕ) (v : ℕ) (hG : IsGiugaSequence S v)
    (hodd : ∀ x ∈ S, Odd x) : S.card % 8 = (v + 1) % 8 :=
  value_card_pos S v hodd (rat_giuga S (fun x hx => (hodd x hx).pos) v hG.2.2)

/-- **All-odd Znám-type sets of value `v`** (`∑ 1/x + 1/∏ x = v`): `|S| ≡ v - 1 (mod 8)`. -/
theorem znam_value_odd_card (S : Finset ℕ) (v : ℕ) (hodd : ∀ x ∈ S, Odd x)
    (h : (∑ x ∈ S, (x : ℚ)⁻¹) + (∏ x ∈ S, (x : ℚ))⁻¹ = v) : S.card % 8 = (v + 7) % 8 :=
  value_card_neg S v hodd (rat_znam S (fun x hx => (hodd x hx).pos) v h)

/-! ## Giuga numbers and primary pseudoperfect numbers -/

/-- Giuga number (Wikipedia / BBBG): composite `n` with `p ∣ n/p - 1` for every prime `p ∣ n`.
(Defined locally: formal-conjectures has no definition of Giuga numbers.) -/
def IsGiugaNumber (n : ℕ) : Prop :=
  1 < n ∧ ¬ n.Prime ∧ ∀ p ∈ n.primeFactors, p ∣ n / p - 1

/-- Primary pseudoperfect number (Butske–Jaje–Mayernik): `n > 1` with
`∑_{p ∣ n} 1/p + 1/n = 1`. (Defined locally: not in formal-conjectures.) -/
def IsPrimaryPseudoperfect (n : ℕ) : Prop :=
  1 < n ∧ ∑ p ∈ n.primeFactors, (p : ℚ)⁻¹ + (n : ℚ)⁻¹ = 1

lemma dvd_div_other {n p q : ℕ} (hp : p ∈ n.primeFactors) (hq : q ∈ n.primeFactors)
    (hne : p ≠ q) : p ∣ n / q := by
  have hc : Nat.Coprime q p :=
    (Nat.coprime_primes (Nat.prime_of_mem_primeFactors hq) (Nat.prime_of_mem_primeFactors hp)).mpr
      (Ne.symm hne)
  exact Nat.dvd_div_of_mul_dvd (hc.mul_dvd_of_dvd_of_dvd (Nat.dvd_of_mem_primeFactors hq)
    (Nat.dvd_of_mem_primeFactors hp))

lemma div_pos_of_mem {n p : ℕ} (hp : p ∈ n.primeFactors) : 0 < n / p :=
  Nat.div_pos (Nat.le_of_dvd (Nat.pos_of_ne_zero (Nat.mem_primeFactors.mp hp).2.2)
    (Nat.dvd_of_mem_primeFactors hp)) (Nat.prime_of_mem_primeFactors hp).pos

theorem giugaNumber_squarefree {n : ℕ} (h : IsGiugaNumber n) : Squarefree n := by
  rw [Nat.squarefree_iff_prime_squarefree]
  intro p hp hpp
  have hp' : p.Prime := hp
  have hpn : p ∣ n := dvd_trans (dvd_mul_right p p) hpp
  have hmem : p ∈ n.primeFactors := Nat.mem_primeFactors.mpr ⟨hp', hpn, by have := h.1; omega⟩
  have h1 := h.2.2 p hmem
  have h2 : p ∣ n / p := Nat.dvd_div_of_mul_dvd hpp
  have hpos := div_pos_of_mem hmem
  have h3 : p ∣ (n / p - 1) + 1 := by rw [show n / p - 1 + 1 = n / p by omega]; exact h2
  exact hp'.one_lt.ne' (Nat.dvd_one.mp ((Nat.dvd_add_right h1).mp h3))

theorem giugaNumber_eq {n : ℕ} (h : IsGiugaNumber n) :
    ∃ v : ℕ, ∑ p ∈ n.primeFactors, n / p = v * n + 1 := by
  have hdiv : ∀ p ∈ n.primeFactors, p ∣ ∑ q ∈ n.primeFactors, n / q - 1 := by
    intro p hp
    rw [← add_sum_erase n.primeFactors _ hp]
    have hR : p ∣ ∑ q ∈ n.primeFactors.erase p, n / q :=
      dvd_sum (fun q hq => dvd_div_other hp (mem_of_mem_erase hq) (ne_of_mem_erase hq).symm)
    have hpos := div_pos_of_mem hp
    rw [show n / p + ∑ q ∈ n.primeFactors.erase p, n / q - 1 =
      (n / p - 1) + ∑ q ∈ n.primeFactors.erase p, n / q by omega]
    exact dvd_add (h.2.2 p hp) hR
  have hdvd : ∏ p ∈ n.primeFactors, p ∣ ∑ q ∈ n.primeFactors, n / q - 1 :=
    Finset.prod_primes_dvd _ (fun p hp => (Nat.prime_of_mem_primeFactors hp).prime) hdiv
  rw [Nat.prod_primeFactors_of_squarefree (giugaNumber_squarefree h)] at hdvd
  obtain ⟨v, hv⟩ := hdvd
  obtain ⟨p, hp⟩ := Nat.nonempty_primeFactors.mpr h.1
  have hle : n / p ≤ ∑ q ∈ n.primeFactors, n / q := Finset.single_le_sum (f := fun q => n / q)
    (fun _ _ => Nat.zero_le _) hp
  have hpos := div_pos_of_mem hp
  refine ⟨v, ?_⟩
  rw [Nat.mul_comm] at hv
  omega

lemma odd_of_mem {n p : ℕ} (hodd : Odd n) (hp : p ∈ n.primeFactors) : Odd p :=
  Odd.of_dvd_nat hodd (Nat.dvd_of_mem_primeFactors hp)

lemma div_eq_erase_pf {n : ℕ} (hn : Squarefree n) {p : ℕ} (hp : p ∈ n.primeFactors) :
    n / p = ∏ y ∈ n.primeFactors.erase p, y := by
  conv_lhs => rw [← Nat.prod_primeFactors_of_squarefree hn]
  exact div_eq_erase (fun x hx => (Nat.prime_of_mem_primeFactors hx).pos) hp

/-- **Odd Giuga numbers.** If `n` is an odd Giuga number with `m = ω(n)` prime factors, then
`∑_{p ∣ n} 1/p - 1/n = v` is a natural number and `m ≡ v + 1 (mod 8)`. -/
theorem odd_giugaNumber_card {n : ℕ} (h : IsGiugaNumber n) (hodd : Odd n) :
    ∃ v : ℕ, (∑ p ∈ n.primeFactors, (p : ℚ)⁻¹) - (n : ℚ)⁻¹ = v ∧
      n.primeFactors.card % 8 = (v + 1) % 8 := by
  obtain ⟨v, hv⟩ := giugaNumber_eq h
  have hsq := giugaNumber_squarefree h
  have hprod := Nat.prod_primeFactors_of_squarefree hsq
  refine ⟨v, ?_, ?_⟩
  · have hn0 : (n : ℚ) ≠ 0 := by exact_mod_cast (show n ≠ 0 by have := h.1; omega)
    have hq : (n : ℚ) * ∑ p ∈ n.primeFactors, (p : ℚ)⁻¹ = v * n + 1 := by
      have hc := congrArg (Nat.cast : ℕ → ℚ) hv
      rw [Nat.cast_sum, Nat.cast_add, Nat.cast_mul, Nat.cast_one] at hc
      rw [← hc, mul_sum]
      refine sum_congr rfl (fun p hp => ?_)
      rw [Nat.cast_div (Nat.dvd_of_mem_primeFactors hp)
        (by exact_mod_cast (Nat.prime_of_mem_primeFactors hp).ne_zero), div_eq_mul_inv]
    have hinv : (n : ℚ) * (n : ℚ)⁻¹ = 1 := mul_inv_cancel₀ hn0
    linear_combination (n : ℚ)⁻¹ * hq - ((∑ p ∈ n.primeFactors, (p : ℚ)⁻¹) - v) * hinv
  · refine value_card_pos _ v (fun x hx => odd_of_mem hodd hx) ?_
    rw [← sum_congr rfl (fun p hp => div_eq_erase_pf hsq hp), hprod]
    exact hv

theorem ppn_nat {n : ℕ} (h : IsPrimaryPseudoperfect n) :
    ∑ p ∈ n.primeFactors, n / p + 1 = n := by
  have hn0 : (n : ℚ) ≠ 0 := by exact_mod_cast (show n ≠ 0 by have := h.1; omega)
  apply Nat.cast_injective (R := ℚ)
  rw [Nat.cast_add, Nat.cast_sum, Nat.cast_one]
  rw [sum_congr rfl (fun p hp => Nat.cast_div (Nat.dvd_of_mem_primeFactors hp)
    (by exact_mod_cast (Nat.prime_of_mem_primeFactors hp).ne_zero))]
  calc ∑ p ∈ n.primeFactors, (n : ℚ) / p + 1
      = (n : ℚ) * (∑ p ∈ n.primeFactors, (p : ℚ)⁻¹ + (n : ℚ)⁻¹) := by
        rw [mul_add, mul_sum, mul_inv_cancel₀ hn0]
        simp [div_eq_mul_inv]
    _ = n := by rw [h.2, mul_one]

theorem ppn_squarefree {n : ℕ} (h : IsPrimaryPseudoperfect n) : Squarefree n := by
  rw [Nat.squarefree_iff_prime_squarefree]
  intro p hp hpp
  have hp' : p.Prime := hp
  have hpn : p ∣ n := dvd_trans (dvd_mul_right p p) hpp
  have hmem : p ∈ n.primeFactors := Nat.mem_primeFactors.mpr ⟨hp', hpn, by have := h.1; omega⟩
  have hsum : p ∣ ∑ q ∈ n.primeFactors, n / q := by
    refine dvd_sum (fun q hq => ?_)
    by_cases hqp : q = p
    · rw [hqp]; exact Nat.dvd_div_of_mul_dvd hpp
    · exact dvd_div_other hmem hq (Ne.symm hqp)
  have h3 : p ∣ ∑ q ∈ n.primeFactors, n / q + 1 := by rw [ppn_nat h]; exact hpn
  exact hp'.one_lt.ne' (Nat.dvd_one.mp ((Nat.dvd_add_right hsum).mp h3))

/-- **Odd primary pseudoperfect numbers** have `ω(n) ≡ 0 (mod 8)`. -/
theorem odd_ppn_card {n : ℕ} (h : IsPrimaryPseudoperfect n) (hodd : Odd n) :
    n.primeFactors.card % 8 = 0 := by
  have hsq := ppn_squarefree h
  have hprod := Nat.prod_primeFactors_of_squarefree hsq
  have := value_card_neg _ 1 (fun x hx => odd_of_mem hodd hx) (by
    rw [← sum_congr rfl (fun p hp => div_eq_erase_pf hsq hp), one_mul, hprod]
    exact ppn_nat h)
  simpa using this

/-! ## All-odd coprime Erdős #307 -/

lemma res_side {P Q : Finset ℕ} (hd : Disjoint P Q) (hposP : ∀ x ∈ P, 0 < x) (hA : A P = M Q)
    {x : ℕ} (hx : x ∈ P) :
    ((∏ y ∈ (P ∪ Q).erase x, y : ℕ) : ℤ) ≡ ((M Q : ℕ) : ℤ) ^ 2 [ZMOD x] := by
  have hxQ : x ∉ Q := disjoint_left.mp hd hx
  rw [erase_union_distrib, erase_eq_of_notMem hxQ,
    prod_union (disjoint_of_subset_left (erase_subset x P) hd)]
  obtain ⟨k, hk⟩ := sum_split hx
  rw [A_eq hposP, hk] at hA
  have hAz : ((∏ w ∈ P.erase x, w : ℕ) : ℤ) + x * k = ((M Q : ℕ) : ℤ) := by exact_mod_cast hA
  refine (Int.modEq_iff_dvd.mpr ⟨-(k * ((M Q : ℕ) : ℤ)), ?_⟩).symm
  unfold M at hAz ⊢
  push_cast at hAz ⊢
  linear_combination (∏ y ∈ Q, (y : ℤ)) * hAz

lemma side_law {P Q : Finset ℕ} (hoddP : ∀ x ∈ P, Odd x) (hoddQ : ∀ x ∈ Q, Odd x)
    (hA : A P = M Q) :
    ∑ x ∈ P, (x : ZMod 8) = (∏ x ∈ P, (x : ZMod 8)) * ∏ x ∈ Q, (x : ZMod 8) ∧
    (P.card : ZMod 8) = 2 * cnt3 P + (-1) ^ cnt3 P * (-1) ^ cnt3 Q + 4 * cnt35 Q := by
  have hposP : ∀ x ∈ P, 0 < x := fun x hx => (hoddP x hx).pos
  rw [A_eq hposP] at hA
  have hc := congrArg (Nat.cast : ℕ → ZMod 8) hA
  unfold M at hc
  push_cast at hc
  rw [sum_erase_mod8 P hoddP] at hc
  have hP2 := prod_sq_mod8 P hoddP
  obtain ⟨hMP, hTP⟩ := mod8_inv P hoddP
  obtain ⟨hMQ, -⟩ := mod8_inv Q hoddQ
  have h8 : (8 : ZMod 8) = 0 := by decide
  generalize ∏ x ∈ P, (x : ZMod 8) = MP at hc hP2 hMP ⊢
  generalize ∏ x ∈ Q, (x : ZMod 8) = MQ at hc hMQ ⊢
  generalize ∑ x ∈ P, (x : ZMod 8) = TP at hc hTP ⊢
  have hX : TP = MP * MQ := by linear_combination MP * hc - TP * hP2
  refine ⟨hX, ?_⟩
  rw [hMP, hMQ] at hX
  have hsP := neg_one_pow_eq_or (ZMod 8) (cnt3 P)
  have hsQ := neg_one_pow_eq_or (ZMod 8) (cnt3 Q)
  generalize ((-1 : ZMod 8)) ^ cnt3 P = sP at hsP hX ⊢
  generalize ((-1 : ZMod 8)) ^ cnt3 Q = sQ at hsQ hX ⊢
  generalize (cnt3 P : ZMod 8) = aP at hTP ⊢
  generalize (cnt35 P : ZMod 8) = bP at hTP hX ⊢
  generalize (cnt35 Q : ZMod 8) = bQ at hX ⊢
  rcases hsP with rfl | rfl <;> rcases hsQ with rfl | rfl
  · linear_combination hX - hTP + (-aP + 2 * bP * bQ) * h8
  · linear_combination hX - hTP + (-aP + 2 * bP * bQ - bP) * h8
  · linear_combination hX - hTP + (-aP + 2 * bP * bQ - bQ) * h8
  · linear_combination hX - hTP + (-aP + 2 * bP * bQ - bP - bQ) * h8

/-- **All-odd coprime Erdős #307: reciprocity + side laws.** Let `P, Q` be disjoint finite sets of
odd positive integers, pairwise coprime on `P ∪ Q`, with `(∑_P 1/p)(∑_Q 1/q) = 1`. Then, with
`a = cnt3 (P ∪ Q)`, `a_P = cnt3 P`, `b_P = cnt35 P` (and likewise for `Q`):
* `a ≡ 0, 1 (mod 4)`;
* `∑_P x ≡ ∑_Q x ≡ M(P) M(Q) (mod 8)`;
* `|P| ≡ 2 a_P + (-1)^a + 4 b_Q` and `|Q| ≡ 2 a_Q + (-1)^a + 4 b_P (mod 8)`. -/
theorem erdos307_all_odd_laws {P Q : Finset ℕ} (hP : Admissible P) (hQ : Admissible Q)
    (hd : Disjoint P Q) (hcop : ∀ x ∈ P ∪ Q, ∀ y ∈ P ∪ Q, x ≠ y → Nat.Coprime x y)
    (hodd : ∀ x ∈ P ∪ Q, Odd x)
    (heq : (∑ a ∈ P, (a : ℚ)⁻¹) * (∑ b ∈ Q, (b : ℚ)⁻¹) = 1) :
    (cnt3 (P ∪ Q) % 4 = 0 ∨ cnt3 (P ∪ Q) % 4 = 1) ∧
    ∑ x ∈ P, (x : ZMod 8) = (∏ x ∈ P, (x : ZMod 8)) * ∏ x ∈ Q, (x : ZMod 8) ∧
    ∑ x ∈ Q, (x : ZMod 8) = (∏ x ∈ P, (x : ZMod 8)) * ∏ x ∈ Q, (x : ZMod 8) ∧
    (P.card : ZMod 8) = 2 * cnt3 P + (-1) ^ cnt3 (P ∪ Q) + 4 * cnt35 Q ∧
    (Q.card : ZMod 8) = 2 * cnt3 Q + (-1) ^ cnt3 (P ∪ Q) + 4 * cnt35 P := by
  obtain ⟨hAP, hAQ⟩ := (forcing hP hQ).1 heq
  have hoddP : ∀ x ∈ P, Odd x := fun x hx => hodd x (mem_union_left Q hx)
  have hoddQ : ∀ x ∈ Q, Odd x := fun x hx => hodd x (mem_union_right P hx)
  obtain ⟨hTP, hcP⟩ := side_law hoddP hoddQ hAP
  obtain ⟨hTQ, hcQ⟩ := side_law hoddQ hoddP hAQ
  have hu : (-1 : ZMod 8) ^ cnt3 (P ∪ Q) = (-1) ^ cnt3 P * (-1) ^ cnt3 Q := by
    rw [cnt3_union hd, pow_add]
  refine ⟨?_, hTP, by rw [hTQ, mul_comm], by rw [hu]; exact hcP, by rw [hu, mul_comm ((-1 : ZMod 8) ^ cnt3 P)]; exact hcQ⟩
  -- reciprocity
  have hgcd : ∀ x ∈ P ∪ Q, Int.gcd
      ((fun x => if x ∈ P then ((M Q : ℕ) : ℤ) else ((M P : ℕ) : ℤ)) x) x = 1 := by
    intro x hx
    dsimp only
    by_cases hxP : x ∈ P
    · rw [if_pos hxP, Int.gcd_natCast_natCast]
      show Nat.Coprime (∏ a ∈ Q, a) x
      refine Nat.Coprime.prod_left (fun q hq => hcop q (mem_union_right P hq) x hx ?_)
      rintro rfl; exact disjoint_left.mp hd hxP hq
    · rw [if_neg hxP, Int.gcd_natCast_natCast]
      show Nat.Coprime (∏ a ∈ P, a) x
      refine Nat.Coprime.prod_left (fun p hp => hcop p (mem_union_left Q hp) x hx ?_)
      rintro rfl; exact hxP hp
  refine recip_sq (P ∪ Q) hodd hcop
    (fun x => if x ∈ P then ((M Q : ℕ) : ℤ) else ((M P : ℕ) : ℤ)) hgcd (fun x hx => ?_)
  by_cases hxP : x ∈ P
  · rw [if_pos hxP]; exact res_side hd hP.1 hAP hxP
  · rw [if_neg hxP]
    have hxQ : x ∈ Q := (mem_union.mp hx).resolve_left hxP
    rw [union_comm]; exact res_side hd.symm hQ.1 hAQ hxQ

/-- **Natural-number form.** Same hypotheses: `|P|, |Q|` are odd and
`|P| ≡ 2 a_P + 4 b_Q + (1 or 7) (mod 8)`, `|Q| ≡ 2 a_Q + 4 b_P + (1 or 7)`, the last term being
`1` if `a = cnt3 (P ∪ Q)` is even and `7` if odd. -/
theorem erdos307_all_odd_card_mod8 {P Q : Finset ℕ} (hP : Admissible P) (hQ : Admissible Q)
    (hd : Disjoint P Q) (hcop : ∀ x ∈ P ∪ Q, ∀ y ∈ P ∪ Q, x ≠ y → Nat.Coprime x y)
    (hodd : ∀ x ∈ P ∪ Q, Odd x)
    (heq : (∑ a ∈ P, (a : ℚ)⁻¹) * (∑ b ∈ Q, (b : ℚ)⁻¹) = 1) :
    (cnt3 (P ∪ Q) % 4 = 0 ∨ cnt3 (P ∪ Q) % 4 = 1) ∧
    P.card % 8 = (2 * cnt3 P + 4 * cnt35 Q + (if cnt3 (P ∪ Q) % 2 = 0 then 1 else 7)) % 8 ∧
    Q.card % 8 = (2 * cnt3 Q + 4 * cnt35 P + (if cnt3 (P ∪ Q) % 2 = 0 then 1 else 7)) % 8 ∧
    Odd P.card ∧ Odd Q.card := by
  obtain ⟨ha, -, -, hcP, hcQ⟩ := erdos307_all_odd_laws hP hQ hd hcop hodd heq
  have h8 : (8 : ZMod 8) = 0 := by decide
  have key : ∀ (m x y : ℕ), (m : ZMod 8) = 2 * x + (-1) ^ cnt3 (P ∪ Q) + 4 * y →
      m % 8 = (2 * x + 4 * y + (if cnt3 (P ∪ Q) % 2 = 0 then 1 else 7)) % 8 := by
    intro m x y hm
    apply (ZMod.natCast_eq_natCast_iff' _ _ 8).mp
    split_ifs with hpar
    · rw [Even.neg_one_pow (Nat.even_iff.mpr hpar)] at hm
      push_cast; linear_combination hm
    · rw [Odd.neg_one_pow (Nat.odd_iff.mpr (by omega))] at hm
      push_cast; linear_combination hm - h8
  have h1 := key _ _ _ hcP
  have h2 := key _ _ _ hcQ
  refine ⟨ha, h1, h2, ?_, ?_⟩
  · rw [Nat.odd_iff]; split_ifs at h1 <;> omega
  · rw [Nat.odd_iff]; split_ifs at h2 <;> omega

end Erdos307.K1
