# Referee 4: Lemma S2, Theorem R2 and Theorem R3 (Referee 3's report, §3)

> Editor's note. The report as written, anonymised (the referees are numbered 1–4), with details of how the work was
> organised removed; every finding and verdict is kept. File names and line numbers refer to the drafts that were reviewed, which
> are not reproduced. The results, with all repairs applied, are in `two-cycles/support-count/NOTE.md` (claim C81).
> `checks.py` was re-run for this repository (`checks.out`).
>
> **Note added 2026-11-30.** Proposition K (§3), Lemma C (§4.1) and Theorem R4 (§4.2) are this referee's own work. They were
> unrefereed when this report was written, and its text and labels below are unchanged. Referee 5 later refereed all three and
> rated them VERIFIED (`../referee-5/REVIEW.md`). Nothing else marked UNREFEREED below was part of that review.

2026-11-30. Line numbers are those of Referee 3's report (`../referee-3/REVIEW.md`) as of this review, and its sections are written
"Referee 3 §". A plain "§" means this file. Symbols are as there and in the draft note. I re-derived every step by hand. `checks.py`
imports nothing from Referee 3's scripts.

## Verdicts

- **Lemma S2: VERIFIED.**
- **Theorem R2: VERIFIED.** I found no gap.
- **R2 constant: VERIFIED and independently certified.** 0.4413169 < c₂ ≤ 0.44135 < log₂1.358 = 0.44148347….
- **Theorem R3: VERIFIED, given the cited KL theorem.** §3 also proves the asymptotic bound it needs from standard facts about
  spherical harmonics. **That proof is UNREFEREED.** κ(60°) = 0.4014135460… < log₂1.321 is certified.

**I found no mathematical errors in S2, R2 or R3.** There are two things to fix, and neither is in a proof:
- **Prior art:** the method behind R3 has a clear precedent, Helfgott–Venkatesh 2006, and Referee 3 §6 doesn't mention it (E1).
- **Not the best exponent:** κ(60°) isn't the best exponent known for this angle, so R3 isn't the end of the method (E2).

**Easy improvement (Theorem R4, §4, PROVED, UNREFEREED): at most 1.3204^{π(y)} for all large y.** A known step, restricting to
spherical caps, lowers the exponent from 0.401414 to at most 0.400945. The gain is small.

## 1. The eight items

| # | Item | Result |
|---|---|---|
| 1 | Lemma S2 | **Correct** (§2.1). It covers q = 2, every overlap, empty K or J, and the swap. D can't be empty. The example is right. One small detail about the analogue is in E4. |
| 2 | Theorem R2 | **Correct** (§2.2). The changes to Steps 0, 1 and 3 are right, and Step 2 carries over. It holds near a = 0 and at a = 1/2. m ≤ 2a/η₂ + o(1), which contradicts m → ∞. |
| 3 | R2 constant | **Certified** (§5, check 1) with my own outward-rounded interval arithmetic: 581 adaptive cells that cover [0, 1/2] without gaps, including both ends. |
| 4 | R3 geometry | **Correct** (§2.3). This includes negative inner products, normalisation, small supports and the order of limits. |
| 5 | KL | **The statement, range and sine convention are right.** It covers every fixed 0 < φ < 90°, including 60° and just below. **I didn't read the 1978 paper:** its page links the full text, but the server answered HTTP 403 (§6). Sources are in §6 and a proof is in §3. |
| 6 | Conclusion | **Correct and fairly stated.** See §2.4 for what's counted, what the proof uses, its limits and the falsification tests. |
| 7 | Improvements | **Theorem R4 (§4).** I got nothing from the antipodal pairs or the cross terms (§4.3). |
| 8 | Prior art | **Not found in the sources in §6:** Lemma S2, or any bound of this kind for this problem, 2-cycles of the arithmetic derivative or unit-fraction equations. **Found: a precedent for the method** (E1). |

## 2. Re-derivation

### 2.1 Lemma S2 [PROVED]

