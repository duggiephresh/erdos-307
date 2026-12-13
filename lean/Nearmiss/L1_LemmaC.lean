import Mathlib

/-!
# L1. Lemma C of NOTE-3 §3: the determinant identity (3.2) and the dichotomy

NOTE-3 §3, proof of Lemma C, "The determinant identity":

    d₁a₂ − d₂a₁ = d₁d₂(d₁ + d₂)Φ[m₁, m₂, m₃] + E,   E := d₁ϵ₃ − (d₁ + d₂)ϵ₂ + d₂ϵ₁        (3.2)

where m′ᵢ = Φ(mᵢ) + ϵᵢ, dᵢ = mᵢ₊₁ − mᵢ, aᵢ = m′ᵢ₊₁ − m′ᵢ, and Φ[·,·], Φ[·,·,·] are divided differences.

This file proves (3.2) for an arbitrary function Φ (a rational-function identity, `field_simp; ring`),
the closed form of the second divided difference of the partner map Φ(m) = u′²m/(u² − δm) of the note
(so Φ[m₁,m₂,m₃] = δu²u′²/∏(u² − δmᵢ) exactly; the note writes it as Φ″(ξ)/2), the bound
|E| ≤ 2η₀(d₁ + d₂), and the two branches (i) collinear / (ii) curved in their algebraic form.
The analytic inputs (the size of Φ″ on [G/2, G], the partner bound |ϵᵢ| ≤ η₀) are hypotheses here.
-/

namespace Nearmiss

/-- First divided difference Φ[a, b]. -/
noncomputable def dd1 (Φ : ℝ → ℝ) (a b : ℝ) : ℝ := (Φ b - Φ a) / (b - a)

/-- Second divided difference Φ[a, b, c]. -/
noncomputable def dd2 (Φ : ℝ → ℝ) (a b c : ℝ) : ℝ := (dd1 Φ b c - dd1 Φ a b) / (c - a)

/-- NOTE-3 (3.2), the determinant identity of Lemma C, for any Φ and distinct m₁ < m₂ < m₃
(only pairwise distinctness is used). -/
theorem lemmaC_det_identity (Φ : ℝ → ℝ) (m₁ m₂ m₃ ϵ₁ ϵ₂ ϵ₃ : ℝ)
    (h12 : m₁ ≠ m₂) (h23 : m₂ ≠ m₃) (h13 : m₁ ≠ m₃) :
    let d₁ := m₂ - m₁
    let d₂ := m₃ - m₂
    let a₁ := (Φ m₂ + ϵ₂) - (Φ m₁ + ϵ₁)
    let a₂ := (Φ m₃ + ϵ₃) - (Φ m₂ + ϵ₂)
    d₁ * a₂ - d₂ * a₁
      = d₁ * d₂ * (d₁ + d₂) * dd2 Φ m₁ m₂ m₃ + (d₁ * ϵ₃ - (d₁ + d₂) * ϵ₂ + d₂ * ϵ₁) := by
  intro d₁ d₂ a₁ a₂
  have h1 : m₂ - m₁ ≠ 0 := sub_ne_zero.mpr (Ne.symm h12)
  have h2 : m₃ - m₂ ≠ 0 := sub_ne_zero.mpr (Ne.symm h23)
  have h3 : m₃ - m₁ ≠ 0 := sub_ne_zero.mpr (Ne.symm h13)
  simp only [d₁, d₂, a₁, a₂, dd2, dd1]
  field_simp
  ring

/-- The step of (3.2) used in the note: Φ[m₂, m₃] − Φ[m₁, m₂] = (d₁ + d₂)Φ[m₁, m₂, m₃]. -/
theorem dd_step (Φ : ℝ → ℝ) (m₁ m₂ m₃ : ℝ) (h13 : m₁ ≠ m₃) :
    dd1 Φ m₂ m₃ - dd1 Φ m₁ m₂ = ((m₂ - m₁) + (m₃ - m₂)) * dd2 Φ m₁ m₂ m₃ := by
  have h3 : m₃ - m₁ ≠ 0 := sub_ne_zero.mpr (Ne.symm h13)
  simp only [dd2]
  field_simp
  ring

