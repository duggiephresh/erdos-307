# REVIEW_MAIN: independent referee report on TREE3.md (Theorem C, c = 10873/10000)

Second independent referee report, 2026-11-29, on `TREE3.md` (with `certify_tree3.py`, `BASE.md`, Lemma 7 of `TREE1.md`, `TREE2.md`
and `V_CHECK.md`). The first report and its scripts were not consulted.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

**VERDICT: VERIFIED.** c = 10873/10000 = 1.0873 is proved, given BASE.md's cited inputs (Estermann, SUBEXP Lemmas 1–4, SMOOTH
Lemma 0/2, ELEM Prop. 3.1 and Cases, FREE/LATTICE/WINDOW lemmas), which I took as given. I found no fatal defect and no repairable one.
There are three cosmetic remarks (§7).

## 1. Lemma S′ (task 1)

**Proof check, line by line.** I find it correct. Each exclusion gives a *strict* contradiction "B³ < A⁴", so the
non-strict hypothesis B³ ≥ A⁴ (S3) is enough:
- step 4, m ≥ 3: B′³ < Π_h ≤ h < A gives q³ > B³/A ≥ A³, i.e. q > A, against q < A;
- step 5, g′ > B″: the third jump prime q″ exists, with B/A < q″ < A″ (the same argument one level down), so (B/A)³ < qq′q″ < A;
- step 5, m′ ≥ 2: B″² < h′ < A/q gives B² < Aqq′² < A²q′ < A⁴/B (using qq′ < A and q′ < A/q < A²/B);
- step 5, M′ > 1: B/A < M′ < Aq/B gives q > B²/A², and q < A²/B.

The gap-prime facts (n_{<p₀} = t, t < (A/B)p₀, p₀ > B/A) and the side remarks (q² > B in S1, q²A > B² in S2,
q < A/q′ < A²/B in T) also check. Exclusivity holds: g < A′ versus g > B′, then m = 1 versus m = 2.

**Own brute force:** `ref_main_lemmaS3.py` → `ref_main_lemmaS3.out` (4 workers, nice 19, 3.7 min).
- *Exact arithmetic.* Every decision uses int or Fraction.
- *Types tested from their definitions.* For each of S1, S2 and T, the script searches all choices of P, (P₁, P₂) or (P, q′)
  among the primes of h. It does not follow the proof's case split. It requires exactly one type, checks every side remark
  and the gap-prime facts, and checks h < A, q < A, hq > B and q > B/A.
- *Two generators.* INT uses genuine squarefree integers; its primes are found by deterministic Miller–Rabin near targeted
  sizes up to about 10¹⁶. ABS uses distinct rationals as "primes": the lemma never uses primality, and this lets the sizes
  cluster tightly at B/A, A, √B, A²/B, B/√A and so on.
- *Windows.* For each n, every gap (dᵢ, dᵢ₊₁) of its divisor list is used, in three ways: A and B at the extremes of the
  gap, random interior points, and **exact boundary windows A = s³, B = s⁴** (so B³ = A⁴ exactly, s rational).

| set | instances | S1 | S2 | T | on B³ = A⁴ | violations |
|---|---|---|---|---|---|---|
| INT, B³ ≥ A⁴ | 198,058 | 172,814 | 14,817 | 10,427 | 103,884 | **0** |
| ABS, B³ ≥ A⁴ | 146,581 | 125,911 | 11,665 | 9,005 | 76,176 | **0** |
| INT control, B³ < A⁴ | 1,275,774 | — | — | — | — | **1,019,768** (4 of them with log B/log A > 1.30) |
| ABS control, B³ < A⁴ | 262,815 | — | — | — | — | **215,092** (1 with log B/log A > 1.30) |

All three types occur in large numbers, including on the boundary. The control fails often. Example: n = 19·1373·15671·20011·…
with A ≈ 4.09·10⁸, B ≈ 5.22·10⁸ fits no type. So the search can find failures, and the hypothesis is what removes them.
Control failures close to the boundary (4/3 > log B/log A > 1.30) are rare but present. This is expected: the
counterexamples need a third nested jump or an extra prime, and that becomes tight as the ratio approaches 4/3.

