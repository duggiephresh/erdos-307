import Erdos307.MinSize.Basic
import Erdos307.MinSize.Algebra
import Erdos307.MinSize.Kernel
-- Claims: C56 (cardinality bound only; see CLAIMS.md and LEAN_COVERAGE.md)

/-!
# Theorem A: an all-odd prime solution has at least 1414 primes

**Theorem A.** If `P, Q` are finite sets of primes, `2 ∉ P ∪ Q`, and
`(∑_P 1/p)(∑_Q 1/q) = 1`, then `|P ∪ Q| ≥ 1414`.
(Disjointness of `P` and `Q` is not assumed: it follows from the equation.)

Proof, with `U = P ∪ Q`:
1. *Rigidity / parity* (`Erdos307.forcing`, `odd_card_of_rigid`): `|P|`, `|Q|` odd, `|U|` even.
2. *Mass* (AM–GM): `∑_U 1/u = σ_P + σ_Q ≥ 2`. By `sum_le_prefSum`, `|U| ≤ 1411` would give
   `∑_U 1/u ≤ T₁₄₁₁ < 2`.
3. *Level 1412*: every `u ∈ U` is `< 15593` (pool), every odd prime `≤ 9479` lies in `U` (forced),
   and summing the Euler-form Legendre conditions (`even_nr_card`) over the 326 certificate
   rows gives an even number that the kernel checks (`k_free`, `k_forced`) is odd.
4. *Level 1413* is odd, so excluded by parity.
-/

namespace Erdos307.MinSize

open Finset

/-- `T₁₄₁₁`, `T₁₄₁₃`: reciprocal sums of the first 1411 / 1413 odd primes. -/
noncomputable def T11 : ℚ := ((opBelow 11784).map (fun n : ℕ => (n : ℚ)⁻¹)).sum
noncomputable def T13 : ℚ := ((opBelow 11802).map (fun n : ℕ => (n : ℚ)⁻¹)).sum

lemma opBelow_pos {B n : ℕ} (h : n ∈ opBelow B) : 0 < n := by
  have := three_le_of_isOP (mem_opBelow.1 h).2
  omega

lemma aux11 (R N : ℕ) (hN : 0 < N) (h : R * 15593 + N < 2 * N * 15593) :
    (R : ℚ) / N + (15593 : ℚ)⁻¹ < 2 := by
  have hN' : (0 : ℚ) < N := by exact_mod_cast hN
  have h' : ((R * 15593 + N : ℕ) : ℚ) < ((2 * N * 15593 : ℕ) : ℚ) := by exact_mod_cast h
  push_cast at h'
  rw [div_add' _ _ _ hN'.ne', div_lt_iff₀ hN']
  nlinarith

