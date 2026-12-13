import Nearmiss.StepModel
import Nearmiss.L2_TauStar

/-!
# L3. The rational instance of the clustered period-2 cycle (NOTE-3 §6.2, `rungs3.py` Part 2)

x = 843/2500, e = 3x − 1 = 29/2500, β_A = 41/50, y = 148613/500000, β_B = 1,
(r_A, s_A) = (0.349097, 0.587275), (r_B, s_B) = (0.40557, 0.493143).
Every condition of NOTE-3 (5.2) at step A and of NOTE-2 (1.2) at step B holds strictly, and
τ(x, y) = 1039284241/3328500000, which lies strictly between τ* and 5/16.
All literals are rationals; every check is exact (`norm_num`).
-/

namespace Nearmiss

namespace RI
/-- step A window x = 843/2500 -/
noncomputable def x : ℝ := 843 / 2500
/-- cluster exponent e = 3x − 1 = 29/2500 -/
noncomputable def e : ℝ := 29 / 2500
noncomputable def βA : ℝ := 41 / 50
/-- step B window y = 148613/500000 -/
noncomputable def y : ℝ := 148613 / 500000
noncomputable def βB : ℝ := 1
noncomputable def rA : ℝ := 349097 / 1000000
noncomputable def sA : ℝ := 587275 / 1000000
noncomputable def rB : ℝ := 40557 / 100000
noncomputable def sB : ℝ := 493143 / 1000000
end RI

open RI

/-- e = 3x − 1 (NOTE-3 §6.2). -/
theorem ri_e : e = 3 * x - 1 := by norm_num [e, x]

/-- NOTE-3 §6.3: at the instance x = (1 + e)/3, so the Lemma C term equals the K² term. -/
theorem ri_x_eq : x = (1 + e) / 3 := by norm_num [e, x]

/-- NOTE-3 §6.2 table, "A: C_cl = 2r_c = Lemma C term": C_cl = 2r_c = 2(r_A − e) = 337497/250000. -/
theorem ri_Ccl : Ccl rA sA x βA e = 2 * (rA - e) := by
  norm_num [Ccl, rA, sA, x, βA, e, max_def]

/-- NOTE-3 §6.2 table, "T4 below it by 8.97·10⁻³": 2r_c − T4 = 2243/250000. -/
theorem ri_T4_margin :
    2 * (rA - e) - ((rA - e) + (1 - sA) + 3 * x + βA / 2 + (1 - e) / 2 - 2) = 2243 / 250000 := by
  norm_num [rA, sA, x, βA, e]

/-- (5.2)(a) at A, "A: Lemma A (before clustering), r_A − (1 − 2x) = +2.350·10⁻²": exactly 23497/10⁶. -/
theorem ri_A_lemmaA : rA - (1 - 2 * x) = 23497 / 1000000 := by norm_num [rA, x]

/-- (5.2)(b) at A, "A: separation, s_A − x = +0.2501": exactly 10003/40000. -/
theorem ri_A_sep : sA - x = 10003 / 40000 := by norm_num [sA, x]

/-- (5.2)(c) at A, "A: Lemma C and Proposition C2, 2 − 3x − β_A = +0.1684": exactly 421/2500. -/
theorem ri_A_C2 : 2 - 3 * x - βA = 421 / 2500 := by norm_num [x, βA]

/-- (5.2)(d) at A, "A: closure, output − r_B = +1.095·10⁻⁵": exactly 4551/415700000. -/
theorem ri_A_closure_r :
    (2 * (rA - e) + 2 * x - Ccl rA sA x βA e) / (2 - x) - rB = 4551 / 415700000 := by
  rw [ri_Ccl]; norm_num [rA, x, e, rB]

/-- (5.2)(d) at A, "A: closure, β_A/(2 − x) − s_B = +1.09·10⁻⁶": exactly 4549/4157000000. -/
theorem ri_A_closure_s : βA / (2 - x) - sB = 4549 / 4157000000 := by norm_num [βA, x, sB]

/-- At B the K² term is the maximum: C_B = 2r_B (NOTE-3 §6.1 table, "B: K² term (the maximum)"). -/
theorem ri_Cord : Cord rB sB y βB = 2 * rB := by
  norm_num [Cord, rB, sB, y, βB, max_def]

/-- NOTE-2 (1.2) at B, "B: Lemma A, r_B − (1 − 2y) = +2.20·10⁻⁵": exactly 11/500000. -/
theorem ri_B_lemmaA : rB - (1 - 2 * y) = 11 / 500000 := by norm_num [rB, y]

/-- "B: separation, s_B − y = +0.1959": exactly 195917/10⁶. -/
theorem ri_B_sep : sB - y = 195917 / 1000000 := by norm_num [sB, y]

/-- "B: β_B + 2y < 2, margin +0.4055": 2 − β_B − 2y = 101387/250000. -/
theorem ri_B_beta : 2 - βB - 2 * y = 101387 / 250000 := by norm_num [βB, y]

