# Referee B: the unconditional gap ladder down to 0.422118 (2026-12-05)

Independent referee report (Referee B) on an earlier version of the proof of C95, written without reading Referee A. The repairs it asks for are applied in `../../../gap-ladder/NOTE-2.md` (§§2–8). The report is kept as written, apart from script names (the scripts are not kept) and a few phrases; a side remark on optimising A is shortened. Section and lemma numbers are those of the version reviewed (see the header of `../referee-a/REVIEW.md` for the correspondence and for F1–F3); "the file" is the version reviewed, and d there is the spacing exponent, written s in the note. The seed in the note uses the cell count suggested in F6.

I wrote this report without reading Referee A's. Everything below was re-derived with my own scripts (not kept):
- my own exponent bookkeeping, a search over (r, β), and the infimum h for each rung;
- the quadratics in exact symbolic arithmetic;
- the Lemma A threshold over all σ, and which zero-density inputs it actually needs;
- brute-force collisions, a numerical test of Lemma 5.1, and a test of the extraction step.

## Verdict: ACCEPT WITH FIXES. Lowest certified rung: h* = (3225 − √4313265)/2720 = 0.4221176…

**The framework survived every attack.** That includes the elementary rung, which I tried hardest to break. All six fixed points come out exactly as claimed from my own derivation. The required fixes are written out in the "Required fixes" section:
- **F4 (real error):** the restated Lemma A does not follow as written.
- **F5:** the "tight packing" choice of β leaves zero margin.
- **F6:** the seeding numbers violate packing.
- **F7:** the region-2 bound in Lemma 6.1 fails near |t| ≈ D.
- **F8:** the dependency claim "only GT Thm 1.2 + Ivić" is false.

None of these moves an exponent.

**Status of each rung.** All rungs carry fixes F1 and F4–F8. Where the table says "as published", I accepted the theorem as published and did not re-prove it.

| rung | status |
|---|---|
| 0.459688 (fixed spacing, Thm 1.2) | stands (refereed before) |
| 0.453693 (fixed spacing, Thm 1.3) | stands (refereed before, with F1–F3) |
| **0.436059 elementary** | **stands** |
| 0.425403 van der Corput (1/6, 2/3) | stands |
| 0.423394 Bourgain (13/84, 55/84) | stands. Bourgain's Thm 6 was read |
| 0.422545 Heath-Brown M(12) = 2 | stands. The input was checked only secondhand, via the Trudgian–Yang table |
| 0.422185 Ivić M(178/13) ≤ 29/13 | stands. It is the endpoint of the TY-listed piece 2 + 3(A−12)/22 |
| **0.422118 Trudgian–Yang M(14) ≤ 259/114** | **stands.** The bound is stated directly by TY Thm 2.2 at A = 14 (second piece) |

## 1. Emphasis 1: trying to break the elementary rung 0.436059

### 1(a) Brute force with synthetic parents

**Setup.**
- Parents in [U, 2U]; children c(u, m) = u + u²/m for **all** integers m ∈ (G/2, G].
- Every ordered pair u ≠ u′ is scanned exactly for all m′ with |c(u,m) − c(u′,m′)| ≤ Δ.
- Configurations, 15 runs in all:
  - (U, G, Δ) = (10⁸, 1000, U^0.9), (10⁸, 1000, U^0.98) and (10¹⁰, 1995, U^0.95);
  - K up to 160;
  - five parent families: jittered-random, arithmetic, square-root lattice u_j = U√(1+3j/K), geometric lattice u_j = U·2^{j/K}, and planted sets {u, u√(a/d) : a, d ≤ 5}.

