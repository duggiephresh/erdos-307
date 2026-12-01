# Referee 1: "Support count for #307 with saving exp(−c√y/log y), from GRH"

> Editor's note. The report as written, anonymised (the referees are numbered 1–4), with details of how the work was
> organised removed; every finding and verdict is kept. File names and line numbers refer to the drafts that were reviewed, which
> are not reproduced. The results, with all repairs applied, are in `two-cycles/support-count/NOTE.md` (claim C81).
> Only §1 of this report (the support count, Theorem A of C81) bears on C81; the rest concerns the GRH note, and its
> `rank_check.py` is not reproduced. `checks.py` here was re-run for this repository (`checks.out`).
> Labels used below: **S9** is the count of C55 as recorded in the author's working notes; **S10** is a related count in those
> notes with saving exp(−c·y^{1/4}/log²y); **the GRH note** is a note giving a support count under GRH, which is not part of this
> repository.

Independent adversarial referee, 2026-11-30. Reviewed version: the GRH note, sha256 `0245f0ad…`. GRH is treated as a hypothesis;
the status of its proof was not checked.

## Verdict: REPAIRABLE (proof VERIFIED, but the comparison is false and the bound is superseded)

**The theorem and its proof are correct under GRH.** But **the bound doesn't need GRH and is far from the best available.** §1 proves
unconditionally that the number of ordered solutions with every prime ≤ y is at most

    2^{π(y)}·exp(−(1/18 + o(1))·y/log y),

and also at most (3/2^{2/3})^{(1+o(1))π(y)} ≈ 1.890^{(1+o(1))π(y)}. Both save an exponential factor in π(y) over 2^{π(y)}. They beat
the GRH bound, S10's y^{1/4} bound and S9, and for large y they imply the note's theorem without GRH. So "The unconditional bound
is…" in the Comparison is **wrong** as a statement of what's known (**B1**). The GRH proof is still valid, but its bound no longer
improves on what can be proved without it. (H) may still be useful as a statement about rank.

**Basis for each part.**
- **Proved here:** §1, (H), P6, P7, the quadratic condition and the final count, given the cited facts.
- **Cited, not re-proved:** the prime number theorem, Mertens, the standard facts about L(s,χ), and Hoeffding. GRH is assumed. S9 and
  its proof are in the working notes. I re-derived its 1/e limit, but not its full upper bound.
- **Numerical:** `checks.py` → `checks.out` (one thread, about 3 s). Checks A–C are finite. Check D evaluates the proved bound in
  ordinary floating point, not interval arithmetic. `rank_check.py` was re-run, with the same output.
- **Not done:** no literature search, so no novelty claim for §1. Keyword searches of the working notes' Markdown files found no earlier
  version. They didn't cover two other working folders, and they can't rule out an earlier version in different wording.

| # | Item | Verdict | Finding |
|---|---|---|---|
| 1a | (n \| d) primitive, non-principal | VERIFIED | For odd squarefree d > 1, it is a product of primitive characters to distinct prime moduli. |
| 1b | Primes dividing d, lower bound, prime powers | VERIFIED | Every prime in [y/2, y] is > z, so it isn't in L and doesn't divide d. Higher powers add O(√y), whatever their sign. |
| 1c | Explicit formula | VERIFIED | Poles, trivial zeros, the contour shift and the zero count are right (§2). |
| 1d | z = c₀√y, uniform in d | VERIFIED | log(2d) ≤ log 2 + θ(z) ≪ z, and the constants depend only on w. |
| 2a | P7 and P6 | VERIFIED | §2. The factor 2 counts ordered pairs. |
| 2b | Quadratic condition | VERIFIED | M(U)/ℓ ≡ M(Q)² for ℓ ∈ P, and ≡ M(P)² for ℓ ∈ Q. Both are non-zero, since P and Q are disjoint. |
| 2c | Final count and constants | VERIFIED | 2(3/4)^{\|L\|}, with \|L\| ~ 2c₀√y/log y. |
| 3a | Comparison with S9 | **WRONG as the state of the art (B1)** | S9 and its *method's* 1/e limit are quoted correctly. |
| 3b | GRH and SK | Needs correction (**B2**) | The calculation is valid, but it only rules out one method. "Below √q" is the wrong range. |
| 4 | `rank_check.py` | Code correct; see **B3** | It tests (H) exactly, for a few finite cases. It doesn't test GRH or any asymptotic claim. |

## 1. A stronger unconditional bound (B1)

Let V be the primes ≤ y, with y ≥ 5. Write θ(S) = Σ_{p∈S} log p, θ = θ(V) and X = Σ_{p≤y} 1/p, so X > 1.

