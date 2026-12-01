# Referee 3: Lemma S, Theorem R and c* (Referee 2's report, §2.2–2.3)

> Editor's note. The report as written, anonymised (the referees are numbered 1–4), with details of how the work was
> organised removed; every finding and verdict is kept. File names and line numbers refer to the drafts that were reviewed, which
> are not reproduced. The results, with all repairs applied, are in `two-cycles/support-count/NOTE.md` (claim C81).
> `certify.py` and `tests.py` were re-run for this repository (`certify.out`, `tests.out`).

2026-11-30. Line numbers are those of Referee 2's report (`../referee-2/REVIEW.md`) as of this review. Symbols are defined there and in the
draft note.

## Verdicts

- **Lemma S: VERIFIED.** One side remark about it (line 56) is wrong. Nothing uses it (E1).
- **Theorem R: VERIFIED.** I found no gap in the proof. The small wording fixes are in §2.
- **Constant: VERIFIED and certified.** 0.56432494 < c* < 0.56433766 < 0.56441 < log₂1.479 = 0.56462205….

**Improvement (§3, new and UNREFEREED): Lemma S holds with M(K)² in place of M(K).** Two bounds follow, for all large y:
- **1.358^{π(y)}**, by the same method. Like Theorem R, it uses only standard results.
- **1.321^{π(y)}**, if we also use the Kabatiansky–Levenshtein theorem (cited, not reproved here).

Both need their own referee.

## 1. The nine items

| # | Item | Result |
|---|---|---|
| 1 | Lemma S | **Correct.** **c ≠ 0:** determination gives P ≠ P′, so D ≠ ∅. For p ∈ D, exactly one term of c isn't divisible by p, so p ∤ c. So c is a nonzero integer. **M(K) divides c:** take q ∈ K. Each solution's sets are disjoint, so q ∉ P∪P′, and therefore q ∉ D. (K's primes can't lie in P, P′ or D.) Lowest terms give q \| A(P) and q \| A(P′), so v_q(σ_P − σ_{P′}) ≥ 1. **Size:** both σ's lie in (0, X], so \|c\| < X·M(D) strictly. If K is empty, the lemma says 1 < X·M(D), which still follows from 1 ≤ \|c\|. D can't be empty. If (P, Q) is a solution, so is (Q, P), which gives the swapped version. |
| 2 | Step 0 | **Correct.** **Groups:** a group fixes P∩S and Q∩S, where S is the primes ≤ y/log y, so there are at most 3^{π(y/log y)}. π(y/log y) ~ y/log²y = o(n). **(1):** inside a group P△P′ ⊆ L. Small primes in Q∩Q′ only help, and dropping them is in the safe direction. The error is at most n·log log y/log y + log X/log y = o(n), uniformly. **Balance:** \|log σ_P\| ≤ log X, because both σ_P and 1/σ_P = σ_Q are at most X. The small primes contribute θ(y/log y) = O(y/log y), and replacing log p by log y costs O(n·log log y). All of these are o(n log y). |
| 3 | Step 1 | **Correct.** A failure gives a fixed γ > 0 and infinitely many y. The pigeonhole costs 2^{o(n)}, and n ≤ π(y) is the safe direction. Both size ratios tend to the same a, and \|P_L\| + \|Q_L\| ≤ n gives a ≤ 1/2. Within a group, P_L gives P and so Q. h(a) ≥ c* + 2γ keeps a away from 0, so the argument is never used near a = 0. v(a) < a(1−a), because (1−a)(2−3a) > 0 for all a ≤ 1/2, including a = 1/2, where v = 1/6 < 1/4. δ is chosen strictly below δ(a), which gives 0 < δ < a. So 1−2δ > 0 and 0 < c ≤ 1/2. At a = 1/2, r = 1 and c = 1/2. (2) holds because r²(1−a−v) − 2v strictly decreases in v and is 0 at v(a). Everything is fixed before y → ∞, so η is a positive constant. |
| 4 | Step 2 | **Correct.** The rows and columns add up. Every member of F has the same exact sizes (\|P_L\|, \|Q_L\|, rest), so one integer cell type, rounded to be feasible, works for all of F. \|C\| is then fixed. The number of C that fit is the same for every member: the product of three binomials. Dividing by C(n, \|C\|) gives 2^{−n(I(W;Z)+o(1))} (entropy is continuous, including for an o(n) column at a = 1/2). P(Z=1 \| Q) = P(Z=1 \| neither) = cδ/(1−a). So I(W;Z) = I(1_P;Z) = h(a) − h(δ). Double counting the pairs (member, C) gives some C with \|F_C\| ≥ \|F\|·(that fraction), so m ≥ 2^{(γ−o(1))n}. |
| 5 | Step 3 | **Correct.** Over all ordered pairs, Σ\|P_L△P′_L\| = 2m²Σf_i(1−f_i), and its diagonal is 0. For Q, the diagonal m\|Q_L\| is removed. The error is at most εn·m(m−1). Σ_{i∈C} f_i = \|P_L∩C\| exactly, and the same holds off C and for g, because the type is fixed. Both convexity bounds go the way they need to: an upper bound for f(1−f) (concave) and a lower bound for g² (convex). E(1−f)² = 1−a−v is right. Dividing by n gives \|Q_L\|/(mn) ≥ η − o(1), so m ≤ a/η + o(1). **m doesn't need to be large in any other way:** the contradiction needs only m > a/η + o(1), and exponential growth easily gives that. |
| 6 | Constant | **Formulas, monotonicity and bounds correct.** Solving 2v = r²(1−a−v) gives v(a). Its numerator has derivative a(2−3a) ≥ 0 and its denominator has derivative 6a−4 < 0. Both are positive for 0 < a ≤ 1/2, so v increases, and so does δ. v(0) = 0. Certified in §4. |
| 7 | Conclusion | **Correct.** "For all large y" needs only the strict inequality c* < log₂1.479 and π(y) → ∞. It gives no explicit starting point. **No P6 and no GRH** is right, but the proof does use determination (P gives Q), disjointness, PNT or Chebyshev, Mertens, and type counting. The remarks on lines 131–138 hold: Theorem R implies both asymptotic estimates in the draft note, and G(1/3) = 0.5141. Its numerical search (lines 135–136) wasn't saved, and I didn't reproduce it. **I couldn't make the abstract argument prove anything false** (§5). At a = 1/2, (1) becomes a binary code with relative distance 1/3, and G(1/2) is exactly the classical Elias–Bassalygo value, 0.255992. |
| 8 | Improvements | **Large: §3.** Using (1) in both directions adds nothing to this method: in a fixed cell each direction gives one inequality on the averages, and an average of the two can fail only if one of them fails. A better centre for Theorem R was superseded by §3. |
| 9 | Prior art | **Lemma S, Lemma S2 and a coding-theory count for this problem: not found in the sources in §6.** |