- **Lowest terms.** For q ∈ Q, A(Q) ≡ M(Q)/q ≢ 0 (mod q), so v_q(σ_Q) = −1. This also holds for q = 2. P∩Q = ∅, because a
  common prime would give v_q(σ_Pσ_Q) = −2.
- **Overlaps.** If q ∈ K, then q ∈ Q gives q ∉ P, and q ∈ Q′ gives q ∉ P′. So q ∉ P∪P′, and q ∤ M(D). Primes in P∩Q′ or Q∩P′ can
  be in D but never in K or J, so they don't affect the argument.
- **Valuation.** σ_P − σ_{P′} = (σ_{Q′} − σ_Q)/(σ_Qσ_{Q′}). The 1/q terms cancel in the numerator, so its valuation is ≥ 0. The
  denominator's is −2. So v_q(c) ≥ 2. Multiplying over the distinct primes q ∈ K gives M(K)² | c.
- **c is a nonzero integer.** M(Q) = A(P), so P determines Q. Different solutions therefore have P ≠ P′ and D ≠ ∅. For p ∈ D, exactly
  one term of c = Σ_{p∈D} ±M(D)/p isn't divisible by p.
- **Size.** Both σ's are in (0, X], so |σ_P − σ_{P′}| < X, and M(K)² ≤ |c| < X·M(D).
- **Equivalent form.** D is P△P′, so M(P)M(P′) = M(D)M(J)². Multiplying by M(J)² > 0 is reversible. If K or J is empty, its
  product is 1. If K = ∅, the claim 1 < X·M(D) follows from 1 ≤ |c|.
- **Swap.** (Q, P) and (Q′, P′) are also different solutions. The swapped bound is (M(J)M(K))² < X·M(Q)M(Q′).
- **Example.** Both products are 1, K = {2, 3}, D = {5, 41} and c = 41 − 5 = 36 = 6². ✓

### 2.2 Theorem R2 [PROVED, given S2; the numerical bound is CERTIFIED]

- **Step 0.** In a group, D ⊆ L. So |D| log y ≥ θ(D) > 2θ(K) − log X ≥ 2|K_L|(log y − log log y) − log X. This gives (1′), with
  error at most (2n·log log y + log X)/log y = o(n), uniformly. Dropping the small primes of K is in the safe direction. The groups and
  the size balance don't use S2.
- **Step 1.** v₂ ≤ a(1−a) is equivalent to (1−a)² + a² − a = (1−a)(1−2a) ≥ 0. So v₂ ≤ 1/4 and 0 < δ₂ ≤ a for a > 0, with δ₂ = a
  only at a = 1/2. c₂ > 0 and h(a) ≥ c₂ + 2γ keep a away from 0. h is continuous, so there's a δ strictly below δ₂ with
  h(a) − h(δ) ≤ G₂(a) + γ. Then δ < a, δ < 1/2, and 0 < c ≤ 1/2, because 2(a−δ) ≤ 1−2δ. At a = 1/2, r = 1 and c = 1/2, so nothing
  degenerates. r²(1−a−v) − v strictly decreases in v and is 0 at v₂, so v < v₂ gives η₂ > 0. η₂ is fixed before y → ∞.
- **Step 2.** The table needs 0 < δ < a ≤ 1/2, so that 0 < c < 1 and r ≤ 1. Its P entries add up to a, and its Q entries to
  r[cδ + (1−c)(1−δ)] = r(1−a) = a. Nothing in this step depends on the constant in (1). So m ≥ 2^{(γ−o(1))n}.
- **Step 3.** Sum over ordered pairs. The D terms are 0 on the diagonal, and the K terms lose m|Q_L|. So
  2Σf(1−f) ≥ 2Σg² − 2|Q_L|/m − εn. Jensen gives the upper bound 2vn on the left (concave) and the lower bound 2r²(1−a−v)n on
  Σ2g² (convex), each up to o(n). So 2a/m ≥ η₂ − o(1), and m is bounded, a contradiction.
- **Monotonicity.** The numerator of v₂ has derivative a(2−3a) ≥ 0. Its positive denominator has derivative 4a−2 ≤ 0. So v₂ and δ₂
  are nondecreasing, and G₂ ≤ h(a₁) − h(δ₂(a₀)) on [a₀, a₁].

