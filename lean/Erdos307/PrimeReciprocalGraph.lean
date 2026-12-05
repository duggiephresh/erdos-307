import Mathlib
-- Claims: C78 (part (a); see CLAIMS.md and LEAN_COVERAGE.md)

/-!
# Turán chromatic–mass theorem

Let `G` be a simple graph on a finite vertex type `V`, `f : V → ℝ` a nonnegative weight,
and `c : G.Coloring (Fin χ)` a proper `χ`-colouring. Write
`E = ∑_{uv ∈ E(G)} f u * f v` (sum over unordered edges) and `S = ∑_v f v`. Then

  `2 χ E ≤ (χ - 1) S²`,

so `E = 1` forces `S² ≥ 2χ/(χ-1)`, equivalently `1 ≤ ((χ-1)/(2χ)) S²`.

Proof: every edge joins two different colour classes, so
`2E ≤ ∑_{c u ≠ c v} f u f v = S² - ∑_i F_i²` where `F_i` is the mass of colour class `i`,
and Cauchy–Schwarz gives `χ ∑_i F_i² ≥ (∑_i F_i)² = S²`.

Corollary (prime case, `χ = 2`): for a finset `U` of primes and a bipartite (2-colourable)
graph on `U` with `∑_{pq ∈ E} 1/(pq) = 1`, we get `∑_{p ∈ U} 1/p ≥ 2`.
-/

namespace Erdos307.PrimeReciprocalGraph

open Finset

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The symmetric edge weight `s(u, v) ↦ f u * f v`. -/
def edgeWeight (f : V → ℝ) : Sym2 V → ℝ :=
  Sym2.lift ⟨fun u v => f u * f v, fun _ _ => mul_comm _ _⟩

omit [Fintype V] [DecidableEq V] in
@[simp] lemma edgeWeight_mk (f : V → ℝ) (u v : V) : edgeWeight f s(u, v) = f u * f v := rfl

/-- The unordered-edge sum `∑_{uv ∈ E(G)} f u * f v`. -/
def edgeMass (G : SimpleGraph V) [DecidableRel G.Adj] (f : V → ℝ) : ℝ :=
  ∑ e ∈ G.edgeFinset, edgeWeight f e

/-- Twice the unordered-edge sum is the ordered-pair sum over adjacent pairs. -/
lemma two_mul_edgeMass (G : SimpleGraph V) [DecidableRel G.Adj] (f : V → ℝ) :
    2 * edgeMass G f = ∑ u, ∑ v, if G.Adj u v then f u * f v else 0 := by
  -- Step 1: sum over darts = 2 * sum over edges.
  have h1 : ∑ d : G.Dart, edgeWeight f d.edge = 2 * edgeMass G f := by
    unfold edgeMass
    rw [← Finset.sum_fiberwise_of_maps_to (s := (univ : Finset G.Dart)) (t := G.edgeFinset)
      (g := SimpleGraph.Dart.edge) (fun d _ => by
        rw [SimpleGraph.mem_edgeFinset]; exact d.edge_mem)]
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun e he => ?_
    have hfib : ∀ d ∈ (univ.filter fun d : G.Dart => d.edge = e),
        edgeWeight f d.edge = edgeWeight f e := fun d hd => by
      rw [(Finset.mem_filter.1 hd).2]
    rw [Finset.sum_congr rfl hfib, Finset.sum_const, nsmul_eq_mul,
      G.dart_edge_fiber_card e (SimpleGraph.mem_edgeFinset.1 he)]
    norm_num
  -- Step 2: sum over darts = sum over ordered adjacent pairs.
  have h2 : ∑ d : G.Dart, edgeWeight f d.edge =
      ∑ p ∈ (univ.filter fun p : V × V => G.Adj p.1 p.2), f p.1 * f p.2 := by
    rw [← Finset.sum_coe_sort (univ.filter fun p : V × V => G.Adj p.1 p.2)]
    refine Fintype.sum_equiv
      { toFun := fun d => ⟨d.toProd, by simp [d.adj]⟩
        invFun := fun p => ⟨p.1, (Finset.mem_filter.1 p.2).2⟩
        left_inv := fun d => rfl
        right_inv := fun p => rfl } _ _ fun d => ?_
    obtain ⟨⟨u, v⟩, h⟩ := d
    rfl
  rw [← h1, h2, Finset.sum_filter, Fintype.sum_prod_type]

