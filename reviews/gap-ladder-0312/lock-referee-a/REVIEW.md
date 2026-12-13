# Referee A (line by line): the draft of the lock, sections 2 to 5 (2026-12-11)

Independent referee report (Referee A) on an earlier single-author draft of NOTE-3 §7 (Theorem 7, the lock), with
its first versions of Lemma C, Corollary C1 and Proposition C2 (the note's §§3–4) and of the remark of §8.2. The repairs
it asks for are applied in `../../../gap-ladder/NOTE-3.md`. The report is kept as written, apart from paths, script
names (the referee's script is not kept) and a few phrases. Correspondence: "the draft" is that draft; its Theorem L
is the note's Theorem 7; its (cap) r′ ≤ min(2h, 1 − h)/(2 − h) is the note's (L2) with the original cap (the cap
max(h, min(2h, 1 − h)) proposed here was replaced after the whole-note review, `../whole-note/`, by
c(h) = min(2h, (1 + h)/2)); its Corollary C3 ("Lemma C gives no gain") was refuted by Referee B (`../lock-referee-b/`)
and is not in the note, whose Theorem 6 is the clustered cycle found there; its sec. 3 audits a proposed schedule
reaching 3/10 that is not part of this repository; its sec. 5 (the threshold κ and the floor-free model) is reduced to
the note's §8.2 remark. "The 5/16 proof" is the version of `../../../gap-ladder/NOTE-2.md` reviewed in
`../../gap-ladder-516/` (its Lemma A is NOTE-2's Lemma 3.1, its Lemmas 3.1 and 4.1 are NOTE-2's Lemma 4.1 and
Corollary 5.3); d is the spacing exponent, written s in the note; the draft's constants 5, 33, 660, 34 and 68 in
Lemma C and Corollary C1 are 5, 9, 180, 9 and 18 in the note.

Referee A, 2026-12-11. I read the 5/16 proof and its two referee reports, the draft, and the draft's two dynamic-programming scripts (models R1 and κ).
My checks are exact rational computations in a script of my own ("items" below).

## Answer first (5 lines)

1. **Verdict: ACCEPT WITH FIXES.** Theorem L is true, and the 5/16 lock stands. The two-case bracket inequality checks exactly, and equality holds only at (1/3, 3/10).
2. **One real mismatch.** The (cap) hypothesis r' <= (1-h)/(2-h) is false for the method when h > 1/2.
   - Partner uniqueness alone gives C_off <= K^2 G, so the method certifies about G children, i.e. r' = h/(2-h).
   - The 5/16 proof's own seed step (h_0 = 0.6, r_1 = 6/17 > 2/7) breaks (cap). As stated, the theorem does not cover the construction it calls sharp.
   - Fix: use the cap max(h, min(2h, 1-h)). The pairing then gives bracket >= 1 - (5/16)(3 - x) > 0 when x >= 1/2, so the conclusion is unchanged.
3. **Bookkeeping fixes.**
   - The "O(n)" error is not justified by log V_j = W_j log V_0 (1 + o(1)). Run the pairing on the actual log V_j.
   - "log S_n >= (3/2)^(n-1) log V_0" is false when h_j > 1/2.
   - The seed hypothesis tau_0 >= T is load-bearing for "every n". State the min(tau_0, 5/16) form.
4. **The rest holds.**
   - Floor equals (cap) for beta < 1 (K >= 2, h <= 1/2).
   - The 3/10 counterexample (sec. 3).
   - Lemma C, with constants 5, 33, 660, 34 all valid and generous.
   - Corollary C1 gap counting, Proposition C2, Corollary C3.
5. **DPs.**
   - Rounding directions are right. Model R1 is not a strict relaxation at h > 1/2 (same issue as point 2). Adding the missing option changes nothing.
   - The "lower" endpoints are grid estimates, not rigorous bounds: with 1/3 in the grid, R1's lower end is 0.312373 < 5/16.

---

## 1. Theorem L (the draft, sec. 2.2)

### 1.1 The bracket inequality: checked, exact

Notation: x = h_j and y = h_{j+1}. The pair contributes W_j [x + (2-x) y - T(3-x)]. This is right, because W_{j+1} = W_j (2-x).

- **Case y >= 1/2.** The bracket is >= x + (2-x)/2 - (5/16)(3-x) = 1/16 + 13x/16 > 0. Correct.
- **Case y < 1/2.**
  - Lemma A gives y >= (1 - r_{j+1})/2. With r_{j+1} <= min(2x, 1-x)/(2-x), this gives x + (2-x) y >= (2 + x - min(2x, 1-x))/2. Correct.
  - x <= 1/3: 16(2-x) >= 10(3-x) is equivalent to x <= 1/3.
  - x >= 1/3: 8(1+2x) >= 5(3-x) is equivalent to 21x >= 7.
  - Equality holds only at x = 1/3, which forces r' = 2/5 and y = 3/10.
- **Check.** An exact rational scan over x in steps of 1/1000 gives the minimum bracket 0 at (1/3, 3/10), and > 0 elsewhere (my script, item 1).
- **Pairing from the end.** This is the right choice. Pairing from the start would leave the last step alone, and with h = 3/10 that step costs (5/16 - 3/10) W = W/80, which is not o(1). Pairing from the end leaves step 0 over instead, and step 0 has h_0 >= 1/2.

### 1.2 Seed bookkeeping: correct, but the hypothesis needs stating

- **r_0 = 0 forces h_0 >= 1/2.** Correct. For h < 1/2, Lemma A needs K >> Y^{1-2h+eps}, and a single parent cannot satisfy that. At h = 1/2 exactly, neither Lemma A nor von Koch (which needs h > 1/2) certifies anything, but the bound h_0 >= 1/2 holds either way. The leftover term W_0 (h_0 - T) is then > 0.
- **The seed term >= 0 needs tau_0 >= T.** Without it, the same proof gives
  log D_n - T log S_n >= (log D_0 - T log S_0) - O(n).
  So every node has ratio >= min(tau_0, 5/16) - O(n)/log S_n. This mediant form is the honest statement: the ladder cannot push the ratio below min(seed ratio, 5/16). **Fix 2.**
- **r_0 = 0 is load-bearing only for odd n.** Take a seed family of density r_0 > 0 at one scale (a forest, supplied from outside the method). All the pairs are still >= 0. The leftover step loses at most (T - h_0)_+ log V_0, once. So liminf over depth is still >= 5/16 for any fixed forest, though not "for every n". A forest built from nodes the method itself certified is just a longer tree, so Theorem L covers it.

### 1.3 Error terms: Fix 3

- **(a)** The proof writes log V_j = W_j log V_0 (1 + o(1)) and then claims an O(n) error. But o(1) · W_j log V_0 is not O(1). The correct route:
  - Run the pairing on L_j = log V_j, using L_{j+1} = (2 - h_j) L_j + O(1) in both directions. This holds because u' lies in [U^2/G, 9U^2/G].
  - Then (h_j - T) L_j + (h_{j+1} - T) L_{j+1} = L_j · bracket + O(1).
  - With the per-step O(1) terms (m >= G/2, x <= 3U, and the constants in N, Caro–Wei and packing, which only shrink r' and so act in the safe direction), this gives exactly O(n).
- **(b)** "log S_n >= (3/2)^(n-1) log V_0" is false when some h_j > 1/2, e.g. h_j = 0.9 for all j. Use log S_n >= n log V_0 - O(n) instead. The ratio error is then O(1/log V_0) uniformly in n, and taking V_0 large is enough.
- **(c)** State 0 < h_j < 1 as a hypothesis. The step model V' ≍ U^{2-h} and the weight W_{j+1} = W_j (2 - h_j) both need h < 1.

### 1.4 Do (K^2) and (cap) bound everything the method can certify? Fix 1

**(K^2) is a valid upper bound.** Every collision bound the method has contains P_1 <= K^2 or something larger:
- Lemma 4.1: K^2 + ...;
- the trivial bound: K^2 G;
- Lemma C: K^2 U^{h - 1/3}.

Caro–Wei then gives K' <= N^2/K^2 <= G^2. Thinning the parents, thinning the m's, or random sub-sampling cannot beat N^2/C, because sub-sampling scales N^2 and C by the same factor. Log factors only lower the count. So the hypothesis holds with an O(1/log V) error in the safe direction.

**(cap) holds for K >= 2 and h <= 1/2.**
- beta >= 1: packing gives (2 - h - beta) <= 1 - h.
- beta < 1: the floor term is U^{r - d + 3h}, and Caro–Wei against it gives U^{r + d - h} <= U^{1 - h}, since (K - 1) Delta_par <= U means r + d <= 1.
- Splitting parent pairs by distance L does not help. In each class the ratio of floor to trivial bound is G^2/(K Delta_par), which does not depend on L.
- So the draft's claim that the floor reproduces (cap) for every beta < 1 is right in this range.

**(cap) fails for h > 1/2.** Partner uniqueness (referee A #5 of the 5/16 proof; needs only beta + 2h < 2) gives at most one partner per (m, pair). So C <= KG + K^2 G, and Caro–Wei certifies about G children, i.e. r' = h/(2-h), for every K, including K = 1.
- For h > 1/2 this exceeds (1-h)/(2-h). Numbers: at h = 0.6, 0.4286 against 0.2857 (my script, item 2).
- In that range the trivial bound beats the floor bound, since G^2 > U >= (K - 1) Delta_par. Also beta >= 1 is impossible there, because beta + 2h < 2.
- So the method's true per-step cap is

    c(h) = max(h, min(2h, 1 - h)),   r' <= c(h)/(2 - h)   (and r' <= (r + h)/(2 - h)).

- Concretely, the 5/16 proof's seed step has h_0 = 0.6 and outputs r_1 = 6/17 (raw 3/7). That is above the (cap) value 2/7.
- The same fact makes the draft's sec. 2.1 sentence "So every step obeys ... (cap)" false. The displayed formulas omit the trivial per-pair bound.

**The repair is immediate.** With c(x) = x for x >= 1/2, the pairing bound is x + (2-x) y >= x + (2 - 2x)/2 = 1 > (5/16)(3 - x). For 1/3 <= x <= 1/2 we have x <= 1 - x, so nothing changes. The minimum bracket is unchanged (item 3), and equality still holds only at (1/3, 3/10).

**Fix 1:** in Theorem L and sec. 2.1, replace (cap) with c(h) as above, and add the x >= 1/2 line to the proof. Corollary C3 is unaffected, because x <= x + 1/3.

### 1.5 What "this method" means

The lock should be stated for exactly this class:

> Trees grown from one clean seed pair with tau_0 >= T. Every node in generation j takes one prime x = u + m, with m in (G_j/2, G_j] and G_j = V_j^{h_j}, 0 < h_j < 1, added to P (adding to Q has the same dynamics). Node-dependent windows reduce to sub-families and are allowed.
>
> Each step's primes are certified by von Koch (h > 1/2) or by Lemma A (Selberg L^2; h < 1/2; parent density r >= 1 - 2h, spacing d >= h).
>
> Each step's Delta-spaced child set is certified by Caro–Wei or greedy deletion from a collision bound containing P_1 >= K^2. That bound is one of:
> - Lemma 4.1 with beta >= 1;
> - Lemma 4.1 with the Lemma 3.1 floor for beta < 1;
> - the trivial per-pair bound;
> - Lemma C / Proposition C2 (by Corollary C3).
>
> Plus packing.

The lock does **not** cover:
- a better single-collision bound than P_1 <= K^2;
- a floor-free beta < 1 collision lemma (sec. 5: about 0.3112);
- moments of primes in short intervals beyond L^2;
- non-spaced parents with a multiplicity-weighted Lemma A;
- several primes per step (one version is handled in a separate proposal);
- dense seed families supplied from outside (they lose at most once, see 1.2);
- certification that uses the arithmetic of the actual parent set rather than worst case over (r, d).

Sec. 0 item 2 ("any beta, every schedule") should say "this method" in this sense.

## 2. Floor equals (cap) for beta < 1 (the draft, sec. 1 and 2.1)

Checked.
- Lemma 3.1 step 3 with |u - u'| <= U gives a relative error ≍ G/U.
- In Lemma 4.1 the floor part of M · E_spac is (G/D)(G/U) D^2 (U/Delta_par) K = G^2 D K/Delta_par <= G^3 K/Delta_par. This equals T3 at beta = 1.
- The T3 cap (r + d + 1 - beta_eff - h)/(2-h) <= (1-h)/(2-h) uses r + d <= 1, which holds for K >= 2.
- The 1/c expansion and the partner-map curvature in sec. 1 (Phi'' ≍ delta/U^2, with tolerance Delta G^2/U^2 in m') are correct.
- Scope: K >= 2 and h <= 1/2 (see 1.4).

## 3. The 3/10 counterexample (sec. 3)

Correct.
- tau(1/2, 1/6) = (1/2 + (3/2)(1/6))/(5/2) = 3/10.
- The h = 1/6 step needs r >= 2/3. The (diag) bound at h = 1/2 gives (r + 1/2)/(3/2), which needs r >= 1/2.
- The h = 1/6 step outputs at most 2/11, and (2/11 + 1/2)/(3/2) = 5/11 < 2/3.
- (diag) is unconditional (K' <= KG), and the argument works in the floor-free model R3 too.
- Side note: the trivial cap c(1/2) = 1/2 gives r' <= 1/3, so the proposed schedule also needs the K^2 cap 2/3 at h = 1/2, which no method certifies with diag active.
- The 1 - 1/sqrt2 stationary value checks: 2h^2 - 4h + 1 = 0.

## 4. Lemma C, Corollary C1, Proposition C2, Corollary C3 (sec. 4.2)

**Lemma C: holds.**
- The exact partner Phi(m) = u'^2 m/(u^2 - delta m) is right.
- |m' - Phi(m)| = |e| m' Phi/u'^2 <= (1 + o(1)) Delta G^2/U^2, so the constant 5 is generous.
- Phi'' = 2 delta u^2 u'^2/(u^2 - delta m)^3, and |Phi''| lies in [|delta|/(8U^2), 8|delta|/U^2](1 + o(1)), so 33 is generous.
- (i) The chord deviation is (1/2)|Phi''(xi)| d1 d2 <= 2 eta0. This gives d1 d2 <= 4 · 5 · 33 Delta G^2/|delta| = 660 Delta G^2/|delta|.
- (ii) |a2 d1 - a1 d2| >= 1 gives >= 1/(d1 d2). The second divided difference contributes (d1 + d2)|Phi''|/2 <= 16.5 |delta|(d1 + d2)/U^2. The error is 2 eta0 (1/d1 + 1/d2), so after multiplying by d1 d2 it is <= 2 eta0 G = o(1), given beta + 3h < 2. This yields the constant 34.
- The dichotomy (equal slopes or not) is exhaustive.
- Partners are unique and monotone because eta0 = o(1) and the same-parent spacing is U^{2-2h} > 2 Delta.

**Corollary C1: holds.**
- Two consecutive gaps that are both > S cannot be collinear. So by (ii) one of them is >= g*, using d1 d2 (d1 + d2) <= 2 max^3, which gives 68.
- Each medium gap maps injectively to its right neighbour, and that neighbour is small or huge (or the medium gap is the last one). So #medium <= #small + #huge + 1, and #huge <= G/g*. Hence k <= 2 + 2 #small + 2G/g*.

**Proposition C2: holds.**
- Near pairs: Lemma 3.1 step 3 is verbatim. The far-class floor is (|delta| + Delta) G/U^2 <= 3LG/U^2. The draft writes 2LG/U^2; the constant goes into C0.
- At most G/D preimages per (u, u', d, a): starting points of consecutive gaps that are >= D are >= D apart. Correct.
- The tolerance eps_D + LG/U^2 is still separable in (u, u'), so the MV computation goes through.
- The floor part is G^2 D L K/(U Delta_par) with D <= min(S, G).
- When L < 660 Delta (S > G), use D <= G. The term is then <= T3, which is consistent.
- The hypothesis 1 - 2h < beta is never used. Drop it or justify it.

**Corollary C3: holds.**
- For x > 1/3, max(1 - x, min(2x, x + 1/3)) = x + 1/3.
- The bracket is 5/6 - (5/16)(3 - x) >= 0 if and only if x >= 1/3.
- After Fix 1, the trivial option x <= x + 1/3 changes nothing.

**Sec. 5 threshold kappa = 3/8: partly proved.**
- "kappa >= 3/8 gives no gain" is PROVED by the pairing: the slope 2 - kappa <= 13/8, with equality at x = 1/3.
- "kappa < 3/8 gives a gain" does not follow from the pairing failing. It follows in the relaxed model from the explicit 2-cycle (1/3 + eps, y(eps)), because the 1/3 step has Lemma A slack 1/51. Add this line, and label it as a relaxed-model result (T3 and spacing not checked).

## 5. DPs (the draft's scripts for models R1 and κ)

**Recursion and conventions: correct.**
- Phi' = (Phi + h - T)/(2 - h) is the W-normalised potential.
- B is monotone in density (min-accumulate from the top): more density is never worse.
- B only decreases, so stopping at the iteration cap errs upward (conservative).
- Bisection to 2^-24–2^-30 precision is fine.
- Lemma A uses the input r. The h >= 0.5 allowance includes 0.5, which is slightly generous and harmless.

**Rounding directions: right as labelled.** floor(r') is conservative and gives the upper value. ceil(r') is optimistic.

**Seeds: correct.** The seed is a source with Phi = 0 at r = 0 (the worst case tau_0 = T), and it is not counted as a result. A state at r = 0 can only be the seed. Correct.

**Issue (a): the "lower" endpoints are not rigorous lower bounds.** They are optimistic grid estimates: the h-grid restricts the model, and ceil rounding over-credits density. Evidence: R1 with 1/3 and 3/10 added to the grid gives [0.312373, 0.312500]. The lower end sits about 1.3e-4 below the true 5/16 (my script, item 4). So the R3 and kappa lower ends ([0.31118, ...]) carry similar optimism. Label them as "COMPUTED grid brackets", not bounds.

**Issue (b): R1 is not a strict relaxation at h > 1/2.** Its docstring calls it one, but at h > 1/2 it misses the trivial option r' = h/(2-h) (same issue as Fix 1). With that option added, the bracket is identical: [0.312373, 0.312500] (item 4). R3 and the kappa model already dominate h (min(r + h, 2h) >= h, and h + 1/3 >= h), so they are unaffected.

**Cycle values (item 5):**
- (10 - 2 sqrt2)/23 = 0.3118075 matches the best rotation of (1 - 1/sqrt2, 6 - 4 sqrt2).
- 19/61 = 0.3114754 matches (2/7, 1/3, 3/10, 6/17).
- That period-4 cycle is exactly feasible in R3 at those rationals, with Lemma A at equality at three of its four steps, so it needs the usual eta-perturbation. I did not check it in the full model M3.

## Numbered fixes

1. **Sec. 2.1 and Theorem L hypotheses (the draft, lines 59–66 and 70): replace (cap).** Use r' <= max(h, min(2h, 1-h))/(2-h). Reason: the trivial per-pair bound gives r' = h/(2-h) at h > 1/2, and the 5/16 proof's seed step (h_0 = 0.6, r_1 = 6/17 > 2/7) breaks the current (cap). Add the x >= 1/2 case to the proof (bracket >= 1 - (5/16)(3 - x) > 0). Also fix the line 66 claim "holds for every beta > 0" to say "for K >= 2 and h <= 1/2".
2. **Theorem L claim (line 72) and seed bullet (line 75): state the seed form.** Write log D_n - T log S_n >= (log D_0 - T log S_0) - O(n), i.e. ratio >= min(tau_0, 5/16) - o(1). Say that tau_0 >= T is needed only for the "every n" form. Add a remark that r_0 > 0 forests lose at most (T - h_0)_+ log V_0, once.
3. **Lines 70–75: fix the error bookkeeping.** Run the pairing on L_j = log V_j with L_{j+1} = (2 - h_j) L_j + O(1), instead of W_j (1 + o(1)). Replace "(3/2)^(n-1)" with "n log V_0 - O(n)", which gives a ratio error O(1/log V_0) uniformly in n. Add the hypothesis 0 < h_j < 1.
4. **Sec. 0 item 2 and sec. 2.2 "Setting": define "this method" as in 1.5.** Name what is excluded: better P_1, a floor-free beta < 1 lemma, L^{2m} moments, non-spaced parents with a multiplicity Lemma A, multi-prime steps, external dense seed families, and structure-dependent counts. The words "any beta, every schedule" are correct only inside that class.
5. **Sec. 5 (line 168): split the kappa = 3/8 threshold.** "PROVED" covers only kappa >= 3/8 ⇒ no gain. kappa < 3/8 ⇒ gain is a relaxed-model statement, shown by the explicit perturbed (1/3 + eps, y) cycle.
6. **Secs. 0, 2.2, 5 and 8, and the docstrings of the DP scripts: relabel the DP output.** Call the [lower, upper] pairs grid brackets; the ceil end is not a rigorous lower bound (R1 with 1/3 in the grid has its lower end at 0.312373). Fix the "R1 relaxes M1 and M2" docstring for h > 1/2 (numerically harmless, item 4).
7. **Proposition C2 (line 145): clean up.** Drop or justify the unused hypothesis 1 - 2h < beta. Write the far floor as (|delta| + Delta) G/U^2 <= 3LG/U^2. Use D <= min(S, G).
8. **Optional, Lemma C: note the generous constants.** The true values are about 1 (for 5) and 8 (for 33). The constants as stated are valid.

**Verdict: ACCEPT WITH FIXES.** Theorem L, the floor equals (cap) claim, the 3/10 counterexample, Lemma C, Corollaries C1 and C3, and Proposition C2 all hold. Fix 1 is a real hypothesis mismatch that the paper's own seed step triggers, but the lock survives it unchanged. The others are bookkeeping and labelling.
