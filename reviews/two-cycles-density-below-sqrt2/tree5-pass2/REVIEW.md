# TREE5 referee report (independent, main): Theorem E, c = 11324/10000 = 1.1324

Second independent referee report, 2026-11-29, on `TREE5.md` (with `certify_tree5.py`), on the base of `TREE4.md` (Lemma N),
`TREE3.md`, `TREE2.md`, Lemma 7 and `BASE.md`. The first report and the other scripts were not consulted. BASE's external inputs
(Estermann, SUBEXP Lemmas 1/3/4, ELEM statements) and the statement of TREE4's Lemma N were taken as given.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Verdict: **VERIFIED** (modulo the inherited inputs of §1 of the note)

I found no gap that affects the theorem. The fixes listed at the end are cosmetic.

## 1. Lemma U (priority 1)

**Proof, line by line.** All correct.
- (★) holds: h_i's primes lie below q_i < q_{i−1} < …, so the q's are distinct and do not divide h_i. Then e | h_i gives
  e·q₁⋯q_i | n, and that lies in [A,B] iff e ∈ [A_i,B_i].
- Step i+1: g_i ≥ A_i, so g_i > B_i by (★). Then q_{i+1} ≤ B_i and is not in [A_i,B_i], so q_{i+1} < A_i. h_{i+1} < A_i by
  minimality, and h_{i+1}q_{i+1} > B_i.
- **Termination:** q_i > B_{i−1}/h_i > B/A and A_i > 1, so (B/A)^j < A. The depth is bounded by w₁/z₀.
- **Π ≠ ∅:** h_j > B_j > A_j > g_j.
- **(U2):** the induction "the primes of n below q_i are the primes of h_i" is right. The step uses q_{i+1} ≤ B_i, so primes below
  q_{i+1} lie in g_i and hence in h_{i+1}. t's primes are ≤ B_j < p₀.
- **(U5):**
  - S1 uses P > B/q₁ and q₁² > q₁P > B.
  - (j=1, m≥2) uses P₁P₂ | h₁ < A.
  - (j≥2) uses (U4) when log p₀ ≤ ½log A. The other sub-case (log p₀ > ½log A) is actually empty: then q_{j−1} > q_j > p₀ > A^{1/2}
    would give q₁⋯q_j > A. The argument given there is still correct, so this is harmless.
- **Types are exhaustive** trivially: the only split is S1 or not S1.
- (U6) matches TREE3's S1 in both directions.
- Remark (b) (not used) is also correct.
- Sharpness (Remark (c)): verified analytically for S2 at q → B/A^{1/2}, P₁, P₂ → A^{1/2}, t → 1. This needs B < A^{3/2}, which
  holds near β = 1.

**Brute force: my own, exact.** Script `ref_lemmaU.py`, output `ref_lemmaU.out`, seed 2026, 420 s. It uses two models:
- **INT:** real squarefree integers with rational A < B.
- **LEV:** abstract integer log-levels, where divisors are subset sums. This is a strict generalisation, because every claim of
  Lemma U depends only on the ordered log p.

Every claim U0–U6, plus (★) at every level and Remark (b), is checked exactly on every jumper:

| generator | jumpers | depth / m reached |
|---|---|---|
| INT exhaustive: all subsets ≤ 6 of the first 15 primes × 88 (A, B) | 59,735 | j ≤ 5 |
| INT random (primes < 2·10⁵, sizes near B/A, √A, √B, A) | 75,414 | j ≤ 4, m ≤ 5 |
| LEV random (clustered at critical fractions) | 245,820 | j ≤ 5, m ≤ 6 |
| LEV nested constructions | 206,329 | **j ≤ 16, m ≤ 10** |
| LEV deep (B/A ≈ A^{1/(J+1)}) | 4,233 | j = 3…14 |
| LEV at the two sharp points of (U5) | 2,800,930 | S1, (1,2) |

**Result: 0 violations** across about 3.39 M jumpers.

Controls (each fails, so the test has teeth):

| control | failures |
|---|---|
| C1: the non-S1 bound applied to S1 | 1,225,463 |
| C2: the non-S1 bound with 0.2 in place of ¼ | 1,602,093 |
| C5: the non-S1 bound with 0.24 in place of ¼ (¼ is sharp) | 1,600,773 |
| C4: the S1 bound with 0.8 in place of ¾ | 1,274,208 |
| C3: t := n_{<q_j} | 3,392,461 |
| C6: no recursion (always stop at depth 1), which breaks U0/U1 on deep jumpers | 163,607 |

## 2. Lemma N′ (priority 2)