/-- The partner map of NOTE-3 §3, Φ(m) = u′²m/(u² − δm), written with v = u², w = u′². -/
noncomputable def partnerMap (v w δ : ℝ) (m : ℝ) : ℝ := w * m / (v - δ * m)

/-- Exact second divided difference of the partner map:
Φ[m₁, m₂, m₃] = δ·u²·u′² / ((u² − δm₁)(u² − δm₂)(u² − δm₃)).
(The note bounds it through Φ″(ξ)/2 = δu²u′²/(u² − δξ)³; this closed form avoids the mean value step.) -/
theorem partnerMap_dd2 (v w δ m₁ m₂ m₃ : ℝ)
    (h12 : m₁ ≠ m₂) (h23 : m₂ ≠ m₃) (h13 : m₁ ≠ m₃)
    (p1 : v - δ * m₁ ≠ 0) (p2 : v - δ * m₂ ≠ 0) (p3 : v - δ * m₃ ≠ 0) :
    dd2 (partnerMap v w δ) m₁ m₂ m₃
      = δ * v * w / ((v - δ * m₁) * (v - δ * m₂) * (v - δ * m₃)) := by
  have h1 : m₂ - m₁ ≠ 0 := sub_ne_zero.mpr (Ne.symm h12)
  have h2 : m₃ - m₂ ≠ 0 := sub_ne_zero.mpr (Ne.symm h23)
  have h3 : m₃ - m₁ ≠ 0 := sub_ne_zero.mpr (Ne.symm h13)
  have e12 : dd1 (partnerMap v w δ) m₁ m₂ = v * w / ((v - δ * m₁) * (v - δ * m₂)) := by
    simp only [dd1, partnerMap]
    rw [div_sub_div _ _ p2 p1, div_div, div_eq_div_iff (mul_ne_zero (mul_ne_zero p2 p1) h1)
      (mul_ne_zero p1 p2)]
    ring
  have e23 : dd1 (partnerMap v w δ) m₂ m₃ = v * w / ((v - δ * m₂) * (v - δ * m₃)) := by
    simp only [dd1, partnerMap]
    rw [div_sub_div _ _ p3 p2, div_div, div_eq_div_iff (mul_ne_zero (mul_ne_zero p3 p2) h2)
      (mul_ne_zero p2 p3)]
    ring
  simp only [dd2]
  rw [e12, e23, div_sub_div _ _ (mul_ne_zero p2 p3) (mul_ne_zero p1 p2), div_div,
    div_eq_div_iff (mul_ne_zero (mul_ne_zero (mul_ne_zero p2 p3) (mul_ne_zero p1 p2)) h3)
      (mul_ne_zero (mul_ne_zero p1 p2) p3)]
  ring

