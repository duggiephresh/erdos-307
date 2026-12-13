# Referee B (adversarial): the draft of the lock and of Lemma C (2026-12-11)

Independent referee report (Referee B) on the same earlier single-author draft of NOTE-3 as `../lock-referee-a/`,
written without reading Referee A. Its principal finding, that clustering the parents before a step breaks the
draft's Corollary C3 and gives a period-2 cycle below 5/16, is the origin of Theorem 6; the repairs it asks for are
applied in `../../../gap-ladder/NOTE-3.md` (§§3, 5, 7, 8.2). The report is kept as written, apart from paths, script
names (the referee's scripts are not kept) and a few phrases. Correspondence as in the header of
`../lock-referee-a/REVIEW.md`; in addition err20 := 20ΔG³/U², the draft's form of the size condition, which is
(3.1), 5ΔG³/U² ≤ 1/2, in the note; the "hand-built cycle" (x = 1/3 + 0.0035) is not used in the note, whose cycle is
the optimum (§6) with the closed form found by C2 Referee B (`../c2-referee-b/`). The proposition C2 used here was
refereed separately (`../c2-referee-a/`, `../c2-referee-b/`).

Referee B, 2026-12-11. Independent of referee A (A's report not read). Labels: PROVED / COMPUTED / HEURISTIC.
Scripts and outputs: my own (listed in Sec. 7).

## 0. Answer (5 lines)

1. Verdict: **ACCEPT WITH FIXES for Theorem L, the beta < 1 audit, the refutation of the 3/10 proposal, Lemma C and the kappa threshold. REJECT Corollary C3** and the draft's verdict "no improvement; 5/16 stands under the present lemmas".
2. Theorem L (the lock) holds. I re-proved the pairing inequality and checked its error terms. I found no schedule that beats it (non-stationary DP on a 6000 x 6000 grid: 0.312500). It also survives every extra move I tried: Q-steps, applying Lemma A to the pre-thinned set, clustered parents, and seed families.
3. **Breaking point (C3).** C3 sums Lemma C's curved term over parent pairs up to distance U. A legitimate move is to restrict the parents, by pigeonhole, to an interval of length U^(1-e). This turns the term into K^2 G (L/U^2)^(1/3) with L = U^(1-e). That cap is h + 1/3 + e/3 instead of h + 1/3. The cost is e in density, which the 5/16 cycle can pay out of its 1/51 slack in Lemma A and in (diag).
4. Result, COMPUTED from the draft's own Lemma 4.1 + Lemma C + Prop C2 with every per-step constraint (no relaxation): a period-2 cycle at **tau = 0.312224 < 5/16**. A hand-built cycle at 0.3122598 has exact rational slack (my slack table, Sec. 7). This is conditional on Prop C2, whose small-gap part I did not re-prove.
5. Lemma C itself holds (re-derived line by line). Its finite-U hypothesis must be made explicit: 20 Delta G^3/U^2 < 1. Curved triples appear in lattice hunts only once this error is at least about 250, and only there does (ii) fail. The floor-free value bracket in the draft is numerically wrong: R3 is at most 0.311204, below the draft's claimed lower bound of 0.311240. The kappa < 3/8 threshold re-derives exactly.

---

## 1. Theorem L (Sec. 2.2): HOLDS

**Algebra re-derived (PROVED).** The pair bracket is x + (2-x)h' - T(3-x). Lemma A plus the caps give h' >= (1 - min(2x, 1-x)/(2-x))/2. This yields:
- (2-x)/2 >= (5/16)(3-x) if and only if x <= 1/3;
- (1+2x)/2 >= (5/16)(3-x) if and only if x >= 1/3;
- the case h' >= 1/2 is trivially positive.

Equality holds only at (1/3, 3/10).

**Error term.** The "-O(n)" is correct as stated. The relation log V_{j+1} = (2 - h_j) log V_j + O(1) enters each pair only through its second member, so the error is O(1) per pair, not O(W_n). The directions of the bounds are also correct: D grows by at least G/2, S grows by at most 3U, and the method wants D small.

**Numerical attack (COMPUTED).** I wrote an independent forward DP over all non-stationary schedules (my DP, Sec. 7), on an r grid of 1/6000 and an h grid of 1/6000 plus the special rationals.

| model | tau* bracket |
|---|---|
| L (diag + K^2 + cap) | [0.312478, 0.312500] |
| C (Lemma C cap c(x) = min(2x, x + 1/3), unclustered) | [0.312478, 0.312500] |

A Powell random-restart search over h-sequences of length 4 to 6 (my sequence search) found nothing below the seed-dominated values.

**Hypothesis audit.**
- *Does the lock exclude legitimate moves?* I checked each of these; none escapes the two caps the pairing proof uses.
  - (a) Adding the prime to Q instead of P. Then v' = v + (S/D)^2/m, the same structure.
  - (b) Applying Lemma A to the G'-spaced, pre-Delta-thinned child set. The rigorous caps on that set are again min(2x, 1-x)/(2-x), because the method's collision bound still has K^2 and the floor.
  - (c) Clustering the parents in an interval of length U^l. The T3 cap and the floor cap become r_c + d - h + (1 - l) and r_c + d + 1 - beta - h, with r_c + d <= l. Both stay <= 1 - h exactly.
  - (d) Unions of Delta-spaced sets. Montgomery–Vaughan then charges the union as smaller spacing.
  - (e) Seed families. Within the method they are earlier generations of the same tree, which the pairing already covers. A family of external seeds at ratio about T with r_0 > 3/8 would beat T in one step, so "one clean seed" is essential and should be stated as such.
- *Does it include moves the method can't make?* That only strengthens a lower bound, so it is harmless.
- **But the lock's hypothesis (cap) is violated by Lemma C steps** (c(x) = x + 1/3 > 1 - x for x > 1/3). Theorem L therefore does not cover Lemma C, and C3 carries the whole "no gain" claim. See Sec. 3.

**Refutation of the 3/10 proposal (Sec. 3): correct.** The (cap) line alone gives max_h min(2h, 1-h)/(2-h) = 2/5 < 2/3, so the h = 1/6 step is never fed. The draft's (diag) argument is also right.

## 2. "beta < 1 gains nothing" with the floor (Sec. 2.1): HOLDS

The floor cap is (r + d - h)/(2 - h) <= (1 - h)/(2 - h) for every beta > 0. With clustering it is r_c + d - h + 1 - l <= 1 - h. Confirmed.

## 3. Corollary C3: BROKEN (the principal finding)

**The move.** Before a step with window x > 1/3:
- Keep only the parents in some interval of length L = U^(1-e). By pigeonhole, K_c >= K U^(-e), so r_c = r - e. Spacing d is unchanged.
- Lemma A still applies to the cluster, because the RH bad-count bound is global: it needs r - e > 1 - 2x.
- In Prop C2 every far pair now has |u - u'| <= L. Summing Corollary C1 over pairs gives a single-collision term K_c^2 G (L/U^2)^(1/3), with exponent 2r_c + x - (1 + e)/3.
- The resulting cap 2r_c + 2x - C is **x + 1/3 + e/3**, independent of r_c. Taking e = 3(x - 1/3) restores the full K^2 cap 2x for x slightly above 1/3. This is kappa = 0 locally.
- The cost appears only in (diag), r_c + x, and in Lemma A, r - e > 1 - 2x. On the 5/16 cycle both have slack 6/17 - 1/3 = 1/51.

By the draft's own kappa analysis (Sec. 5), kappa < 3/8 near x = 1/3 gives a strict gain. I re-derived this: d tau/dx = (4 kappa/3 - 1/2)(9/64).

**Explicit cycle (COMPUTED, exact rationals, my slack table).** Parameters:
- x = 1/3 + 0.0035, e = 0.0105, beta_A = 0.915 (Lemma C step);
- y = (1 - 2x/(2-x))/2 + 1e-5, beta_B = 1.0645 (an ordinary Lemma 4.1 step).

Every constraint has slack >= 0. This includes Lemma A on the cluster (+0.0116), (diag) (+0.0011), Prop C2's T3 and sqrt term T4 (+4.4e-4), packing, beta + 3h < 2 (+0.0745), Lemma 4.1's hypothesis, disjointness, and r + d <= 1. The cycle closes, and tau = (x + (2-x)y)/(3-x) = **0.3122598**, which is 5/16 - 2.40e-4. The same cycle without clustering (e = 0) violates Lemma A at step B.

**Optimised (COMPUTED, my cycle search).** Differential evolution over all step types, at period 2, with 1e-6 strict margins, gives **tau = 0.3122240**. The parameters are h = (0.33726, 0.29717), e = (0.0118, -) and beta = (0.832, 1.003). Period 3 gives nothing better (0.31386). The relaxed 1-D model with clustering (my DP, model CC) gives tau* in [0.312177, 0.312250] and is reachable from a single seed.

**Status.** This uses only the draft's own Lemma 4.1, Lemma C, Cor. C1 and Prop C2 plus pigeonhole. If Prop C2 is right, G(0.31223 + eps) follows under RH, and C3 and the "5/16 stands" verdict are false. The one ingredient I did not re-prove is Prop C2's small-gap part (Lemma 4.1 with tolerance eps_D + 2LG/U^2, and the G/D preimage count). The cycle is sensitive to its T4 term (slack 4.4e-4). Prop C2 needs a full referee pass **before** anyone states the gain.

## 4. Lemma C and Corollary C1: HOLD (with an explicit U_0)

**Re-derived (PROVED).** The partner bound eta0 <= 4 Delta G^2/U^2 (1 + o(1)) <= 5 Delta G^2/U^2 holds. So do Phi'' = 2 delta u^2 u'^2/(u^2 - delta m)^3 in [|delta|/(8U^2), 8|delta|/U^2] (inside 1/33 and 33), the chord-deviation case (i), the integer-numerator case (ii) (the m-differences are integers because x - u with x prime is shifted by the fixed frac(u)), and the C1 counting (#medium <= #small + #huge + 1). The constants are conservative: 2 eta0 (d1 + d2) <= eta0 G would do.

**Required fix.** "U >= U_0(h, beta)" must read: the proof needs 20 Delta G^3/U^2 < 1 (or <= 1/2 to get the stated 34).

**Stress test (COMPUTED).**
- The collinear-only families in the draft cannot exercise (ii). Integer collision points of (u, u') lie on the level curve 1/x' - 1/x = 1/u' - 1/u, so I hunted lattice clusters on these curves directly (my lattice hunt), checking all triples exactly with Fractions.
- At err20 := 20 Delta G^3/U^2 <= 126 (U = 1e10 to 1e11, h = 0.40, beta = 0.66 to 0.88), no curved triple exists: projected lattice points are three-gap spaced, so no coincidences at all for generic u'/u. Rational u'/u gives only collinear runs.
- Curved triples first appear at err20 = 252, 632 and 2000. There (ii) fails, as expected, since the lemma's hypothesis is violated by a factor of more than 250. Cor. C1's bound was never violated, even there (max k/bound = 0.33).
- An exact divisor construction found no curved exact triples at these sizes (divisor gaps >> G).
- Conclusion: the curved branch is essentially unpopulated in the lemma's range. No counterexample. The lemma's G/g* count is a worst-case bound.

## 5. Floor-free value and kappa threshold

- **kappa < 3/8: PROVED and re-derived.** The bracket slope at x = 1/3 is -3/16 + kappa/2. Independently, the period-2 perturbation gives d tau/dx proportional to 4 kappa/3 - 1/2. A full-constraint check shows the gain is feasible with beta in about [0.5, 0.95) at the Lemma step.
- My DP (grid 1/6000):

| kappa | tau* bracket (my DP) |
|---|---|
| 0 | [0.311154, 0.311204] |
| 0.2 | [0.311811, 0.311868] |
| 0.3 | [0.312172, 0.312224] |
| 0.375 | [0.312448, 0.312500] |
| 0.4 | 0.3125 |
| 0.5 | 0.3125 |

  This matches the draft's table within grid error.
- **Fix: the draft's R3 bracket [0.311240, 0.311297] is not a valid bracket.** My feasible R3 schedule reaches 0.311204, below the claimed lower bound. The cause is that restricting h to a 1/1000 grid is a restriction, not a relaxation, so "round up" is not a lower bound. My lower bounds share this defect. They are labelled grid values, not proofs.
- Full floor-free model M3, cycles:
  - p = 2 gives (10 - 2 sqrt2)/23 = 0.3118075 (confirmed, closed form re-derived);
  - p = 4 gives 19/61 = 0.3114754 (confirmed);
  - **p = 6 gives 0.3114571**, better than the draft's best of 0.311476/0.311528.
- So the honest statement is tau*_floor-free in about [0.31115, 0.311457]. "About 0.3112" is acceptable only with that bracket.

## 6. Required fixes (summary)

1. **Withdraw C3 and the "no improvement" verdict.** Replace them with the following: Lemma C plus parent clustering gives about 0.31222 *if* Prop C2 holds. Then referee Prop C2 (small-gap part, the T4 term) first.
2. Theorem L: state explicitly that it assumes the (cap) line, so it does not cover Lemma C steps. Also state that "one clean seed" is essential.
3. Lemma C: state U_0 as 20 Delta G^3/U^2 < 1.
4. Sec. 5: correct the R3 bracket. Report M3 as being in about [0.31115, 0.31146]. Label grid DP lower bounds as non-rigorous.
5. Minor: Theorem L remark "R1 = 0.312619 on a grid missing 1/3" is fine. My grid including 1/3 gives 0.312500 exactly.

## 7. Files

(Not kept.)
- 1-D DP for models L, C, R3, K(kappa); the same for the clustered Lemma C model CC.
- Full floor-free cycles, p = 1..6.
- Full-constraint clustered Lemma C cycles (the break).
- Exact slack table for the hand cycle.
- Exact collision checker; lattice hunt for curved triples.
- Exact divisor construction; no triples at these sizes.
- Powell sequence search, superseded by the DP.
