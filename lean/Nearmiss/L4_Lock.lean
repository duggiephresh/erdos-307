import Nearmiss.StepModel
import Nearmiss.L3_Cycle

/-!
# L4. Theorem 7 of NOTE-3 (the lock): the pairing inequality and (0.1)

NOTE-3 §0, Theorem 7: let (h_j, r_j), 0 ≤ j < n, with 0 < h_j < 1, r_0 = 0, and
  (L1) if h_j ≤ 1/2 then r_j ≥ 1 − 2h_j;
  (L2) if j + 1 < n then r_{j+1} ≤ c(h_j)/(2 − h_j).
With W_0 = 1, W_{j+1} = (2 − h_j)W_j:  Σ_{j<n} W_j(h_j − 5/16) ≥ 0.        (0.1)

Two caps are covered:
* ORIGINAL (NOTE-3 as drafted): c(h) = max(h, min(2h, 1 − h))            — `capL`, theorems `*_original`;
* CORRECTED (the whole-note referee report (`reviews/gap-ladder-0312/whole-note/`) Issue 1, required fix): c̃(h) = max(h, min(2h, (1 + h)/2))
                                                                           — `capT`, theorems `*_corrected`.
The referee showed the original (L2) is not satisfied by every NOTE-2 tree for 1/3 < h < 1/2; the corrected cap
is the one that matches the class. Both satisfy c(x) ≤ (13x + 1)/8 with equality only at x = 1/3, which is all
the pairing uses, so the proof is done once for any such cap (`AdmissibleCap`).

The proof is that of NOTE-3 §7.2: pair the steps from the end; each pair (x, y) = (h_j, h_{j+1}) has
x + (2 − x)y ≥ (5/16)(3 − x), with equality only at (1/3, 3/10); a left-over step 0 has h_0 ≥ 1/2.
-/

namespace Nearmiss

/-- The corrected cap of the whole-note referee report (`reviews/gap-ladder-0312/whole-note/`) Issue 1: c̃(h) = max(h, min(2h, (1 + h)/2)). -/
noncomputable def capT (h : ℝ) : ℝ := max h (min (2 * h) ((1 + h) / 2))

/-- A cap for which the pairing of NOTE-3 §7.2 works: c(x) ≤ (13x + 1)/8 for x > 0, with equality only at
x = 1/3. (13x + 1)/8 is the value of c at which the bracket lower bound x + ((2 − x) − c)/2 − (5/16)(3 − x)
vanishes. -/
def AdmissibleCap (c : ℝ → ℝ) : Prop :=
  (∀ x : ℝ, 0 < x → c x ≤ (13 * x + 1) / 8) ∧
  (∀ x : ℝ, 0 < x → c x = (13 * x + 1) / 8 → x = 1 / 3)

/-- The original cap c(h) = max(h, min(2h, 1 − h)) is admissible. -/
theorem capL_admissible : AdmissibleCap capL := by
  refine ⟨fun x hx => ?_, fun x hx h => ?_⟩
  · unfold capL
    apply max_le
    · linarith
    · rcases le_total x (1 / 3) with h | h
      · exact le_trans (min_le_left _ _) (by linarith)
      · exact le_trans (min_le_right _ _) (by linarith)
  · unfold capL at h
    rcases max_choice x (min (2 * x) (1 - x)) with hm | hm <;> rw [hm] at h
    · linarith
    · rcases min_choice (2 * x) (1 - x) with hn | hn <;> rw [hn] at h <;> linarith

/-- The corrected cap c̃(h) = max(h, min(2h, (1 + h)/2)) is admissible. -/
theorem capT_admissible : AdmissibleCap capT := by
  refine ⟨fun x hx => ?_, fun x hx h => ?_⟩
  · unfold capT
    apply max_le
    · linarith
    · rcases le_total x (1 / 3) with h | h
      · exact le_trans (min_le_left _ _) (by linarith)
      · exact le_trans (min_le_right _ _) (by linarith)
  · unfold capT at h
    rcases max_choice x (min (2 * x) ((1 + x) / 2)) with hm | hm <;> rw [hm] at h
    · linarith
    · rcases min_choice (2 * x) ((1 + x) / 2) with hn | hn <;> rw [hn] at h <;> linarith