## 2. The count rows (task 2)

**Row 5 (Σ*, new Step 1): correct.**
- *The claim.* Negating it gives p < K₀·a_{<p} for every prime p ≤ q_a. Lemma 7′ (N = a_{≤q_a}) then makes the divisor gaps
  ≤ K₀. Since a_{≤q_a} > Be^{ε₁S} > B ≥ K₀A, a divisor lands in [A, B] ⊆ W_a, which is excluded (not row 4).
  The step B ≥ K₀A needs SA with a *fixed* positive margin: K₀A/B = 32XL·e^{−(z₀−d_min−ε₁)S}.
- *Fixing p.* For the chosen p, p ≥ K₀ > 8XL, so Lemma 1 at Z = p − 1 is legal and gives b_{≤Z} ≥ K₀/(8XL) ≥ D₀.
- *The divisor d′.* Lemma 7 then gives d′ < 8XL·a_{<p}·D₀ ≤ p·e^{−ε₁S}/4 ≤ Qe^{−ε₁S}/2.
- *Step 2.* The variables r_i ≥ q_a > e^{z₀S} satisfy (H1) and (H2) for d′ ≤ Qe^{−ε₁S}. The cofactor is A-smooth times
  fewer than k big primes (a has no prime in [A, Be^{ε₁S}]), which is Lemma 4(b) at t = w₁, λ = 1. The modulus is ≤ A
  (Lemma 3 at λ = w₁). The saving is d_min + 1/(2w₁) ≥ c (IIb2).

**Corollary C′: correct.** For Z ∈ [p₀/2, p₀), Z > B/(2A) > 4XL, and p₀ > Z is a prime of n with n_{≤Z} | t.

**Row 8a (X of type S1; count X; two pins): correct.**
- *Pin 1 (cutoff Q, the box of q).* When 2Π ≤ Q we have X_{≤Q} = tP: t's primes are ≤ B/q < P, and h = tP holds all of X
  below q. Lemma 1(iv) at Z = Q, with q > Q as the prime above the cutoff, fixes t and Y_{≤Q} = v_{≤Q}. The length bound
  holds because σ(v_{≤Q}) ≥ 1/(2X) for every v that arises; the class fixes Π and Q, so Lemma 1(iii) applies to every cycle
  in it. When 2Π > Q we have Π = Q and the gain is o(1). Both cases are correct.
- *Pin 2 (cutoff B).* As in TREE2: it fixes (tP, M, v) and constrains q.
- *No double counting.* The pins sit at different cutoffs and constrain different variables (P given (t, v); q given
  (tP, n_{≤A}, v)). The sum Σ_t Σ_{P∈pin1} Σ_{n∈𝒩} #pin2 bounds a superset of the tuples. Q replaces q in 𝒩's size only as
  an upper bound (q > Q). Weights: Σ_t 1/t ≤ 1, and Σ_P 1/P ≤ 4Π|I₁| + 1/Π.
- *The constraints.* δ ≥ π − τ (Corollary C′ at P − 1) and δ ≥ ρ − π − τ (Lemma 1 at q − 1, where X_{≤q−1} = tP and
  Y_{≤q−1} | v) are both valid.
- *The minimum.* G ≥ w₂ − τ in both sub-cases π ≤ ρ/2 and π > ρ/2. Since τ ≤ w₁ − ρ and ρ ≥ w₂/2, G ≥ 3w₂/2 − w₁. I
  re-derived this by hand, and an exact 61³ lattice check at six bands finds minimum gap 0 (`ref_main_cert.py`, Part F).
  So the bound is sharp and never violated.

**Row 8b (X of type S2 or T; count the light Y; modulus d = X_{<q}; pin f | Y_{≤Π₀}): correct.**
- *Existence of f.* By Corollary C′ at Π₀, Y_{≤Π₀} ≥ Π₀/(4XLt). By Lemma 7 at cutoff Π₀, the divisor gaps are
  ≤ 8XL·X_{≤Π₀} ≤ 8XLt. Both branches give min(φ, ζ − φ) ≥ ζ/2 − τ − o(1). If τ > ζ/2 the bound is vacuous, but the final
  sum is still ≥ (h without t) + π₀/2, because λ_D contains τ.