**Change 1 (data from Lemma U).** The TREE4 proof of Lemma N uses only the following facts, and each holds:
- d̃ | X, squarefree, coprime to Y, with d̃ < A ≤ B. This gives (H1), since the variables are ≥ ½Be^{ε₁S}.
- p₀ > B/A, so Π₀ > 8XL.
- X_{<p₀} = t (U2), and every prime of d̃ outside t exceeds p₀. Hence X_{≤Z} = d̃_{≤Z} for Z ∈ [p₀/2, p₀), and the pin interval is a
  function of (d̃_{≤Π₀}, m_{≤Π₀}).
- Cor. C′ and Lemma 7 at cutoff Π₀, with 𝒦 = 8XL·X_{≤Π₀} ≤ 8XL·t.

These hold for both d̃ = d = t·q₁⋯q_j (by U3, q_i > p₀) and d̃ = t·r (r > p₀, tr < A). Also F ≤ T𝒦^{1/2} < Π₀ < A, so Lemma 4(b)
keeps log y = L + O(kS).

**Change 2 (symmetric pin).** Correct.
- The pin count is (4F²|I| + 1)/F ≤ e^{o(S)}(e^{−(π₀−φ)S} + e^{−φS}), which is symmetric in φ about π₀/2. So TREE4's restriction
  f ≤ Π₀^{1/2} was a choice, not a need.
- Case g ≤ T: φ ≥ π₀ − τ ≥ π₀/2 − τ/2. This uses τ ≤ π₀, which follows from (U2) (t < (A/B)p₀, so τ ≤ π₀ − z₀).
- Middle and upper cases: |φ − π₀/2| ≤ κ/2 ≤ τ/2.
- The degenerate case T𝒦^{−1/2} < 1 cannot occur for large x, since κ ≤ τ ≤ π₀ − z₀.

**Count.** K + λ_D + min(φ, π₀ − φ) ≥ K + log(d/t)/S + π₀/2 + τ/2. If τ > π₀ the min is 0, but then K + τ + log(d/t)/S is
≥ the same expression. Combined with (U5), this gives SB2 for non-S1 and K + ρ + π/2 + τ/2 for S1. The second bullet, with
d̃ = t·r, is K + μ + π/2 + τ/2.

**Class bookkeeping.** Each count's class bound is uniform in its own data (D, Π₀, F, R). Rows 5, 8 and 9 choose a count by the
boxes of (τ, π, ρ, μ). This works by intersecting with those boxes: O(L) boxes each, e^{o(S)} in total, and the bound for a subset
is ≤ the bound for the class. Each cycle's own f satisfies the guarantee, so every class that meets a box tuple has bound ≥ the
closed form.

**Variables above modulus·e^{ε₁S}**, case by case:
- Y = b: Supply primes > e^{z_cut S} = Be^{2ε₁S}.
- Y = a (rows 8, 9, case III): ≥ k primes > Be^{ε₁S}.
- Every d̃ < A < B, so (H1) holds. (H2) holds by I1.
- Σ_μ: the variables are a's k smallest primes ≥ q. They exist because a_{<q} < A holds ≤ w₁/z₀ + 1 mid primes and ω(mid) → ∞.
  Since R_i ≥ Q/2 and d′ ≤ Qe^{−ε₁S}, (H1) holds.

## 3. Rows 5, 8, 9 (priority 3)

**Row 5 (a non-S1):** Lemma N′ gives SB2.

**Row 5 (a S1):**
- **Region constraints:** ρ ≥ w₂/2, w₂ − ρ ≤ π ≤ ρ, τ ≤ w₁ − ρ, τ ≤ π − z₀. All follow from U2/U6.
- **Case split:** tr | a and a has no divisor in W_a ⊇ [A, B], so either tr < A or tr > B. The split is exhaustive.
- **Σ_μ cofactor:** a has no prime in (r, Be^{ε₁S}]. Primes in (r, A) are excluded by r's maximality; primes in
  [A, Be^{ε₁S}] would be divisors in W_a. So c′ = (e^{μS}-smooth) · (< k primes in (Be^{ε₁S}, 2e^{10S}]). Lemma 4(b) applies at
  t = μ ∈ [w₂/2, w₁] ⊂ [0.3005, 0.8319], a compact range (checked).
- **Σ_μ modulus:** level(d′) ≥ min(π, ρ − ε₁) − τ. The two branches use Cor. C′ at P − 1 and Lemma 7 at P − 1 with
  a_{<P} = t.