lemma aux13 (R N : ℕ) (hN : 0 < N) (h : R * 9479 < 2 * N * 9479 + N) :
    (R : ℚ) / N - (9479 : ℚ)⁻¹ < 2 := by
  have hN' : (0 : ℚ) < N := by exact_mod_cast hN
  have h' : ((R * 9479 : ℕ) : ℚ) < ((2 * N * 9479 + N : ℕ) : ℚ) := by exact_mod_cast h
  push_cast at h'
  rw [sub_lt_iff_lt_add, div_lt_iff₀ hN']
  nlinarith

lemma T11_lt : T11 + (15593 : ℚ)⁻¹ < 2 := by
  rw [T11, sum_inv_eq_recipNum _ (fun q hq => opBelow_pos hq)]
  exact aux11 _ _ (List.prod_pos (fun q hq => opBelow_pos hq)) k_mass11.2

lemma T13_lt : T13 - (9479 : ℚ)⁻¹ < 2 := by
  rw [T13, sum_inv_eq_recipNum _ (fun q hq => opBelow_pos hq)]
  exact aux13 _ _ (List.prod_pos (fun q hq => opBelow_pos hq)) k_mass13.2

/-- Mass bound at level 1411: any set of at most 1411 odd primes has `∑ 1/p ≤ T₁₄₁₁`. -/
lemma mass_le_T11 (V : Finset ℕ) (hV : ∀ v ∈ V, v.Prime ∧ v % 2 = 1) (hcard : V.card ≤ 1411) :
    ∑ v ∈ V, (v : ℚ)⁻¹ ≤ T11 := by
  have hlen := k_mass11.1
  refine (sum_le_prefSum isOP 11784 (fun n hn => by have := three_le_of_isOP hn; omega) V
    (fun v hv hvB => (isOP_iff (by omega)).2 (hV v hv)) ?_).trans (prefSum_le_sum _ _)
  change V.card ≤ (opBelow 11784).length
  omega

/-- Main step: level 1412 is impossible. -/
theorem not_level_1412 (U : Finset ℕ) (hU : ∀ u ∈ U, u.Prime ∧ u % 2 = 1)
    (hcard : U.card = 1412) (hmass : 2 ≤ ∑ u ∈ U, (u : ℚ)⁻¹)
    (hleg : ∀ l ∈ U, Even ((U.erase l).filter (fun u => nr u l = true)).card) : False := by
  -- pool
  have hpool : ∀ u ∈ U, u < 15593 := by
    intro u hu
    by_contra hge
    simp only [not_lt] at hge
    have h1 := mass_le_T11 (U.erase u) (fun v hv => hU v (mem_of_mem_erase hv))
      (by rw [card_erase_of_mem hu]; omega)
    have h2 : (u : ℚ)⁻¹ ≤ (15593 : ℚ)⁻¹ :=
      inv_anti₀ (by norm_num) (by exact_mod_cast hge)
    rw [← add_sum_erase U _ hu] at hmass
    linarith [T11_lt]
  -- forced
  have hforced : ∀ p ∈ opBelow 9480, p ∈ U := by
    intro p hp
    by_contra hpU
    obtain ⟨hp9480, hpOP⟩ := mem_opBelow.1 hp
    have hp13 : p ∈ opBelow 11802 := mem_opBelow.2 ⟨by omega, hpOP⟩
    have hM : (List.range 11802).filter (fun n => isOP n && n != p) = (opBelow 11802).erase p := by
      rw [(opBelow_nodup 11802).erase_eq_filter, opBelow, List.filter_filter]
      congr 1
      funext n
      rw [Bool.and_comm]
    have hlen : ((opBelow 11802).erase p).length = 1412 := by
      rw [List.length_erase_of_mem hp13, k_mass13.1]
    have hsum : (((opBelow 11802).erase p).map (fun n : ℕ => (n : ℚ)⁻¹)).sum = T13 - (p : ℚ)⁻¹ := by
      have := (List.perm_cons_erase hp13).map (fun n : ℕ => (n : ℚ)⁻¹)
      rw [T13, this.sum_eq, List.map_cons, List.sum_cons]
      ring
    have hle := sum_le_prefSum (fun n => isOP n && n != p) 11802
      (fun n hn => by
        simp only [Bool.and_eq_true] at hn
        have := three_le_of_isOP hn.1; omega) U
      (fun u hu huB => by
        simp only [Bool.and_eq_true, bne_iff_ne, ne_eq]
        exact ⟨(isOP_iff (by omega)).2 (hU u hu), fun h => hpU (h ▸ hu)⟩)
      (by rw [hM, hlen, hcard])
    rw [hM] at hle
    have h3 := prefSum_le_sum ((opBelow 11802).erase p) U.card
    have hpos : 0 < p := opBelow_pos hp
    have h4 : (9479 : ℚ)⁻¹ ≤ (p : ℚ)⁻¹ :=
      inv_anti₀ (by exact_mod_cast hpos) (by exact_mod_cast (show p ≤ 9479 by omega))
    linarith [T13_lt]
  -- the GF(2) certificate
  have hcertU : ∀ l ∈ cert, l ∈ U := by
    intro l hl
    have := List.all_eq_true.1 k_cert.1 l hl
    simp only [Bool.and_eq_true, decide_eq_true_eq] at this
    exact hforced l (mem_opBelow.2 ⟨this.2, this.1⟩)
  let ind : ℕ → ℕ → ℕ := fun u l => if (l != u && nr u l) = true then 1 else 0
  have hrow : ∀ l ∈ U,
      ((U.erase l).filter (fun u => nr u l = true)).card = ∑ u ∈ U, ind u l := by
    intro l hl
    rw [← add_sum_erase U _ hl, card_filter]
    have : ind l l = 0 := by simp [ind]
    rw [this, zero_add]
    refine sum_congr rfl fun u hu => ?_
    have hne : u ≠ l := ne_of_mem_erase hu
    simp [ind, Ne.symm hne]
  have hcoef : ∀ u, coef u = ∑ l ∈ cert.toFinset, ind u l := by
    intro u
    rw [coef, ← List.toFinset_card_of_nodup (k_cert.2.filter _), List.toFinset_filter,
      card_filter]
  have hEven : Even (∑ l ∈ cert.toFinset, ∑ u ∈ U, ind u l) :=
    even_sum _ fun l hl => by
      have hlU := hcertU l (List.mem_toFinset.1 hl)
      rw [← hrow l hlU]
      exact hleg l hlU
  rw [sum_comm] at hEven
  simp_rw [← hcoef] at hEven
  set F := (opBelow 9480).toFinset
  have hFU : F ⊆ U := fun p hp => hforced p (List.mem_toFinset.1 hp)
  rw [← sum_sdiff hFU] at hEven
  have hFsum : ∑ u ∈ F, coef u = ((opBelow 9480).map coef).sum :=
    List.sum_toFinset _ (opBelow_nodup _)
  have hfree : Even (∑ u ∈ U \ F, coef u) :=
    even_sum _ fun u hu => by
      obtain ⟨huU, huF⟩ := mem_sdiff.1 hu
      have huF' : u ∉ opBelow 9480 := fun h => huF (List.mem_toFinset.2 h)
      have h9 : 9479 < u := by
        by_contra h
        exact huF' ((mem_opBelow_iff (by norm_num)).2 ⟨by omega, hU u huU⟩)
      have hmem : u ∈ (opBelow 15593).filter (fun p => 9479 < p) := by
        rw [List.mem_filter]
        exact ⟨(mem_opBelow_iff (by norm_num)).2 ⟨hpool u huU, hU u huU⟩, by simpa using h9⟩
      have := List.all_eq_true.1 k_free u hmem
      simp only [beq_iff_eq] at this
      exact Nat.even_iff.2 this
  have hodd := k_forced
  rw [← hFsum] at hodd
  rw [Nat.even_add] at hEven
  have := hEven.1 hfree
  rw [Nat.even_iff] at this
  omega

/-- **Theorem A.** If `P, Q` are finite sets of odd primes with `(∑_P 1/p)(∑_Q 1/q) = 1`, then
`|P ∪ Q| ≥ 1414`. -/
theorem allOdd_card_ge_1414 (P Q : Finset ℕ) (hP : ∀ p ∈ P, p.Prime) (hQ : ∀ q ∈ Q, q.Prime)
    (h2 : 2 ∉ P ∪ Q)
    (h : (∑ p ∈ P, (p : ℚ)⁻¹) * (∑ q ∈ Q, (q : ℚ)⁻¹) = 1) :
    1414 ≤ (P ∪ Q).card := by
  obtain ⟨hAP, hAQ⟩ := (forcing (admissible_of_primes hP) (admissible_of_primes hQ)).1 h
  have hdisj : Disjoint P Q := (prime_solution hP hQ h).2.2.2
  have h2P : 2 ∉ P := fun h' => h2 (mem_union_left _ h')
  have h2Q : 2 ∉ Q := fun h' => h2 (mem_union_right _ h')
  have hU : ∀ u ∈ P ∪ Q, u.Prime ∧ u % 2 = 1 := fun u hu =>
    ⟨prime_of_mem hP hQ hu, odd_of_prime_ne_two (prime_of_mem hP hQ hu)
      (fun e => h2 (e ▸ hu))⟩
  -- parity
  have hcP := odd_card_of_rigid hP hQ h2P h2Q hAP
  have hcQ := odd_card_of_rigid hQ hP h2Q h2P hAQ
  have heven : (P ∪ Q).card % 2 = 0 := by
    rw [card_union_of_disjoint hdisj]; omega
  -- mass (AM–GM)
  have hmass : 2 ≤ ∑ u ∈ P ∪ Q, (u : ℚ)⁻¹ := by
    rw [sum_union hdisj]
    have hx : 0 ≤ ∑ p ∈ P, (p : ℚ)⁻¹ := sum_nonneg fun _ _ => by positivity
    have hy : 0 ≤ ∑ q ∈ Q, (q : ℚ)⁻¹ := sum_nonneg fun _ _ => by positivity
    nlinarith [sq_nonneg ((∑ p ∈ P, (p : ℚ)⁻¹) - ∑ q ∈ Q, (q : ℚ)⁻¹)]
  -- level ≤ 1411 fails on mass
  have h1412 : 1412 ≤ (P ∪ Q).card := by
    by_contra hlt
    have := mass_le_T11 (P ∪ Q) hU (by omega)
    have : (0 : ℚ) < (15593 : ℚ)⁻¹ := by norm_num
    linarith [T11_lt]
  -- level 1412 fails on the certificate
  have hne : (P ∪ Q).card ≠ 1412 := fun hc =>
    not_level_1412 (P ∪ Q) hU hc hmass fun l hl =>
      even_nr_card hP hQ hdisj hAP hAQ hl (fun e => h2 (e ▸ hl))
  -- level 1413 fails on parity
  omega

end Erdos307.MinSize
