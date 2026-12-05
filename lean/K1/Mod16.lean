import K1.Corollaries
-- Claims: C40 (the modulo-16 law; see CLAIMS.md and LEAN_COVERAGE.md)

/-!
# K1: the all-odd Erdős #307 side law modulo 16

`∑_P x ≡ ∑_Q x ≡ M(P) M(Q) (mod 16)`. Uses `x (x + 8 β(x)) ≡ 1 (mod 16)` with
`β(x) = [x ≡ 3, 5 mod 8]`, hence `A(S) ≡ M(S) (T(S) + 8 b(S))` and `M(S)² ≡ 1 + 8 b(S) (mod 16)`.
-/

open Finset

namespace Erdos307.K1

def b35 (y : ℕ) : ℕ := if y % 8 = 3 ∨ y % 8 = 5 then 1 else 0

lemma cnt35_eq_sum (S : Finset ℕ) : cnt35 S = ∑ y ∈ S, b35 y := by
  unfold cnt35 b35; rw [card_filter]

lemma b35_mod (y : ℕ) : b35 y = b35 (y % 16) := by
  simp only [b35, Nat.mod_mod_of_dvd y (by norm_num : 8 ∣ 16)]

lemma inv16 (y : ℕ) (hy : Odd y) : (y : ZMod 16) * (y + 8 * (b35 y : ZMod 16)) = 1 := by
  have hpar : y % 16 % 2 = 1 := by have := Nat.odd_iff.mp hy; omega
  have hr : y % 16 < 16 := Nat.mod_lt _ (by norm_num)
  rw [b35_mod, ← ZMod.natCast_mod y 16]
  generalize y % 16 = r at hpar hr ⊢
  interval_cases r <;> first | omega | decide

lemma sq16 (y : ℕ) (hy : Odd y) : (y : ZMod 16) * y = 1 + 8 * (b35 y : ZMod 16) := by
  have hpar : y % 16 % 2 = 1 := by have := Nat.odd_iff.mp hy; omega
  have hr : y % 16 < 16 := Nat.mod_lt _ (by norm_num)
  rw [b35_mod, ← ZMod.natCast_mod y 16]
  generalize y % 16 = r at hpar hr ⊢
  interval_cases r <;> first | omega | decide

lemma prod_one_add_eight (S : Finset ℕ) (f : ℕ → ZMod 16) :
    ∏ x ∈ S, (1 + 8 * f x) = 1 + 8 * ∑ x ∈ S, f x := by
  have h16 : (16 : ZMod 16) = 0 := by decide
  induction S using Finset.induction_on with
  | empty => simp
  | insert z S hz ih =>
    rw [prod_insert hz, sum_insert hz, ih]
    linear_combination (4 * f z * ∑ x ∈ S, f x) * h16

lemma M2_16 (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x) :
    (∏ x ∈ S, (x : ZMod 16)) * (∏ x ∈ S, (x : ZMod 16)) = 1 + 8 * (cnt35 S : ZMod 16) := by
  rw [← prod_mul_distrib, prod_congr rfl (fun x hx => sq16 x (hodd x hx)), prod_one_add_eight,
    cnt35_eq_sum]
  push_cast; rfl

lemma A16 (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x) :
    ∑ y ∈ S, ∏ w ∈ S.erase y, (w : ZMod 16) =
      (∏ w ∈ S, (w : ZMod 16)) * (∑ w ∈ S, (w : ZMod 16) + 8 * (cnt35 S : ZMod 16)) := by
  rw [cnt35_eq_sum]
  push_cast
  rw [mul_sum, ← sum_add_distrib, mul_sum]
  refine sum_congr rfl (fun y hy => ?_)
  have h := inv16 y (hodd y hy)
  rw [← mul_prod_erase S (fun w => (w : ZMod 16)) hy]
  linear_combination (-(∏ w ∈ S.erase y, (w : ZMod 16))) * h

