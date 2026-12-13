# C2 Referee A (hostile): Proposition C2 of the draft, Sec. 4.2 (2026-12-12)

Independent referee report (C2 Referee A) on Proposition C2 as stated in the earlier single-author draft of NOTE-3
(see `../lock-referee-a/`), in the clustered setting proposed by Referee B (`../lock-referee-b/`). The repairs it asks
for are applied in `../../../gap-ladder/NOTE-3.md` (§§2, 4, 5): Proposition C2 is stated with L_max (Issue 1), the
far-pair tolerance is 3LG/U² (Lemma 4.2; Issue 2), the unused hypothesis 1 − 2h < β is dropped (Issue 4), and
D ≤ min(S_L, G) is used (Issue 5). The report is kept as written, apart from paths, script names (the referee's
scripts are not kept) and a few phrases. Correspondence as in the header of `../lock-referee-a/REVIEW.md`; T1, T2a,
T2b, T3, T4 are the note's diagonal, K², Lemma C, T3 and T4 terms of (5.1); "the hand cycle" is Referee B's cycle at
x = 1/3 + 7/2000, not used in the note.

Referee C2-A, 2026-12-12. Independent pass. I read the draft, lock Referee B's report, the 5/16 proof (Lemmas 3.1, 4.1) and lock Referee B's cycle scripts.
Labels: PROVED / COMPUTED / HEURISTIC. Scripts: a slack table (exact Fractions) and an optimisation (search + exact re-check), my own.

## 0. Verdict

**ACCEPT WITH FIXES.** All the fixes are minor: one change to the statement and some constants. None of them costs exponent.