**Results.**
- **At most one m′ per m**, in all runs (0 violations).
- **The chain holds in all 15 runs:** C_off ≤ K² + Σ 2M·P_M ≤ K² + Σ_M 2M·min(K², Σ_{D≤G/M} E_brute(D)) ≤ the same with the elementary closed form for E(D).
  - Example (sqrt lattice, U = 10¹⁰): 145 830 ≤ 218 664 ≤ 7.1·10⁶ ≤ 3.8·10⁷.
  - The check P_M ≤ Σ_{D≤G/M} E(D) is True in every run.
- **The adversarial families do what they should.** The sqrt-lattice and planted families push C_off far above the generic count:
  - 145 830 against about 1 800 for the sqrt lattice;
  - 36 180 against about 600 for the planted set;
  - up to 167 collisions on one pair.

  The bound still holds, because it uses only the parents' spacing, never their randomness.
- **Looseness.** At these finite scales the bound is loose by a factor of 10²–10³. That is expected, since it is a worst-case bound.

### 1(b) Extraction

**Theory.**
- The children are points on a line, and we want an independent set in the "within Δ" graph.
- Caro–Wei plus Cauchy–Schwarz gives an independent set of size ≥ N²/(N + 2E), where E is the number of unordered close pairs. So K^pre ≫ N²/(N + C_off) is correct.
- Greedy left-to-right is optimal on interval graphs.

**Numerics.** Greedy ≥ N²/(N+2E) in all 15 runs. Example: 104 033 against 54 002 in the worst-case lattice.

**Same-parent pairs.** Siblings are spaced ≥ u²/(m m′) ≥ U²/G² = U^{2−2h}. Since β < 1 < 2 − 2h, there are no same-parent pairs within Δ_n for large U.
- Example: at the 0.4221 rung, 2 − 2h = 1.156 against β ≈ 0.876.
- Numerically, the minimum sibling spacing was 10¹⁰ against Δ ≤ 7·10⁷, and 2.5·10¹³ against 3·10⁹.

### 1(c) Zero slack: does m + E_spac(D) ≡ C_max break the induction? FIXABLE (F5), no exponent loss

**My bookkeeping, in log base U.**
- Notation: d = β/(2−h) (spacing of the previous generation), ε_D = max(β+2h−2−D, h−1), T_D = −ε_D.
- Target: C_max = 2(r+h) − (2−h)r = 2h + hr.
- For a general β, the pre-kink spacing term is (h−D) + E_spac(D) = r + 3h − 1 + β(1−h)/(2−h).
- Its slack below C_max is exactly ((1−h)/(2−h))·[(2−h)(1−r) − β], which is a multiple of the packing slack. **The spacing condition is equivalent to packing.**

**What this means.**
- With the file's choice β = (2−h)(1−r) the slack is zero for every D below the crossing point. No log or U^ε loss can then be absorbed, so the file's tight choice is not usable as written.
- The fix is to take β strictly below the packing limit. My search over (r, β) gives the feasible-region infimum for each rung, which agrees with the claimed values to grid resolution:

| rung | claimed | my infimum |
|---|---|---|
| elementary | 0.436059 | 0.436068 |
| vdC | 0.425403 | 0.425434 |
| Bourgain | 0.423394 | 0.423415 |
| HB | 0.422545 | 0.422547 |
| Ivić | 0.422185 | 0.422205 |
| TY | 0.422118 | 0.422131 |

The small positive gaps come from the grid; the exact values are in §4.

- At h = h* + 10⁻³, every condition has a uniform positive power margin. The minimum margin is about 1.6–2.0·10⁻³ for every rung; at the TY rung it is reached at (r, β) = (0.4440, 0.8720).
- **Then the losses are harmless.**
  - The losses are: the sums over dyadic D and M (O(log²U) terms), the log U in T_D, the (log V)² in N², and the U^ε from the moment/pair bounds and from GT. All are U^{o(1)}.
  - Parameters (h, r, β) are fixed across generations. Trimming to exactly V^r keeps the spacing, so nothing accumulates (unlike the tree for the rung 0.4537, where the packing deficit was a neutral direction).