## 2. Errors and minimal repairs

- **E1, line 56 (wrong, not used).** "Determination is the case Q = Q′" is false. If Q = Q′ but P ≠ P′, the inequality only says M(Q) < X·M(P△P′), which isn't a contradiction. Lemma S also assumes determination. What gives determination is **c ≠ 0**: Q = Q′ forces σ_P = σ_{P′}, so c = 0, so D = ∅. Repair: replace the first sentence of line 56 with that. Lines 56–57, "So the solutions behave like an error-correcting code", is a fair heuristic.
- **E2, lines 10–11 (wording).** "It keeps the divisibility that gives determination" has the same problem in a milder form. A(P) = M(Q) does give determination, but the proof of Lemma S uses only its consequence that q | A(P) and q | A(P′). Suggested repair: "It uses A(P) = M(Q) to compare two solutions, not only to show that P determines Q."
- **E3, line 123 (notation).** The a/m term is really |Q_L|/(mn) = (a + o(1))/m. This doesn't change the conclusion.
- **E4, lines 127–129 (numerical method).** "Not formal interval arithmetic" was accurate for check D. `certify.py` now replaces it. The stated figures (0.564409, 0.564325, and a base between 1.47869 and 1.47879) are all consistent with the certified enclosure.

None of these affects Lemma S, Theorem R or the constant.

## 3. Improvements: new, UNREFEREED

### 3.1 Lemma S2 [PROVED, UNREFEREED]

**Let (P, Q) ≠ (P′, Q′) be solutions with all primes ≤ y. Put D = P△P′, K = Q∩Q′ and J = P∩P′. Then M(K)² divides c = M(D)(σ_P − σ_{P′}), so**

    M(K)² < X·M(D),   or equivalently   (M(J)·M(K))² < X·M(P)·M(P′).      (S2)

**The same holds with P and Q swapped.**

*Proof.* By Lemma S, c is a nonzero integer with |c| < X·M(D). Since σ_P = 1/σ_Q and σ_{P′} = 1/σ_{Q′},

    σ_P − σ_{P′} = (σ_{Q′} − σ_Q)/(σ_Q σ_{Q′}).