- *X_{≤Π₀} = d_{≤Π₀}.* All of X below p₀ < q lies in h = d. A prime of t may lie in (Π₀, p₀), and that is harmless.
- *The pin.* It is Lemma 1(iv), second statement, with the roles exchanged. It fixes (d, g₁) and constrains σ(f). Lemma 2(b)
  gives Σ1/f ≤ 4F|I| + 1/F.
- *No double counting.* The freedoms are disjoint: d is summed outside (a union bound, since each cycle has its own d); f is
  pinned given (d, g₁); g₁ and g₂ carry weight Σ1/g ≤ ∏_{p≤B}(1 + 1/p) = e^{o(S)}; m is counted by Lemma 4(b) at t = β + ε
  with j = 3; the r_i are counted by Lemma 3 mod d², with d < A ≤ B, so (H1) holds against Y's variables (≥ ½Be^{ε₁S}).
- *The minima.* S2: π₁ + π₂ + π₁/2 ≥ 2.5(w₂ − w₁). T: π + ρ′ + π/2 ≥ 1.5(w₂ − ρ) − 0.5(w₁ − ρ) ≥ 2.5z₀, using ρ ≤ 2w₁ − w₂.
  Both checked by hand and on the exact lattice (minimum 0).

**Inherited rows 0–4, 6 and 7.** I checked the hypotheses and numbers at c = 1.0873: the H cases (6.74, 4.46 ≥ c), T3, the
Case 1 band, Prop. F (γ = β/2 ∈ (0, 11]), IIa, IIb-1 and LL. Details are in §5.

## 3. Coverage, and the double jump (task 3)

**Coverage.** Rows 0–6 are TREE2's yes/no tests. In case III both members have no divisor in [A, B] (W_a ⊇ [A, B];
W_b = [A, B]). So n_{≤B} ∉ [A, B]: each member is either light (n_{≤B} < A) or a jumper (n_{≤B} > B). The four combinations
are LL (row 7), LJ in both orientations (row 8), and JJ (row 9). Row 8 splits by the jumper's type, which is unique by Lemma
S′ (S3 holds in every band, minimum +0.2028). The counts in 8a and 8b are written for X, Y ∈ {a, b} in either orientation.
The variables are a's k primes above Be^{ε₁S} (branch hypothesis) or b's Supply.

**JJ is empty, for all nine type pairs.**
- *The lower bound.* Let X be the member with the smaller gap prime. Then Y_{≤p_X−1} | t_Y, and Lemma 1 at p_X − 1 together
  with t_X < (A/B)p_X gives t_Y > B/(8XL·A). This uses only the gap-prime facts, which hold for every type of X.
- *The upper bound.* It depends only on Y's type:
  - S1: t_Y < A/B^{1/2};
  - S2: t_Y < A^{3/2}/B (from q_Y > B/√A);
  - T: t_Y < A³/B² (from q_Y, q′_Y > B/A).
- *The margins.* The contradiction needs 3w₂/2 − 2w₁, 2w₂ − 5w₁/2 and 3w₂ − 4w₁ to be positive with fixed margins. They are
  +0.1014, +0.2304 and +0.2028. So the 8XL = e^{o(S)} is absorbed.

## 4. Independent exact check of the inequalities (task 4)

`ref_main_cert.py` → `ref_main_cert.out` (42 s). I wrote it from §5 and §7 of the note, not from the author's script.

**Bands (Part A).** R1 and R2 are re-enclosed exactly (f(R1), f(R2) > 0, tight to 2·10⁻¹⁵). The band list is that of the note:
170,751 bands, covering [R1 − ε, R2] ⊇ (r₁, r₂).

**Every band end (Part B), exact.** 0 failures. Reproduced minima:

