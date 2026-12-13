# C2 Referee B: independent rebuild of the clustered Lemma C cycle (2026-12-12)

Independent referee report (C2 Referee B) rebuilding, from the statements of the earlier single-author draft of
NOTE-3 (see `../lock-referee-a/`) and of the 5/16 proof, the clustered cycle of Referee B (`../lock-referee-b/`),
without reading that referee's code. It found the closed form τ* = (87 − √801)/188 of Theorem 6. The repairs it asks
for are applied in `../../../gap-ladder/NOTE-3.md` (§§4, 6): Proposition C2 is stated with the L_max^{1/2} form of T4
(issue 1), and the cycle of the note is the optimum of §4 below, not the hand-built cycle. The report is kept as
written, apart from paths, script names (the referee's scripts are not kept) and a few phrases. Correspondence as in
the header of `../lock-referee-a/REVIEW.md`; step type CL is the note's clustered step (§5), S its ordinary step; the
β_A range in row 9 is corrected by Lemma C Referee A (`../lemma-c-referee-a/`, Issue 5) to [0.80783, 0.82549], the
interval stated in the note (§6.1) for T4 with L_max = V.

Referee C2-B, 2026-12-12. This is a hostile, independent rebuild of lock Referee B's Sec. 3, which claims that clustering the parents gives a period-2 cycle below 5/16. I built my own constraint system from the statements of the draft and of the 5/16 proof only and did not import or read lock Referee B's code. I read only its outputs, and only at the end, for the comparison in Sec. 5.
Labels: PROVED / COMPUTED / HEURISTIC.
Files (my own): the constraint system, an exact check of the hand cycle, an LP optimisation, and the closed form with an exact rational cycle at the optimum.

## 0. Verdict

**CONFIRMED, conditional on Prop C2 (and on Lemma C / Cor C1).** Neither had been independently refereed at this point.

- The clustered period-2 cycle beats 5/16 under the draft's own lemmas, and the move costs nothing that lock Referee B left out.
- The optimum has a closed form: **tau\* = (87 - sqrt 801)/188 = 0.3122237053**. That is 5/16 - 2.763e-4 (COMPUTED by LP, closed form PROVED by hand from the active constraints; Sec. 4).
- I found one real discrepancy, MEDIUM severity. The hand-built cycle at 0.3122598 does **not** close under Prop C2 *as stated*. It needs a sharper T4 term that follows from C2's own proof (Sec. 2). The optimum does not depend on that sharpening.

## 1. My constraint system (from the statements)

I use the per-step exponent model of the draft, Sec. 2.1, and of the 5/16 proof, Sec. 5. Notation: step window h, input (r, d), d = beta_prev/(2 - h_prev), output r'. Clustering keeps the parents in an interval of length U^l, with l = 1 - e, so the cluster has r_c = r - e. Every constraint below must hold with a strict margin s > 0 wherever the source has a strict inequality or an o(1).

- **Lemma A** (h < 1/2):
  - r > 1 - 2h. Variant "cluster": r - e > 1 - 2h.
  - d >= h.
- **Common to every step:**
  - beta + 2h < 2.
  - Lemma 4.1 hypothesis: 1 - d <= 2 - beta - h.
- **Step type S** (Lemma 4.1, beta >= 1, e = 0):
  - C = max(r + h, 2r, T3), with T3 = r + 1 - d + beta + 3h - 2.
- **Step type CL** (Prop C2 plus clustering):
  - Hypotheses: 1 - 2h < beta < 1 and beta + 3h < 2.
  - C = max(r_c + h, 2r_c, 2r_c + h - (1 + e)/3, T3(r_c), T4).
  - The Lemma C term is K_c^2 G (U^l/U^2)^(1/3).
  - T4 = 3h + beta/2 + r_c - 1/2 - d as stated in C2 (L <= U).
  - T4 = 3h + beta/2 + (1 - e)/2 + r_c - 1 - d with C2's proof-level L^(1/2) (L <= U^l).
- **Step type N** (cluster shorter than Delta):
  - l <= beta, so every pair is near.
  - Lemma 4.1 with beta < 1 and no floor.
- **Output** (Caro–Wei and packing):
  - r' <= (2r_c + 2h - C)/(2 - h).
  - r' <= (2 - h - beta)/(2 - h).
  - d' = beta/(2 - h).
- **Cycle closure:** r_next <= each cap (thinning is allowed).
- **Exponent:** tau = (x + (2 - x) y)/(3 - x). Both step orders are searched.

For fixed windows (x, y), every constraint is linear in (r_A, r_B, e_A, e_B, beta_A, beta_B, s). So feasibility is an exact LP, and no DE or grid over the betas is needed.

Sanity checks (COMPUTED, my LP):
- S,S reproduces 5/16 (0.3125001 at x = 1/3, y = 3/10).
- CL with e forced to 0 reproduces the draft's C3: 5/16, no gain.

## 2. The hand-built cycle, in exact rationals

Parameters as lock Referee B gives them:
- x = 1/3 + 0.0035, e = 0.0105, beta_A = 0.915;
- y = (1 - 2x/(2 - x))/2 + 1e-5, beta_B = 1.0645.

I computed r_A and r_B myself by iterating the exact output maps.

| setting | closes? | worst slack | tau |
|---|---|---|---|
| T4 with L <= U^l (proof-level), Lemma A on cluster | **yes**: r_A = 0.3484381, r_B = 0.4050506 | 0 (K^2 = Lemma C at A; T3 at B), Lemma A at B +2.0e-5 | 0.3122598279 = 498959979/1597900000 |
| T4 as stated in Prop C2 (L <= U) | **no** | T4 exceeds C_A by +4.81e-3; the re-closed cycle violates Lemma A at B by -4.45e-3 | (infeasible) |
| e = 0 | no | Lemma A at B -2.08e-3 | (infeasible) |

Slacks in the closing case (COMPUTED, exact):
- **Step A:**
  - Lemma A on the cluster: +1.160e-2. Global Lemma A: +2.210e-2.
  - Disjointness: +0.288.
  - beta < 1: +0.085.
  - beta + 3h < 2: +0.0745.
  - Lemma 4.1 hypothesis: +0.373.
- **Caps at step A:**
  - diag: +6.6e-4.
  - K^2: 0.
  - Lemma C: 0.
  - T3: +2.27e-2.
  - T4: +2.64e-4.
  - Packing: +4.48e-2.
- **Terms minus C_A:**
  - diag: -1.10e-3.
  - T3: -3.77e-2.
  - T4: -4.39e-4.
- **Step B:**
  - Lemma A: +2.0e-5.
  - beta >= 1: +0.0645.
  - T3 cap: 0.
  - K^2 cap: +1.03e-3.
  - Packing: +2.63e-2.

All of these agree with lock Referee B's slack table to the printed digits. So lock Referee B's "T4 slack 4.4e-4" is the **L^(1/2)-refined** T4, not the draft's Prop C2 as written.

## 3. Attack on the margin: what clustering might cost

| # | possible cost | finding | severity |
|---|---|---|---|
| 1 | **T4 uses a bound sharper than Prop C2's statement** | The proof line G^2 S L K/(U Dpar), with S ≍ G (Delta/L)^(1/2), gives G^3 (Delta L)^(1/2) K/(U Dpar). The draft then relaxes L <= U. Under clustering, L <= U^(1-e) holds legitimately, so the refinement is valid (PROVED from C2's own proof). But the hand cycle *needs* it, and Prop C2 must be restated with L^(1/2) if anyone cites the hand cycle. The optimum does not need it (row 9). | MEDIUM (presentation; the result is unaffected) |
| 2 | Pigeonhole density loss | K_c >= K U^(-e)/2, an exponent loss of exactly e and no log. Priced in the model. It binds through (diag) at A: r_A - e >= x. | none (priced) |
| 3 | Number of clusters | U^e clusters, and only one is used. Clusters cannot be combined, because their children overlap in [V', 9V'] and cross-cluster collisions are not controlled. There is nothing more to pay. | none |
| 4 | Lemma A on the cluster | Bad parents can be removed globally first (r > 1 - 2x) and the pigeonhole applied to the good set. Lock Referee B's r - e > 1 - 2x is stricter than needed. It is not binding in either form (the optimum is identical in both modes). | none (favourable) |
| 5 | Next step / Lemma A at B | Children c = u + u^2/m of a cluster at u0 fill [u0^2/G, 2u0^2/G], the full dyadic range, so the step-B input is not clustered. The packing V'/Delta is unchanged. Lemma A at B binds, but it is the standard constraint and is in the model. | none |
| 6 | Single-seed start | The cycle entry state (r_A, d_A) = (0.349, 0.588) has r + d <= 1. A one-parent step with h0 = 0.6 and beta0 = d_A(2 - h0) ≈ 0.823 outputs r = min(h0, 2 - h0 - beta0)/(2 - h0) = 0.412 >= 0.349 and d = d_A. A single parent has no cross collisions. Greedy thinning keeps >= N/(Delta G^2/U^2 + 1) children (PROVED, exponent level). Primes in (u + G/2, u + G] exist under RH for h0 > 1/2. | none |
| 7 | epsilon / log losses | Every loss (U^eps from Lindelöf, O(log U) dyadic classes, the constants 660, 68 and 34, and 1/log in N) is U^(o(1)). For every tau > tau\*, a cycle exists with a fixed positive margin (my exact cycle: margin 2.05e-7 at tau\* + 4e-7, exact rationals), so eps -> 0 is absorbed. | none |
| 8 | Lemma C finite-U hypothesis 20 Delta G^3/U^2 < 1 | This is beta + 3x < 2, with slack 0.180 at the optimum. | none |
| 9 | Is the "4.4e-4 / 2.4e-4 headroom" real? | The 4.4e-4 figure belongs to the hand cycle's choice beta_A = 0.915. At the optimum, beta_A can be anywhere in [0.808, 0.868]. With T4 *as stated* (L <= U), its best slack there is 5.26e-3. T4 never binds at the optimum. The real headroom is the gain itself: 5/16 - tau\* = 2.763e-4. | informational |
| 10 | Dependence on unrefereed ingredients | Prop C2's small-gap part (Lemma 4.1 with tolerance eps_D + 2LG/U^2, the G/D preimage count) and Cor C1's gap counting had not yet been independently refereed. I re-derived T4's L-dependence and nothing more. | HIGH (as a dependency; I found no error in them) |