### 2.3 Theorem R3 [PROVED given KL, as cited or as proved in §3]

- **Inner product.** ⟨x, x′⟩ = θ(J) + θ(K) − θ(P∩Q′) − θ(Q∩P′). Dropping the last two terms can only raise it. By S2,
  θ(J) + θ(K) < (θ(P) + θ(P′) + log X)/2.
- **Balance.** |θ(P) − θ(Q)| ≤ log X and |x|² = θ(P) + θ(Q) give θ(P) ≤ (|x|² + log X)/2. Together with the line above,
  ⟨x, x′⟩ < (|x|² + |x′|²)/4 + (log X)/2 + (log X)/2. ✓
- **Cosine.** The ranges are for |x|² = θ(U). In [R, (1+ε)R), ⟨x, x′⟩ < B := (1+ε)R/2 + log X, and |x||x′| ≥ R. A positive inner
  product gives cosine < B/R. A zero or negative one gives cosine ≤ 0 < B/R. So the cosine is < 1/2 + ε/2 + (log X)/R ≤ 1/2 + ε once
  (log X)/R ≤ ε/2. That holds for every range at once for large y, because R ≥ εy/2. And 1/2 + ε < 3/4 < 1, so different solutions
  give different unit vectors.
- **Small supports.** Σ_{k≤εN} C(N,k)2^k ≤ 2^{h(ε)N + εN}, because ε ≤ 1/2. Otherwise |U| ≥ ⌈εN⌉. The first ⌈εN⌉ primes go up to
  (ε+o(1))y, so their log p's add up to (ε+o(1))y ≥ εy/2. Also θ(V) < 2y for large y. The number of ranges depends only on ε.
- **Limits.** Fix ε. Then φ_ε = arccos(1/2 + ε) is a fixed angle in (0, 90°), and one KL error term covers all the ranges. First
  let y → ∞. Since κ decreases with the angle, κ(φ_ε) ≥ κ(60°) > h(ε) + ε, so the limsup is at most κ(φ_ε). Then let ε → 0 and use
  continuity. No uniformity in φ is needed.

### 2.4 The conclusion and its limits

- **What's counted.** Ordered solutions, so (P, Q) and (Q, P) count separately. Because κ(60°) < log₂1.321 strictly and π(y) → ∞, the
  o(1) term is eventually smaller than the gap. This gives some unspecified y₀, not an explicit starting point.
- **What R3 uses.** S2 (including determination, which gives c ≠ 0, and disjointness), the size balance, PNT, log X = o(y) and KL. It
  uses neither P6 nor GRH. Chebyshev's bounds would be enough if the cut-offs were changed.
- **Limits.** Lines 176–177 say this doesn't decide existence, change N(x), bound the third-largest prime or give an explicit starting
  point. That's fair, and so is the draft note. Lines 112–113 rightly say that "at least 60° apart" is asymptotic and holds
  within a narrow range.
- **Does it prove anything false?** I found no example. §5 (checks 2–4) says what each test does and doesn't show. The last step
  of R3 is a spherical-code bound, so the main risk is in the step from S2 to the code. Checks 2 and 3 test parts of that step. They
  include overlapping sets, q = 2 in K, and an abstract example that meets R3's limit exactly.

## 3. A self-contained proof of the asymptotic KL bound [PROVED, UNREFEREED]

This is the standard linear-programming (Christoffel–Darboux) method, not a new bound. It makes R3's conclusion independent
of the 1978 paper, which I couldn't read.

**Proposition K.** Let n ≥ 4, k ≥ 1 and s = cos θ. Let λ be the largest zero of the degree k+1 Gegenbauer polynomial for S^{n−1}.
If s < λ, then A(n, θ), the largest size of a code on S^{n−1} ⊂ R^n with all angles ≥ θ, satisfies

    A(n, θ) ≤ ((1−s)/(λ−s))·(C(n+k−1, k) + C(n+k−2, k−1)).

**So limsup (1/n)·log₂A(n, θ) ≤ κ(θ) for every fixed 0 < θ < π/2,** where κ is R3's formula.