| inequality | min margin | β |
|---|---|---|
| SA | +0.000150807 | 1.116071 |
| LJ2 | +0.072465 | 0.990601 |
| LJ1 | +0.101403 | 0.977461 |
| JJ | +0.101396 | 0.977461 |
| S3 = JJ3 | +0.202792 | 0.977461 |
| JJ2 | +0.230401 | 0.960126 |
| I1 | +0.252755 | 0.900751 |
| IIIb | +0.252792 | 0.900746 |
| IIa | +4.27·10⁻⁶ | 0.660421 |
| IIb2 | +1.0·10⁻⁵ | 0.796871 |
| F | 0 | identity |
| w₁ < β | +0.326904 | 0.707106 |

**Gaps between grid points (Part C).** Every parameter in the proof is a band constant: it is defined from β_j, and the
counts use β_j ≤ β₃ < β_j + ε together with (B). So the finite check in Part B is already complete. As a stronger,
grid-free check, I certified I1, S3, JJ, JJ2, LJ1, LJ2, SA, IIIb and w₁ < β **for every real β ∈ [R1 − ε, R2 + ε]**. The
method is 244 adaptive boxes with exact rigorous lower bounds: z_cut, w₂, w₁ and d_min increase with β, and 1/(2(β+ε))
decreases. The worst box lower bound is SA ≥ +3.25·10⁻⁷, conservative on a box of width 2·10⁻⁴. F, IIa and IIb2 are
algebraic:
- F: β/2 + (2c − β)/2 = c on [r₁, r₂], and β/2 + 1/(2β) ≥ c outside it;
- IIa = ε₁ − ε/(2β(β+ε)) > 0, because 2β(β+ε) > 1/2;
- IIb2 ≥ ε₁ by the definition of d_min.

**Binding (Part D).** At c = 10874/10000, SA = −3.4997·10⁻⁴ at β = 1.116117 (exact). A float bracket puts the ceiling of
this tree at c* ≈ 1.0873301. This agrees with the stated "≈ 1.08733".

**Side conditions (Part E).** All hold:
- K1: 3.09998 ≥ c. K2: 3.1 > 3.0283.
- λ_max = 1.51416.
- E: 5.73·10⁻⁶ < ε₁.
- Lemma 4 t-range [0.3302, 1.5142].
- T3: 1/(2c) = 0.4599 < R1 − ε, and 1/(2(ℓ₀ − 0.1)) = 1.389 > c.
- H steps with M = 10, η = 1/10.
- 2 > c.

**The author's certificate.** I re-ran it: exit 0, output identical to certify_tree3.out (`author_certify_rerun.out`), and
the same minima as mine.

## 5. Hunt for θ ≤ 1 assumptions, strictness and o(1) direction (task 5)

1. **V_CHECK's reasoning.** I verified the logic, not ELEM's internals. BASE §4.2 derives Case 1's three exponents directly:
   s + γ = c; s + y₂/2 ≥ t_b/2 + 1/(2t_b); and 2s + y₁ + y₂ − t_a − c ≥ t_b + 1/t_b − c, using y₁ − t_a ≥ −o(1) and
   y₂ ≥ t_b. Each is ≥ c iff t_b ∉ (r₁, r₂), for every θ.
   - ELEM's own margin lines use 1 − θ > 0, so they are θ-specific. They are *not* used; BASE's derivation replaces them.
   - The θ-dependence of Prop. 3.1 enters only through the window D₁ = e^{γS} ≤ e^{11S}, with γ ≤ c.
   - T3 needs only ℓ₀ − 0.1 > 0 and 1/(2(ℓ₀ − 0.1)) > c.
   - The H cases need only the numerical inequalities above; η = 1/10 replaces ELEM's (1 − θ)/4.
   - The gap (0.4599, r₁) is covered by Case 1 off-band.

   CHECK.md's conclusion therefore stands at θ = 1.0873, *given* that ELEM Prop. 3.1's statement is as CHECK.md and BASE
   quote it. I did not read ELEM.
2. **Inequality T (w₁ < β) and Lemma 4 with λ < 1 / Lemma 5.** TREE3 uses none of these. All Lemma 4 uses are at λ = 1, on
   the compact t-range [0.33, 1.52]. Lemma 3 is used with fixed λ ≤ 1.5142, and (k − 2)ε₁ = 3.09998 covers every error term.