/-- "B: closure, output − r_A = +1.098·10⁻⁵": exactly 9352461/851387000000. -/
theorem ri_B_closure_r :
    (2 * rB + 2 * y - Cord rB sB y βB) / (2 - y) - rA = 9352461 / 851387000000 := by
  rw [ri_Cord]; norm_num [rB, y, rA]

/-- "B: closure, β_B/(2 − y) − s_A = +2.00·10⁻⁶": exactly 67983/34055480000. -/
theorem ri_B_closure_s : βB / (2 - y) - sA = 67983 / 34055480000 := by norm_num [βB, y, sA]

/-- "packing at A and B (consequences) +0.1013, +6.36·10⁻²". -/
theorem ri_packing :
    (2 - x - βA) / (2 - x) - rB = 42104551 / 415700000 ∧
    (2 - y - βB) / (2 - y) - rA = 54170352461 / 851387000000 := by
  constructor <;> norm_num [x, βA, rB, y, βB, rA]

/-- Step A satisfies every condition of NOTE-3 (5.2), strictly, mapping (r_A, s_A) ↦ (r_B, s_B). -/
theorem ri_stepA : ClusteredOK x βA e rA sA rB sB where
  h_pos := by norm_num [x]
  h_lt_half := by norm_num [x]
  lemmaA := by norm_num [x, rA]
  sep := by norm_num [x, sA]
  beta3h := by norm_num [x, βA]
  e_pos := by norm_num [e]
  e_lt := by norm_num [e, βA]
  lemma41 := by norm_num [x, βA]
  s_le_one := by norm_num [sA]
  cluster := by norm_num [rA, sA, e]
  out_r := by have := ri_A_closure_r; linarith
  out_s := by have := ri_A_closure_s; linarith

/-- Step B satisfies every condition of NOTE-2 (1.2), strictly, mapping (r_B, s_B) ↦ (r_A, s_A). -/
theorem ri_stepB : OrdinaryOK y βB rB sB rA sA where
  h_pos := by norm_num [y]
  h_lt_half := by norm_num [y]
  lemmaA := by norm_num [y, rB]
  sep := by norm_num [y, sB]
  beta_ge_one := by norm_num [βB]
  lemma41 := by norm_num [y, βB]
  s_le_one := by norm_num [sB]
  out_r := by have := ri_B_closure_r; linarith
  out_s := by have := ri_B_closure_s; linarith

/-- NOTE-3 §6.2: τ(x, y) = 1039284241/3328500000. -/
theorem ri_tau : tau x y = 1039284241 / 3328500000 := by norm_num [tau, x, y]

/-- "5/16 − 2.62·10⁻⁴": τ(x, y) < 5/16, with 5/16 − τ = 872009/3328500000. -/
theorem ri_tau_lt : 5 / 16 - tau x y = 872009 / 3328500000 := by norm_num [tau, x, y]

/-- "τ* + 1.43·10⁻⁵": τ* < τ(x, y) < τ* + 1.44·10⁻⁵ (and > τ* + 1.42·10⁻⁵). -/
theorem ri_tau_vs_tauStar :
    tauStar + 1.42e-5 < tau x y ∧ tau x y < tauStar + 1.44e-5 := by
  rw [ri_tau]
  have := tauStar_tight
  constructor <;> linarith [this.1, this.2]

/-- NOTE-3 §6.3: the exponent of (9/64)U^{3x + (1 − e) − 2} is 0 at the instance, so Lemma C(ii) is vacuous. -/
theorem ri_lemmaC_ii_vacuous : 3 * x + (1 - e) - 2 = 0 := by norm_num [x, e]

/-- NOTE-3 §6.3: the size condition U^{2 − β_A − 3x} ≥ 10 has exponent 421/2500 > 0. -/
theorem ri_size_exponent : 0 < 2 - βA - 3 * x := by norm_num [βA, x]

/-- NOTE-3 §6.5 (seed): h₀ = 3/5 > 1/2; (7/5)s_A − 4/5 = 0.0222 > 0; 1 − s_A − r_A = 0.0636 > 0. -/
theorem ri_seed :
    (1 : ℝ) / 2 < 3 / 5 ∧ (7 / 5) * sA - 4 / 5 = 4437 / 200000 ∧ 1 - sA - rA = 15907 / 250000 := by
  refine ⟨by norm_num, by norm_num [sA], by norm_num [sA, rA]⟩

/-- NOTE-3 §6.4: step A outputs r_B above the cap c(x)/(2 − x) of (L2) by 6.97·10⁻³ (exactly
2895449/415700000); step B respects it (r_A below c(y)/(2 − y) by 9352461/851387000000). -/
theorem ri_vs_lock :
    rB - capL x / (2 - x) = 2895449 / 415700000 ∧
    capL y / (2 - y) - rA = 9352461 / 851387000000 := by
  constructor <;> norm_num [capL, x, rB, y, rA, max_def, min_def]

end Nearmiss
