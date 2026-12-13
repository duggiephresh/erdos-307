# Referee B on the conditional rung G(5/16 + eps) under RH

Independent referee report (Referee B) on an earlier version of the proof of C94, written without reading Referee A. The repairs it asks for are applied in `../../../gap-ladder/NOTE-2.md` (§§3–7). The report is kept as written, apart from script names and a few phrases. Section and lemma numbers are those of the version reviewed (see the header of `../referee-a/REVIEW.md` for the correspondence); d there is the spacing exponent, written s in the note. Lemma A in the note is `NOTE.md` Lemma A (fixed length 7G/16), one of the repairs offered in issue 1.

Date: 2026-12-05. Adversarial read plus brute-force collision counts and an exact rational margin check.

## Verdict: ACCEPT WITH FIXES

I could not break the result. The super-linear regime (beta > 1) is handled correctly: nothing in Lemma 3.1 or Lemma 4.1 needs Delta <= U, and the brute-force counts stay below the Lemma 4.1 bound for every parent geometry I tried, including an adversarial one. Two things must be fixed before the write-up is clean. The constants in Lemma A are wrong as written, though the fix is easy (issue 1). The perturbation as printed uses beta1 = 1 - eta, which is outside the proof's own lemmas, and the printed audit numbers come from that variant. The proof's own parenthetical alternative, beta1 = 1, works with every margin strictly positive (issue 2). Nothing is fatal.

## Issues

**1. FIXABLE: Lemma A, a bad window does not force a deficit on the stated subinterval.**
A bad c has fewer than G/(8 log Y) primes in (c+G/2, c+G]. So for y in I_c, psi(y+H) - psi(y) <= (G/8)(1+o(1)). But H = y^h/16 lies in [G/16, 2^h G/16], which is *below* G/8. The bound from badness is above the expected value H, so there is no deficit at all on the subinterval. The step "|psi(y+H) - psi(y) - H| >> G" therefore fails as written.
*Fix:* use a fixed H = 3G/8 and y in [c+G/2, c+5G/8]. Then (y, y+H] lies inside (c+G/2, c+G], psi(y+H) - psi(y) <= G/8 + o(G), and the deficit is at least G/4 - o(G) on a set of measure G/8. Disjointness needs spacing >= 5G/8, which holds because d >= h. Use the RH mean-square bound with fixed H, ∫_Y^{2Y} |psi(y+H) - psi(y) - H|^2 dy << H Y log^2 Y. The conclusion #bad << Y^{1-2h+eps} is unchanged.