- **Beyond the kink** (D > β + h − 1, which the file does not discuss): E_spac = 2D + r + h − d. This is ≤ the elementary 2D + r because d ≥ h (window disjointness). So it never binds.

## 2. Lemma 5.1 line by line, explicit constants. HOLDS

**Notation.** x = u²d/(m(m+d)) and y = u′²a/(m′(m′+a)).

**Steps.**
- **Step 1.** |x − y| ≤ 2Δ. Correct.
- **Step 2.** x ≥ U²d/G², so |y/x − 1| ≤ e₁ := 2ΔG²/(dU²). With e₁ < 1 this forces a ≥ 1: a ≤ 0 gives y ≤ 0.
- **Steps 3–4.** |u²/m − u′²/m′| ≤ |u−u′| + Δ ≤ 2U, and u′²/m′ ≥ U²/G. So each ratio is 1 + θe₂ with e₂ := 2G/U. The same holds with m+d, m′+a.
- **Step 5.** x/y = (d u′²/(a u²))·(1+θ₁e₂)(1+θ₂e₂), exactly. Hence

  |log(u′/u) − ½log(a/d)| ≤ e₂ + e₁/2 + O(e₁² + e₂²) = 2G/U + ΔG²/(dU²) + O(·).

  So C₀ = 2 + o(1) suffices, and C₀ = 3 is safe for large U.

**Write-up.** Step 5's displayed implication is garbled typographically ("⟹" between two non-equations), but the algebra is right.

**Numerics.**
- Over about 8·10⁶ collision pairs, the worst value of |log(u′/u) − ½log(a/d)| / (ΔG²/(dU²) + 2G/U) is 0.716 ≤ 1.
- a ≥ 1 in every case.

**The min-gap step.** k ≥ M ≥ 2 collisions have distinct m (one m′ per m), so the minimum consecutive gap is ≤ (G/2)/(k−1) ≤ G/M. Correct.

## 3. Off-diagonal analysis, R ∈ [D, T_D], and the sources

**Elementary E(D).** For fixed (u, d, a), u′ is confined to an interval of length ≤ 4.1·C₀ε_D·U. So

E(D) ≤ K(D+1)(9.8D+2)(1 + 8.2·C₀ε_D U/Δ_par).

This is exactly Lemma 6.1's bound (1) at R = T_D: ε_D D² T_D K = D²K. No Fourier analysis is needed.

**Fourier step.**
- Beurling–Selberg majorant with ĝ supported in [−T, T] and |ĝ| ≪ ε (T = 1/ε suffices; the extra log U is harmless). Then |S_D S_A| ≤ (|S_D|² + |S_A|²)/2.
- The diagonal u = u′ inside U(t) only over-counts.
- Montgomery–Vaughan applies with δ = Δ_par/(2U). Correct.

**F7: region 2 (1 ≤ |t| < D).**
- The claim |S| ≪ D/|t| is false near |t| ≈ D. With supp w ⊂ [1/2, 4], the phase derivative t/(2x) reaches 1 at x = D/2 when t = D, so a stationary point enters there.
- Correct version:
  - For |t| ≤ D/8, Poisson plus integration by parts give |S| ≪_B D|t|^{−B}, which is better than claimed.
  - For D/8 ≤ |t| ≤ D, the second-derivative test gives |S| ≪ √D, or one can treat it as part of region 3 with R ≍ D.
- No exponent changes: every bound is increasing in R, so R = T_D dominates.

**Bound (2), exponent pairs.**
- The identity (R/D)^k D^{k+1/2} = R^k D^{1/2} holds.
- Both pairs lie on ℓ = k + ½: 1/6 + 1/2 = 2/3 and 13/84 + 42/84 = 55/84.
- **Range of validity, read in Bourgain's §5 (Theorem 6):**
  - (13/84+ε, 55/84+ε) is an exponent pair in the Graham–Kolesnik sense.
  - The text treats M ≤ √T as the principal case of (5.1), α = log M/log T ∈ (0, ½]. It then extends to √T < M ≤ T ("one will at least not have M > T").
  - So the bound is valid for every R ≥ D, including R ≫ D². At large R it is weak, and the trivial bound takes over. My bookkeeping takes the minimum.
  - At the binding point, T_{D*} = 2D* exactly (because T = X + D and D* = X), so R = D².