/-- |E| ≤ 2η₀(d₁ + d₂) when |ϵᵢ| ≤ η₀ and d₁, d₂ ≥ 0 (NOTE-3 §3, after (3.2)). -/
theorem lemmaC_E_bound (d₁ d₂ ϵ₁ ϵ₂ ϵ₃ η₀ : ℝ) (hd₁ : 0 ≤ d₁) (hd₂ : 0 ≤ d₂)
    (e1 : |ϵ₁| ≤ η₀) (e2 : |ϵ₂| ≤ η₀) (e3 : |ϵ₃| ≤ η₀) :
    |d₁ * ϵ₃ - (d₁ + d₂) * ϵ₂ + d₂ * ϵ₁| ≤ 2 * η₀ * (d₁ + d₂) := by
  have t1 : |d₁ * ϵ₃| ≤ d₁ * η₀ := by
    rw [abs_mul, abs_of_nonneg hd₁]; exact mul_le_mul_of_nonneg_left e3 hd₁
  have t2 : |(d₁ + d₂) * ϵ₂| ≤ (d₁ + d₂) * η₀ := by
    rw [abs_mul, abs_of_nonneg (by linarith)]; exact mul_le_mul_of_nonneg_left e2 (by linarith)
  have t3 : |d₂ * ϵ₁| ≤ d₂ * η₀ := by
    rw [abs_mul, abs_of_nonneg hd₂]; exact mul_le_mul_of_nonneg_left e1 hd₂
  calc |d₁ * ϵ₃ - (d₁ + d₂) * ϵ₂ + d₂ * ϵ₁|
      ≤ |d₁ * ϵ₃| + |(d₁ + d₂) * ϵ₂| + |d₂ * ϵ₁| := by
        have := abs_sub (d₁ * ϵ₃) ((d₁ + d₂) * ϵ₂)
        have := abs_add_le (d₁ * ϵ₃ - (d₁ + d₂) * ϵ₂) (d₂ * ϵ₁)
        linarith
    _ ≤ 2 * η₀ * (d₁ + d₂) := by nlinarith

/-- Lemma C (i), algebraic form. If the integer determinant vanishes (d₁a₂ = d₂a₁), then by (3.2)
d₁d₂(d₁ + d₂)|Φ[m₁,m₂,m₃]| = |E| ≤ 2η₀(d₁ + d₂), hence d₁d₂·|Φ[m₁,m₂,m₃]| ≤ 2η₀.
With |Φ[m₁,m₂,m₃]| = |Φ″(ξ)|/2 ≥ |δ|/(18U²) and η₀ = 5ΔG²/U² this is d₁d₂ ≤ 180ΔG²/|δ|. -/
theorem lemmaC_collinear (d₁ d₂ φ E η₀ : ℝ) (hd₁ : 0 < d₁) (hd₂ : 0 < d₂)
    (hdet : 0 = d₁ * d₂ * (d₁ + d₂) * φ + E) (hE : |E| ≤ 2 * η₀ * (d₁ + d₂)) :
    d₁ * d₂ * |φ| ≤ 2 * η₀ := by
  have hs : 0 < d₁ + d₂ := by linarith
  have h1 : |d₁ * d₂ * (d₁ + d₂) * φ| = |E| := by
    rw [show d₁ * d₂ * (d₁ + d₂) * φ = -E by linarith, abs_neg]
  rw [abs_mul, abs_of_pos (by positivity)] at h1
  have : (d₁ + d₂) * (d₁ * d₂ * |φ|) ≤ (d₁ + d₂) * (2 * η₀) := by nlinarith
  exact le_of_mul_le_mul_left this hs

/-- Lemma C (i) with the note's constants: if |Φ[m₁,m₂,m₃]| ≥ |δ|/(18U²) and η₀ = 5ΔG²/U², then
d₁d₂ ≤ 180ΔG²/|δ|. -/
theorem lemmaC_i (d₁ d₂ φ E Δ G U δabs : ℝ) (hd₁ : 0 < d₁) (hd₂ : 0 < d₂) (hU : 0 < U)
    (hδ : 0 < δabs) (hφ : δabs / (18 * U ^ 2) ≤ |φ|)
    (hdet : 0 = d₁ * d₂ * (d₁ + d₂) * φ + E)
    (hE : |E| ≤ 2 * (5 * Δ * G ^ 2 / U ^ 2) * (d₁ + d₂)) :
    d₁ * d₂ ≤ 180 * Δ * G ^ 2 / δabs := by
  have h := lemmaC_collinear d₁ d₂ φ E _ hd₁ hd₂ hdet hE
  have hU2 : 0 < U ^ 2 := by positivity
  have hp : 0 < d₁ * d₂ := mul_pos hd₁ hd₂
  have h2 : d₁ * d₂ * (δabs / (18 * U ^ 2)) ≤ 2 * (5 * Δ * G ^ 2 / U ^ 2) :=
    le_trans (mul_le_mul_of_nonneg_left hφ hp.le) h
  rw [le_div_iff₀ hδ]
  have h3 : d₁ * d₂ * δabs / (18 * U ^ 2) ≤ 10 * Δ * G ^ 2 / U ^ 2 := by
    have : d₁ * d₂ * (δabs / (18 * U ^ 2)) = d₁ * d₂ * δabs / (18 * U ^ 2) := by ring
    rw [← this]; linarith [show 2 * (5 * Δ * G ^ 2 / U ^ 2) = 10 * Δ * G ^ 2 / U ^ 2 by ring]
  rw [div_le_div_iff₀ (by positivity) hU2] at h3
  nlinarith

