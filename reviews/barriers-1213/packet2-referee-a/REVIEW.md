# Packet 2, referee A: no-parallelogram lemma and switch bounds

Reviews claim C121 of section N (packet 2 items 2a-2c and the switch-bound comparisons; statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../barriers/NOTE-5.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Referee A, 2026-12-13. Source: the source note (Wright target) (71 lines, read in full). Wright's Theorem 7.1 was checked against arXiv:1609.00231 (PDF text extracted locally). I did not read any other referee's report.

## Summary

| Item | Verdict |
|---|---|
| 2a no parallelogram | ACCEPT |
| 2b switch bound m < d_2 ≤ 2d | ACCEPT WITH FIXES (Davenport convention must be fixed; minor tightening) |
| 2c rectangle bound 2^{2n/3+O(1)} | ACCEPT |
| Size cap / n − o(n) retention | ACCEPT WITH FIXES (correct asymptotically; as written it only applies once log n ≥ ~1800, so give a better cutoff) |
| Wright comparison | ACCEPT (as a conditional statement; the hypotheses must stay explicit) |
| Fixed-union and external-exact-length side claims | ACCEPT (minor remarks) |

Most serious issue: in 2b, "d(G)" must be the **big** Davenport constant D(G), the least length that forces a nonempty zero-sum subsequence. This is Wright's n(G). Under the other common convention, d(G) = D(G) − 1 (the maximal length of a zero-sum-free sequence), both "d_2 ≤ 2d" and the fixed-union bounds are false. Counterexample: G = Z_2 has D = 2 and d_2 = 4, but D − 1 = 1 gives 2d = 2 < 4. Trivial H gives D = 1, d_2 = 2, D − 1 = 0. The text needs one defining sentence.

---

## 2a. No four points a, a+u, a+v, a+u+v (u, v ≠ 0) on the positive branch of xy = c, for any c > 0

**VERDICT: ACCEPT.**

**Certified statement.** Let c > 0. If a, a+u, a+v and a+u+v all lie on {xy = c, x > 0, y > 0}, then u = 0 or v = 0. Distinctness of a+u+v from the other three points is not needed.

**Proof check.** Put Q(w) = w_x·w_y. Then Q(a+u+v) − Q(a+u) − Q(a+v) + Q(a) = u_x·v_y + u_y·v_x. This is the polarization of the quadratic form, and I verified it by expanding. It equals c − c − c + c = 0. If u ≠ 0, then a and a+u are distinct points of the graph y = c/x, which is strictly decreasing on x > 0. So u_x ≠ 0, u_y ≠ 0, and the two have opposite signs; the same holds for v. Then sign(u_x·v_y) = −sign(u_x)·sign(v_x) = sign(u_y·v_x), so the sum is nonzero, a contradiction. The proof is complete.

**Computation.** 20,000 random exact-rational triples on xy = c (c and x random rationals) were completed to a parallelogram. In no case did the fourth vertex land on the positive branch.

## 2b. m < d_2(H) ≤ d_2(G) ≤ 2·D(G)

**VERDICT: ACCEPT WITH FIXES.**

**Certified statement.** Make these assumptions:
- An m-cube of legal states, with group label g(z) = g_0 + Σ z_i·g_i in a finite abelian group G.
- Reciprocal-sum pair w(z) = w_0 + Σ z_i·v_i.
- Distinct vertices give distinct (P, Q). Hence w is injective, because the reduced denominator of Σ_{p∈P} 1/p is ∏P; check: A ≡ M/p ≢ 0 (mod p).
- Some vertex z* is a solution with g(z*) = h.
- Every vertex has positive sums and xy < 2.
- Every vertex with g = h, positive sums and xy < 2 has xy = 1.

Then m < d_2(H), where H = ⟨g_i⟩. Moreover d_2(H) ≤ d_2(G) ≤ 2·D(G), with D(G) the big Davenport constant. Equivalently, D(G) > m/2.

**Proof check.** Recentre at z* (labels become ±g_i). Two disjoint nonempty zero-sum index sets I and J make z*, z*⊕I, z*⊕J and z*⊕(I∪J) all target hits inside the cap, hence all solutions. Their w-values are a, a+u, a+v, a+u+v with u, v ≠ 0 by injectivity, which contradicts 2a. For d_2 ≤ 2D: split any 2D labels into two halves of length D, and each half has a nonempty zero-sum subsequence. Monotonicity in H ⊂ G is clear.

**Fixes.**
1. State explicitly that d(·) = D(·) is the least length forcing a nonempty zero sum (Wright's n(G)). With the other convention the inequality fails (see the Z_2 counterexample above).
2. Optional tightening: d_2 ≤ 2D is not sharp for non-cyclic groups (Z_2² has d_2 = 5 < 6), so certify "m < d_2(H)" as the principal statement. Do NOT substitute the folklore bound "D + exp(G)": it fails for Z_2³, where d_2 = 7 > 6 = D + exp (computed below).
3. The packet's "d_2(G)" is fine; the draft's "d_2(H)" is stronger. Both hold.
4. Hypotheses that should stay explicit in the release: the witness must be a target hit; the labels must be additive in the switch vector (true for disjoint private batches with an additive label, but an assumption in general); and the cube must lie entirely within the cap.

**Computation (exhaustive over multisets).** All values match 2D in the cyclic cases.

| G | D | d_2 | 2D | D + exp |
|---|---|---|---|---|
| Z_1 | 1 | 2 | 2 | 2 |
| Z_2 | 2 | 4 | 4 | 4 |
| Z_3 | 3 | 6 | 6 | 6 |
| Z_4 | 4 | 8 | 8 | 8 |
| Z_5 | 5 | 10 | 10 | 10 |
| Z_6 | 6 | 12 | 12 | 12 |
| Z_2² | 3 | 5 | 6 | 5 |
| Z_2×Z_4 | 5 | 9 | 10 | 9 |
| Z_3² | 5 | 8 | 10 | 8 |
| Z_2³ | 4 | 7 | 8 | 6 |

This confirms d_2 ≤ 2D in every case tested.

## 2c. At most 2^{2n/3+O(1)} solutions in an injective affine n-cube

**VERDICT: ACCEPT.**

**Certified statement.** Let w: {0,1}^n → R² be injective with w(z) = w_0 + Σ z_i·v_i. Then the number of z with w(z) on the positive branch of xy = c is at most

E ≤ 2^{n−a} + 2^{(n+a)/2}, with a = ⌊n/3⌋,

which is at most (1 + 2^{2/3})·2^{2n/3}. No closure under flips or cap is needed. The same bound E ≤ C + R·√C holds for any two lists with injective sums a_i + b_j. Under fixed union (x + y constant) the count is at most 2.

**Proof check.**
- Split the bits into a row block (R = 2^a rows) and a column block (C = 2^{n−a} columns). Then w(r, c) = f(r) + g(c).
- A 2×2 all-successful rectangle gives a parallelogram with u = f(r_2) − f(r_1) ≠ 0 and v = g(c_2) − g(c_1) ≠ 0, which 2a forbids.
- Each row pair lies in at most one column, so Σ_j b_j(b_j − 1) ≤ R(R − 1).
- Cauchy–Schwarz gives E² ≤ C·Σ b_j² ≤ C(E + R²).
- Then E ≤ (C + √(C² + 4CR²))/2 ≤ C + R√C.
- With a = ⌊n/3⌋ we have n − a ≤ (2n + 2)/3 and (n + a)/2 ≤ 2n/3.

All steps check.

**Computation.** The bound only uses "no combinatorial square" z, z⊕I, z⊕J, z⊕I⊕J (I, J disjoint and nonempty), so I computed the exact maximum size of square-free subsets of {0,1}^n by exhaustive branch and bound:

| n | exact maximum | source bound |
|---|---|---|
| 1 | 2 | 3.41 |
| 2 | 3 | 6 |
| 3 | 5 | 8 |
| 4 | 7 | 13.7 |
| 5 | 12 | 24 |

The bound holds in every case. These maxima are for the combinatorial relaxation; real geometric realizations can only be smaller. I did not determine the true growth rate; the 2/3 exponent is not claimed to be sharp and I make no sharpness claim.

## Size cap and n − o(n) retention

**VERDICT: ACCEPT WITH FIXES.** The results are correct as asymptotic statements.

**Finite test.** ACCEPT. At a solution, W = x + y ≥ 2 and min(x, y) = 1/max(x, y) ≥ 1/W. If Σ r_i ≤ r = 1/(2W), every flip pattern keeps both sums at least 1/(2W) > 0, and the product is at most 1 + Wr + r² ≤ 1.5625 < 2. Correct. Positive sums also guarantee that both sets stay nonempty.

**Mass bound.** ACCEPT. Σ_{p≤t} 1/p ≤ e·Σ p^{−s} with s = 1 + 1/log t, because p^{−1/log t} ≥ e^{−1} for p ≤ t. This is at most log ζ(s) (using −log(1 − u) ≥ u and the finite Euler product), which is at most log(1 + log t). Primes above n^C in a pool of at most n^C primes contribute less than 1. Also W ≤ L, and Σ r_i ≤ L because the batches are disjoint and |Δx_i|, |Δy_i| ≤ the batch mass.

Numerical check of Σ_{p≤t} 1/p against e·log(1 + log t):

| t | Σ 1/p | e·log(1 + log t) |
|---|---|---|
| 10 | 1.18 | 3.25 |
| 10² | 1.80 | 4.69 |
| 10⁴ | 2.48 | 6.32 |
| 10⁶ | 2.89 | 7.33 |
| 10⁷ | 3.04 | 7.72 |

**Prime counting.** ACCEPT. The product of the primes in (k, 2k] divides C(2k, k) ≤ 4^k, so there are at most k·log 4/log k such primes. Summing over dyadic ranges above √T, plus at most √T primes below, gives π(T) = O(T/log T). Discarding the switches that touch primes ≤ T removes at most π(T) switches, since the batches are disjoint.

**Bounded batch regime.**
- **Gap (effectivity, not validity).** With T = n√(log n), the condition "remaining mass b/√(log n) ≤ 1/(2L)" using the draft's own L = e·log(1 + C·log n) + 1 needs log n ≥ 1838 for (b, C) = (1, 1), log n ≥ 11080 for (2, 1), log n ≥ 13147 for (2, 2), and log n ≥ 70702 for (4, 2). Also π(T)/n is still 0.33, 0.29 and 0.27 at n = 10⁴, 10⁵ and 10⁶, so the "o(n)" is extremely slow. The statement "m = n − o(n)" is correct as an asymptotic, but has no content at any realistic n.
- **Fix.** Take T = 2bLn directly. The retained mass is then at most bn/T = 1/(2L) ≤ 1/(2W), and the discarded count is O(bLn/log n) = O(n·log log n/log n). This is a better o(n), with the same proof, and every constant is explicit.
- **Remark.** "Batch size b" should be defined so that each switch's r_i ≤ b/T. That holds whether b counts the primes per alternative or in total.

**Arbitrary batches.** ACCEPT. The cheapest ⌊n/(2L²)⌋ switches have total cost at most (n/(2L²))·(L/n) = 1/(2L) ≤ 1/(2W). Hence D(G) > m/2 ≫ n/(log log n)².

**Resulting headline bounds.** ACCEPT, with D the big Davenport constant: D(G) ≥ (1/2 − o(1))n, and D ≥ (1 − o(1))n under fixed union. Both are conditional on a witness existing, the target being attained there, and the cap hypothesis. The draft says this.

## Fixed union / anchor (side claims)

**VERDICT: ACCEPT.**
- x + y = W fixed and xy = 1 means x and y are the roots of t² − Wt + 1. By injectivity there are at most 2 solution vertices, and the second is (Q, P) because each sum determines its prime set.
- x = y is impossible because ∏P ≠ ∏Q.
- With an anchor prime fixed on one side, the swap is excluded. So there are no nonempty zero subsums, the sequence is zero-sum-free, and m ≤ D − 1.
- Without an anchor there is at most one nonempty zero subsum. Deleting one of its indices leaves a zero-sum-free sequence, so m ≤ D.
- A line meets the hyperbola in at most 2 points, so the "any affine line" remark is also correct.
- All of this needs the big-D convention.

## External exact length

**VERDICT: ACCEPT.** Pairing selected and unselected items gives min(k, N − k) independent exchange switches, with difference labels and affine masses. After discarding the items that touch small primes (O(N/√log N) items, or better with the T above), at least min(k, N − k) − o(N) pairs remain. Therefore D ≥ (min(k, N − k) − o(N))/2, and without the factor 2 under fixed union.

Minor point: "k/N away from 0 and 1" is not needed for the inequality itself, only to make it linear in N. The "polynomially many primes" hypothesis is implicitly required and should be stated in this paragraph too.

## Comparison with Wright, Theorem 7.1(ii)

**VERDICT: ACCEPT** as a conditional comparison.

**Verified against the paper.** Wright's n(G) is "the smallest number such that a collection of at least n(G) elements must contain some subset whose product is the identity", which is the big Davenport constant D(G). That supports fix 1 above. Theorem 7.1 (cited there to Matomäki, Lemma 6) reads as follows:
- A is a sequence of n non-identity elements.
- The theorem supplies a nontrivial subgroup H; we do not choose it.
- (ii) If s(G) < t < n − n(G), then for every h ∈ H at least C(n − n(G), t − n(G))/C(n, n(G)) distinct subsequences of length at most t, and at least t − n(G), have product h.
- s(G) = ⌈5λ(G)²·Ω(λ(G))·log(3λ(G)·Ω(|G|))⌉, where λ is the exponent.

The draft's paraphrase is accurate.

**Arithmetic.** With d = o(n) and t = ⌊n/2⌋, we get C(n − d, t − d)/C(n, d) = 2^{n − o(n)}, because log C(n, d) ≤ d·log(en/d) = o(n). Numerically, log₂ of the count compared with 2n/3:

| n | d | log₂ count | 2n/3 |
|---|---|---|---|
| 1000 | 10 | 906.8 | 666.7 |
| 1000 | 30 | 773.4 | 666.7 |
| 10000 | 100 | 9089.0 | 6666.7 |
| 10000 | 300 | 7747.9 | 6666.7 |

So the count exceeds the 2c bound, and the "contradiction if every counted hit is eligible and successful" is correct. So is the success fraction ≤ 2^{−n/3 + o(n)}.

**Hypotheses to keep explicit.**
- s(G) < ⌊n/2⌋. Note that s(G) grows like λ², which can be much larger than D(G).
- The relevant target difference h − g_0 must lie in Wright's H.
- The labels must be non-identity. A zero label is a free bit, and two zero labels are already excluded by 2b.
- Distinct subsequences correspond to distinct cube vertices, which holds by injectivity.

The draft does say "if the theorem applies" and "the target lies in that subgroup".

## Not verified / caveats

- Whether real #307 switch constructions satisfy the affine-label and private-batch hypotheses. This is a modelling question outside the proofs.
- The sharpness of the 2/3 exponent in 2c. Only n ≤ 5 was computed.
- d_2 values beyond the ten groups listed.

Scripts (scratch, not kept in the repo): chk.py, sq.py, num.py (not shipped).