**Lemma.** For every solution with all primes ≤ y, put U = P ∪ Q. Then θ(P) ≤ θ/3 or θ(V∖U) < θ/3 + log X.

*Proof.* M(Q) = A(P) = M(P)σ_P gives θ(Q) = θ(P) + log σ_P. Since σ_P = 1/σ_Q ≥ 1/X, we get θ(Q) ≥ θ(P) − log X. P and Q are
disjoint. So if θ(P) > θ/3, then θ(V∖U) = θ − θ(P) − θ(Q) ≤ θ − 2θ(P) + log X < θ/3 + log X. ∎

**Theorem.** #{ordered solutions with all primes ≤ y} ≤ 3·#{S ⊆ V : θ(S) ≤ θ/3 + log X}.

*Proof.* P determines Q, the set of primes dividing A(P). So in the first case, each small set S = P gives at most one solution.
In the second case, the small set V∖U determines U, and P6 allows at most 2 ordered solutions per U. ∎

**Explicit form.** For a uniformly random S ⊆ V, θ(S) has mean θ/2. If θ/6 ≥ log X, Hoeffding and Σ_{p≤y} log²p ≤ θ·log y give

    count ≤ 3·2^{π(y)}·exp(−2(θ/6 − log X)²/(θ log y)) ≤ 2^{π(y)}·exp(−(1/18 + o(1))·y/log y).

This uses θ ~ y, and log X = O(log log log y) by Mertens. With Chebyshev's θ ≫ y instead of θ ~ y, the same argument gives some c > 0.

**The method's sharp constant.** For λ > 0, Chernoff gives #{S : θ(S) ≤ T} ≤ e^{λT}·∏_{p≤y}(1 + p^{−λ}), with T = θ/3 + log X. Take
λ = log 2/log y. All but o(π(y)) primes have log p = (1+o(1))·log y, so their factors are 3/2 + o(1), and
e^{λT} = 2^{(1/3+o(1))π(y)}. The count is therefore ≤ (3/2^{2/3})^{(1+o(1))π(y)}. The saving over 2^{π(y)} is
exp(−(0.05663… + o(1))·π(y)), where 0.05663… = log 2·(1 − H₂(1/3)) and H₂ is binary entropy in bits.

**Why it works.** M(P) and M(Q) are nearly equal, and almost all primes ≤ y have log p ≈ log y. So if |P| ≈ a·π(y), then
|Q| ≈ a·π(y) too. Up to factors 2^{o(π(y))}, counting by P gives 2^{H₂(a)π(y)} and counting by U gives 2^{H₂(2a)π(y)}. The smaller
exponent is largest at a = 1/3. S9 and S10 don't use this size balance.

**Checks.**
- **Check C** covers all 9,055 ordered pairs of disjoint sets of primes ≤ 31 with |θ(P) − θ(Q)| ≤ log X. There were 0 failures
  of the corresponding size statement. The pairs needn't be #307 solutions, so this tests the size argument, not the solution count.
- **Check D** evaluates log(bound/2^{π(y)}), including the factor 3:

| y | Hoeffding | Chernoff | √y/log y (scale only) |
|---|---|---|---|
| 10³ | −7.75 | −7.93 | 4.58 |
| 10⁶ | −4,327 | −4,412 | 72.4 |
| 10⁸ | −3.19·10⁵ | −3.25·10⁵ | 543 |

The last column leaves out the GRH theorem's unspecified constant, so it only shows the scale. The other two columns
are bounds at these specific y, up to floating-point rounding; they don't rely on asymptotics.

**What needs to change:**
1. *The GRH note:* replace the Comparison. Don't present the GRH bound as the best one. Either state the theorem unconditionally, using
   §1, or use the GRH argument only for (H) and rank. In the header and limits, say that a much larger saving holds without GRH.
   "To go further" applies only to the rank method.
2. *Elsewhere (not edited; for the author):* several working notes that restate S9, S10, C55 or a corollary of C2 (not in this
   repository), and C55 itself.
   This list may be incomplete. I didn't check the public notes. **S9/C55's bounds are still true, but superseded, and the 1/e limit
   still applies to S9's method.** Get a second referee on §1 before changing any of these.
3. This doesn't address the third-largest-prime bound, N(x), or whether a solution exists.

## 2. The GRH proof re-derived

