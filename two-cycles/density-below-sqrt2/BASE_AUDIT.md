# BASE_AUDIT: cited inputs under BASE → TREE1 → … → TREE6 (2026-11-29)

An independent audit of every cited input of the chain (one auditor). Script: `kloost_sq.py` → `kloost_sq.out`.

## Bottom line: SOUND
No input is used outside its proved range. No k-dependent constant fails at k = 3.8·10⁶: Lemma 4(b)'s e^H does not depend on j, and c_k(d) ≤ ζ(2). Every o(1) is uniform where needed. No load-bearing input is unrefereed. Prop F is uniform in the cofactor m. Ranges hold at every rung, 1.04 → 1.2071: moduli up to e^{1.883S} < e^{2S}; K1 (k−2)ε₁ ≥ c at each rung.
Re-derived by hand: SUBEXP Lemmas 1–4; BASE Lemmas 1, 2, 3, 4, 6; WINDOW Lemma 2.1, Prop 3.1, Lemmas 4.1/4.2; SMOOTH Lemmas 0, 2; FREE Lemma F; LATTICE Lemma A, F*; ELEM Lemma 1, Prop 3.1; Prop F; UÅ Thms 4–5.

## Residual points (none a gap)
1. Estermann's primary paper was not consulted, and it is NOT needed. q₁ | d² with d squarefree, so [E] reduces to Weil for ℓ (|K| ≤ 2√ℓ; a Ramanujan sum when ℓ | t) plus an elementary evaluation for ℓ² (|K| ≤ 2ℓ for odd ℓ; |K(·;4)| ≤ 2). Hence |K| ≤ 2^{ω}√q₁ ≤ τ(q₁)√q₁, i.e. c_E = 1 as used. Numerics (kloost_sq.out): max |K|/(2√ℓ) = 0.9972 (ℓ ≤ 150); max |K|/(2ℓ) = 0.99998 (ℓ ≤ 23).
2. x₀ is astronomically large: log S ≳ 3·10⁶ at ε₁ = 1e-6, λ ≈ 1.9; the main-term factor (2τ(d))^k with k = 3.8M needs log S ≫ 5·10⁶. This affects explicitness only, on every rung (it grows with k: 26,602 → 3.8·10⁶).
3. Cosmetic: BASE Lemma 3 step 2 writes "(1+L)" assuming log P ≤ L. True in every use.

## Table (condensed)
| # | input | verdict |
|---|---|---|
| 1 | 2-cycle structure (WINDOW Lemma 1.1, UÅ Thms 4–5) | SOUND |
| 2 | SUBEXP Lemma 1 congruence mod d² | SOUND |
| 3 | Estermann inside SUBEXP Lemma 2 | SOUND (primary not reached; not needed) |
| 4 | SUBEXP Lemma 3 / BASE (3.1) k-variable count | SOUND |
| 5 | BASE Lemma 4(b) (j = k, class-dependent t) | SOUND |
| 6 | [Ψ] CEP/Rankin; SMOOTH Lemma 0 | SOUND (citation accurate) |
| 7 | Mertens | SOUND |
| 8 | WINDOW L2.1, Prop 3.1; SMOOTH Lemma 2 windows | SOUND (WINDOW Thm 2 in Lean) |
| 9 | WINDOW Lemmas 4.1/4.2 | SOUND |
| 10 | FREE Lemma F/F′ | SOUND |
| 11 | LATTICE Lemma A, F* | SOUND |
| 12 | ELEM Lemma 1, Prop 3.1 | SOUND |
| 13 | Theorem V cases at θ ∈ [1.04, 1.2071] | SOUND |
| 14 | Prop F (forced supply, uniform in m) | SOUND (fully re-derived) |
| 15 | BASE Lemma 1 (near-miss, pins) | SOUND |
| 16 | BASE Lemma 2 (spacing) | SOUND |
| 17 | BASE Lemmas 5, 6, 1.0 | SOUND |
Referee history: SUBEXP (C61) twice; WINDOW, SMOOTH, FREE, LATTICE, ELEM (C62–C75) refereed as recorded in `reviews/`; Prop F in outline by BASE's first referee and in full here; V_CHECK on θ > 1.
