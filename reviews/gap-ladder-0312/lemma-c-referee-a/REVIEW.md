# Lemma C Referee A (hostile): Lemma C and Corollary C1 of the draft, Sec. 4.2 (2026-12-12)

Independent referee report (Lemma C Referee A) on Lemma C and Corollary C1 as stated in the earlier single-author
draft of NOTE-3 (see `../lock-referee-a/`). The repairs it asks for are applied in `../../../gap-ladder/NOTE-3.md` (§3):
the integrality of the differences d_i, a_i is stated (Issue 1), the size condition is explicit, (3.1) with
5ΔG³/U² ≤ 1/2 (Issue 2), partner uniqueness is part of Lemma C (Issue 3), and the constants are tightened to 9, 180
and 18 (Issue 4). The report is kept as written, apart from paths, script names (the referee's scripts are not kept)
and a few phrases. Correspondence as in the header of `../lock-referee-a/REVIEW.md`; "20 Delta G^3/U^2 <= 1/2" is the
draft's size condition.

Referee LC-A, 2026-12-12. Independent pass. I re-derived the proof from the statement before reading other referees' remarks on Lemma C (lock Referee B, Sec. 4). I read the draft, the 5/16 proof (Sec. 1, 3, 4), the reports of C2 Referees A and B and of lock Referee B.
Labels: PROVED / COMPUTED / HEURISTIC.
Files (my own): an exact sympy evaluation of the optimum and every hypothesis, and an exact-Fraction stress test of the dichotomy, including the curved regime. A first version that tested collisions at the Delta level was uninformative, because at the lemma's tolerance random pairs give almost no triples.

## 0. Verdict

**ACCEPT WITH FIXES.** All fixes are statement-level or constants. None costs exponent.

- Lemma C is correct (PROVED, re-derived line by line below). So is Cor C1. Every constant (5, 33, 660, 34, 68) is valid and conservative.
- The lemma holds verbatim in the clustered setting of C2 Referee B.
- tau\* = (87 - sqrt 801)/188 = 0.3122237053 survives unchanged. My exact recomputation reproduces it, with every Lemma C / C1 hypothesis strictly satisfied at the optimum.
- One minor numerical slip, in C2 Referee B's report, not in the draft. The feasible beta_A range there is overstated. It does not affect tau (Issue 5).

## 1. Line-by-line re-derivation of Lemma C

Notation: c(u, X) = u + u^2/m with m = X - u, and delta = u' - u.

**What is assumed about parents and children.** This is the point the statement leaves implicit.
- Parents u = MB/D are **rationals**, not integers or primes (the 5/16 proof, Sec. 1).
- Children come from **integer** (prime) X. So every m lies in -u + Z, and every m' lies in -u' + Z.
- Lemma C uses only the following:
  - u, u' in [U, 2U], so |delta| <= U;
  - delta ≠ 0;
  - m, m' in (G/2, G];
  - integrality of the differences d_i = m_{i+1} - m_i and a_i = m'_{i+1} - m'_i.
- Parent spacing and primality are **not** used.
- All of these hold in the clustered setting, which only restricts which u's are kept. Clustering also gives |delta| <= U^l, and that only helps.

**(a) Partner map (PROVED).**
- Collision: c(u, X) - c(u', X') = e with |e| <= Delta. This gives u'^2/m' = u^2/m - delta - e. The sign agrees with the draft.
- With y0 = u^2/m - delta: Phi(m) = u'^2/y0 = u'^2 m/(u^2 - delta m). Correct.
- m' - Phi(m) = u'^2 e/(y' y0), where y' = u'^2/m'. So |m' - Phi| = |e| m'/y0 <= Delta G/(U^2/G - U) = (1 + O(G/U)) Delta G^2/U^2.
- So eta0 = 5 Delta G^2/U^2 holds with room. The true constant is 1 + o(1); lock Referee B's 4 is also safe.
- Needed: G = o(U), i.e. h < 1.

**(b) Partner uniqueness (PROVED, implicit in the draft).**
- Two partners of the same m differ by a nonzero integer, but both lie within eta0 of Phi(m). That needs eta0 >= 1/2, and eta0 = o(1) because beta + 2h < 2.
- Two m's with the same m' differ in c by >= U^2/G^2 >> 2 Delta.
- So k(u, u') is well defined, and C_off is the sum of k over pairs.

**(c) Curvature (PROVED).**
- Phi' = u'^2 u^2/(u^2 - delta m)^2, and Phi'' = 2 delta u^2 u'^2/(u^2 - delta m)^3. Correct.
- |delta m| <= UG gives |u^2 - delta m| = u^2 (1 + O(G/U)). So |Phi''| = 2|delta| u'^2/u^4 (1 + O(G/U)), which lies in [|delta|/(8U^2), 8|delta|/U^2] (1 + O(G/U)).
- So the draft's [1/33, 33] is valid once the O(G/U) factor is below 4. Phi'' has constant sign on the window, so the mean-value forms below are legitimate.

**(d) Case (i), collinear (PROVED).**
- a1/d1 = a2/d2 means the three points (m_i, m'_i) are collinear.
- The chord of Phi through m1 and m3 is within eta0 of the m'-chord, which passes through m'_2. And |Phi(m2) - m'_2| <= eta0.
- So |Phi(m2) - chord| <= 2 eta0. By linear interpolation that deviation is (1/2)|Phi''(xi)| d1 d2.
- Hence d1 d2 <= 4 eta0 · 33 U^2/|delta| = 660 Delta G^2/|delta|. The constant is exact as written: 2 · 2 · 5 · 33 = 660.

**(e) Case (ii), curved (PROVED).**
- a2 d1 - a1 d2 is a nonzero **integer** (this is where integrality enters). So |a2/d2 - a1/d1| >= 1/(d1 d2).
- a_i/d_i = Phi[m_i, m_{i+1}] + O(2 eta0/d_i), and Phi[m2, m3] - Phi[m1, m2] = (d1 + d2) Phi''(xi)/2.
- Multiplying by d1 d2: 1 <= (33/2)|delta| d1 d2 (d1 + d2)/U^2 + 2 eta0 (d1 + d2).
- d1 + d2 < G/2, so the last term is < eta0 G, which the draft bounds generously by 4 eta0 G = 20 Delta G^3/U^2.
- With that term <= 1/2: d1 d2 (d1 + d2) >= U^2/(33|delta|) >= U^2/(34|delta|). Correct.
- The proof really needs only eta0 G <= 1/2, i.e. 5 Delta G^3/U^2 <= 1/2. The draft's form is 4 times stronger than necessary.

**(f) Dichotomy and g\* (PROVED).** The cases are exhaustive. d1 d2 (d1 + d2) <= 2 max(d1, d2)^3, so in case (ii) max(d1, d2) >= (U^2/(68|delta|))^(1/3) = g\*. The exponent 1/3 is right.

## 2. Corollary C1 (PROVED)

- Label the k - 1 consecutive gaps small (<= S), medium (S < g < g\*) or huge (>= g\*), with S^2 = 660 Delta G^2/|delta|.
- Two adjacent gaps both > S would have d1 d2 > S^2. That rules out case (i), so by (ii) the larger one is >= g\*.
- So a medium gap's right neighbour is small or huge, or the medium gap is the last one. The map is injective: #medium <= #small + #huge + 1.
- The huge gaps sum to < G/2, so #huge <= G/(2 g\*).
- Hence k <= 2 + 2 #small + G/g\*. The draft's 2G/g\* is a factor 2 weaker, and fine.
- **Exponents.** S ≍ G (Delta/|delta|)^(1/2). G/g\* = G (68|delta|/U^2)^(1/3). Summed over a dyadic class |delta| in [L, 2L), this gives K^2 G (136 L/U^2)^(1/3), matching C2 and the clustered T2b.
- **No log and no U^eps is lost in C1.** The constants are absolute.
- **Uniformity.** The bound holds uniformly over all pairs with delta ≠ 0, |delta| <= U, for every U above an explicit U0. U0 depends only on (h, beta) through 20 Delta G^3/U^2 <= 1/2, eta0 < 1/2 and G/U small. Near pairs (|delta| <= Delta) are covered as well: there S >= G, so every gap is small and C1 is just k <= 2 + 2(k - 1)-type bookkeeping. C2 routes near pairs through Lemma 3.1 anyway.

## 3. Stress test (COMPUTED, my stress test)

Earlier checks never exercised branch (ii) inside the lemma's range: the draft's numerical check saw only collinear triples, and lock Referee B's lattice hunt found curved triples only at 20 Delta G^3/U^2 >= 252.

I tested the proof's logic directly. A collision is defined as an integer X' with |m' - Phi(m)| <= eta. The parents are random rationals (denominator 9973). Every triple of collisions of each pair, not just consecutive ones, was checked in exact Fractions. Tolerance is measured as eta·G, where eta·G = 1/8 is exactly the draft's hypothesis 20 Delta G^3/U^2 = 1/2.

| U, h | eta·G = 1/8 (lemma) | 1/2 (proof's sharp edge) | 2 | 8 |
|---|---|---|---|---|
| 1e6, 0.40 | 43 triples, 0 curved, 0 violations | 1487, 0 curved, 0 viol. | 527 curved, 526 violate (ii) | 344490 curved, all but 436 violate (ii) |
| 1e8, 0.34 | 38, 0 curved, 0 viol. | 7013, 0 curved, 0 viol. | 540 curved, 540 violate | 343780, all violate |
| 1e9, 0.36 | 1, 0 viol. | 749, 0 curved, 0 viol. | 234, all violate | 174806, all violate |

- (i) is never violated: max d1 d2/bound = 3.2e-3.
- C1 is never violated, even far outside the range: max k/bound = 0.499.
- Partners are always unique.

Reading:
- Inside the range, every triple is collinear. This agrees with lock Referee B.
- Curved triples appear, and break (ii), exactly once eta·G passes the proof's real threshold, somewhere in (1/2, 2]. So the hypothesis is **necessary up to a constant**, and the draft's stated form has a factor-4 safety margin.
- C1's G/g\* term is a worst-case bound that is never populated. That is HEURISTIC evidence that the true single-collision cost is even smaller.

## 4. Hypotheses at the optimum (COMPUTED exactly; sympy, limit point with margins -> 0)

The optimum, re-derived from the active set (diag at A, Lemma C at A, K^2 at A, Lemma A at B, K^2 = T3 at B with beta_B = 1):
- x\* = (31 - sqrt 801)/8 = 0.337257075;
- e = 3x\* - 1 = 0.011771226;
- r_A = 4x\* - 1 = 0.349028302, r_c = x\*;
- r_B = 2x\*/(2 - x\*) = 0.405663522;
- y\* = 0.297168239.

The closure r_A = 2y/(2 - y) holds **exactly (symbolic 0)**. tau\* = (87 - sqrt 801)/188 = 0.3122237053, exactly, so 5/16 - tau\* = 2.7629e-4.

Feasible beta_A, from all beta_A-dependent constraints:
- **[0.807829, 0.825486]** with T4 as stated in C2 (L <= U);
- [0.807829, 0.837257] with the clustered T4.

The lower end comes from T3 at step B; the upper end from T4.

Lemma C / C1 hypotheses at step A (all strict):
- **beta + 3h < 2:** slack 0.1804 to 0.1627 across the beta_A interval.
- **Explicit U0 (20 Delta G^3/U^2 <= 1/2):** holds for U >= 7.6e8 (at beta_A = 0.8078) to 7.0e9 (at beta_A = 0.8255). The scales V_n grow doubly exponentially, so this is eventually true.
- **beta + 2h < 2** (eta0 = o(1), partner uniqueness): slack 0.50.
- **Far classes exist:** l = 0.98823 > beta_A.
- **The cluster fits** (r_c + d_A <= l): +0.0637.
- **Sizes:** S ≍ U^0.247 to U^0.256 < G = U^0.337. g\* ≍ G exactly, because e = 3x - 1, so G/g\* -> 136^(1/3) = 5.14, a constant. The Lemma C term is therefore K_c^2 · O(1), consistent with its being an active (binding) cap.
- Lemma C is used only at step A. Step B (beta_B = 1) uses Lemma 4.1 / Lemma 3.1, where |u - u'| <= U = Delta holds at equality, which is allowed.

## 5. Issues

| # | severity | issue | fix | exponent cost |
|---|---|---|---|---|
| 1 | MINOR (statement) | The integrality of d_i and a_i (m in -u + Z, m' in -u' + Z) is essential to (ii) but not stated. Parents are rationals, not integers. | Add: "m = X - u, m' = X' - u' with X, X' integers (the primes added)". | none |
| 2 | MINOR (statement) | "U >= U_0(h, beta)" is vague. | Write it explicitly as (a) 20 Delta G^3/U^2 <= 1/2 (in fact 5 Delta G^3/U^2 <= 1/2 suffices); (b) eta0 < 1/2; (c) G/U small enough for the 33-bounds. This agrees with lock Referee B and C2 Referee A. | none |
| 3 | MINOR | Partner uniqueness (one m' per m) is used to equate C_off with the sum of k, but it is not stated in Lemma C. | One line: it follows from eta0 < 1/2 and integrality. | none |
| 4 | COSMETIC | The constants are loose: eta0 = (1 + o(1)) Delta G^2/U^2; \|Phi''\| is within a factor 8 of \|delta\|/U^2; C1 holds with G/g\* in place of 2G/g\*. | Optional. | none (o(1) in exponents) |
| 5 | INFORMATIONAL (C2 Referee B, not the draft) | C2 Referee B's row 9 says beta_A can be anywhere in [0.808, 0.868] "with T4 as stated". With T4 = 3h + beta/2 + r_c - 1/2 - d_A <= 2 r_c, I get beta_A <= 1 + 2 d_A - 4x = 0.825486. The interval is [0.80783, 0.82549]: narrower, but nonempty. Both referees' witness cycles (beta_A = 0.80782 and 0.82002) lie inside it. | Correct the range. | none (tau does not depend on beta_A) |

I found no gap in the dichotomy, the curvature estimate, the gap-counting injection, or the exponents of S and g\*.

## 6. Final status of tau\*

- **tau\* = (87 - sqrt 801)/188 = 0.3122237053 survives**, at the same value. No repair costs exponent.
- Lemma C and Cor C1 are now PROVED by a second, independent pass. They hold in the clustered setting with the hypotheses strictly satisfied at the optimum (beta + 3h < 2 with slack >= 0.163).
- What remains single- or double-checked elsewhere:
  - Prop C2's small-gap part, re-derived by C2 Referee A only;
  - Lemma 4.1 / Lemma A, inherited from the 5/16 proof.

  The G(tau\* + eps) claim under RH is conditional on those.
- Confidence:
  - 97% that Lemma C and C1 are correct as fixed;
  - 85% for the full chain to 0.31222, the residual being C2's Fourier part and the inherited lemmas.