- van der Corput's AB(0,1) = (1/6, 2/3) is classical. I did not read Graham–Kolesnik.

**Bound (3), moments.**
- The Mellin step is correct: the pole residue D^{1+iπt} w̃(1+iπt) is ≪ D R^{−B}.
- Minkowski in L^A[R, 2R]: for |v| ≤ R/2, |v − πt| ≍ R; the tail |v| > R/2 is negligible by convexity and the decay of w̃. This gives ‖S‖_{L^A[R,2R]} ≪ D^{1/2}R^{M(A)/A+ε}.
- Hölder with p = A/2, q = A/(A−2), and |U|^{2q} ≤ K^{2q−2}|U|², gives exactly D R^{2M/A} K^{1+2/A} (R + U/Δ_par)^{1−2/A}. Checked.

**The moment inputs, read in Trudgian–Yang arXiv:2306.05599v3.**
- §2.1 table: M(A) ≤ 2 + 3(A−12)/22 on 12 ≤ A < 178/13. Its endpoint value is 29/13. At A = 178/13 itself, convexity of M (Hölder) gives ≤ 29/13 + ε.
- **Thm 2.2 at A = 14:**
  - Lower piece: (16A+35)/114 on [866/65, 14), whose limit is 259/114.
  - Second piece: (176677·14 + 358428)/1246476 = 259/114 exactly, valid at A = 14.
  - So M(14) ≤ 259/114 is stated directly. The file's "continuity as A → 14⁻" is unnecessary.
- M(12) = 2 (Heath-Brown) is taken from TY's table. I did not read the primary paper.

## 4. Fixed points recomputed from my own derivation. HOLDS

**Derivation.**
- Binding configuration: r = (3−5h)/2 and β → (2−h)(1−r).
- Put X := (2−h)r − h. Since M = U^{h−D} and C_max − 2r = h + X, the condition max_D (h−D) + min(2r, E(D)) ≤ C_max is equivalent to E(X) ≤ 2r. This is because E has slope ≥ 1, so (h−D) + E is nondecreasing.
- Pre-kink, T_D = X + D.
- Elementary, E = 2D + r: 2X ≤ r, giving 10h² − 25h + 9 = 0.
- Pair, E = D + 2kT + r: (1+4k)X ≤ r.
  - k = 1/6: 25h² − 60h + 21 = 0.
  - k = 13/84: 170h² − 405h + 141 = 0.
- Moment: (1+2a)X ≤ (1−b)r, with a = 2(M−1)/A and b = 2/A.
  - HB: 40h² − 95h + 33 = 0.
  - Ivić: 605h² − 1435h + 498 = 0.
  - TY: 1360h² − 3225h + 1119 = 0.
- Every root equals the claimed closed form. The sympy symbolic equality returned True for all except HB, where the check printed False only because the coefficients came out as floats ([13.33, −31.67, 11] = (40, −95, 33)/3); the root and decimals agree. Decimals: 0.436058970, 0.425403331, 0.423394197, 0.422544936, 0.422184816, 0.422117593.

**Side conditions at the TY rung.**
- D* = 0.2796 < kink 0.2983.
- T(D*) = 0.5592 > 1 − d = r = 0.4447.
- D* > r/2 = 0.2224, so the deep bound really beats the elementary one.