**2. FIXABLE: the perturbation as printed violates beta >= 1, and the printed audit numbers come from that variant.**
Section 5 sets beta1 = 1 - eta. Lemmas 3.1 and 4.1 are proved only for beta >= 1: step 3 of Lemma 3.1 uses |u - u'| <= U <= Delta. Section 6, note 1, itself says that beta1 < 1 brings in the G/U curvature floor. The printed figure LemA_2 = +1.84e-4 matches the beta1 = 1 - eta recursion exactly; my recomputation gives +1.83987e-4. So the "10,001-point audit" applied the lemmas outside their hypotheses.
*Fix:* keep beta1 = 1 (the proof's parenthetical option). Exact fractions at eta = 1e-4, with h1 = 1/3+eta, beta1 = 1, h2 = 3/10+2eta, beta2 = 11/10-2eta, r0 = 6/17-2eta, d0 = 11/17-2eta:
- Step 1: C = 12/17 + 3eta. r1 = min((2/3-5eta)/(5/3-eta), (2/3-eta)/(5/3-eta)) = 0.399724. d1 = 0.600036.
- Step 2: C = 0.800088. r0' = 0.352842. d0' = 0.647017. tau = 0.312663.
- Margins, all > 0:
  - LemA_1 = +1.961e-2
  - **LemA_2 = +1.240e-4** (not 1.84e-4)
  - r0-close = +1.003e-4
  - d0-close = +1.585e-4
  - Disj_1 (d0 - h1) = +0.3134
  - Disj_2 (d1 - h2) = +0.2998
  - r <= 1 - d: +4.0e-4 (step 1) and +2.4e-4 (step 2)
  - Lemma 4.1 hypothesis 1 - d <= 2 - beta - h: +0.313 and +0.200
  - beta + 2h < 2: +0.333 and +0.300
  - same-parent separation 2 - 2h > beta: +0.333 and +0.300
  - same-m cross-parent separation 1 + d - h > beta: +0.313 and +0.200
  - beta >= 1: 0 (step 1, allowed) and +0.0998 (step 2)

  (Even with beta1 = 1 - eta and the curvature floor added at D in [h1 - eta, h1], the floor term is r0 + 3h1 - d0 = 12/17 + 3eta. That gives exactly the same r1 as the beta1 = 1 case, so the variant would also survive. But beta1 = 1 is the clean choice.)

**3. MINOR: Lemma A's prime-power remark is false as written.** "O(Y^{1/2}) = o(G/log Y)" fails because G = Y^h with h < 1/2. The correct local bound is that prime powers p^k (k >= 2) in a window of length G < Y^{1/2} contribute O(log^2 Y), which is o(G).

**4. MINOR: Lemma 4.1, middle t-range.** The bound |S_D^sm(t)| << D/|t| on [1, D) is not literally the right statement near |t| ~ D. It makes no difference: the Lindelöf bound D^{1/2} |t|^eps holds for all |t| >= 1, and on [1, D) it gives eps_D D (D + U/Delta_par) K <= DK + E_spac, because eps_D D = Delta G^2/U^2 < 1. Poisson summation actually gives |S| << D|t|^{-B} for |t| <= D/4.

**5. MINOR: Lemma 4.1's hypothesis (T_D >= U/Delta_par at D = G, i.e. 1 - d <= 2 - beta - h) is never used** in the proof. It holds anyway, with margins 0.31 and 0.20.

**6. MINOR: Seeding, the phrase "greedily thinning" needs one line of justification.** RH does not put a prime in every m-window of length u0^{0.106}, which is what one cell at spacing V1^{11/17} corresponds to. Use Cauchy–Schwarz instead: count collisions over all integer m. Each m has about u0^{0.106} partners within L = V1^{11/17}, so N^2/C ≈ V1^{6/17}/log^2. That is enough, with room to spare against r0 = 6/17 - 2eta.

**7. MINOR: tightness to note.** At the exact fixed point, Lemma A holds only with equality in step 2 (r1 = 1 - 2h2), and r = 1 - d holds with equality in both steps (tight packing, where Montgomery–Vaughan meets the trivial K^2 bound on |t| <= 1). The perturbation supplies the strict slack. The statement "Lemma A: r1 = 2/5 = 1 - 2h2" should be flagged as borderline in the text, not presented as satisfied.

## Attack-plan results

**1. Super-linear beta > 1.** No hidden assumption that Delta <= U:
- Lemma 3.1 step 3 uses only |u - u'| <= U <= Delta, so beta >= 1 is what *helps*.
- Same-parent collisions with m != m' are impossible, because their separation U^{2-2h} exceeds Delta when beta < 2 - 2h.
- Equal-m collisions across parents are impossible, because their separation is about U^{1+d-h}, and 1 + d - h > beta in both steps.
- eps_D <= U^{beta+2h-2} = o(1) always.
- The packing is consistent: capacity U^{2-h-beta} = U^{0.6} in step 2 (V-exponent 6/17) equals the distinct-children count G^2 = U^{0.6} from N^2/C with C ≈ K^2. The raw child count KG = U^{0.7} exceeds both.
- In both steps beta + 3h - 2 = 0 and r = 1 - d, so the spacing term equals K^2 exactly. That term matches the random heuristic K^2 G^3 Delta / U^2.

**2. Brute force** (two scripts, not kept). Children are u + u^2/m for every integer m in (G/2, G]. C_off counts ordered pairs from different parents that lie within Delta. Ratio = C_off / max(KG, K^2, T3).

Parent families:
- ap: arithmetic progression
- jit: arithmetic progression with jitter
- geo: geometric progression
- sqrt: u^2 in arithmetic progression, so (u'/u)^2 = j'/j is exactly rational. This is the adversarial case, because whole families of m collide exactly.

Step 2 parameters (h = 0.3, beta = 1.1, spacing U^0.6, K about U^0.4):

| U | fam | K | G | C_off | KG | K^2 | ratio |
|---|---|---|---|---|---|---|---|
| 1e7 | ap | 630 | 63 | 42,702 | 39,690 | 396,900 | 0.107 |
| 1e8 | ap | 1584 | 126 | 270,168 | 199,584 | 2,509,056 | 0.108 |
| 1e9 | ap | 3981 | 251 | 1,711,264 | 999,231 | 15,848,361 | 0.108 |
| 1e9 | jit | 3981 | 251 | 1,709,888 | 999,231 | 15,848,361 | 0.108 |
| 1e9 | geo | 2760 | 251 | 911,032 | 692,760 | 7,617,600 | 0.083 |
| 1e7 / 1e8 / 1e9 | sqrt | 471 / 1188 / 2985 | 63 / 126 / 251 | 44,096 / 276,506 / 1,703,554 | | | 0.148 / 0.147 / 0.143 |

Step 1 parameters (h = 1/3, beta = 1, spacing U^{11/17}, K about U^{6/17}):

| U | fam | K | G | C_off | C/KG | C/K^2 | ratio |
|---|---|---|---|---|---|---|---|
| 1e9 | ap | 1501 | 500 | 240,918 | 0.32 | 0.107 | 0.107 |
| 1e11 | ap | 7626 | 2321 | 6,399,838 | 0.362 | 0.110 | 0.110 |
| 1e7 | sqrt | 219 | 108 | 37,786 | 1.60 | 0.79 | 0.584 |
| 1e8 | sqrt | 498 | 232 | 213,464 | 1.85 | 0.86 | 0.644 |
| 1e9 | sqrt | 1125 | 500 | 1,193,604 | 2.12 | 0.94 | 0.707 |
| 1e10 | sqrt | 2535 | 1077 | 6,512,948 | 2.39 | 1.01 | 0.759 |
| 3e10 | sqrt | 3738 | 1554 | 14,596,872 | 2.51 | 1.05 | 0.783 |
| 1e11 | sqrt | 5718 | 2321 | 35,226,932 | 2.65 | 1.08 | 0.808 |

Stress runs with beta raised so that T3 dominates (h = 0.3 with beta = 1.3, and h = 0.25 with beta = 1.45; U = 1e8 and 1e9): C_off/T3 = 0.108 (ap) and 0.076 (sqrt), flat in U.

Reading:
- Same-parent collisions: 0 in every run, as predicted.
- Every ratio is below 1.
- The only growth is in the sqrt family at step-1 parameters. There C/KG rises by about 0.27 per decade of U, which is linear in log U. That is the expected sum-of-gcd log factor and sits inside the U^eps allowance; it is not a power loss.
- Lemma 3.1 checked on every consecutive collision pair (U <= 1e8): a >= 1 always. max |log(u'/u) - (1/2) log(a/d)| / eps_d = 0.63, so C0 about 1 suffices; in the sqrt family the deviation is essentially exact, about 1e-11.

**3. Lemma A.** The constants fail as written; see issue 1. The fix is routine, and the RH mean-square input is standard.

**4. Fixed point and perturbation.** All exact; see issue 2 (script not kept). The ratio (h1 + (2 - h1) h2)/(3 - h1) = 5/16 checks. The S and D exponent sums in Section 1 check. Per-step U^eps losses are absorbed by the fixed eta-margins, because V_n grows doubly exponentially, and thinning resets r to r0 every cycle, so nothing drifts.

**5. Section 6 optimality.** Two searches over period-2 cycles inside the proof's own recursion (beta >= 1, beta + 2h < 2, Lemma A strict, r <= 1 - d, Lemma 4.1 hypothesis; scripts not kept):
- Coarse grid (step 0.005): best tau = 0.31373.
- 300k-point random search: best tau = 0.31300, at (h1, beta1, h2, beta2) ≈ (0.327, 1.014, 0.305, 1.092).

Neither went below 5/16; both approach it from above. That is consistent with Section 6. I see no easy improvement and no inconsistency, except that Section 6's own note 1 contradicts the beta1 = 1 - eta choice in Section 5 (issue 2).