Let q ∈ K. The two 1/q terms in σ_{Q′} − σ_Q cancel, so its q-adic valuation is ≥ 0. By lowest terms, v_q(σ_Q) = v_q(σ_{Q′}) = −1. So
v_q(σ_P − σ_{P′}) ≥ 2. Also q ∉ P∪P′, so q ∤ M(D) and q² | c. K's primes are distinct, so M(K)² | c and M(K)² ≤ |c| < X·M(D). For
the equivalent form, multiply by M(J)² and use M(D)·M(J)² = M(P)·M(P′). (Q, P) is also a solution, which gives the swapped version. ∎

**Example (not #307, because it uses 1).** (1 + 1/5)(1/2 + 1/3) = 1 and (1 + 1/41)(1/2 + 1/3 + 1/7) = 1. Here c = 41 − 5 = 36 = (2·3)²
= M(K)². The proof still works with a fixed integer added to each σ, because it cancels in both differences (and lowest terms still
hold). Test A uses that analogue.

### 3.2 Theorem R2 [PROVED; constant CERTIFIED; UNREFEREED]

Let v₂(a) = a²(1−a)/((1−a)² + a²), δ₂ = (1 − √(1−4v₂))/2, G₂ = h(a) − h(δ₂(a)), and c₂ = max of G₂ on [0, 1/2].

**There are at most 2^{(c₂+o(1))π(y)} ordered solutions with all primes ≤ y. Also 0.44131694 < c₂ < 0.44133375 < log₂1.358 =
0.44148347…, so there are at most 1.358^{π(y)} for all large y.**

*Proof.* Follow Theorem R's proof, with these changes.
- **Step 0.** S2 gives **(1′) |P_L△P′_L| ≥ 2|Q_L∩Q′_L| − εn**. The groups and the size balance don't change.
- **Step 1.** Replace c* by c₂, G by G₂ and δ(a) by δ₂(a). As before, h(a) ≥ c₂ + 2γ and c₂ > 0, so a > 0. Since
  (1−a)² + a² − a = (1−a)(1−2a), we have 0 < v₂(a) ≤ a(1−a) for 0 < a ≤ 1/2, with equality only at a = 1/2. So 0 < δ₂(a) ≤ a.
  Choose δ with 0 < δ < δ₂(a) and h(a) − h(δ) ≤ G₂(a) + γ ≤ c₂ + γ. Then 0 < δ < a, **including at a = 1/2**, where
  δ₂ = 1/2 and G₂ = 0. There c = (a−δ)/(1−2δ) = 1/2, and in general 0 < c ≤ 1/2. v₂(a) solves v = r²(1−a−v), so
  v = δ(1−δ) < v₂(a) gives **(2′) η₂ := 2[r²(1−a−v) − v] > 0**.
- **Step 2.** This is unchanged: it only needs 0 < δ < a and the fixed sizes. It gives m ≥ 2^{(γ−o(1))n}.
- **Step 3.** Add (1′) over ordered pairs of different members and divide by m²:
  Σ 2f_i(1−f_i) ≥ 2Σ g_i² − 2|Q_L|/m − εn. The same two convexity bounds give 2v + o(1) ≥ 2r²(1−a−v) − 2(a+o(1))/m − o(1).
  So 2(a+o(1))/m ≥ η₂ − o(1), and m is bounded. But m → ∞, a contradiction. ∎

*Constant.* v₂'s numerator has derivative a(2−3a) ≥ 0, and its denominator 1 − 2a + 2a² is positive with derivative 4a−2 ≤ 0. So v₂
and δ₂ are nondecreasing, and the certificate's cell bound applies (§4).

### 3.3 Theorem R3 [PROVED given the cited Kabatiansky–Levenshtein theorem; UNREFEREED]

**KL theorem (cited).** Let M(N, φ) be the largest number of points on the unit sphere in R^N whose pairwise inner products are at
most cos φ. For fixed 0 < φ < π/2, as N → ∞, (1/N)·log₂M(N, φ) ≤ κ(φ) + o(1), where

    κ(φ) = ((1+s)/(2s))·log₂((1+s)/(2s)) − ((1−s)/(2s))·log₂((1−s)/(2s)),   s = sin φ.

I read this in Manin–Marcolli, arXiv 1801.01552, eq. (2.5), which credits Kabatiansky–Levenshtein (1978). I didn't read the 1978 paper.

**Theorem R3. There are at most 2^{(κ(60°)+o(1))π(y)} ordered solutions with all primes ≤ y. Also κ(60°) = 0.40141354…
< log₂1.321 = 0.40163046…, so there are at most 1.321^{π(y)} for all large y.**

*Proof.* Let N = π(y). Map each solution to x ∈ R^N with x_p = √(log p)·(1_P(p) − 1_Q(p)) for each prime p ≤ y. Put U = P∪Q. Then
|x|² = θ(U). For different solutions, the cross terms (P∩Q′ and Q∩P′) are ≤ 0. So, using S2 in the last step,

    ⟨x, x′⟩ ≤ θ(J) + θ(K) < (θ(P) + θ(P′) + log X)/2.

The size balance gives θ(P) ≤ (|x|² + log X)/2, and the same for P′. So **⟨x, x′⟩ < (|x|² + |x′|²)/4 + log X**.

Fix a small ε ∈ (0, 1/4) with h(ε) + ε < κ(60°).
- **Solutions with |U| ≤ εN.** There are at most Σ_{k≤εN} C(N,k)·2^k ≤ 2^{(h(ε)+ε)N} of these.
- **The other solutions.** θ(U) is at least the sum of log p over the first ⌈εN⌉ primes. By PNT this is at least εy/2 for large y,
  while θ(U) ≤ θ(V) ≤ 2y. Split [εy/2, 2y] into O_ε(1) ranges [R, (1+ε)R). In one range, the cosine between different x and x′ is less
  than (1+ε)/2 + (log X)/R ≤ 1/2 + ε for large y, since log X = o(y) and R ≥ εy/2. This is less than 1, so different solutions
  give different unit vectors. By the KL theorem with φ_ε = arccos(1/2 + ε), each range has at most 2^{(κ(φ_ε)+o(1))N} solutions.

Let y → ∞, then ε → 0. κ is continuous at 60°, so the limsup of (1/N)·log₂(number of solutions) is at most κ(60°). ∎

This proof needs no groups, centre or P6. In other words, the weighted vectors are asymptotically at least 60° apart within each
narrow range of lengths, which is the kissing-number angle. The theorem gives only an upper bound.

### 3.4 What I tried beyond this [NUMERICAL ONLY; nothing here is claimed]

These floating-point searches were throwaway and weren't saved. They aren't certificates, and the minimisations may have stopped early.
- With S2 in place of (1), three-symbol centres gave about 0.4026–0.4027 at a = 0.18 and 0.20, on a coarse grid. That isn't enough
  to beat κ(60°) over all a.
- Choosing a centre first and then applying KL to the centred vectors gave about 0.4009 at a = 0.18. That gains almost nothing.
- By symmetry, (Q′, P′) is also a solution. When it isn't (P, Q), S2 also gives |P_L△Q′_L| ≥ 2|Q_L∩P′_L| − εn. Averaged, this becomes
  f + g ≥ 4fg, which always holds when f + g ≤ 1 (4fg ≤ (f+g)² ≤ f+g). So it doesn't help this averaging step. [That implication is proved.]
- I didn't try discrete linear programming, semidefinite bounds or conditions on three or more solutions.

## 4. Certified constants (`certify.py`, about 12 seconds, one thread)

The certificate uses only integers scaled by 2¹²⁸. Every bound is rounded outwards: logs use the atanh series with an explicit tail
bound, and square roots use `isqrt`. The 65,536 cells cover all of [0, 1/2]. On [a₀, a₁], monotonicity gives G ≤ h(a₁) − h(δ(a₀)).
The first cell uses h(0) = 0 and δ(0) = 0 exactly, and the last cell includes a = 1/2. The lower bounds come from one exact grid
point. This is a computer-assisted certificate, not a formally verified one. It doesn't use the author's `checks.py`.

| Quantity | Certified | Used for |
|---|---|---|
| c* | 0.56432494 < c* < 0.56433766 < 0.56441 < log₂1.479; log₂1.47869 < c* < log₂1.47879 | Theorem R |
| c₂ | 0.44131694 < c₂ < 0.44133375 < log₂1.358 | Theorem R2 |
| κ(60°) | 0.4014135460 < κ(60°) < 0.4014135462 < log₂1.321 | Theorem R3 |

## 5. Attempts to falsify it (`tests.py`, about 4 seconds, one thread)

| Test | Result | What it shows and doesn't show |
|---|---|---|
| **A.** Lemma S and S2 on exact solutions of (u + σ_P)(w + σ_Q) = ±1, with u, w ∈ [−3, 3]. Each comparison uses two solutions with the same u, w and sign. The search takes at most 5 primes ≤ 43 for Q. | 64 solutions and 172 comparisons, counting both directions. K is nonempty in 49. **0 failures** of M(K) \| c or M(K)² \| c. In **24** of those 49, \|c\| = M(K)². Determination never failed. | Exact. These are real solutions of the analogue, not of #307, so this tests the divisibility but not the size bound, the asymptotics or the counting. The square is attained in the analogue, but that doesn't prove S2 is best possible for #307. A's that couldn't be fully factored were skipped, so coverage is incomplete. |
| **B.** Families satisfying the abstract conditions (ε = 0, n ≤ 12, 12 choices of (n, k)), compared with the exact finite version of Steps 2–3. Theorem R uses t = 1 and R2 uses t = 2. | No family was larger than its bound. 14 of the 24 cases were equal: eight with t = 1 and six with t = 2. Examples: (n, k) = (8, 3) gives 56 = 56 with t = 1, and (8, 4) gives 14 = 14 with t = 2. | The bounds are exact. The families come from a randomised greedy search and needn't be the largest. Some equalities only reach the trivial bound C(n, k). |
| **C.** Random-coding (Gilbert–Varshamov) exponents for the same conditions, at 12 values of a. | Every exponent is ≤ G(a) (t = 1) or G₂(a) (t = 2). The largest are 0.3566 and 0.1807. | Floating point. Standard random-coding arguments suggest that abstract families of about these sizes exist, but I didn't write out that proof. They aren't #307 solutions, so they say nothing about how many exist. |

With t = 1, the 0.3566 suggests that (1) and determination by P alone can't give an exponent much below that. Going further would
need more arithmetic. S2 is an example: at a = 1/2, G₂ = 0, while G = 0.256. For t = 2, the gap between 0.1807 and 0.4014 is still open.

## 6. Prior art and limits

**Not found in the sources below:** Lemma S; Lemma S2; a coding-theory bound on sets with distinct reciprocal sums, on 2-cycles of
the arithmetic derivative, or on #307; or a bound like Theorems R–R3. This is a limited search, not a novelty claim.
- **Web:** I ran seven searches. Two looked for the KL formula. The other five covered #307 (twice), counting arithmetic-derivative
  2-cycles, Egyptian fractions with coding bounds, and Giuga or primary pseudoperfect numbers with KL bounds. I used search
  summaries only. None of the queries named this project.
- **Papers:** arXiv 1801.01552, pages 1–8 (KL statement). Automated excerpts of arXiv 2001.00185 gave matching terms in its Δ(θ), but
  covered only part of the paper, and excerpts of 1803.02702 gave no explicit formula. I didn't read either paper directly.
- **Working notes:** capped text searches of Markdown, TeX and Lean. The final search covered the notes and working folders, for KL, spherical
  codes, kissing numbers, Bassalygo, Plotkin, P△P′ and comparisons of two solutions. A broader, capped search mostly
  returned unrelated material, so it doesn't rule anything out. Both searches skipped one working folder that was in use, and
  excluded the folder of this note. I didn't search Bonfioli's paper or the other repository. Wording my terms
  didn't match could have been missed.
- **Not reached:** erdosproblems.com (not tried), Bado's preprints, MathSciNet, zbMATH, and the 1978 KL paper.
  Elias–Bassalygo, Plotkin and KL are standard. Only this use of them was searched for.

## 7. What each claim rests on

- **Proved here by hand (re-derived):** Lemma S, Theorem R and the monotonicity of v and δ. **Proved here, new and UNREFEREED:** Lemma S2
  and Theorem R2. R2's numerical constant also uses the certificate.
- **Proved given a citation, UNREFEREED:** Theorem R3, using the KL theorem (from a secondary source). Its constant is certified.
- **Certified by computer:** the bounds in §4. **Exact finite checks, which aren't proofs:** tests A and B.
- **Numerical only:** test C and the searches in §3.4, except the proved implication noted there.
- **Standard results used:** PNT, Chebyshev, Mertens, Stirling/type counting, Jensen's inequality and the binary-entropy bound on
  sums of binomials.

None of this decides whether a solution exists, changes N(x), or bounds the third-largest prime. None of the "for all large y"
statements gives an explicit starting point.