- **Contour shift.** W is entire and decays rapidly in vertical strips. Shift along heights that stay away from the zeros, where
  L′/L is polylogarithmic in d(|T|+2). For each fixed d, the decay of W makes the horizontal parts vanish.
  - χ is non-principal, so there's no pole at s = 1. Under GRH, each nontrivial zero has |y^ρ| = √y. The zero count and the decay of W
    then give ≪ √y·log(2d).
  - For even χ, s = 0 is a simple zero because L(1,χ) ≠ 0. It contributes −W(0) = O(1). For odd χ, the first trivial zero is at
    −1, beyond the contour.
  - On Re s = −1/2, the functional equation relates L′/L(s,χ) to L′/L(1−s,χ̄) at Re = 3/2, where it is bounded. The gamma terms have
    no poles on this line. So L′/L ≪ log(d(|t|+2)), and the integral is ≪ y^{−1/2}·log(2d).
- **Contradiction.** S ≤ C_w·√y·(log 2 + θ(z)) ≤ C_w·(1.04c₀ + o(1))·y, but S ≥ c_w·y/2. So c₀ depends only on w.
- **P7.** Fix D′ = U ∩ L. The unknowns are x_q for q ∈ V∖L, and (H) makes the rows of D′ independent. The total is
  2^{|V|−|L|}·Σ_{D′⊆L} 2^{−|D′|} = 2^{|V|}(3/4)^{|L|}. This includes D′ = ∅, and the column q = 2 is handled correctly.
- **P6 and disjointness.** σ_P = A(P)/M(P) and σ_Q = A(Q)/M(Q) are in lowest terms. So σ_Pσ_Q = 1 forces A(P) = M(Q) and
  A(Q) = M(P), which makes P and Q disjoint. The quadratic for σ_P then gives P6.

## 3. Other corrections

**B2. "GRH doesn't prove SK or SI" and "The range below √q stays out of reach".**
- *What's right:* the Gauss sums here are ≤ √q in absolute value. Under GRH, each non-principal prime character sum is ≪ √v·log q.
  Adding absolute values over about q characters gives ≪ √(qv)·log q, so the note's (qv)^{1/2}(log q)² is valid. The principal
  character's term is no larger. GRH does already give square-root cancellation for each non-principal character.
- *Too strong:* this shows that *this expansion* doesn't prove SK or SI. It doesn't rule out another proof from GRH.
- *Wrong range:* the note's bound beats the trivial bound v only when v ≫ q(log q)⁴. Even the sharper bound needs v ≫ q(log q)².
  For large q, both miss **SK's whole range v ≤ 2q**, not just v < √q. There are better unconditional results below q. Completion
  proves SI for v ≥ q^{1/2+ε}. For primes, the working notes cite power savings from q^{3/4+ε}. Its q^{5/8+ε} result (Korolev) is secondhand.
- *Repair:* "For large q, this character expansion gives nothing anywhere in SK's range v ≤ 2q. This doesn't show that GRH can't
  imply SK some other way." The barrier notes don't show that either: they use only prime character sums of GRH size.

**B3. What `rank_check.py` shows.**
- For V = {primes ≤ y} and L = {odd primes ≤ z}, full row rank is *equivalent* to (H): a dependency on D means that (q | ∏D) = 1 for
  every column q. Check B confirms this on small cases. So if the code is right, the output proves (H) at the listed finite cases.
  It says nothing about other y, the asymptotics, GRH or c₀.
- Check A recomputes the results using Jacobi symbols and confirms all five values of z. For each y, it also finds no larger k up to
  ⌊π(y)/2⌋ with full rank. Beyond that, full rank is impossible because there are more rows than columns.
- **Looking for failures below the best z adds nothing.** Full rank at k implies full rank at every smaller k: dropping a row keeps
  the others independent, and that prime becomes an extra column. The failure list must be empty, even where the script says
  "not listed". Say so, or drop that output.
- The largest full-rank z is about 0.40–0.45y, far above √y. In each case, k is within four of ⌊π(y)/2⌋. This suggests the
  GRH proof is far from sharp, but five values of y don't prove a trend.

**B4 (optional: allowing rank defects).** If the rank is r, choose r independent rows and apply P7 to those primes. Move the other L
primes to the columns; the chosen rows stay independent. So count ≤ 2·2^{π(y)}(3/4)^r. Each rank lost costs at most a factor 4/3.
This makes the note's last bullet precise, but §1 is still much stronger.

## Required edits

1. Replace the Comparison and update the header and limits using §1 (B1). Get §1 refereed before using it elsewhere.
2. Narrow the GRH/SK claim and correct its range (B2).
3. Say that the rank check is exact but finite, and that full rank passes to every smaller k (B3).

The GRH proof itself needs no changes.