*Standard facts used.* Let q_j be the orthonormal polynomials for the law of ⟨x, y⟩, where x and y are independent uniform points on
S^{n−1}. Their leading coefficients are positive. Each q_j(⟨x, y⟩) is positive definite, and q_j(1)² is the dimension of the
degree-j harmonics (addition theorem). A product of positive-definite kernels is positive definite (Schur), so each product q_iq_j has
nonnegative coefficients in the q's. The zeros of successive q_j interlace. Let a_j > 0 be the coefficients in
tq_j = a_{j+1}q_{j+1} + a_jq_{j−1}.

*Proof of the finite bound.* Let F(t) = Σ_{j≤k} q_j(λ)q_j(t). By interlacing, q_j(λ) > 0 for j ≤ k. Since q_{k+1}(λ) = 0,
Christoffel–Darboux gives (t−λ)F(t) = a_{k+1}q_k(λ)q_{k+1}(t). Let f(t) = (t−s)F(t)² = a_{k+1}q_k(λ)q_{k+1}(t)F(t) + (λ−s)F(t)².
- Both terms have nonnegative coefficients.
- The first has mean 0, because deg F = k. So f has mean f₀ = (λ−s)Σ_{j≤k} q_j(λ)² > 0.
- f ≤ 0 on [−1, s].

For a code of size M, M²f₀ ≤ Σ_{x,x′} f(⟨x, x′⟩) ≤ M·f(1). By Cauchy–Schwarz, f(1) = (1−s)F(1)² ≤
(1−s)·Σ_{j≤k} q_j(λ)²·Σ_{j≤k} q_j(1)². Dividing by f₀ leaves ((1−s)/(λ−s))·Σ_{j≤k} q_j(1)². The sum is the dimension of the
polynomials of degree ≤ k on the sphere, which is C(n+k−1, k) + C(n+k−2, k−1).

*Asymptotics.* a_j² = j(j+n−3)/((2j+n−2)(2j+n−4)) = (1/4)·(z²−(n−3)²)/(z²−1), where z = 2j+n−3, so a_j is nondecreasing for n ≥ 4. λ is
the largest eigenvalue of the (k+1)×(k+1) Jacobi matrix, with 0 on the diagonal and a₁, …, a_k beside it. Keep only its last L rows
and columns. By monotonicity for nonnegative matrices, λ ≥ 2a_{k−L+2}·cos(π/(L+1)). Put k = ⌈τn⌉, let n → ∞, and then let L → ∞.
This gives liminf λ ≥ 2√(τ(1+τ))/(1+2τ) = √(1 − (1+2τ)^{−2}). That is more than cos θ exactly when τ > ρ := (1−sin θ)/(2 sin θ).
For such a fixed τ, λ−s stays away from 0. The binomials then grow at rate (1+τ)log₂(1+τ) − τ·log₂τ. Letting τ → ρ from above gives
κ(θ), because 1+ρ = (1+sin θ)/(2 sin θ). ∎

This also confirms the convention: κ uses **s = sin φ, where φ is the full minimum angle**. It doesn't use φ/2.

## 4. Easy improvement: Theorem R4

### 4.1 Lemma C (the cap step) [PROVED, UNREFEREED; a known type of inequality]

**For fixed 0 < θ < θ′ < π/2, limsup (1/n)·log₂A(n, θ) ≤ κ(θ′) + log₂(sin(θ′/2)/sin(θ/2)).**

Sardari–Zargar's Prop. 2.2 (the statement and proof, read in part) also implies this, when combined with KL. They credit Sidelnikov
with an earlier version, and Barg–Musin, building on Agrell–Vardy–Zeger, with another. I didn't read those papers. Here is
a direct proof.

*Proof.* Choose ρ ∈ (0, π/2) with sin ρ = sin(θ/2)/sin(θ′/2), which is less than 1. Fix φ ∈ (0, θ′). For w ∈ S^{n−1} and a small
η ∈ (0, ρ), let T(w) be the points whose angle from w lies in [ρ−η, ρ]. Take different code points x, x′ ∈ T(w), at angles α and α′
from w. Write x = cos α·w + sin α·u, with u a unit vector orthogonal to w, and define u′ in the same way. Then

    ⟨u, u′⟩ ≤ (cos θ − cos α cos α′)/(sin α sin α′).

