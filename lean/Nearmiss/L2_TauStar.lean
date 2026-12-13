import Mathlib

/-!
# L2. The exponent τ* = (87 − √801)/188 of NOTE-3 Theorem 6

NOTE-3 §0: τ* = (87 − √801)/188 = 0.3122237053…, the smaller root of 94τ² − 87τ + 18 = 0, and
τ* lies below 5/16 by 2.763·10⁻⁴. NOTE-3 §6.1: x* = (31 − √801)/8 is the smaller root of
4x² − 31x + 10 = 0, and τ(x*, y*) = (2 − x*)/(2(3 − x*)) = τ*.
-/

namespace Nearmiss

/-- τ* = (87 − √801)/188 (NOTE-3 Theorem 6). -/
noncomputable def tauStar : ℝ := (87 - Real.sqrt 801) / 188

/-- x* = (31 − √801)/8 (NOTE-3 §6.1). -/
noncomputable def xStar : ℝ := (31 - Real.sqrt 801) / 8

lemma sqrt801_sq : Real.sqrt 801 ^ 2 = 801 := Real.sq_sqrt (by norm_num)
lemma sqrt801_nonneg : 0 ≤ Real.sqrt 801 := Real.sqrt_nonneg _

/-- 28.3 < √801 < 28.31 -/
lemma sqrt801_bounds : (28.3 : ℝ) < Real.sqrt 801 ∧ Real.sqrt 801 < 28.31 := by
  have h := sqrt801_sq; have h0 := sqrt801_nonneg
  constructor <;> nlinarith

/-- Tight bounds: 28.301943 < √801 < 28.301944 (√801 = 28.301943…). -/
lemma sqrt801_tight : (28.301943 : ℝ) < Real.sqrt 801 ∧ Real.sqrt 801 < 28.301944 := by
  have h := sqrt801_sq; have h0 := sqrt801_nonneg
  constructor <;> nlinarith

/-- 94τ*² − 87τ* + 18 = 0. -/
theorem tauStar_quadratic : 94 * tauStar ^ 2 - 87 * tauStar + 18 = 0 := by
  have h := sqrt801_sq
  unfold tauStar
  ring_nf
  rw [show Real.sqrt 801 ^ 2 = 801 from h]
  norm_num

/-- τ* is the smaller root: the other root is (87 + √801)/188. -/
theorem tauStar_smaller_root (t : ℝ) (ht : 94 * t ^ 2 - 87 * t + 18 = 0) :
    t = tauStar ∨ t = (87 + Real.sqrt 801) / 188 := by
  have h := sqrt801_sq
  have hfac : 94 * t ^ 2 - 87 * t + 18 = 94 * (t - tauStar) * (t - (87 + Real.sqrt 801) / 188) := by
    unfold tauStar; ring_nf; rw [h]; ring
  rw [hfac] at ht
  rcases mul_eq_zero.mp ht with h1 | h1
  · left; rcases mul_eq_zero.mp h1 with h2 | h2
    · norm_num at h2
    · linarith
  · right; linarith

/-- 0.3122 < τ*. -/
theorem tauStar_gt : (0.3122 : ℝ) < tauStar := by
  have := sqrt801_tight; unfold tauStar; rw [lt_div_iff₀ (by norm_num)]; linarith [this.2]

/-- τ* < 5/16. -/
theorem tauStar_lt_five_sixteenths : tauStar < 5 / 16 := by
  have := sqrt801_tight; unfold tauStar; rw [div_lt_iff₀ (by norm_num)]; linarith [this.1]

/-- 2.7629·10⁻⁴ < 5/16 − τ* < 2.7630·10⁻⁴ (the note rounds this to 2.763·10⁻⁴). -/
theorem five_sixteenths_sub_tauStar :
    (2.7629e-4 : ℝ) < 5 / 16 - tauStar ∧ 5 / 16 - tauStar < 2.7630e-4 := by
  have := sqrt801_tight; unfold tauStar
  constructor <;> linarith [this.1, this.2]

/-- 0.3122237 < τ* < 0.3122238 (τ* = 0.3122237053…). -/
theorem tauStar_tight : (0.3122237 : ℝ) < tauStar ∧ tauStar < 0.3122238 := by
  have := sqrt801_tight; unfold tauStar
  constructor <;> linarith [this.1, this.2]

/-- τ* < 0.3139. -/
theorem tauStar_lt_03139 : tauStar < 0.3139 := by
  have := tauStar_tight; linarith [this.2]

/-- τ* < (7 − √33)/4 (= 0.313859…; the note rounds it to 0.3139). -/
theorem tauStar_lt_sqrt33 : tauStar < (7 - Real.sqrt 33) / 4 := by
  have h33 : Real.sqrt 33 ^ 2 = 33 := Real.sq_sqrt (by norm_num)
  have h0 : 0 ≤ Real.sqrt 33 := Real.sqrt_nonneg _
  have hs : Real.sqrt 33 < 5.745 := by nlinarith
  have := tauStar_tight
  linarith [this.2]

/-- (7 − √33)/4 < 0.3139 (so the rounded value 0.3139 is an upper bound for it). -/
theorem sqrt33_val_lt : (7 - Real.sqrt 33) / 4 < 0.3139 := by
  have h33 : Real.sqrt 33 ^ 2 = 33 := Real.sq_sqrt (by norm_num)
  have h0 : 0 ≤ Real.sqrt 33 := Real.sqrt_nonneg _
  have hs : (5.7444 : ℝ) < Real.sqrt 33 := by nlinarith
  linarith

/-- 4x*² − 31x* + 10 = 0 (NOTE-3 §6.1). -/
theorem xStar_quadratic : 4 * xStar ^ 2 - 31 * xStar + 10 = 0 := by
  have h := sqrt801_sq
  unfold xStar; ring_nf; rw [h]; norm_num

/-- 0.33725 < x* < 0.33726 (x* = 0.3372570755…). -/
theorem xStar_bounds : (0.33725 : ℝ) < xStar ∧ xStar < 0.33726 := by
  have := sqrt801_tight; unfold xStar
  constructor <;> linarith [this.1, this.2]

/-- τ(x*, y*) = (2 − x*)/(2(3 − x*)) = τ* (NOTE-3 §6.1). -/
theorem tauStar_eq_xStar : (2 - xStar) / (2 * (3 - xStar)) = tauStar := by
  have h := sqrt801_sq
  have hb := sqrt801_tight
  have hne : (3 - xStar) ≠ 0 := by unfold xStar; intro h'; linarith [hb.1, hb.2]
  unfold tauStar
  rw [div_eq_div_iff (mul_ne_zero two_ne_zero hne) (by norm_num)]
  unfold xStar
  nlinarith [h]

/-- With y* = (2 − 3x*)/(2(2 − x*)) (NOTE-3 §6.1), τ(x*, y*) = (x* + (2 − x*)y*)/(3 − x*) = τ*. -/
theorem tau_limit_point :
    (xStar + (2 - xStar) * ((2 - 3 * xStar) / (2 * (2 - xStar)))) / (3 - xStar) = tauStar := by
  have hb := xStar_bounds
  have h2 : (2 - xStar) ≠ 0 := by intro h'; linarith [hb.2]
  rw [← tauStar_eq_xStar]
  have h3 : (3 - xStar) ≠ 0 := by intro h'; linarith [hb.2]
  field_simp
  ring

end Nearmiss
