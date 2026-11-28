import Erdos307.MinSize.Compute

/-!
# Theorem A: generic lemmas

* `isOP_iff` : the trial-division test `isOP` is exactly "odd prime" below `127²`.
* `sum_inv_eq_recipNum` : `∑_{q ∈ l} 1/q = recipNum l / l.prod` (exact, in `ℚ`).
* `sum_le_prefSum` : **mass reduction.** If every element of `U` below `B` satisfies `s`, then
  `∑_{u ∈ U} 1/u` is at most the sum of reciprocals of the `|U|` smallest `n < B` with `s n`.
-/

namespace Erdos307.MinSize

open Finset

/-! ## The primality test -/

lemma mem_oddDivs {d : ℕ} : d ∈ oddDivs ↔ d < 126 ∧ d % 2 = 1 ∧ 3 ≤ d := by
  simp [oddDivs, List.mem_filter, List.mem_range]

lemma three_le_of_isOP {n : ℕ} (h : isOP n = true) : 3 ≤ n := by
  simp only [isOP, Bool.and_eq_true, decide_eq_true_eq] at h
  exact h.1.2

lemma isOP_iff {n : ℕ} (hn : n < 16129) : isOP n = true ↔ n.Prime ∧ n % 2 = 1 := by
  simp only [isOP, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq, List.all_eq_true,
    Bool.or_eq_true, bne_iff_ne, ne_eq]
  constructor
  · rintro ⟨⟨hodd, h3⟩, hall⟩
    refine ⟨?_, hodd⟩
    by_contra hnp
    have hm := Nat.minFac_prime (show n ≠ 1 by omega)
    have hsq := Nat.minFac_sq_le_self (show 0 < n by omega) hnp
    have hdvd := Nat.minFac_dvd n
    have hmodd : n.minFac % 2 = 1 := by
      rcases hm.eq_two_or_odd with h | h
      · rw [h] at hdvd; omega
      · exact h
    have h2 := hm.two_le
    have hlt : n.minFac < 127 := by
      by_contra h
      simp only [not_lt] at h
      have : 127 * 127 ≤ n.minFac ^ 2 := by nlinarith
      omega
    rcases hall n.minFac (mem_oddDivs.2 ⟨by omega, hmodd, by omega⟩) with h | h
    · nlinarith
    · exact h (Nat.mod_eq_zero_of_dvd hdvd)
  · rintro ⟨hp, hodd⟩
    have h3 : 3 ≤ n := by
      have := hp.two_le
      omega
    refine ⟨⟨hodd, h3⟩, fun d hd => ?_⟩
    obtain ⟨-, -, hd3⟩ := mem_oddDivs.1 hd
    by_cases hlt : n < d * d
    · exact Or.inl hlt
    · right
      intro hmod
      have hdn : d ∣ n := Nat.dvd_of_mod_eq_zero hmod
      rcases hp.eq_one_or_self_of_dvd d hdn with h | h
      · omega
      · subst h
        nlinarith

lemma mem_opBelow {B n : ℕ} : n ∈ opBelow B ↔ n < B ∧ isOP n = true := by
  simp [opBelow, List.mem_filter, List.mem_range]

lemma mem_opBelow_iff {B n : ℕ} (hB : B ≤ 16129) :
    n ∈ opBelow B ↔ n < B ∧ n.Prime ∧ n % 2 = 1 := by
  rw [mem_opBelow]
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨h1, (isOP_iff (by omega)).1 h2⟩
  · rintro ⟨h1, h2⟩
    exact ⟨h1, (isOP_iff (by omega)).2 h2⟩

lemma opBelow_nodup (B : ℕ) : (opBelow B).Nodup :=
  (List.nodup_range).filter _

/-! ## Exact reciprocal sums -/

lemma sum_inv_eq_recipNum (l : List ℕ) (hpos : ∀ q ∈ l, 0 < q) :
    (l.map (fun q : ℕ => (q : ℚ)⁻¹)).sum = (recipNum l : ℚ) / (l.prod : ℚ) := by
  have hP : (l.prod : ℚ) ≠ 0 := by
    have : 0 < l.prod := List.prod_pos hpos
    exact_mod_cast this.ne'
  rw [eq_div_iff hP, recipNum, Nat.cast_list_sum, List.map_map, ← List.sum_map_mul_right]
  congr 1
  refine List.map_congr_left fun q hq => ?_
  have hq0 : (q : ℚ) ≠ 0 := by exact_mod_cast (hpos q hq).ne'
  simp only [Function.comp_apply]
  rw [Nat.cast_div (List.dvd_prod hq) hq0]
  field_simp

/-! ## The mass reduction -/