/-- The linear pieces of the bracket lower bound x + ((2 − x) − c(x))/2 − (5/16)(3 − x) (NOTE-3 §7.2):
(1 − 3x)/16 where c = 2x; (21x − 7)/16 where c = 1 − x (original); (9x − 3)/16 where c = (1 + x)/2
(corrected, the whole-note referee report (`reviews/gap-ladder-0312/whole-note/`) §4); (1 + 5x)/16 where c = x. -/
theorem bracket_pieces (x : ℝ) :
    x + ((2 - x) - 2 * x) / 2 - 5 / 16 * (3 - x) = (1 - 3 * x) / 16 ∧
    x + ((2 - x) - (1 - x)) / 2 - 5 / 16 * (3 - x) = (21 * x - 7) / 16 ∧
    x + ((2 - x) - (1 + x) / 2) / 2 - 5 / 16 * (3 - x) = (9 * x - 3) / 16 ∧
    x + ((2 - x) - x) / 2 - 5 / 16 * (3 - x) = (1 + 5 * x) / 16 := by
  refine ⟨by ring, by ring, by ring, by ring⟩

/-- The corrected cap, as literally written, in its ranges on (0, 1): c̃(x) = 2x for x ≤ 1/3 and
c̃(x) = (1 + x)/2 for 1/3 ≤ x < 1. NB: since (1 + x)/2 > x for x < 1, the literal formula does NOT reduce to
c̃(x) = x for x ≥ 1/2 (as the whole-note referee report (`reviews/gap-ladder-0312/whole-note/`) §4 states); it is the weaker (1 + x)/2 there. The pairing still
holds with it (`capT_admissible`); for x ≥ 1/2 the bracket piece is then (9x − 3)/16 ≥ 3/32 > 0. -/
theorem capT_pieces (x : ℝ) (hx : 0 < x) (hx1 : x < 1) :
    (x ≤ 1 / 3 → capT x = 2 * x) ∧ (1 / 3 ≤ x → capT x = (1 + x) / 2) := by
  unfold capT
  refine ⟨fun h => ?_, fun h1 => ?_⟩
  · rw [min_eq_left (by linarith), max_eq_right (by linarith)]
  · rw [min_eq_right (by linarith), max_eq_right (by linarith)]