- **Case A:**
  - Suppose N_r fails, i.e. K + μ + π/2 + τ/2 < c.
  - With ρ ≤ μ and π ≥ w₂ − ρ, this gives π − τ > 2(w₂ − c′) and 2μ < 4c′ − 2w₂ (the latter because π + τ ≥ π − τ).
  - Hence Σ_μ ≥ R5A. Both derived inequalities are correct.
  - R5A0 is not logically needed: if 4c′ − 2w₂ ≤ 0, N_r cannot fail.
- **Case B:** t > B/r > B/A gives τ > z₀, and ρ + π/2 ≥ 3w₂/4, so N_q ≥ R5B. Correct.

**Row 8:**
- X not S1: Lemma N′ on Y gives SB2.
- X S1: TREE3 §6.1 (8a) gives K + w₂ − τ. I re-checked that this uses only S1 structure plus Lemma 1: the constraints
  δ ≥ π − τ and δ ≥ ρ − π − τ, and pins at Q and B. It does not use B³ ≥ A⁴.
- ⅓(i) + ⅔(ii) ≥ K + 5w₂/6, using ρ + π ≥ w₂ and ρ ≥ w₂/2. Correct.
- Both orientations (X = a or b) are covered by both counts.

**Row 9:**
- A non-S1 member gives SB2 by counting the other member.
- Both S1:
  - P_X ≠ P_Y because gcd(a, b) = 1, and the member with the smaller gap prime is X.
  - Lemma 1 at P_X − 1 gives Y_{≤Z} | t_Y (since Z < P_Y), so τ_X + τ_Y ≥ π_X.
  - ½α + ½β ≥ K + ½(ρ_X + π_X) + 3w₂/8 ≥ K + 7w₂/8. Correct.
  - Both counts need the counted member's variables. Case III supplies them for a and Supply for b.
- The row is non-empty and is counted in both orientations.

**Coverage.** Rows 0–4, 6, 7 are unchanged. Row 5 splits into non-S1 / S1-A / S1-B. Row 8 is the light/jumper case and row 9 the
jumper/jumper case (light means n_{≤B} < A, jumper means n_{≤B} ≥ A, and n_{≤B} ∉ [A,B]). All splits are exhaustive. "Double
counting" is irrelevant to an upper bound: each cycle is put in at least one class, and the classes number e^{o(S)}.

**Sanity check (floating point, not a proof).** `ref_combos.py` samples the full feasible regions at 107 values of β, weighted
toward the boundaries. Results for min (best available count − c): R5A +0.034, R5B +0.041, L8 +0.026, JJ′ +0.060. Results for
min (best − closed form): all ≥ 0 (+0.000022 for L8). So the closed forms are valid lower bounds, and they are near-tight for L8,
R5B and JJ′.

## 4. Item 4 (S3, SB1, LJ1, JJ as multiples of 3w₂ − 4w₁)

Put d := ε₁ − ε/(2β(β+ε)). By hand: w₁ = c − 1/(2β) + ε₁, so K − c = −w₁ + d. Hence:
- SB1 = (3w₂ − 4w₁)/4 + d;
- LJ1 = (3w₂ − 4w₁)/2 + d;
- JJ = (3w₂ − 4w₁)/2;
- S3 = 3w₂ − 4w₁.

These were also checked as **exact rational identities at every one of the 212,540 bands: 0 mismatches** (`ref_certify.py`,
Part D). So "positive multiples up to O(ε₁)" is correct; d ≈ 5.8·10⁻⁶–7.5·10⁻⁶ > 0. The β-derivative claim also holds:
f = 3/(2c−β) + 2/β − 4c has f′(1) = 0 iff (2c−1)² = 3/2, and f(1) = 3/s − 2s vanishes at the same s.

## 5. Certificate (priority 5)

**Author's script, re-run:** `certify_tree5.py` took 27.6 s, exited 0, and its output is byte-identical to `certify_tree5.out`.

**My own certificate** (`ref_certify.py` → `ref_certify.out`, independent code, exact Fractions, ALL PASS):
- **Part A: continuous, rigorous between grid points.** Every inequality is proved ≥ 0 (or > 0) for every real
  β ∈ [r₁ − 2ε, r₂] by adaptive bisection with exact monotone enclosures (K decreasing; z_cut, w₂, w₁, c′ increasing), using 278
  intervals. So no band grid can fail. Certified lower bounds:

  | inequality | certified lower bound |
  |---|---|
  | SB2 | ≥ +1.45·10⁻⁶ (the enclosure is coarse; the true minimum is larger) |
  | IIa | +3.1·10⁻⁶ |
  | R5A0 | +7.8·10⁻⁶ |
  | L8 | +0.0253 |
  | R5B | +0.0380 |
  | JJ′ | +0.0558 |
  | R5A | +0.181 |
  | I1 | +0.143 |
  | IIIb | +0.143 |

  The μ-range for Lemma 4 stays in [0.3, 0.9].
