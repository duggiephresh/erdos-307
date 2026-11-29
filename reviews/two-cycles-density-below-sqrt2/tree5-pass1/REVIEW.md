# TREE5 referee report (Theorem E, c = 11324/10000)

Independent adversarial referee report, 2026-11-29, on `TREE5.md`.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

**Overall verdict: c = 1.1324 is proved (given BASE and its cited inputs, plus the inherited base TREE2, TREE3, TREE4 Lemma N,
Lemma 7, V_CHECK).** I found no failing step. Items 1–7: VERIFIED (cosmetic notes only). Item 8 (the "(2c − 1)² = 2 is
structural" claim, not part of Theorem E): the configuration is consistent with Lemma 1 at every cutoff, but the argument that
every present count saves ≤ 1/2 + w₂ + 2ε₁ there is a **sketch**, not a proof. The configuration only beats the tree where
z₀ < 0, i.e. where the window [A, B] is empty and the tree is not defined.

My files (this folder): `ref_lemmaU.py/.out` (my own Lemma U brute force), `ref_cert.py/.out` (my own exact certificate, valid on
the whole β continuum), `ref_minima.py/.out` (sanity of the minimisations), `ref_limit.py/.out` (§11 configuration),
`certify_tree5_rerun.out` (author's certificate re-run: byte-identical to certify_tree5.out, exit 0, 29 s).

---

## 1. Lemma U (PROOF l.87–139): VERIFIED

*Statement as I re-derived it.* Jumper: n squarefree, no divisor in [A, B], n_{≤B} ≥ A, any 1 < A < B. Recursion (l.91–93):
q_i is the smallest prime of G_{i−1} with (G_{i−1})_{≤q_i} ≥ A_{i−1}; h_i = (G_{i−1})_{<q_i}; A_i = A_{i−1}/q_i, B_i = B_{i−1}/q_i;
g_i = (h_i)_{≤B_i}; continue with G_i = g_i iff g_i ≥ A_i. At the stop: t = g_j, Π = primes of h_j above B_j, p₀ = min Π,
d = t·q₁⋯q_j. S1 ⇔ (j, m) = (1, 1); "every other type" = (1, m ≥ 2) or j ≥ 2.

*Proof check.*
- (★) (l.101): h_i | h_{i−1} | … | n, and q_1 > … > q_i are distinct primes not dividing h_i (each q_{i'} ∤ h_{i'} ⊇ h_i). So
  e | h_i gives e·q₁⋯q_i | n, and e ∈ [A_i, B_i] ⇔ e·q₁⋯q_i ∈ [A, B]. Correct.
- (U0) (l.103–107): existence of q_{i+1} from g_i ≥ A_i; g_i > B_i by (★); q_{i+1} ≤ B_i (prime of g_i) and ∉ [A_i, B_i], so
  q_{i+1} < A_i; h_{i+1} < A_i by minimality (A_i > q_{i+1} ≥ 2 covers h_{i+1} = 1); h_{i+1}q_{i+1} ≥ A_i divides h_i, so > B_i.
  q_i > B_{i−1}/h_i > B/A. Termination: (B/A)^j < q₁⋯q_j < A, so j < log A/log(B/A) (at c = 1.1324 this is < 4 in every band:
  max w₁/z₀ = 3.997). Π ≠ ∅ since h_j > B_j > A_j > g_j. Correct.
- (U1), (U3), (U4): immediate, correct.
- (U2) (l.110–113): the induction "primes of n below q_i = primes of h_i" is right (primes of h_i below q_{i+1} are ≤ q_{i+1} ≤ B_i,
  so lie in g_i, hence in h_{i+1}); then n_{<p₀} = t since t's primes ≤ B_j < p₀ ≤ min Π. t < (A/B)p₀ and p₀ > B/A follow. Correct.
- (U5) (l.115–119): S1: log q + ½log P > ½log B + ½log q > ¾log B (P > B/q, q² > qP > B). (1, m ≥ 2): P₁P₂ | h₁ < A gives
  P₁ < A^{1/2}, and log q + log P₁ > log B. j ≥ 2, log p₀ ≤ ½log A: by (U4). The "otherwise" branch (l.118) is correct but in fact
  vacuous: for j ≥ 2, q₁q₂ > p₀² > A contradicts q₁⋯q_j < A. Correct.
- (U6): correct; it is TREE3's S1 with q = q₁ (TREE3's jump prime q_a is the same object).
- Well-definedness: the decomposition is a deterministic function of (n, A, B); "S1" and (j, m) are well defined. No uniqueness
  claim beyond that is needed (the counts only use the data of this one decomposition).

*My brute force* (`ref_lemmaU.out`, written from the statement, exact: integers with Fraction A, B, (U5) as
(d/t)⁴p₀² > B³ resp. (d/t)⁴p₀²A > B⁴; exact rational levels; window test by meet-in-the-middle):

| generator | jumpers | regimes (B²≥A³ / B³≥A⁴ / B⁴≥A⁵ / B⁴<A⁵) | depths | violations |
|---|---|---|---|---|
| G1 all subsets (2..6) of first 16 primes × 110 (A, B), B/A down to A^{0.03} | 159,436 | 56 / 784 / 6,589 / 152,007 | 1–5 | 0 |
| G2 constructed nestings with real primes, A ≤ e⁴⁰, primes clustered at B_j, B/A, √A, √B, B/√A | 3,843 | 70 / 154 / 125 / 3,494 | 1–5 | 0 |
| G3 random subsets of primes < 5000, random (A, B) | 2,205 | 71 / 191 / 189 / 1,754 | 1–3 | 0 |
| G4 exact levels A = 1, B = 1 + z, z ∈ [0.01, 1], nested + clustered | 12,383 | 594 / 441 / 709 / 10,639 | 1–7 | 0 |

Total 177,867 jumpers, 0 violations of U0–U6 and of the depth bound. Types found: (j, m) up to j = 7, m = 8.
Smallest (U5) slack (log A units): S1 +0.000176 (G2), +0.000404 (G4); (1,2) +0.0042; (2,1) +0.0042; (1,3) +0.087; (3,1) +0.087;
deeper types ≥ +0.13. So both bounds of (U5) are near-sharp exactly where Remark (c) says (balanced S1, balanced S2), and the
(2,1) bound is also near-sharp. Controls (all fail): K1 S1 with 0.76 log B (962 failures in total); K2 non-S1 with log B − 0.24 log A
(15); K3 non-S1 bound for S1 (8,404); K4 modulus t·q_j instead of t·q₁⋯q_j (57,201); K5 n_{<p₀} = g₁ for j ≥ 2 (57,201).
(My K6, "h_j q₁⋯q_j < A", and the author's C3 fail by definition, so they have no teeth; the others do.)

## 2. Lemma N′ (PROOF l.141–169): VERIFIED

- *Pinned divisor.* f | g := Y_{≤Π₀}, Π₀ the dyadic box of p₀ (p₀ ∈ (Π₀, 2Π₀]), chosen per cycle (l.162–165): f = g if g ≤ T𝒦^{1/2},
  T = Π₀^{1/2}, 𝒦 = 8XL·t; otherwise a divisor in [T𝒦^{−1/2}, T𝒦^{1/2}]. It exists by Lemma 7 (n = Y, m = X, cutoff Π₀; ratio
  ≤ 8XL·X_{≤Π₀} ≤ 8XL·t since X_{≤Π₀} | t by (U2)): the largest divisor ≤ T𝒦^{1/2} has its successor ≤ 𝒦 times it. If g ≤ T,
  Cor. C′ at Z = Π₀ (hypotheses: Π₀ ≥ p₀/2 > B/(2A) > 4XL, p₀ > Π₀ a prime of X, X_{≤Π₀} | t) gives φ ≥ π₀ − τ − o(1) ≥ π₀/2 − τ/2
  (τ < π₀ − z₀ by (U2)). Gain: Lemma 2(b) gives ≤ 4F²|I| + 1 squarefree f ∼ F, i.e. F·e^{−(min(φ, π₀−φ) − o(1))S}; this was already
  symmetric in TREE4's count, only TREE4's *choice* f ≤ Π₀^{1/2} lost τ/2. Gain ≥ π₀/2 − τ/2 − o(1). Correct.
- *Pin interval.* Lemma 1(iv), second statement, at Z = Π₀ fixes σ(Y_{≤Π₀}) in an interval depending only on σ(X_{≤Π₀}).
  X_{≤Π₀} = t_{≤Π₀} = d̃_{≤Π₀} because d̃'s other primes exceed p₀ > Π₀ (q_i > p₀ by (U3); r > q > P). Y_{≤Π₀} = f·m_{≤Π₀}. So σ(f) ∈
  I(d̃_{≤Π₀}, m_{≤Π₀}), and the f-count is uniform in the summed (d̃, m). Correct (it does not matter if some prime of t lies in
  (Π₀, p₀)).
- *Held fixed:* band, label, X-role, S1 flag, D, Π₀, F, R₁..R_k. *Summed:* d̃ ∼ D, m = Y/(f r₁⋯r_k), f (pin), r (congruence).
  Injectivity: the cycle determines X, hence d̃, f and (m, r). Cofactor m ≤ Xx/(F∏R), e^{(β+ε)S}-smooth except P₁(Y), P₂(Y) by (B);
  Lemma 4(b) with t = β + ε, λ = 1, j = 3 (F ≤ Π₀ < A). Lemma 3 with λ = w₁. No double counting needed. All as TREE4.
- *(H1) for d̃ = d:* d < A (U1), R_i ≥ ½Be^{ε₁S} ≥ ½de^{ε₁S}. *For d̃ = t·r (row 5, case A):* tr | a (r ∤ t as t's primes are < P < r),
  squarefree, coprime to b, tr < A by the case, and Y = b's variables lie above e^{z_cut S} = Be^{2ε₁S} > A e^{ε₁S} > tr·e^{ε₁S}.
  Correct. (H2) trivial.
- *Saving:* λ_D + gain ≥ τ + log(d̃/t)/S + π₀/2 − τ/2. With (U5): > K + 3w₂/4 (S1), > K + w₂ − w₁/4 (not S1) (SB2). With d̃ = tr:
  K + μ + π/2 + τ/2. Correct.

## 3. Row 5 (PROOF l.171–201): VERIFIED

- Case split (l.179–180): tr | a and a has no divisor in W_a ⊇ [A, Be^{ε₁S}], so tr < A or tr > Be^{ε₁S}: exhaustive; A ≤ tr ≤ B is
  impossible. r ≥ q since q < A is a prime of a; in fact r > q (a has ω(mid) → ∞ primes ≥ q, all < A).
- N_q, N_r: Lemma N′ with d̃ = tq (tq < A by S1) and d̃ = tr. Correct.
- Σ_μ: count a; variables the k smallest primes ≥ q (exist; all are mid primes < A, hence ≤ r); d′ = largest divisor of b_{<P} that
  is ≤ Qe^{−ε₁S}; level(d′) ≥ min(π − τ, ρ − ε₁ − τ) − o(1) ≥ π − τ − ε₁ − o(1) (Cor. C′ at P − 1, resp. Lemma 7 at cutoff P − 1 with
  ratio ≤ 8XL·a_{<P} = 8XL·t; π ≤ ρ). H1: R_i > Q/2 ≥ ½d′e^{ε₁S}. **Smoothness claim true:** the primes of c′ = a/∏r_i are t's, P,
  primes of a in (r_k, r] (no prime of a in (r, A) by the definition of r, none in [A, Be^{ε₁S}] by not-row-4), and < k primes above
  Be^{ε₁S} > e^{μS}, all < 2e^{10S}. So c′ = s·e with s e^{(μ+o(1))S}-smooth and e as in Lemma 4(b) with j = k. μ is the level of the
  box of r: class data, O(L) choices, e^{o(S)} classes in total. Lemma 4(b) is stated uniformly for t in a fixed compact range;
  μ ∈ [w₂/2 − o(1), w₁] ⊂ [0.3005 − o(1), 0.8319] ⊂ [0.3, 0.9] (both certificates). Lemma 3 at λ = w₁, Σ_{d′∼D′} d′^{−2} ≤ 1/D′.
  Saving min(π − τ − ε₁ + 1/(2μ), (k − 2)ε₁). Correct.
- R5A re-derived: if N_r < c − o(1) then μ + (π + τ)/2 < c′; with ρ ≤ μ and π ≥ w₂ − ρ: π − τ > 2(w₂ − c′); and 2μ < 2c′ − (π + τ) ≤
  2c′ − (π − τ) < 4c′ − 2w₂. Both enter Σ_μ monotonically, so Σ_μ > 2(w₂ − c′) − ε₁ + 1/(4c′ − 2w₂) (R5A). Correct; the bound is loose
  (grid sanity, `ref_minima.out`: conditional min of Σ_μ − c ≈ +0.248 vs closed form +0.238 at β = 1). R5A0 > 0 is needed only so
  that 1/(4c′ − 2w₂) makes sense; near the band edges, where its margin is 5·10⁻⁵, the case "N_r fails" is empty anyway (μ ≥ w₂/2).
- R5B: tr > B and r < A give t > B/A, τ > z₀ − o(1); N_q ≥ K + 3w₂/4 + z₀/2. Correct.
- Each class fixes the boxes of t, P, q, r, D, D′, F and both families of variable boxes; the better count is taken per class. Correct.

## 4. Rows 8 and 9 (PROOF l.203–219), SB2: VERIFIED

- Row 8, X S1, Y light: (i) TREE3 8a: G ≥ w₂ − τ re-derived (two sub-cases π ≤ ρ/2, π > ρ/2 with δ ≥ π − τ, δ ≥ ρ − π − τ); its
  inputs are S1's shape (supplied by (U6)), Lemma 1 at P − 1, q − 1, Q, B, and no B³ ≥ A⁴. (ii) Lemma N′, d̃ = tq. ⅓(i) + ⅔(ii) =
  K + w₂/3 + ⅔ρ + ⅓π > K + 5w₂/6 (ρ + π > w₂, ρ ≥ w₂/2). Correct, and sharp (ρ = π = w₂/2, τ = w₂/6; grid min +0.0277 vs
  +0.0265 at β = 1). Both orientations: X = b uses Supply for (i) and a's case-III variables for (ii); X = a the reverse. Correct.
- Row 8, X not S1, and row 5, a not S1: Lemma N′ with d̃ = d, SB2 for every non-S1 type ((1, m ≥ 2) and all j ≥ 2: (U5)). Correct.
- Row 9: some member non-S1 → count the other on it (SB2). Both S1, P_X < P_Y: Lemma 1 at P_X − 1 (> 4XL), X_{≤Z} = t_X,
  Y_{≤Z} | Y_{<P_Y} = t_Y, so τ_X + τ_Y ≥ π_X − o(1). ½(α) + ½(β) ≥ K + ½(ρ_X + π_X) + 3w₂/8 > K + 7w₂/8. Correct (grid min +0.066 vs
  +0.059). Both counts are available in either orientation (case III gives a its k variables above Be^{ε₁S}).

## 5. Coverage and union bound (PROOF l.267–273): VERIFIED

Rows 0–9 tested in order; rows 5, 8, 9 split by S1 / not S1 (a deterministic property of (n, A, B)), row 5 by tr < A / tr > B
(exhaustive). Every cell has a count ≥ c − o(1). Classes: TREE4's list × S1 flag × case × boxes of t, P, q, r, D, D′, F, Π₀ (O(L)
each) × 2k variable boxes ((2L)^{2k} = e^{O(k log₂x)} = e^{o(S)} for fixed k = 340,000). The depth j is not class data and is
bounded (j ≤ 3 here). Union bound and N ≤ 2#𝒞 as before. Correct.

## 6. Inherited conditions at c = 1.1324: VERIFIED

Case 1 of Theorem V only off-band (β₃ ∉ (r₁, r₂)); T3 threshold 1/(2c) = 0.4415 < r₁ − ε, ℓ₀ − 0.1 = 0.3415 > 0,
1/(2(ℓ₀ − 0.1)) = 1.464 > c; H cases (M = 10, η = 1/10) valid for c ≤ 1.65: M − 4c = 5.47, M − 5c − η = 4.24 ≥ c, 3c ≤ 11; Prop. F:
F ≡ max(β/2 + 1/(2β) − c, 0) ≥ 0 (exact identity, = 0 on [r₁, r₂]), γ = min(c − 1/(2β), β/2) ∈ (0, 11]; IIa = ε₁ − ε/(2β(β+ε)) > 0
(E: 6.9·10⁻⁶ < ε₁); K1 3.39998 ≥ c, K2 3.4 > 3.3275; Lemma 3 moduli λ ≤ 1.664 (fixed); Lemma 4 levels β + ε, z_cut ∈ [0.601, 1.664],
μ ∈ [0.3005, 0.832] (λ = 1, j ≤ k fixed). Prop. F's per-m uniformity and ELEM's internals: inherited, not re-checked.

## 7. Certificate: VERIFIED

`certify_tree5.py`: Fractions in every decision; it evaluates each inequality at every band end β_j (212,540 bands), which is
exactly what the proof needs, since parameters are defined from β_j and K = 1/(2(β_j + ε)) absorbs β₃ < β_j + ε. Each formula
matches the proof (SB2 l.68, L8 l.69, JJ′ l.70, R5A0/R5A l.71–72, R5B l.73, IIa, IIIb, F, I1). Re-run: byte-identical, exit 0.
My `ref_cert.py` (independent code) certifies every inequality on the **whole continuum** β ∈ [r₁ − ε − 10⁻¹², r₂ + ε + 10⁻¹²] by
monotone box bounds with bisection: SB2 min +1.138·10⁻⁴ (β ≈ 0.9999), L8 +0.02633, JJ′ +0.05880, R5B +0.03949, R5A +0.2234, R5A0
+5.0·10⁻⁵, IIa +3.08·10⁻⁶, IIIb +0.1543, I1 +0.1543, Fg +0.3005: all certified; the same run at c = 11325/10000 fails SB2 only.
Ceiling: with ε, ε₁ → 0, SB2 at β = 1 is 1/s − 5s/8 (s = 2c − 1), zero iff s² = 8/5; f(β) = 5/(8β) + 1/(2c − β) − 5c/4 has f′(1) = 0
exactly there and f″ > 0, so (2c − 1)² = 8/5, c* = 1/2 + √10/5 = 1.1324555, and 11324/10000 < c* < 11325/10000 (exact).

## 8. §11 limit claim (not part of Theorem E): configuration consistent, argument a SKETCH

`ref_limit.out`: at c = 1.2, 1.2071, 1.21 (β = 1) the configuration satisfies Lemma 1(ii) at every cutoff (worst slack −10⁻⁷, the
chain bottom standing for primes of level o(1)), both members are light, neither has a divisor in its window, a has its primes above
Be^{ε₁S}, b its Supply: row 7. But:
- It beats the tree (K + w₂ + 2ε₁ < c) only at c = 1.21, where **z₀ = w₂ − w₁ = −0.0058 < 0**: A > B, the windows are empty, I1
  fails and rows 4–9 are not defined. At 1.2071 z₀ = −1.6·10⁻⁵ and the configuration does not beat c (+1.1·10⁻⁵); at 1.2 (z₀ > 0) it
  saves c + 0.014.
- Exactly, IIIb − z₀ = ε₁ − ε/(2β(β+ε)): "K + w₂ ≥ c" is "z₀ ≥ −ε₁ + tiny". So (2c − 1)² = 2 is the point where w₁ = w₂ at β = 1,
  i.e. where the parameterisation w₁ = c − 1/(2β) + ε₁ (forced by IIa) closes the window. That it is also a limit of all "present
  count shapes" is asserted (l.295–300: "a modulus dividing the other small part has level ≤ …", "no pin cutoff lies above the tiny
  primes", "both cofactors are smooth only at level β") without a definition of the class of counts or a proof that each of the tree's
  counts is covered. Complete for the LL count itself; a sketch as a structural statement. PROOF §12 already labels it as limited to
  "the listed count shapes"; it should also say "sketch".

## Cosmetic (no effect on the proof)

1. PROOF l.118: the "otherwise" branch for j ≥ 2 is vacuous (q₁q₂ > p₀² > A); could be said.
2. certify_tree5.py l.13 cites "PROOF.md Sec. 7" (the working name of TREE5.md) for the inequality list; it is §8.
3. brute_univ.py: docstring C2 says "exponent 0.3 … replaced by 0.2"; C3 fails by definition (n_{<q_j} contains p₀), so it is not a
   control; U0 does not test q_i ≤ B_{i−1}. My brute force covers these.
4. PROOF l.123 "Types (j, m) of every depth occur once B³ < A⁴": depth is bounded by log A/log(B/A); "every depth occurs as B/A → 1".
5. R5A0's +5·10⁻⁵ margin at the first band is not structural (the case it serves is empty there).

## Not checked

BASE's cited inputs (SUBEXP Lemmas 1–4 internals, Estermann, the Ψ bound, ELEM Prop. 3.1 and Theorem V internals, Prop. F's per-m
uniformity); TREE1.md (Lemma 7 used as restated in TREE2 §6); TREE3 8a and TREE4 Lemma N beyond re-deriving the steps TREE5
changes or relies on (treated as verified base); step_a.py's Step A configurations and check_combos.py were read but
not re-run (not part of Theorem E; replaced by my own ref_minima.py); brute_univ.py not re-run (replaced by ref_lemmaU.py).