**Lemma A threshold.**
- Over all σ (200k-point grid plus left limits at every Table 1 boundary), μ(h) = (3/2)(1−h) with argmax σ* = (3/2)(1−h) at every rung tested. h = 0.4221 gives σ* = 0.8668 ∈ [4/5, 7/8).
- The runner-up (σ < 0.84) is 0.845 at h = 0.4221 (gap 0.022), and 0.841 at h = 0.436 (gap 0.005).
- **F8.** With Ingham's 3/(2−σ) alone below 4/5, the sup is 0.889 at σ = 4/5, above the target. With Ingham + Guth–Maynard 15/(3+5σ) on [7/10, 4/5) + Ivić from 4/5, the sup returns to σ*. So **Guth–Maynard is genuinely needed in Lemma A**, and the claim "uses only GT Thm 1.2 and Ivić" is false as a dependency statement. Ivić's own range σ ≥ 4/5 suffices; the Bourgain extension is not needed.

## 5. Lemma A as restated in the version reviewed. FAILS AS WRITTEN, FIXABLE (F4)

**What the file says.** For y ∈ I_c it uses the subinterval (y, y + y^h/16]. It then claims that if c is bad (fewer than G/(8 log Y) primes in (c+G/2, c+G]), every such subinterval has fewer than ½(y^h/16)/log y primes.

**Why that fails.** That is a non sequitur. The expected count in the subinterval is only about G/(16 log Y), so all fewer-than-G/(8 log Y) primes of the window may sit inside it, and it is then not deficient.

**Fix.** Use the earlier version (for the rung 0.4537): subinterval length 7G/16, so that (y, y+7G/16] ⊂ (c+G/2, c+G] for y ∈ [c+G/2, c+G/2+G/16).
- Badness then gives a deficit of at least (7/16 − 2/16)G, which is 5/7 of the expected count.
- Add the window-length bridge F1 (tiling with θ′ = θ − η). It needs μ to be left-continuous at h; here μ = (3/2)(1−h) is smooth there.
- The exponent is unchanged.

## 6. Check-by-check table

| # | item | status |
|---|---|---|
| 1 | one-step dynamics; u′ = u + u²/m; D′ = D(x−u); log D/log S → h | HOLDS |
| 2 | Lemma A as restated (subinterval y^h/16) | FAILS as written; FIXABLE (F4 + F1) |
| 3 | μ(h) = (3/2)(1−h) on the rung range, sup over all σ | HOLDS (needs Guth–Maynard as well: F8) |
| 4 | Lemma 5.1 (a ≥ 1, a/d ∈ [1/5,5], error ΔG²/(dU²) + G/U, C₀ = 2+o(1)) | HOLDS (algebraic and numerical) |
| 5 | one m′ per m; min-gap d ≤ G/M; C_off ≤ K² + Σ2M P_M; P_M ≤ Σ_{D≤G/M} E(D) | HOLDS (15 brute-force runs incl. adversarial) |
| 6 | elementary E(D) ≤ KD²(1 + Cε_D U/Δ_par) | HOLDS |
| 7 | extraction ≥ N²/(N+C); same-parent pairs never within Δ_n | HOLDS |
| 8 | Fourier majorant, Montgomery–Vaughan, region 1 | HOLDS |
| 9 | region 2 bound D/\|t\| on 1 ≤ \|t\| < D | FIXABLE (F7) |
| 10 | Bound (2): identity, ℓ = k + ½, validity for R ≫ D² | HOLDS (Bourgain Thm 6 / §5 read) |
| 11 | Bound (3): Mellin, Minkowski, Hölder | HOLDS |
| 12 | moment inputs M(12), M(178/13), M(14) | HOLDS: TY read for 178/13 and 14; M(12) only via TY's table |
| 13 | spacing term past the kink | HOLDS (dominated by 2D + r since d ≥ h; not in the file) |
| 14 | zero slack at tight packing | FIXABLE (F5): take β < (2−h)(1−r); uniform margin ≈ 1.7·10⁻³ at h* + 10⁻³ |
| 15 | logarithmic and U^ε losses | HOLDS given F5 (fixed parameters, no accumulation) |
| 16 | the six fixed points and quadratics | HOLDS (exact) |
| 17 | generation-0 seeding (d₁ = 0.556, K₁ ≥ V₁^{0.4449}) | FAILS as written (packing allows ≤ V₁^{0.444}); FIXABLE (F6) |
| 18 | "only GT Thm 1.2 + Ivić" | FAILS as a statement; FIXABLE (F8, wording) |

