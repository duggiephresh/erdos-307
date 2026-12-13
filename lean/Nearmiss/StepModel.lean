import Mathlib

/-!
# The exponent model of NOTE-3 §5 (shared by L3 and L5)

All quantities are exponents (logarithms to base V of the parent scale), as in NOTE-3 §5 and `rungs3.py`.
-/

namespace Nearmiss

/-- NOTE-3 (6.1): τ(x, y) = (x + (2 − x)y)/(3 − x), the limit of log D/log S along the period-2 cycle. -/
noncomputable def tau (x y : ℝ) : ℝ := (x + (2 - x) * y) / (3 - x)

/-- NOTE-3 (5.1): the collision exponent C_cl of a clustered step (h, β, e) at state (r, s),
with r_c = r − e and l = 1 − e (L_max = V^{1−e}). The five terms are: diagonal r_c + h; K² term 2r_c;
Lemma C term 2r_c + h − (1 + e)/3; T3 r_c + (1 − s) + β + 3h − 2; T4 r_c + (1 − s) + 3h + β/2 + l/2 − 2. -/
noncomputable def Ccl (r s h β e : ℝ) : ℝ :=
  max (max (max (max ((r - e) + h) (2 * (r - e))) (2 * (r - e) + h - (1 + e) / 3))
    ((r - e) + (1 - s) + β + 3 * h - 2))
    ((r - e) + (1 - s) + 3 * h + β / 2 + (1 - e) / 2 - 2)

/-- NOTE-3 §5, last paragraph / NOTE-2 (6.1): the collision exponent of an ordinary step (h, β), β ≥ 1:
C = max(r + h, 2r, r + (1 − s) + β + 3h − 2). -/
noncomputable def Cord (r s h β : ℝ) : ℝ :=
  max (max (r + h) (2 * r)) (r + (1 - s) + β + 3 * h - 2)

/-- The conditions (5.2) of NOTE-3 for a clustered step with parameters (h, β, e) = (x, β_A, e)
taking state (r, s) to (r′, s′), together with the side conditions that `rungs3.py` Part 2 checks
(Lemma A range h < 1/2, Lemma 4.1 range β < 2 − 2h, Δ_par ≤ V, and the cluster holding K_c points). -/
structure ClusteredOK (x βA e r s r' s' : ℝ) : Prop where
  /-- 0 < h -/
  h_pos : 0 < x
  /-- h < 1/2 (Lemma A's range) -/
  h_lt_half : x < 1 / 2
  /-- (5.2)(a): Lemma A (Lemma 3.1), r > 1 − 2h -/
  lemmaA : 1 - 2 * x < r
  /-- (5.2)(b): separation, s > h -/
  sep : x < s
  /-- (5.2)(c): Lemma C / Proposition C2, β + 3h < 2 -/
  beta3h : βA + 3 * x < 2
  /-- (5.2)(c): 0 < e -/
  e_pos : 0 < e
  /-- (5.2)(c): e < 1 − β (L_max = V^{1−e} ≥ Δ) -/
  e_lt : e < 1 - βA
  /-- Lemma 4.1 range: β < 2 − 2h -/
  lemma41 : βA < 2 - 2 * x
  /-- Δ_par ≤ V: s ≤ 1 -/
  s_le_one : s ≤ 1
  /-- §5 step 2: the cluster holds K_c points, r_c + s ≤ l, i.e. (r − e) + s ≤ 1 − e -/
  cluster : (r - e) + s ≤ 1 - e
  /-- (5.2)(d): r′ < (2r_c + 2h − C_cl)/(2 − h) -/
  out_r : r' < (2 * (r - e) + 2 * x - Ccl r s x βA e) / (2 - x)
  /-- (5.2)(d): s′ < β/(2 − h) (the next generation is trimmed to spacing exponent s′) -/
  out_s : s' < βA / (2 - x)

/-- The conditions (1.2) of NOTE-2 for an ordinary step (h, β), β ≥ 1, taking (r, s) to (r′, s′), as
checked in `rungs3.py` Part 2, step B. -/
structure OrdinaryOK (y β r s r' s' : ℝ) : Prop where
  h_pos : 0 < y
  /-- Lemma A range -/
  h_lt_half : y < 1 / 2
  /-- Lemma A: r > 1 − 2h -/
  lemmaA : 1 - 2 * y < r
  /-- separation: s > h -/
  sep : y < s
  /-- Lemma 4.1 without the G/U term: β ≥ 1 -/
  beta_ge_one : 1 ≤ β
  /-- Lemma 4.1 range: β < 2 − 2h -/
  lemma41 : β < 2 - 2 * y
  /-- Δ_par ≤ V -/
  s_le_one : s ≤ 1
  /-- output: r′ < (2r + 2h − C)/(2 − h) -/
  out_r : r' < (2 * r + 2 * y - Cord r s y β) / (2 - y)
  /-- output: s′ < β/(2 − h) -/
  out_s : s' < β / (2 - y)

/-- The cap of (L2) in NOTE-3 Theorem 7: c(h) = max(h, min(2h, 1 − h)). -/
noncomputable def capL (h : ℝ) : ℝ := max h (min (2 * h) (1 - h))

end Nearmiss