The right side is continuous. At α = α′ = ρ it's 1 − (1−cos θ)/sin²ρ = 1 − 2sin²(θ′/2) = cos θ′, which is less than cos φ. So if
η is small enough, every such pair has ⟨u, u′⟩ ≤ cos φ < 1. Hence different points in T(w) have different u's, and T(w) contains at
most A(n−1, φ) code points. Now average over a uniformly random w. Each code point is in T(w) with probability

    μ = ∫_{ρ−η}^{ρ} sin^{n−2}t dt / ∫_0^π sin^{n−2}t dt ≥ (η/2π)·sin^{n−2}(ρ−η/2).

So A(n, θ)·μ ≤ A(n−1, φ). Apply KL (or Prop. K) at the fixed angle φ, then let η → 0 and φ → θ′. ∎

### 4.2 Theorem R4 [PROVED; constant CERTIFIED; UNREFEREED]

**Let κ* = min over 60° ≤ θ′ < 90° of κ(θ′) + log₂(2 sin(θ′/2)). As y → ∞, there are at most 2^{(κ*+o(1))π(y)} ordered solutions with
all primes ≤ y. Also κ* < 0.400945 < log₂1.3204 = 0.40097504…, so there are at most 1.3204^{π(y)} for all large y.**

*Proof.* Let g(θ′) = κ(θ′) + log₂(2 sin(θ′/2)). It's continuous, and g(60°) = κ(60°). As θ′ → 90°, g(θ′) → 1/2 > κ(60°), so the
minimum exists. It's less than g(60°), by the certified value below. So it's attained at some θ* with 60° < θ* < 90°, and κ* = g(θ*) > 0.

Follow R3, choosing ε with h(ε) + ε < κ*, and with φ_ε = arccos(1/2 + ε). Since φ_ε < 60° < θ*, Lemma C applies to each range and gives
the limsup bound E_ε = κ(θ*) + log₂(sin(θ*/2)/sin(φ_ε/2)). This is more than κ* > h(ε) + ε, since φ_ε < 60°, so the small supports
don't matter. As ε → 0, E_ε → κ(θ*) + log₂(2 sin(θ*/2)) = κ*.

*Constant.* By definition, κ* is at most the value at any θ′ with 60° ≤ θ′ < 90°. Take cos θ′ = 0.454. Interval arithmetic puts that
value in [0.40094423335, 0.40094423336], which is below 0.400945 and log₂1.3204. ∎

- **Numerical only:** the minimum is near θ′ = 62.9975°, with κ* ≈ 0.4009442331 and 2^{κ*} ≈ 1.3203718. The equation that defines
  θ* = 62.997…° in Sardari–Zargar vanishes there to about 3·10⁻⁷. So optimising θ′ doesn't appear to give 1.3203.
- **This agrees with the literature.** Sardari–Zargar (near (8)) say that for θ < θ* Levenshtein's direct bound is exponentially weaker
  than the one with the cap step. Cohn–Zhao (p. 5, footnote 1) also say that (2.6) can be improved below that angle.
- **How much it gains.** The exponent falls by about 0.00047. That's still an exponential saving, but the base only drops from about
  1.3208 to 1.3204. Like R3, R4 needs no groups, P6 or GRH.

### 4.3 What didn't help

- **Opposite vectors.** (Q, P) gives −x. Suppose x′ ≠ ±x. Applying R3's bound to x′ and −x gives **|cos| ≤ 1/2 + ε within a range**
  [PROVED, UNREFEREED]. So opposite pairs give lines about 60° apart. Going from an antipodal code to lines saves only a factor of 2,
  not an exponent. The version of Prop. K for even polynomials uses the same largest-zero threshold and has the same dimension growth.
  So it appears to give the same exponent [a sketch, not written out]. x and −x can't both be in one of Lemma C's caps. The opposite
  vectors give a lower bound on inner products there, and I didn't find a usable asymptotic bound for that case. I didn't prove
  that the antipodal condition can't help.