## 7. Required fixes

- **F4. Lemma A window.** Restore the 7G/16 subinterval (§5) and add F1.
- **F5. Strict packing.** Choose β = (2−h)(1−r) − η′ and r > (3−5h)/2 strictly, with η′ ≪ η. Replace the "strict margins" list: as stated, it is inconsistent with the file's own tight β, where the CS margin is exactly 0. Valid example at the TY rung, h = h* + 10⁻³: (r, β) = (0.4440, 0.8720), all margins ≥ 1.7·10⁻³.
- **F6. Seeding.**
  - The seed children span a range of length ≍ V₁. Spacing V₁^{0.556} therefore allows at most V₁^{0.444} < V₁^{0.4449}.
  - Instead, thin to spacing V₁^{d₁} with β/(2−h) ≤ d₁ and r₁ + d₁ < 1, for example (r₁, d₁) = (0.4445, 0.5530) at the TY rung. This is available because the natural spacing is V₁^{0.4615} and the natural count is V₁^{0.538}.
  - Then check generation 1 → 2 with these (the analogue of F3).
- **F7. Region-2 split.** Split at |t| = D/8, and treat [D/8, D] by the second-derivative test or as R ≍ D.
- **F8. Dependency statement.** Lemma A needs Ingham + Guth–Maynard on σ < 4/5 and Ivić on σ ≥ 4/5. Correct the "only" claim in the statement of the theorem.
- **F9 (citations).**
  - Cite TY Thm 2.2 at A = 14 directly (its second piece) rather than via continuity.
  - Cite M(178/13) ≤ 29/13 as the endpoint of the 2 + 3(A−12)/22 piece plus convexity. (TY Thm 2.2 gives the better 2.2287 there.)
- **F1 (carry-over).** The window-length bridge for GT's E_δ(X, θ). F2 is moot except at the seed, since h is fixed.
- **Recommended.** Add the past-kink spacing remark (§1(c)), and fix the typography of Lemma 5.1 step 5.

**Side lead, not part of the claim.** The moment rung is not optimised over A; further TY Thm 2.2 pieces may lower it slightly. That would need its own check.

## 8. Sources

**Read in part (pdftotext):**
- **Bourgain, arXiv:1408.5794v2:** the abstract, (0.5), (3.13), (3.19), and **§5 with Theorem 6 in full**. That section covers M > √T and partial intervals.
- **Trudgian–Yang, arXiv:2306.05599v3:**
  - §2.1 in full: the M(A) table, Thm 2.1, and **Thm 2.2 (all pieces up to A ≈ 53.5)**;
  - §5.1 and the start of §5.2: the proof route via Ivić's Lemma 5.1 [Ivi03 Thm 8.2].

**Not read:**
- the primary papers of Heath-Brown 1978 (12th moment) and Ivić (book, Thm 11.4 and §8). I used them secondhand, via the TY table and an earlier transcription of GT Table 1 (checked against GT by the referees of the rung 0.4537);
- Graham–Kolesnik and Montgomery–Vaughan (standard; used as stated);
- the Gafni–Tao paper this round (relied on an earlier referee's reading for Thm 1.2's statement).

**Also read:** the version reviewed, the write-ups of the rungs 0.4537 and 0.4645 (in part), one review of the rung 0.4537, and a transcription of GT Table 1.

**Not read:** Referee A's report; `gap-ladder/NOTE.md` (not needed). No search for Erdős #307 solutions.