/-- The max(h, ·) clause with c(h) = h for h ≥ 1/2 (the referee's intended third range):
c♯(h) = h for h ≥ 1/2, min(2h, (1 + h)/2) for h < 1/2. Also admissible. -/
noncomputable def capT' (h : ℝ) : ℝ := if 1 / 2 ≤ h then h else min (2 * h) ((1 + h) / 2)

theorem capT'_admissible : AdmissibleCap capT' := by
  refine ⟨fun x hx => ?_, fun x hx h => ?_⟩
  · unfold capT'
    split_ifs with h0
    · linarith
    · rcases le_total x (1 / 3) with h | h
      · exact le_trans (min_le_left _ _) (by linarith)
      · exact le_trans (min_le_right _ _) (by linarith)
  · unfold capT' at h
    split_ifs at h with h0
    · linarith
    · rcases min_choice (2 * x) ((1 + x) / 2) with hn | hn <;> rw [hn] at h <;> linarith

/-- c♯ ≤ c̃ on (0, 1): the intended corrected cap is a stronger hypothesis than the literal one. -/
theorem capT'_le_capT (x : ℝ) (_hx : 0 < x) (_hx1 : x < 1) : capT' x ≤ capT x := by
  unfold capT' capT
  split_ifs with h0
  · exact le_max_left _ _
  · exact le_max_right _ _

/-- NOTE-3 §7.2, the pair bracket, direct form. If 0 < x < 1 and h′ ≥ (1 − c(x)/(2 − x))/2
(the y ≤ 1/2 case, from (L1) at j + 1 and (L2) at j), then x + (2 − x)h′ ≥ (5/16)(3 − x). -/
theorem lock_pair_direct (c : ℝ → ℝ) (hcap : AdmissibleCap c) (x h' : ℝ) (hx0 : 0 < x) (hx1 : x < 1)
    (hh : (1 - c x / (2 - x)) / 2 ≤ h') :
    (5 / 16) * (3 - x) ≤ x + (2 - x) * h' := by
  have h2 : 0 < 2 - x := by linarith
  have hc := hcap.1 x hx0
  have key : (2 - x) * ((1 - c x / (2 - x)) / 2) = ((2 - x) - c x) / 2 := by
    field_simp
  have := mul_le_mul_of_nonneg_left hh h2.le
  rw [key] at this
  linarith

/-- NOTE-3 §7.2, the pair bracket from (L1) at j + 1 and (L2) at j: for 0 < x < 1, 0 < y,
if (y ≤ 1/2 → r ≥ 1 − 2y) and r ≤ c(x)/(2 − x), then x + (2 − x)y ≥ (5/16)(3 − x). -/
theorem lock_pair (c : ℝ → ℝ) (hcap : AdmissibleCap c) (x y r : ℝ) (hx0 : 0 < x) (hx1 : x < 1)
    (hL1 : y ≤ 1 / 2 → 1 - 2 * y ≤ r) (hL2 : r ≤ c x / (2 - x)) :
    (5 / 16) * (3 - x) ≤ x + (2 - x) * y := by
  by_cases hy : y ≤ 1 / 2
  · exact lock_pair_direct c hcap x y hx0 hx1 (by have := hL1 hy; linarith)
  · push Not at hy
    have h2 : 0 < 2 - x := by linarith
    nlinarith

/-- Equality case of the pair bracket (NOTE-3 §7.2): equality forces (x, y) = (1/3, 3/10). -/
theorem lock_pair_eq (c : ℝ → ℝ) (hcap : AdmissibleCap c) (x y r : ℝ) (hx0 : 0 < x) (hx1 : x < 1)
    (hL1 : y ≤ 1 / 2 → 1 - 2 * y ≤ r) (hL2 : r ≤ c x / (2 - x))
    (heq : x + (2 - x) * y = (5 / 16) * (3 - x)) :
    x = 1 / 3 ∧ y = 3 / 10 := by
  have h2 : 0 < 2 - x := by linarith
  by_cases hy : y ≤ 1 / 2
  · have hr := hL1 hy
    have hh : (1 - c x / (2 - x)) / 2 ≤ y := by linarith
    have hc := hcap.1 x hx0
    have key : (2 - x) * ((1 - c x / (2 - x)) / 2) = ((2 - x) - c x) / 2 := by
      field_simp
    have hm := mul_le_mul_of_nonneg_left hh h2.le
    rw [key] at hm
    have hceq : c x = (13 * x + 1) / 8 := by linarith
    have hx := hcap.2 x hx0 hceq
    refine ⟨hx, ?_⟩
    subst hx
    linarith
  · push Not at hy
    nlinarith

/-- The weights of Theorem 7: W_0 = 1, W_{j+1} = (2 − h_j)W_j. -/
noncomputable def W (h : ℕ → ℝ) : ℕ → ℝ
  | 0 => 1
  | j + 1 => (2 - h j) * W h j

lemma W_pos (h : ℕ → ℝ) (n : ℕ) (hr : ∀ j < n, h j < 1) : ∀ j ≤ n, 0 < W h j := by
  intro j hj
  induction j with
  | zero => simp [W]
  | succ k ih =>
    simp only [W]
    have := hr k (by omega)
    exact mul_pos (by linarith) (ih (by omega))

/-- NOTE-3 Theorem 7, (0.1): Σ_{j<n} W_j (h_j − 5/16) ≥ 0, under (L1), (L2), 0 < h_j < 1, r_0 = 0. -/
theorem lock_sum (c : ℝ → ℝ) (hcap : AdmissibleCap c) (n : ℕ) (h r : ℕ → ℝ)
    (hrange : ∀ j < n, 0 < h j ∧ h j < 1) (hr0 : r 0 = 0)
    (L1 : ∀ j < n, h j ≤ 1 / 2 → 1 - 2 * h j ≤ r j)
    (L2 : ∀ j, j + 1 < n → r (j + 1) ≤ c (h j) / (2 - h j)) :
    0 ≤ ∑ j ∈ Finset.range n, W h j * (h j - 5 / 16) := by
  have Wp := W_pos h n (fun j hj => (hrange j hj).2)
  -- one pair (j, j + 1)
  have pair : ∀ j, j + 1 < n →
      0 ≤ W h j * (h j - 5 / 16) + W h (j + 1) * (h (j + 1) - 5 / 16) := by
    intro j hj
    have hb := lock_pair c hcap (h j) (h (j + 1)) (r (j + 1)) (hrange j (by omega)).1
      (hrange j (by omega)).2 (L1 (j + 1) hj) (L2 j hj)
    have hw := Wp j (by omega)
    have : W h j * (h j - 5 / 16) + W h (j + 1) * (h (j + 1) - 5 / 16)
        = W h j * (h j + (2 - h j) * h (j + 1) - 5 / 16 * (3 - h j)) := by
      simp only [W]; ring
    rw [this]
    exact mul_nonneg hw.le (by linarith)
  -- 2m consecutive steps starting at k
  have block : ∀ k m, k + 2 * m ≤ n →
      0 ≤ ∑ i ∈ Finset.range (2 * m), W h (k + i) * (h (k + i) - 5 / 16) := by
    intro k m
    induction m with
    | zero => intro _; simp
    | succ m ih =>
      intro hkm
      rw [show 2 * (m + 1) = 2 * m + 1 + 1 by ring, Finset.sum_range_succ, Finset.sum_range_succ]
      have h1 := ih (by omega)
      have h2 := pair (k + 2 * m) (by omega)
      rw [show k + (2 * m + 1) = k + 2 * m + 1 by ring]
      linarith
  rcases Nat.even_or_odd' n with ⟨m, hm | hm⟩
  · subst hm
    have := block 0 m (by omega)
    simpa using this
  · subst hm
    rw [Finset.sum_range_succ']
    have hb := block 1 m (by omega)
    have h0 : 1 / 2 ≤ h 0 := by
      by_cases hh : h 0 ≤ 1 / 2
      · have := L1 0 (by omega) hh; rw [hr0] at this; linarith
      · push Not at hh; linarith
    have hstep0 : 0 ≤ W h 0 * (h 0 - 5 / 16) := by simp only [W]; linarith
    have : ∑ i ∈ Finset.range (2 * m), W h (i + 1) * (h (i + 1) - 5 / 16)
        = ∑ i ∈ Finset.range (2 * m), W h (1 + i) * (h (1 + i) - 5 / 16) := by
      apply Finset.sum_congr rfl; intro i _; rw [Nat.add_comm]
    linarith

/-- The bound is sharp (NOTE-3 §7.2): the pair (1/3, 3/10) gives equality, τ(1/3, 3/10) = 5/16. -/
theorem lock_sharp : (1 / 3 : ℝ) + (2 - 1 / 3) * (3 / 10) = (5 / 16) * (3 - 1 / 3) ∧
    tau (1 / 3) (3 / 10) = 5 / 16 := by
  constructor <;> norm_num [tau]

/-- **Theorem 7, (0.1), CORRECTED cap** (the whole-note referee report (`reviews/gap-ladder-0312/whole-note/`) Issue 1): with
(L2~) r_{j+1} ≤ c̃(h_j)/(2 − h_j), c̃(h) = max(h, min(2h, (1 + h)/2)), Σ_{j<n} W_j(h_j − 5/16) ≥ 0. -/
theorem lock_sum_corrected (n : ℕ) (h r : ℕ → ℝ)
    (hrange : ∀ j < n, 0 < h j ∧ h j < 1) (hr0 : r 0 = 0)
    (L1 : ∀ j < n, h j ≤ 1 / 2 → 1 - 2 * h j ≤ r j)
    (L2 : ∀ j, j + 1 < n → r (j + 1) ≤ capT (h j) / (2 - h j)) :
    0 ≤ ∑ j ∈ Finset.range n, W h j * (h j - 5 / 16) :=
  lock_sum capT capT_admissible n h r hrange hr0 L1 L2

/-- Theorem 7, (0.1), ORIGINAL cap c(h) = max(h, min(2h, 1 − h)) as in NOTE-3 as drafted. -/
theorem lock_sum_original (n : ℕ) (h r : ℕ → ℝ)
    (hrange : ∀ j < n, 0 < h j ∧ h j < 1) (hr0 : r 0 = 0)
    (L1 : ∀ j < n, h j ≤ 1 / 2 → 1 - 2 * h j ≤ r j)
    (L2 : ∀ j, j + 1 < n → r (j + 1) ≤ capL (h j) / (2 - h j)) :
    0 ≤ ∑ j ∈ Finset.range n, W h j * (h j - 5 / 16) :=
  lock_sum capL capL_admissible n h r hrange hr0 L1 L2

/-- Pairing inequality with the CORRECTED cap: if 0 < x < 1 and h′ ≥ (1 − c̃(x)/(2 − x))/2, then
x + (2 − x)h′ ≥ (5/16)(3 − x). -/
theorem lock_pair_corrected (x h' : ℝ) (hx0 : 0 < x) (hx1 : x < 1)
    (hh : (1 - capT x / (2 - x)) / 2 ≤ h') : (5 / 16) * (3 - x) ≤ x + (2 - x) * h' :=
  lock_pair_direct capT capT_admissible x h' hx0 hx1 hh

/-- Equality case with the CORRECTED cap: only (x, y) = (1/3, 3/10). -/
theorem lock_pair_eq_corrected (x y r : ℝ) (hx0 : 0 < x) (hx1 : x < 1)
    (hL1 : y ≤ 1 / 2 → 1 - 2 * y ≤ r) (hL2 : r ≤ capT x / (2 - x))
    (heq : x + (2 - x) * y = (5 / 16) * (3 - x)) : x = 1 / 3 ∧ y = 3 / 10 :=
  lock_pair_eq capT capT_admissible x y r hx0 hx1 hL1 hL2 heq

/-- Pairing inequality with the ORIGINAL cap. -/
theorem lock_pair_original (x h' : ℝ) (hx0 : 0 < x) (hx1 : x < 1)
    (hh : (1 - capL x / (2 - x)) / 2 ≤ h') : (5 / 16) * (3 - x) ≤ x + (2 - x) * h' :=
  lock_pair_direct capL capL_admissible x h' hx0 hx1 hh

/-- The referee's counterexample to the ORIGINAL (L2) at h = 0.4 (the whole-note referee report (`reviews/gap-ladder-0312/whole-note/`)): r′ = 0.4375 exceeds
c(0.4)/(2 − 0.4) = 0.375 but not the corrected c̃(0.4)/(2 − 0.4) = 0.4375. -/
theorem cap_counterexample :
    capL (2 / 5) / (2 - 2 / 5) = 3 / 8 ∧ capT (2 / 5) / (2 - 2 / 5) = 7 / 16 ∧ (3 / 8 : ℝ) < 7 / 16 := by
  refine ⟨?_, ?_, by norm_num⟩ <;> norm_num [capL, capT, max_def, min_def]

/-- NOTE-3 §6.4 with the CORRECTED cap (the whole-note referee report (`reviews/gap-ladder-0312/whole-note/`): "the cap becomes 0.402093 and the excess
3.48·10⁻³"): at the rational instance c̃(x)/(2 − x) = 3343/8314 and step A exceeds it by 1445449/415700000;
step B respects it (r_A below c̃(y)/(2 − y) by 9352461/851387000000). So the cycle stays outside the class. -/
theorem ri_vs_lock_corrected :
    capT RI.x / (2 - RI.x) = 3343 / 8314 ∧
    RI.rB - capT RI.x / (2 - RI.x) = 1445449 / 415700000 ∧
    capT RI.y / (2 - RI.y) - RI.rA = 9352461 / 851387000000 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num [capT, RI.x, RI.rB, RI.y, RI.rA, max_def, min_def]

end Nearmiss