- **Cross terms.** ⟨x, x′⟩ = 2(θ(J) + θ(K)) − θ(U∩U′) exactly. Pairs with no cross terms have θ(U∩U′) = θ(J) + θ(K), and S2 alone
  lets that reach its limit. So S2 and the size balance alone don't rule out such pairs. Knowing only the average overlap doesn't help
  directly, because KL needs a bound for every pair. Check 3 has pairs that meet the limit exactly.
- **An embedding that keeps the cross terms.** Adding a second block of coordinates, 1_U − 2a, turns ⟨x, x′⟩ into
  2(|J| + |K|) − 4a²n in the equal-weight model with |P| = |Q| = an. The cosine is then at most (1−2a)/(2−2a), up to o(1), but the
  dimension doubles. At a = 0.18, hand arithmetic gave an exponent of about 0.52, which is worse. I didn't optimise the embedding.
- **Fixing a few coordinates.** Fixing a fraction τ of coordinates, chosen to match the solution's proportions, lowers the dimension and the
  cosine. Starting from R3, a first-order estimate by hand changes the exponent by about (H₃(a) − 1.13)τ, where H₃(a) = h(2a) + 2a.
  That helps for a below about 0.14, but not in the middle range, so this estimate doesn't improve the maximum over all a [heuristic].
- **Not tried:** LP or SDP bounds on the three-symbol scheme, or conditions on three or more solutions. With t = 2, Referee 3's
  random-coding figure is 0.1807. I didn't reproduce it, and it isn't a limit on what arithmetic could give.

## 5. Checks (`checks.py`, about 1.2 seconds, one thread, `nice`, `python3 -I`)

| Check | Result | What it shows and doesn't show |
|---|---|---|
| **1. Constants.** 40-digit decimal intervals with outward rounding on every operation. Logs use my atanh series with a tail bound. Square roots are checked by squaring. | 0.4413169458 < c₂ ≤ 0.44135 < log₂1.358. 581 cells, with their endpoints checked to cover [0, 1/2] without gaps. κ(60°) = 0.40141354608572… < log₂1.321 = 0.40163046…. R4: see §4.2. | **Rigorous**, given Python's directed rounding and the monotonicity in §2.2. This is a computer-assisted certificate, not a formal proof. |
| **2. Analogue** (u + σ_P)(w + σ_Q) = ±1, with \|u\|, \|w\| ≤ 4 and Q made of at most 5 primes ≤ 47. Pairs share u, w and the sign. Factorisation is complete. | 68 solutions and 176 comparisons, counting both directions. K is nonempty in 50 and contains 2 in 27. J and K are both nonempty in 10. At least one of P∩Q′ and Q∩P′ is nonempty in 74, and both are in 4. **0 failures** of M(K)² \| c or v_q(c) ≥ 2. **0 failures** of the size bound, or of R3's inner-product inequality adjusted for u and w, in the 162 comparisons with all primes ≤ 30,000. \|c\| = M(K)² in 24 of the 50. | S2's divisibility and size bound use exact arithmetic. The inner-product test uses floats. These are real solutions of the analogue, not of #307. The other 14 comparisons include a larger prime and were tested only for divisibility. The sample overlaps Referee 3's test A, though the code is separate. It says nothing about asymptotics or how many #307 solutions exist. |
| **3. Extended ternary Golay code.** It has 264 weight-6 words in {0, ±1}¹². | Largest inner product 3, **exactly half of \|x\|² = 6**. Prop. K's bound is about 2,804. 110 words have \|P\| = \|Q\| = 3. They satisfy (1′) with ε = 0 in both directions, and the finite R2 bound is 660. | The code checks and the finite R2 bound are exact. The Prop. K value uses floats. It's a nontrivial example of the abstract conditions, and the cosine limit 1/2 is reached. It's a single finite case, so it says nothing about asymptotic sharpness or #307. |
| **4. Finite Prop. K at 60°, against known kissing configurations** | Configuration size ≤ bound: n = 4: 24 ≤ 34; 5: 40 ≤ 65; 6: 72 ≤ 120; 7: 126 ≤ 226; 8: 240 ≤ 461; 16: 4,320 ≤ 23,500; 24: 196,560 ≤ 629,190. | Floating-point sanity check. It would catch a badly wrong formula, but it doesn't prove the asymptotic bound. The configuration sizes are standard values from memory, not looked up for this review. |