- **Part B: my own band grid** (my own root enclosure by bisection; 212,540 bands), exact, 0 failures. **SB2 min = +1.13833·10⁻⁴ at
  β = 0.999948.** This matches the author's +1.14·10⁻⁴ at β ≈ 1, and every other minimum matches the author's table.
- **Part C: binding check.** At c = 1.1325, SB2 = −1.3617·10⁻⁴ at β = 1.000035, as claimed. With the ε's, the ceiling is
  c ∈ [1.1324455, 1.1324456]. The ε → 0 closed form is 1/2 + √10/5 = 1.1324555, and SB2 at β = 1 is (8 − 5s²)/(8s). **SB2 is the
  binding inequality**; the next is L8 at +0.0263.

## 6. Hunt for silent assumptions (priority 6)

- **θ ≤ 1:** none found in the new material. Lemma 4 is used only at λ = 1 (log y = L + O(kS) in every new count, because F, d̃,
  d′ < A and k is fixed). The only θ = c > 1 dependencies are the inherited ones (Theorem V, ELEM Prop. 3.1, V_CHECK), and the
  certificate re-checks their numerical conditions at 1.1324.
- **Strict vs non-strict:**
  - [A, B] and W_a are closed, and both the light/jumper split and the case A/B split use strict complements. Correct.
  - (U5) is strict. I1, ord and R5A0 are strict with fixed positive minima, so they absorb the o(1) terms.
  - SB2, L8, JJ′, R5A, R5B and IIIb are ≥ 0 and enter only as "saving ≥ c − o(1)".
- **o(1) direction:** every o(1) is a lower bound coming from boxes (π₀ ≥ log p₀/S − o(1), λ_D ≥ level − o(1), κ ≤ τ + o(1)).
  R5A divides by 4c′ − 2w₂, which is bounded away from 0 in every band where it is used (if it were ≤ 0, N_r would already succeed).
  I found none in the wrong direction.

## 7. Item 7 (secondary, not part of the theorem)

**One-line judgement: the §11 argument that (2c − 1)² = 2 is a structural limit is a sketch, not a complete proof.** The
configuration itself looks consistent: both members light, no window divisors, Lemma 1 at the cutoffs. But the claim that "every
count of the present shapes saves ≤ K + w₂ + 2ε₁" rests on an informal, undefined class of "count shapes". The modulus, pin and
cofactor cases are argued in prose, not proved, and the mixed-modulus count is explicitly not examined. I did not run step_a.py.

## 8. Cosmetic fixes (do not affect the theorem)

1. c′ is used for two things: c − K (§0, §5 Case A) and the cofactor a/∏r_i in Σ_μ. Rename one of them.
2. R5A0 is listed as a needed condition, but it is not logically needed (see §3). Harmless.
3. (U5), j ≥ 2, second sub-case: it is vacuous (it would force q₁⋯q_j > A). It could be noted as such.
4. §1 and §12 call TREE4's Lemma N "unrefereed". This label is stale (TREE4 was refereed).

## 9. Not checked

- The internals of the inherited inputs: TREE4's Lemma N proof beyond the properties listed in §2 above; TREE3 8a beyond its S1
  inequalities; rows 0–4, 6, 7; Theorem V; ELEM/V_CHECK; Prop. F; BASE's cited external lemmas (Estermann, SUBEXP Lemmas 1/3/4, the
  Ψ bound).
- The author's brute_univ.py, step_a.py and check_combos.py, and their outputs: not read or run. So the Step A
  configurations C1–C4b and the §11 configuration's exact levels were not independently verified.
- §12's "next ceiling ≈ 1.1455" speculation.
- The informational reference profiles in the certificate: inherited and not re-derived.
- x₀(k) is not explicit, as the author states.

## Files (this directory)

- `ref_lemmaU.py` → `ref_lemmaU.out`: Lemma U exact brute force with controls.
- `ref_certify.py` → `ref_certify.out`: independent certificate (continuous plus discrete), ceiling, and item 4 identities.
- `ref_combos.py` → `ref_combos.out`: sampling sanity of rows 5, 8, 9 (not a proof).
- `author_certify_rerun.out` and `.time`: re-run of certify_tree5.py (identical to the shipped output).