/-- Sum of reciprocals of the first `k` entries of `M`. -/
noncomputable def prefSum (M : List ℕ) (k : ℕ) : ℚ := ((M.take k).map (fun n : ℕ => (n : ℚ)⁻¹)).sum

lemma prefSum_succ (M : List ℕ) {k : ℕ} (hk : k < M.length) :
    prefSum M (k + 1) = prefSum M k + (M[k] : ℚ)⁻¹ := by
  unfold prefSum
  rw [List.take_add_one, List.getElem?_eq_getElem hk, List.map_append, List.sum_append]
  simp

lemma prefSum_le_sum (M : List ℕ) (k : ℕ) :
    prefSum M k ≤ (M.map (fun n : ℕ => (n : ℚ)⁻¹)).sum := by
  unfold prefSum
  conv_rhs => rw [← List.take_append_drop k M]
  rw [List.map_append, List.sum_append]
  have : 0 ≤ ((M.drop k).map (fun n : ℕ => (n : ℚ)⁻¹)).sum :=
    List.sum_nonneg fun x hx => by
      obtain ⟨n, -, rfl⟩ := List.mem_map.1 hx
      positivity
  linarith

lemma mem_take_of_lt_getElem {M : List ℕ} (hM : M.Pairwise (· < ·)) {k : ℕ}
    (hk : k < M.length) {x : ℕ} (hx : x ∈ M) (hlt : x < M[k]) : x ∈ M.take k := by
  obtain ⟨j, hj, rfl⟩ := List.getElem_of_mem hx
  have hjk : j < k := by
    by_contra h
    simp only [not_lt] at h
    rcases h.lt_or_eq with h | h
    · have := List.pairwise_iff_getElem.1 hM k j hk hj h
      omega
    · subst h
      exact lt_irrefl _ hlt
  rw [List.mem_iff_getElem]
  exact ⟨j, by simp [List.length_take]; omega, by simp⟩

/-- **Mass reduction.** Let `M` be the increasing list of all `n < B` with `s n`. If every
element of `U` lying below `B` satisfies `s`, and `|U| ≤ |M|`, then `∑_U 1/u` is at most the sum
of the reciprocals of the first `|U|` entries of `M`. -/
theorem sum_le_prefSum (s : ℕ → Bool) (B : ℕ) (hpos : ∀ n, s n = true → 0 < n)
    (U : Finset ℕ) (hU : ∀ u ∈ U, u < B → s u = true)
    (hcard : U.card ≤ ((List.range B).filter s).length) :
    ∑ u ∈ U, (u : ℚ)⁻¹ ≤ prefSum ((List.range B).filter s) U.card := by
  set M := (List.range B).filter s with hMdef
  have hMs : M.Pairwise (· < ·) := List.pairwise_lt_range.filter _
  have hmemM : ∀ x, x ∈ M ↔ x < B ∧ s x = true := by
    intro x; simp [hMdef, List.mem_filter, List.mem_range]
  induction U using Finset.induction_on_max with
  | empty => simp [prefSum]
  | insert a t hlt ih =>
    have hat : a ∉ t := fun h => lt_irrefl a (hlt a h)
    rw [Finset.card_insert_of_notMem hat] at hcard ⊢
    rw [Finset.sum_insert hat]
    have hk : t.card < M.length := by omega
    rw [prefSum_succ M hk]
    have ih' := ih (fun u hu => hU u (Finset.mem_insert_of_mem hu)) (by omega)
    have hMk : M[t.card] ≤ a := by
      by_contra h
      simp only [not_le] at h
      have hkB : M[t.card] < B := ((hmemM _).1 (List.getElem_mem hk)).1
      have hsub : insert a t ⊆ (M.take t.card).toFinset := by
        intro x hx
        have hxa : x ≤ a := by
          rcases Finset.mem_insert.1 hx with rfl | hx
          · exact le_rfl
          · exact (hlt x hx).le
        have hxB : x < B := by omega
        have hxM : x ∈ M := (hmemM x).2 ⟨hxB, hU x hx hxB⟩
        exact List.mem_toFinset.2 (mem_take_of_lt_getElem hMs hk hxM (by omega))
      have := (Finset.card_le_card hsub).trans (List.toFinset_card_le _)
      rw [Finset.card_insert_of_notMem hat, List.length_take] at this
      omega
    have hMpos : 0 < M[t.card] := hpos _ ((hmemM _).1 (List.getElem_mem hk)).2
    have : (a : ℚ)⁻¹ ≤ (M[t.card] : ℚ)⁻¹ := by
      apply inv_anti₀ (by exact_mod_cast hMpos)
      exact_mod_cast hMk
    linarith

end Erdos307.MinSize