## 4. Independent optimum (COMPUTED by LP, closed form PROVED)

My LP gives the following (9 type pairs x 3 modes; LP in the betas, rs and e; bisection in y; 4-level refinement in x):
- CL,S = CL,CL = CL,N: **tau = 0.3122238**, at x = 0.337256, y = 0.297169, e_A = 0.01177, r_A = 0.34903, r_B = 0.40566, beta_B = 1.
- The result is the same with Lemma A global or on the cluster, and with T4 as stated (L <= U) or with L^(1/2).
- S,CL and N,N give 0.3134699, which is worse.
- Type N (cluster shorter than Delta) never helps.

The active constraints at the optimum are:
- diag at A: r_A - e = x;
- Lemma C at A: e = 3x - 1;
- K^2 at A: r_B = 2x/(2 - x);
- Lemma A at B: y = (1 - r_B)/2;
- K^2 and T3 at B: r_A = 2y/(2 - y), with beta_B = 1.

Eliminating gives 4x^2 - 31x + 10 = 0. So:
- x\* = (31 - sqrt 801)/8 = 0.3372571;
- y\* = (2 - 3x)/(2(2 - x)) = 0.2971682;
- tau\* = (2 - x\*)/(2(3 - x\*)) = **(87 - sqrt 801)/188 = 0.31222371**.