variable {G : SimpleGraph V} [DecidableRel G.Adj]

/-- **Turán chromatic–mass inequality** (core form): `2 χ E ≤ (χ - 1) S²`, together with
the trivial bound `2 E ≤ S²`. -/
theorem chromatic_mass_le {χ : ℕ} (c : G.Coloring (Fin χ)) (f : V → ℝ) (hf : ∀ v, 0 ≤ f v) :
    2 * edgeMass G f ≤ (∑ v, f v) ^ 2 ∧
      2 * (χ : ℝ) * edgeMass G f ≤ ((χ : ℝ) - 1) * (∑ v, f v) ^ 2 := by
  set S := ∑ v, f v with hS
  -- colour-class masses
  set F : Fin χ → ℝ := fun i => ∑ v ∈ univ.filter (fun v => c v = i), f v with hF
  -- (a) adjacent ordered pairs ≤ pairs in different classes
  have ha : (∑ u, ∑ v, if G.Adj u v then f u * f v else 0) ≤
      ∑ u, ∑ v, if c u = c v then 0 else f u * f v := by
    refine Finset.sum_le_sum fun u _ => Finset.sum_le_sum fun v _ => ?_
    by_cases hadj : G.Adj u v
    · simp [hadj, c.valid hadj]
    · simp only [hadj, ite_false]
      split_ifs
      · exact le_rfl
      · exact mul_nonneg (hf u) (hf v)
  -- (b) same-class pair sum = ∑ F_i²
  have hsame : (∑ u, ∑ v, if c u = c v then f u * f v else 0) = ∑ i, F i ^ 2 := by
    have hrow : ∀ u, (∑ v, if c u = c v then f u * f v else 0) = f u * F (c u) := by
      intro u
      simp only [hF, Finset.mul_sum, Finset.sum_filter]
      refine Finset.sum_congr rfl fun v _ => ?_
      by_cases h : c u = c v
      · simp [h]
      · simp [h, Ne.symm h]
    rw [Finset.sum_congr rfl fun u _ => hrow u]
    rw [← Finset.sum_fiberwise (univ : Finset V) c (fun u => f u * F (c u))]
    refine Finset.sum_congr rfl fun i _ => ?_
    have : ∀ u ∈ univ.filter (fun u => c u = i), f u * F (c u) = f u * F i := fun u hu => by
      rw [(Finset.mem_filter.1 hu).2]
    rw [Finset.sum_congr rfl this, ← Finset.sum_mul, sq]
  -- (c) total split
  have hsplit : (∑ u, ∑ v, if c u = c v then 0 else f u * f v) =
      S ^ 2 - ∑ u, ∑ v, if c u = c v then f u * f v else 0 := by
    have : S ^ 2 = ∑ u, ∑ v, f u * f v := by
      rw [sq, hS, Finset.sum_mul_sum]
    rw [this, eq_sub_iff_add_eq, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun u _ => ?_
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun v _ => ?_
    split_ifs <;> ring
  -- (d) Cauchy–Schwarz on class masses
  have hSF : S = ∑ i, F i := by
    rw [hS, hF]; exact (Finset.sum_fiberwise (univ : Finset V) c f).symm
  have hcs : S ^ 2 ≤ (χ : ℝ) * ∑ i, F i ^ 2 := by
    have := sq_sum_le_card_mul_sum_sq (s := (univ : Finset (Fin χ))) (f := F)
    rw [Finset.card_univ, Fintype.card_fin] at this
    rw [hSF]; exact this
  have hsq_nonneg : 0 ≤ ∑ i, F i ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have hE : 2 * edgeMass G f ≤ S ^ 2 - ∑ i, F i ^ 2 := by
    rw [two_mul_edgeMass, ← hsame, ← hsplit]; exact ha
  have hχ : (0 : ℝ) ≤ χ := Nat.cast_nonneg χ
  refine ⟨by linarith, ?_⟩
  nlinarith [mul_le_mul_of_nonneg_left hE hχ]

/-- **Turán chromatic–mass theorem**: if `∑_{uv ∈ E(G)} f u f v = 1` then
`(∑ f)² ≥ 2χ/(χ-1)`. (For `χ ≤ 1` the right side is `≤ 0` in `ℝ`, so the bound is trivial;
in fact the hypothesis is then unsatisfiable.) -/
theorem turan_chromatic_mass {χ : ℕ} (c : G.Coloring (Fin χ)) (f : V → ℝ)
    (hf : ∀ v, 0 ≤ f v) (h1 : edgeMass G f = 1) :
    2 * (χ : ℝ) / ((χ : ℝ) - 1) ≤ (∑ v, f v) ^ 2 := by
  obtain ⟨-, h⟩ := chromatic_mass_le c f hf
  rw [h1, mul_one] at h
  rcases le_or_gt (χ : ℝ) 1 with hle | hlt
  · have : 2 * (χ : ℝ) / ((χ : ℝ) - 1) ≤ 0 :=
      div_nonpos_of_nonneg_of_nonpos (by positivity) (by linarith)
    exact this.trans (sq_nonneg _)
  · rw [div_le_iff₀ (by linarith)]; linarith

/-- Equivalent form: `1 ≤ ((χ - 1)/(2χ)) (∑ f)²`. -/
theorem turan_chromatic_mass' {χ : ℕ} (c : G.Coloring (Fin χ)) (f : V → ℝ)
    (hf : ∀ v, 0 ≤ f v) (h1 : edgeMass G f = 1) :
    1 ≤ (((χ : ℝ) - 1) / (2 * χ)) * (∑ v, f v) ^ 2 := by
  obtain ⟨h0, h⟩ := chromatic_mass_le c f hf
  rw [h1, mul_one] at h h0
  rcases Nat.eq_zero_or_pos χ with hχ | hχ
  · -- `χ = 0` is impossible: it forces `S² ≤ 0` but `2 ≤ S²`.
    subst hχ
    simp only [Nat.cast_zero, mul_zero, zero_sub, neg_one_mul] at h
    nlinarith [sq_nonneg (∑ v, f v)]
  · have hpos : (0 : ℝ) < 2 * χ := by positivity
    rw [div_mul_eq_mul_div, le_div_iff₀ hpos]; linarith

/-- **Prime corollary (`χ = 2`)**: let `U` be a finset of primes and `G` a 2-colourable
(bipartite) graph on `U` with `∑_{pq ∈ E(G)} 1/(pq) = 1`. Then `∑_{p ∈ U} 1/p ≥ 2`.
(Primality is not used by the argument; it is kept to match the intended application.) -/
theorem prime_reciprocal_sum_ge_two (U : Finset ℕ) (_hU : ∀ p ∈ U, p.Prime)
    (G : SimpleGraph U) [DecidableRel G.Adj] (c : G.Coloring (Fin 2))
    (h1 : edgeMass G (fun p => 1 / (p : ℝ)) = 1) :
    2 ≤ ∑ p ∈ U, 1 / (p : ℝ) := by
  have h := turan_chromatic_mass c (fun p : U => 1 / ((p : ℕ) : ℝ))
    (fun p => by positivity) h1
  rw [Finset.sum_coe_sort U (fun p : ℕ => 1 / (p : ℝ))] at h
  norm_num at h
  simp only [one_div]
  have hnn : 0 ≤ ∑ p ∈ U, (p : ℝ)⁻¹ := Finset.sum_nonneg fun p _ => by positivity
  nlinarith [h, hnn]

end Erdos307.PrimeReciprocalGraph