I also ran one unsaved floating-point script to find the minimum in §4.2. No proof uses it.

## 6. Sources and prior art

**KL: what I read** (passages from the arXiv PDFs, not whole papers):
- **Helfgott–Venkatesh, arXiv math/0405180 (JAMS 19 (2006) 527–550), Prop. 3.7 and (3.26).** This is the best source I reached, and the
  one to cite. It states the formula for **0 < θ < π/2** and a **minimum angle of at least θ** on the unit sphere of R^n. Its o(1) is
  uniform and explicit on closed subintervals of that range. At **π/3** it gives **0.40141…** (printed without the o(1) that the
  general formula has). Its proof cites KL, with expositions by Levenshtein and Conway–Sloane (ch. 9), which I didn't read.
- **Cohn–Zhao, arXiv 1212.5966 (Duke 2014), (2.6) and footnote 1.** It gives the same formula, for 0 < θ < π/2, and the same definition of
  A(n, θ). It says the formula comes from **Theorem 4 of KL78**. Its ≲ is a one-sided asymptotic bound, as R3 needs. The footnote
  says (2.6) can be improved below 1.0995… radians (about 63°).
- **Sardari–Zargar, arXiv 2001.00185, (4)–(12), Lemma 2.1 and part of Prop. 2.2.** It gives θ* = 62.997…° and the
  comparison used in §4.2.
- **Manin–Marcolli, arXiv 1801.01552, (2.5).** I checked the source Referee 3 used, and the formula matches. Its printed range includes
  the endpoints 0 and 90°, and its o(1) isn't shown. R3 needs neither endpoint. Cite one of the first two instead.
- **Musin, arXiv math/0309430:** one line, giving the kissing exponent as 0.401. At that precision it can't separate κ(60°) = 0.4014
  from κ* = 0.4009.
- **Don't copy:** a search summary says arXiv 1803.02702 prints ".4041…". That disagrees with the formula and looks like swapped
  digits. I didn't open the paper.

**Not read: the 1978 KL paper.** Its Math-Net.Ru record (ppi1518) includes a full-text PDF link. I requested that link once. The server
returned HTTP 403 and an HTML page, not the PDF. I treated that as an access block: I didn't retry, change the client or
look for a mirror. So anything here about the paper's contents is secondhand. The fetch tool's summary of its abstract agrees
with the range 0 < Θ < π/2.

**A precedent for the method (read in part).** Helfgott–Venkatesh bound integral points on elliptic curves this way. They slice
the points so that any two in a slice are **almost 60° apart** in the Mordell–Weil lattice, then apply KL. They say they follow
Helfgott, Acta Arith. 111 or later work cited as [He] (Acta Arith. 115 (2004)), §4. They also say the idea that such points tend to
stay apart is already in Silverman (1987) and Gross–Silverman (1995). I didn't read those three. So the general strategy behind R3
isn't new. I haven't found S2 or this use of the strategy on #307.

**Not found in the sources below:** Lemma S2; or a kissing-number, spherical-code or coding bound for #307, 2-cycles of the
arithmetic derivative, or unit-fraction equations. This was a limited search, not a novelty claim.
- **Web:** I ran 11 searches. Five were about KL, lines or the cap step, and one was about Helfgott–Venkatesh. Four covered
  arithmetic-derivative 2-cycles, products of reciprocal sums over primes, unit fractions with codes, and Giuga or pseudoperfect
  numbers with sphere packing. The last was about gap principles with spherical codes for integral points. It found nothing relevant and
  missed Helfgott–Venkatesh, so these searches can miss real precedents. They all used generic mathematics terms. I used the
  search summaries, plus passages from the five arXiv papers and the summary of the Math-Net record.