An exact rational cycle at x = 16863/50000, y = 2901605/9764213 (tau = 0.312224246) passes every constraint exactly. That check uses **Prop C2 as stated** and the strict Lemma A on the cluster, with all strict constraints > 0.

## 5. Comparison with lock Referee B

| quantity | lock Referee B | mine | comment |
|---|---|---|---|
| hand cycle tau | 0.3122598 | 0.3122598279 (exact 498959979/1597900000) | Agrees only with the L^(1/2) T4. It fails under C2 as stated (issue 1). |
| hand-cycle slacks | as in its slack table | identical to the printed digits | Same convention (term - C_A). |
| optimum p = 2 | 0.3122240 (DE) | 0.3122237053 = (87 - sqrt 801)/188 | DE sits 3e-7 above the true infimum, from its 1e-6 margins. |
| optimum parameters | h = (0.33726, 0.29717), e = 0.0118 | x\* = 0.337257, y\* = 0.297168, e = 3x\* - 1 = 0.011771 | agree |
| relaxed clustered DP | [0.312177, 0.312250] | 0.3122237 lies inside | consistent |
| what costs the e | diag and Lemma A (cluster) | diag only. Lemma A at A is never binding, and Lemma A at B binds through r_B, not through e. | minor correction |

Period > 2 was not searched here.

**Final tau: (87 - sqrt 801)/188 = 0.3122237 (5/16 - 2.76e-4), CONFIRMED conditional on Prop C2 + Lemma C/Cor C1.** Before the gain is stated:
- Prop C2 should be restated with the L^(1/2) form of T4.
- Its small-gap part should get a full independent proof check.