3. **Strict versus non-strict.**
   - S3 enters only exact combinatorics (Lemma S′), where non-strict is enough, as verified in §1.
   - SA, I1 and JJ/JJ2/JJ3 are compared with e^{o(S)} factors and have fixed positive minima (they are finitely many band
     constants). The continuous check shows they never dip between bands either.
   - LJ1, LJ2, IIa, IIb2, F and IIIb enter savings of the form "≥ c − o(1)", which the o(1) in Theorem C allows.
4. **o(1) direction.** Every o(1) from box widths or polylog factors goes into a *saving* with a minus sign, or into a
   comparison with a fixed positive margin (Σ* Step 1: K₀A ≤ B; Corollary C′: B/(2A) > 4XL; JJ). I found no place where an
   o(1) is spent in the adversary's favour.
5. **The row 8a sentence about w₁ < β (editor's text).** The fact is true: w₁ < β ⟺ β + 1/(2β) > c + ε₁, and
   min(β + 1/(2β)) = √2 > 1.08731. Margin +0.326904 at β = 0.707106, matching "+0.327". The stated justification is correct.
   **But row 8a does not need it.** The membership n = M·m₂ ∈ 𝒩 needs only (B): every prime of X other than P₁(X), P₂(X) is
   < e^{(β+ε)S}, whatever the size of A. TREE2's (T3) argues exactly this way. The sentence is harmless but should say
   "true, not needed" (cosmetic C1).

## 6. Lemma 7 and Lemma 7′

- **Lemma 7 (TREE1 §5.2).** I re-checked the proof. Step 1 is Lemma 1 at r − 1, which is legal since r is a prime above the
  cutoff. The three-case induction is correct.
- **Lemma 7′.** It is exactly that induction with step 1 replaced by the hypothesis.
- **Brute force:** `ref_main_chain.py` → `ref_main_chain.out`. Exact; the elements are distinct rationals; there is a
  control with one element above K·prefix. Result: 19,180 instances with 0 violations; in the control, 16,816 of 16,816 instances have a gap > K.

## 7. Cosmetic remarks (no effect on the proof)

- **C1.** Row 8a's sentence "uses w₁ < β … for the smoothness of M": true, but not used. (B) alone gives n ∈ 𝒩.
- **C2.** §6.1 "If 2Π > Q": with dyadic boxes this means Π = Q. It is worth saying so, to make clear that P and q may share a
  box.
- **C3.** §6.2 "λ_D + gain ≥ (h without t) + π₀/2" holds even when ζ/2 − τ < 0, because λ_D contains τ. One clause would make
  that visible.

## 8. Not checked

- BASE's cited inputs and their internals: SUBEXP Lemmas 1–4, Estermann, the Ψ bound / SMOOTH Lemma 0, SMOOTH Lemma 2, FREE Lemma F′,
  LATTICE Lemma A/F\*, WINDOW Lemmas 4.1/4.2. I read BASE's derivations of Lemmas 1–6 and Lemma 3's form, but I did not re-derive
  SUBEXP Lemma 3.
- ELEMENTARY_ONE.md itself. Its statements were taken as quoted in BASE and V_CHECK.
- Prop. F's per-m uniformity (BASE §4.3 step 1), beyond its statement.
- TREE2 rows 0–4, 6 and 7 beyond reading them and re-checking their numerical conditions at c = 1.0873.
- The brute force tests only Lemma S′ and Lemma 7′ (exact combinatorics). The analytic counts were checked by hand plus the
  exact lattice minimisations; no computation tests them end to end.
- The informational sanity profiles (Reference profile E74, reference profile A2) in the author's script, beyond seeing that they pass.

## Files (this folder)

- `REVIEW.md`: this report.
- `ref_main_lemmaS3.py` → `ref_main_lemmaS3.out`: Lemma S′ brute force with controls.
- `ref_main_cert.py` → `ref_main_cert.out`: independent exact certificate (band ends, continuous β, binding, side conditions,
  lattice minima).
- `ref_main_chain.py` → `ref_main_chain.out`: Lemma 7′ brute force with control.
- `author_certify_rerun.out`: re-run of certify_tree3.py (identical to certify_tree3.out).