- Prop C2 is correct. I re-derived it line by line. It also holds in the clustered setting (all far pairs have |u - u'| <= U^l), and that is the form lock Referee B uses.
- **tau < 5/16 survives.** On C2's inputs (Lemma 4.1, Lemma C/C1, Lemma A, pigeonhole):
  - Hand cycle: tau = 498959979/1597900000 = 0.3122598, exact (COMPUTED).
  - Optimised cycle: tau = 0.3122243, re-checked in rationals (COMPUTED).
- **The T4 margin of 4.4e-4 is not structural.** It comes from the hand choice beta_A = 0.915.
  - tau does not depend on beta_A in a wide range.
  - At the optimum, T4 has slack 1.36e-2 under the clustered C2, and 7.7e-3 even under C2 as literally stated (L <= U).
  - The binding constraints are (diag) at step A (r_c >= x) and Lemma A at step B. Neither belongs to C2.

## 1. Re-derivation of Prop C2 (PROVED, modulo Lemma 4.1 and Lemma C as written)

Notation: delta = u' - u, m and m' are collisions, c(u, u+m) = u + u^2/m, and Delta = U^beta.

**Same-parent and partner uniqueness.**
- Adjacent m change c by about U^2/G^2, which is much larger than Delta, because beta + 2h < 2.
- Lemma C's partner bound gives |m' - Phi(m)| <= eta0 ~ Delta G^2/U^2 = o(1). So each m has at most one partner.
- Hence C <= O(1) · sum over pairs of k(u, u'). OK.

**Near pairs (|delta| <= Delta).**
- Lemma 3.1 step 3 gives |u^2/m - u'^2/m'| <= |delta| + Delta <= 2 Delta, verbatim.
- Steps 1, 2 and 5 use only beta + 2h < 2 and d <= G.
- Lemma 4.1's proof uses beta >= 1 nowhere else. Its hypothesis T_D >= U/Delta_par is never used in the proof: E_off <= eps D (T + U/Delta_par) K is just two terms, and the second is <= E_spac.
- Result: near pairs <<_eps U^eps (KG + K^2 + T3). OK.

**Far class |delta| in [L, 2L), L > Delta.**

(a) Lemma C / C1 counting. Re-checked:
- The case (i) chord bound: |Phi''| d1 d2 / 2 <= 2 eta0, which gives d1 d2 <= 660 Delta G^2/|delta|.
- The case (ii) integer-numerator bound: a2/d2 - a1/d1 is in (1/(d1 d2)) Z \ {0}. The m-differences are integers because m = x - u with x an integer.
- The C1 count: two consecutive gaps that are both > S are not collinear, so the larger one is >= g*. Each medium gap injects into its right neighbour (small, huge, or the end). So k - 1 <= 2#small + 2#huge + 1, and #huge <= G/(2g*).
- Summed over pairs, the "2 + 2G/g*" part is <= K^2 (2 + 2G (136 L/U^2)^(1/3)). OK.

(b) Small-gap relation. Take consecutive collisions (m, m+d) with partners (m', m'+a).
- Subtracting gives |u^2 d/(m(m+d)) - u'^2 a/(m'(m'+a))| <= 2 Delta. So a >= 1 and the ratio is 1 + O(eps_D).
- Each single collision gives |u^2/m - u'^2/m'| <= |delta| + Delta < 3L. So m/m' = (u/u')^2 (1 + O(LG/U^2)), and the same holds at (m+d, m'+a).
- Hence a/d = (u'/u)^2 (1 + O(eps_D + LG/U^2)), and a lies in [D/5, 10D]. This is the stated tolerance up to the constant: 3L, not 2L (Issue 2).

(c) Fourier count with tolerance eps' = C(eps_D + LG/U^2). E_L(D) is bounded by the count over all pairs, diagonal included, which is a valid upper bound. The three t-ranges of Lemma 4.1 go through unchanged with T' = log U / eps':
- |t| <= 1: eps' D^2 (U/Delta_par) K.
- 1 <= |t| < D: at most the same, summing D^2/R over dyadic R.
- D <= |t| <= T': eps' D (T' + U/Delta_par) K <= DK log U + (at most the first term).

So E_L(D) <<_eps U^eps (DK + eps' D^2 (U/Delta_par) K). The Beurling–Selberg majorant needs eps' = o(1), i.e. l + h < 2. That holds with slack 0.67.

(d) Preimages. For fixed (u, u', d, a), the consecutive gaps of length in [D, 2D) are disjoint subintervals of a window of length G/2. So there are at most G/(2D) of them. **No log is lost and no power is lost.** This is the same multiplicity factor as Lemma 4.1's M <= G/D.

(e) Sum. Summing (G/D) E_L(D) over dyadic D <= min(S, G) gives:
- GK log U, which is T1;
- Delta G^3 K/(U Delta_par) per D, which is T3;
- G (LG/U^2) D (U/Delta_par) K, which is at most G^2 S L K/(U Delta_par) at D = S.

Here S = (660 Delta G^2/L)^(1/2) ≍ G (Delta/L)^(1/2). So T4 = G^3 (Delta L)^(1/2) K/(U Delta_par), which increases with L. Its maximum is at the top class.
- If S >= G (only when L <~ 660 Delta), cap D at G. The term is then <= 660 · T3.
- If S < 1, there are no small gaps.

Then sum over the O(log U) classes. **The C2 bound is PROVED,** with the general-L form below.

**Exponents, derived independently.** Write K = U^r_c, the parents are U^d-spaced, all far pairs have |delta| <= U^l, and h = x.

| term | quantity | exponent |
|---|---|---|
| T1 (diag) | KG | r_c + x |
| T2a (K^2) | K^2 | 2 r_c |
| T2b (Lemma C) | K^2 G (L_max/U^2)^(1/3) | 2 r_c + x + (l - 2)/3 |
| T3 | Delta G^3 K/(U Delta_par) | r_c + beta + 3x - 1 - d |
| T4 | G^3 (Delta L_max)^(1/2) K/(U Delta_par) | r_c + 3x + beta/2 + l/2 - 1 - d |

These match lock Referee B's scripts term by term. **No term is missing.**

The losses are U^eps, powers of log U, and absolute constants (660, 136, 3L). In exponent form every one of them is o(1). So each is harmless against any fixed positive margin, including 4.4e-4: the cycle has strict margins, and eps -> 0 is allowed.

## 2. Answers to the five questions

1. **Lemma 4.1 with enlarged tolerance (PROVED valid).** The hypotheses used are:
   - beta + 2h < 2: slack 0.411 at the hand cycle.
   - The T_D-type hypothesis is not needed. In any case it holds: T' ≍ U^(2-l-h) >= U^(1-d), with slack 0.299.
   - eps' = o(1).

   beta < 1 is used nowhere. The constraint 1 - 2h < beta in C2's statement is never used (Issue 4). beta + 3h < 2 is needed only for Lemma C: slack 0.0745 at the hand cycle, 0.174 at the optimum. **No hypothesis is violated at the cycle parameters** (my slack table).
2. **The G/D preimage count is correct.** It is in fact <= G/(2D). There is no missing log and no missing power.
3. **T1–T4 are as stated, with the general-L forms.** No factor is lost. The epsilons are U^eps and logs only.
4. **Clustered setting: C2 holds,** with L_max = U^l in place of U in T2b and T4. The proof is per dyadic class, and restricting the classes only removes pairs. The parent spacing Delta_par is unchanged, so Montgomery–Vaughan is unchanged. C2's *statement* writes L <= U, though. Under the literal statement the hand cycle fails T4 by +4.81e-3 (my slack table). The statement must be generalised (Issue 1). This is a wording fix: the proof already gives it.
5. **The hand cycle at exact parameters (COMPUTED, my slack table).** Parameters: x = 1/3 + 7/2000, e = 21/2000, beta_A = 183/200, beta_B = 2129/2000, y-margin 1/100000. The fixed point is computed exactly: C_A = 2 r_c, so r_B = 2x/(2-x) exactly, and then r_A is in closed form, with no rounded iteration.
   - Step A (C2 step):
     - Lemma A on the cluster: +1.1605e-2.
     - Cluster fits (r_c <= l - d_A): +2.63e-2.
     - 1 - beta: +0.085.
     - 2 - beta - 3x: +0.0745.
     - l - beta (far classes nonempty): +0.0745.
     - T1 vs C: -1.1048e-3.
     - T2b vs C: 0 exactly, because e = 3(x - 1/3) makes g* ≍ G.
     - T3 vs C: -3.769e-2.
     - **T4 vs C: -4.3948e-4 (satisfied).**
     - Packing: +0.0745.
   - Step B (Lemma 4.1, beta >= 1):
     - Lemma A: +2.0e-5.
     - beta_B - 1: +0.0645.
     - Lemma 4.1 hypothesis: +0.188.
     - T3 is the active max.
   - tau = 0.3122598279 = 5/16 - 2.4017e-4. **Every C2 term is satisfied.**

## 3. Issues

| # | severity | issue | fix | slack cost |
|---|---|---|---|---|
| 1 | MINOR (statement) | C2 is stated with L <= U. The clustered use needs T2b = K^2 G (L_max/U^2)^(1/3) and T4 = G^3 (Delta L_max)^(1/2) K/(U Delta_par). With the literal statement, the hand cycle fails T4 by 4.8e-3. | Restate C2 with L_max, the maximum of \|u - u'\|. The proof is unchanged. | none. Even with the literal statement, re-tuning beta keeps tau: beta_A = 403/500 and beta_B = 1 give the same tau with T4 slack 1.1e-2 (my slack table). Optimised: same tau, slack 3.8e-3 (my optimisation). |
| 2 | MINOR | The tolerance is (\|delta\| + Delta)G/U^2 <= 3LG/U^2, entering twice (two ratios), not 2LG/U^2. | Change the constant. | none (constant) |
| 3 | MINOR | "Lemma 4.1 applies" hides that its T_D hypothesis is unused. For the enlarged tolerance it holds anyway when d >= h. | State it. | none |
| 4 | COSMETIC | The hypothesis 1 - 2h < beta is never used. | Drop it, or say why it is there. | none |
| 5 | MINOR | Cap D at min(S, G). When L <~ Delta the S-range covers all D <= G and the T4 piece is <= 660 T3. When S < 1 the part is empty. | Add one line. | none |
| 6 | NOTE | Lemma C needs 20 Delta G^3/U^2 <= 1/2 explicitly (this agrees with lock Referee B). At the cycle: U^(-0.0745) (hand), U^(-0.174) (optimum). | Already listed by B. | none |
| 7 | NOTE (outside C2) | Order of operations: remove Lemma-A-bad parents globally first, then pigeonhole the good ones. Lemma A then needs only r > 1 - 2x. Lock Referee B's model asks for r_c > 1 - 2x, which is conservative. | Wording. | none (it can only help) |

## 4. Is the 4.4e-4 margin a risk? No (COMPUTED, my optimisation)

- In this cycle family, tau = (x + (2-x)y)/(3-x), with y = (1 - 2x/(2-x))/2 + margin. This does not depend on beta_A or beta_B.
- x is pushed up until (diag) at A binds: r_A - 3(x - 1/3) = x. The betas only move r_A, and T4 only enters through beta_A.
- Optimising with every constraint at a strict margin of 1e-6, then re-checking in rationals, gives the same tau = 0.312224324 (5/16 - 2.757e-4) under all three treatments of T4:

| T4 version | beta_A | beta_B | T4 slack |
|---|---|---|---|
| clustered | 0.81397 | 1.00334 | +1.36e-2 |
| as stated (L <= U) | 0.82002 | 1.00189 | +3.84e-3 (clustered form: +9.7e-3) |
| T4 dropped | 0.87292 | 1.01732 | (would be violated, so this point is not admissible) |

- The binding constraints are (diag) at A (+1e-6) and Lemma A at B (+2e-6). Neither is part of C2.
- The fixed point in my optimisation is iterated in rationals rounded to 1e-18. That is far below every margin. The hand cycle in my slack table is computed exactly.

## 5. Scope and what I did not check

- Taken as given: Lemma 4.1's Fourier/Lindelöf computation. I re-derived its three t-ranges only as far as the enlarged tolerance needs them.
- Also taken as given: Lemma A, the Caro–Wei/packing step bookkeeping, and the tau accounting. These were checked by lock Referees A and B and are outside C2.
- Not attempted: any improvement of C2 itself. For example, Montgomery–Vaughan on the cluster could be sharper than (R + U/Delta_par)K_c.
- **Bottom line.** If Lemma 4.1, Lemma C/C1 and Lemma A stand, then C2 (restated with L_max) plus clustering gives the step model of lock Referee B. The period-2 cycle then gives G(0.31223 + eps) under RH, which is below 5/16 by 2.76e-4. The draft's Corollary C3 ("no gain") is false, as lock Referee B said.
- Confidence:
  - 90% that C2 (general-L form) is correct as re-derived.
  - 85% for the full chain to tau = 0.31223, the residual being the inherited lemmas.
  - A second referee should still read Sec. 1(b)-(e) before the result is stated.