/-- Lemma C (ii), algebraic form. If the determinant is a non-zero integer, then by (3.2)
d₁d₂(d₁ + d₂)|Φ[m₁,m₂,m₃]| ≥ 1 − |E| ≥ 1 − η₀G ≥ 1/2. -/
theorem lemmaC_curved (d₁ d₂ φ E η₀ G : ℝ) (D : ℤ) (hD : D ≠ 0)
    (hdet : (D : ℝ) = d₁ * d₂ * (d₁ + d₂) * φ + E) (hE : |E| ≤ η₀ * G)
    (hsize : η₀ * G ≤ 1 / 2) :
    1 / 2 ≤ |d₁ * d₂ * (d₁ + d₂) * φ| := by
  have h1 : (1 : ℝ) ≤ |(D : ℝ)| := by
    rw [← Int.cast_abs]; exact_mod_cast Int.one_le_abs hD
  have h2 : |(D : ℝ)| ≤ |d₁ * d₂ * (d₁ + d₂) * φ| + |E| := by rw [hdet]; exact abs_add_le _ _
  linarith

/-- Lemma C (ii) with the note's constant: with |Φ[m₁,m₂,m₃]| ≤ 9|δ|/(2U²) (i.e. |Φ″| ≤ 9|δ|/U²),
a curved triple has d₁d₂(d₁ + d₂) ≥ U²/(9|δ|). -/
theorem lemmaC_ii (d₁ d₂ φ E η₀ G U δabs : ℝ) (D : ℤ) (hD : D ≠ 0) (hd₁ : 0 < d₁) (hd₂ : 0 < d₂)
    (hU : 0 < U) (hδ : 0 < δabs) (hφ : |φ| ≤ 9 * δabs / (2 * U ^ 2))
    (hdet : (D : ℝ) = d₁ * d₂ * (d₁ + d₂) * φ + E) (hE : |E| ≤ η₀ * G)
    (hsize : η₀ * G ≤ 1 / 2) :
    U ^ 2 / (9 * δabs) ≤ d₁ * d₂ * (d₁ + d₂) := by
  have h := lemmaC_curved d₁ d₂ φ E η₀ G D hD hdet hE hsize
  have hp : 0 < d₁ * d₂ * (d₁ + d₂) := by positivity
  rw [abs_mul, abs_of_pos hp] at h
  have h2 : 1 / 2 ≤ d₁ * d₂ * (d₁ + d₂) * (9 * δabs / (2 * U ^ 2)) :=
    le_trans h (mul_le_mul_of_nonneg_left hφ hp.le)
  rw [div_le_iff₀ (by positivity)]
  have hU2 : 0 < U ^ 2 := by positivity
  have : d₁ * d₂ * (d₁ + d₂) * (9 * δabs / (2 * U ^ 2))
      = d₁ * d₂ * (d₁ + d₂) * (9 * δabs) / (2 * U ^ 2) := by ring
  rw [this, le_div_iff₀ (by positivity)] at h2
  nlinarith

end Nearmiss