lemma sum_mod_two (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x) : (∑ x ∈ S, x) % 2 = S.card % 2 := by
  induction S using Finset.induction_on with
  | empty => simp
  | insert z S hz ih =>
    rw [sum_insert hz, card_insert_of_notMem hz]
    have := ih (fun x hx => hodd x (mem_insert_of_mem hx))
    have := Nat.odd_iff.mp (hodd z (mem_insert_self z S))
    omega

lemma side16 {P Q : Finset ℕ} (hoddP : ∀ x ∈ P, Odd x) (hcard : Odd P.card) (hA : A P = M Q) :
    ∑ x ∈ P, (x : ZMod 16) = (∏ x ∈ P, (x : ZMod 16)) * ∏ x ∈ Q, (x : ZMod 16) := by
  have hposP : ∀ x ∈ P, 0 < x := fun x hx => (hoddP x hx).pos
  rw [A_eq hposP] at hA
  have hc := congrArg (Nat.cast : ℕ → ZMod 16) hA
  unfold M at hc
  push_cast at hc
  rw [A16 P hoddP] at hc
  have hM2 := M2_16 P hoddP
  obtain ⟨u, hu⟩ : ∃ u, ∑ x ∈ P, x = 2 * u + 1 :=
    ⟨(∑ x ∈ P, x) / 2, by have := sum_mod_two P hoddP; have := Nat.odd_iff.mp hcard; omega⟩
  have hu' : ∑ x ∈ P, (x : ZMod 16) = 2 * u + 1 := by
    rw [← Nat.cast_sum, hu]; push_cast; ring
  have h16 : (16 : ZMod 16) = 0 := by decide
  generalize ∏ x ∈ P, (x : ZMod 16) = MP at hc hM2 ⊢
  generalize ∏ x ∈ Q, (x : ZMod 16) = MQ at hc ⊢
  generalize ∑ x ∈ P, (x : ZMod 16) = TP at hc hu' ⊢
  generalize (cnt35 P : ZMod 16) = bP at hc hM2
  linear_combination MP * hc - (TP + 8 * bP) * hM2 - 8 * bP * hu' +
    (-bP * (u : ZMod 16) - bP - 4 * bP ^ 2) * h16

/-- **All-odd coprime Erdős #307, mod-16 side law:** `∑_P x ≡ ∑_Q x ≡ M(P) M(Q) (mod 16)`. -/
theorem erdos307_all_odd_mod16 {P Q : Finset ℕ} (hP : Admissible P) (hQ : Admissible Q)
    (hd : Disjoint P Q) (hcop : ∀ x ∈ P ∪ Q, ∀ y ∈ P ∪ Q, x ≠ y → Nat.Coprime x y)
    (hodd : ∀ x ∈ P ∪ Q, Odd x)
    (heq : (∑ a ∈ P, (a : ℚ)⁻¹) * (∑ b ∈ Q, (b : ℚ)⁻¹) = 1) :
    ∑ x ∈ P, (x : ZMod 16) = (∏ x ∈ P, (x : ZMod 16)) * ∏ x ∈ Q, (x : ZMod 16) ∧
    ∑ x ∈ Q, (x : ZMod 16) = (∏ x ∈ P, (x : ZMod 16)) * ∏ x ∈ Q, (x : ZMod 16) := by
  obtain ⟨hAP, hAQ⟩ := (forcing hP hQ).1 heq
  obtain ⟨-, -, -, hcP, hcQ⟩ := erdos307_all_odd_card_mod8 hP hQ hd hcop hodd heq
  have hoddP : ∀ x ∈ P, Odd x := fun x hx => hodd x (mem_union_left Q hx)
  have hoddQ : ∀ x ∈ Q, Odd x := fun x hx => hodd x (mem_union_right P hx)
  exact ⟨side16 hoddP hcP hAP, by rw [side16 hoddQ hcQ hAQ, mul_comm]⟩

end Erdos307.K1