- **Working notes:** one search of Markdown, TeX and Lean files for KL, kissing numbers, spherical codes, Sidelnikov, Helfgott and P△P′. I
  searched the three matching Markdown files again for most of those terms and read the matching lines. A working log has this
  result's own entry, and the matches in the other two weren't about this method. I didn't check the four Lean matches, all in
  a copy of the Formal Conjectures library. The search skipped one working folder, which I never opened, and the folder of this note.
  The file list was capped at 30 (it returned seven), and different wording could be missed.
- **Not reached or not tried:** the 1978 paper (HTTP 403), and erdosproblems.com, MathSciNet, zbMATH, Bado's preprints, a second
  repository and a fresh read of Bonfioli (not tried).

## 7. Findings and minimal repairs

Nothing here changes a verdict. All locations are in Referee 3's report.

- **E1, §6 (from line 149): missing precedent.** Add Helfgott–Venkatesh 2006 (Prop. 3.7 and the introduction) as a precedent for
  "nearly 60° apart in slices, then KL". Any public description of R3 should credit it. The statement on lines 151–152 about what
  wasn't found is limited to this problem and the sources searched, so it's still accurate.
- **E2, §3.3 (lines 84–113) and §3.4 (from line 115): not the best known exponent at 60°.** Line 113 calls 60° the kissing-number
  angle, which is correct. But κ(60°) ≈ 0.4014 is only the direct KL bound. The cap step gives κ* ≈ 0.4009. The 0.4009 in
  §3.4, found at a = 0.18 after choosing a centre, is close to that. R4 proves a bound of about 0.4009 that covers every a at once.
  Repair: cite R4 or say "the direct KL bound".
- **E3, lines 86–91: citation.** Cite Helfgott–Venkatesh, Prop. 3.7 or Cohn–Zhao, (2.6). The formula and the open range stated there
  are right.
- **E4, lines 59–60 (the analogue only).** With a fixed integer added, P or Q can be empty, so σ ∈ (0, X] becomes σ ∈ [0, X]. The
  divisibility proof is unchanged. The strict bound on |c| could only fail if one P is empty and the other is every prime ≤ y.
  In that case one Q must be empty, so K is too. S2's final inequality becomes 1 < X·M(V), which holds for y ≥ 5, so the statement
  survives. Repair: add "(if P or P′ is empty, check the size bound separately)". #307 itself is unaffected.
- **E5, line 106 (wording).** The ranges [R, (1+ε)R) are for **|x|² = θ(U)**, not |x|. The inequality uses this correctly, but
  "lengths" on line 113 could mislead. Repair: say "squared lengths".

## 8. What each claim rests on

- **Proved by hand (re-derived):** S2, R2 up to its numerical value, the monotonicity of v₂ and δ₂, and R3 given KL.
- **Proved here and UNREFEREED:** Prop. K and its asymptotic form (from the standard facts in §3), Lemma C (a direct proof of a known
  type of bound), Theorem R4, and the two-sided cosine bound in §4.3.
- **Certified by computer:** 0.4413 < c₂ < log₂1.358, κ(60°) < log₂1.321, and the upper bound κ* < 0.400945 < log₂1.3204.
- **Exact finite checks, which aren't proofs:** divisibility and the size bound in check 2, and check 3 apart from the Prop. K value.
- **Floating point only:** the inner-product part of check 2, all Prop. K values in checks 3–4, and the location and value of the
  minimum for κ*. **By hand and not rigorous:** the numerical estimates in §4.3.
- **Taken from a citation:** the KL theorem (secondary sources; with Prop. K, R3 and R4 don't need it) and the credits for the cap step.
- **Standard results used:** PNT or Chebyshev, Mertens, type counting, Jensen, the entropy bound on binomial sums, and for
  Prop. K, the addition theorem, Schur products, Christoffel–Darboux, interlacing and Perron–Frobenius monotonicity.

None of this decides whether a solution exists, changes N(x), bounds the third-largest prime, or gives an explicit starting point.
R4, Prop. K and Lemma C need a different referee, because I wrote them.
