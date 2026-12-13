# Packet 2 referee report (referee B)

Reviews claim C121 of section N (packet 2 items 2a-2c and the switch-bound comparisons; statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../barriers/NOTE-5.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

13 December 2026 · source checked: the source note (Wright target) (71 lines). Wright, arXiv 1609.00231, Theorem 7.1 checked from the paper's own text (PDF pulled from arXiv, text extracted). No other referee report was read.

Scripts (scratch, not kept in repo): checks.py and sidon.py, run under `nice -n 15` with the erdos-307 .venv Python, exact `Fraction` arithmetic where it matters.

## Notation issue that runs through the whole packet (fix needed)
In this packet, "d(G)" must mean the **big** Davenport constant D(G): the least ℓ such that every length-ℓ sequence has a nonempty zero-sum. The draft's proof of d₂ ≤ 2d ("split 2d labels into two halves, each has a zero subsum") only works for D. With the small constant d = D − 1 (the longest zero-sum-free length), **d₂ ≤ 2d is false**. Computed, exact by brute force:

| G | D | D−1 | d₂ | d₂ ≤ 2D | d₂ ≤ 2(D−1) |
|---|---|---|---|---|---|
| Z2 | 2 | 1 | 4 | yes | **no** |
| Z3 | 3 | 2 | 6 | yes | **no** |
| Z4 | 4 | 3 | 8 | yes | **no** |
| Z5 | 5 | 4 | 10 | yes | **no** |
| Z6 | 6 | 5 | 12 | yes | **no** |
| Z2² | 3 | 2 | 5 | yes | **no** |
| Z2×Z4 | 5 | 4 | 9 | yes | **no** |
| Z3² | 5 | 4 | 8 | yes | yes |
| Z2³ | 4 | 3 | 7 | yes | **no** |

(Every row fits d₂ = D + exp(G), the known value of the k = 2 multiple-Davenport constant. That is a side observation, not used.) This matters across packets: Packet 1b's "d(G) > n − π(n)" reads naturally as the small constant. **Fix:** write D(G) everywhere in 2b, 2c and the fixed-union lemma, define it explicitly, and make Packet 1's convention agree. Wright's n(G) is D(G) (his definition: "smallest number such that a collection of at least n(G) elements must contain some subset whose product is the identity").

---

## 2a. No parallelogram on xy = 1
**VERDICT: ACCEPT** (one clarifying hypothesis).

**Certified statement.** Let c > 0. If a, a+u, a+v, a+u+v all lie on the branch {x > 0, y > 0, xy = c}, then u = 0 or v = 0. In particular, no four distinct points of that branch form a parallelogram (a, a+u, a+v, a+u+v).

**Proof check.** Q(x,y) = xy is quadratic, so Q(a+u+v) − Q(a+u) − Q(a+v) + Q(a) = B(u,v) = u_x v_y + u_y v_x. The left side is c − c − c + c = 0. A nonzero chord u between two points of the positive branch has u_x ≠ 0 (y = c/x is a function of x) and u_y of the opposite sign (c/x is strictly decreasing). Say u_x > 0 > u_y. If v_x > 0 > v_y, both terms are negative; if v_x < 0 < v_y, both are positive. Either way B ≠ 0, a contradiction. Correct and complete.

**Gap (presentational).** Positivity is essential, not decoration. On the full hyperbola there are parallelograms: (1,1), (−2,−1/2), (2,1/2), (−1,−1), with u = (−3,−3/2), v = (1,−1/2). All four products are exactly 1 and a+u+v = (−1,−1), checked in exact arithmetic. The packet says "positive branch", so it is fine; keep that wording wherever the lemma is quoted.

**Computation.** The mixed-difference identity was asserted exactly on 20,000 random rational positive-branch triples. Completing them to a parallelogram never put the fourth point on the curve with u, v ≠ 0 (0 hits).

---

## 2b. Switch bound m < d₂ ≤ 2D
**VERDICT: ACCEPT WITH FIXES** (the D-vs-d notation above, plus explicit hypotheses).

**Certified statement.** Let G be finite abelian and h ∈ G. Take an m-dimensional cube of legal configurations z ∈ {0,1}^m. Assume:
- (i) the labels are affine: g(z) = g₀ + Σ zᵢgᵢ;
- (ii) the reciprocal-sum pairs are affine: w(z) = w₀ + Σ zᵢvᵢ;
- (iii) w is injective;
- (iv) every vertex has x, y > 0 and xy < 2;
- (v) every vertex with g(z) = h has x(z)y(z) = 1;
- (vi) some vertex z* has g(z*) = h (a solution exists).

Then m < d₂(H) ≤ 2D(H) ≤ 2D(G), where H = ⟨g₁, …, g_m⟩.

If moreover x + y is constant on the cube (fixed union), then m ≤ D(H). If in addition one prime lies on the same side at every vertex, then m ≤ D(H) − 1.

**Step check.**
- *Recentring.* Recentre at z* by flipping coordinates. The labels become εᵢgᵢ and the mass vectors εᵢvᵢ, with ε = ±1. Same H, same cube. OK.
- *Two disjoint zero subsums give a contradiction.* Take disjoint nonempty I, J with zero sums. Then z*, z*⊕I, z*⊕J and z*⊕(I∪J) are all hits. By (v) all four lie on xy = 1. By (iv) all four are positive. By (ii) they have the form a, a+u, a+v, a+u+v. By (iii), u, v ≠ 0. That contradicts 2a. OK.
- *d₂ is monotone.* A sequence in H is a sequence in G, so d₂(H) ≤ d₂(G) and D(H) ≤ D(G). OK. The packet writes d₂(G), which is weaker but true.
- *d₂ ≤ 2D.* Correct only for big D (see the table).
- *Fixed union.* Solutions satisfy t² − Wt + 1 = 0, so (x,y) ∈ {(α,β),(β,α)}. With injectivity that allows at most 2 solution vertices, so at most one nonempty zero subsum I. Delete one index of I. Any zero subsum of the remaining m − 1 labels would be a second nonempty zero subsum, so the rest is zero-sum-free: m − 1 ≤ D − 1. OK.
  - With an anchor p on side P, the second solution vertex would have P₂ = Q₁ ∋ p while p ∈ P₁. That contradicts the disjointness of a genuine #307 solution. So there are no nonempty zero subsums, and m ≤ D − 1. OK. This uses the fact that hits are genuine solutions, so P ∩ Q = ∅; state it.
  - "Any other affine line of mass vectors": a line meets xy = 1 in at most 2 points. I checked the degenerate case: the quadratic coefficient u_x u_y and the linear coefficient both vanish only when xy ≡ 0 on the line. OK.
- *Injectivity (iii).* The draft justifies it this way: for squarefree P, the reduced denominator of Σ_{p∈P} 1/p is ∏P, because A ≡ M/p ≢ 0 mod p. So (x,y) determines (P,Q). Verified exactly on 2,000 random prime sets from primes < 200. With disjoint private batches and dummy bits removed, distinct z give distinct (P,Q). OK.

**Fixes.**
1. Use D(G), the big Davenport constant (see above).
2. List hypotheses (iv) and (vi) explicitly in the packet statement. The packet's "every hit … solves #307" also silently needs every cube vertex to be a legal disjoint pair. In the private-batch model that holds when the batches are disjoint from each other and from the core.
3. "A group-valued difference between states absorbs all internal coupling" is fine for private disjoint batches. It is not a proof for coupled switches. The scope section says so; keep it.

### Size-cap claims ("n − o(n) switches can be retained inside the cap")
- **Finite test: ACCEPT.** At a solution, xy = 1 and W = x + y ≥ 2. Also min(x,y) = 1/max(x,y) ≥ 1/W. If Σrᵢ ≤ r = 1/(2W), every vertex has both sums ≥ 1/(2W) > 0 and product ≤ (x+r)(y+r) = 1 + Wr + r² ≤ 1.5 + 1/(4W²) ≤ 1.5625 < 2. Random test, 200,000 trials: maximum product 1.5520 against the bound 1.5625; positivity never failed.
- **Mertens-type bound: ACCEPT** (one omitted step). The draft writes Σ_{p≤t} 1/p ≤ e·Σ p^{−s} ≤ e·log ζ(s). It omits ζ(s) ≤ 1 + 1/(s−1) = 1 + log t; add it. Numerically the bound holds comfortably: t = 10⁷ gives 3.041 against 7.720, and t = 3 gives 0.833 against 2.015. The tail claim (pool primes above n^C contribute < 1) and the claims W ≤ L and Σrᵢ ≤ L are correct for disjoint batches.
- **Bounded batch size: ACCEPT AS AN ASYMPTOTIC STATEMENT ONLY. Serious scope caveat.** The proof is correct: discarded switches number ≤ π(T) = O(n/√log n), and the remaining cost is ≤ bn/T = b/√log n = o(1/L). The dyadic prime-count argument via C(2k,k) ≤ 4^k is also correct. But the o(n) is astronomically slow. With b = 3, C = 2 and the proved L bound, computed numbers:
  - n = 10⁴: 33% of switches discarded, and the remaining mass 0.99 exceeds the allowed 1/(2L) ≈ 0.055.
  - n = 10⁶: 26% discarded; mass 0.81 against 0.049 allowed.
  - n = 10¹²: 18% discarded; mass 0.57 against 0.042 allowed.

  The cap condition b/√log n ≤ 1/(2L) needs roughly √log n ≥ 2bL, that is, log n in the thousands. A better cutoff T ≈ 2bLn improves the discarded fraction to about 2bL/log n, still above 1 at n = 10¹². **Fix:** state "n − o(n)" and "(1/2 − o(1))n" as purely asymptotic. Do not cite them as an obstruction at any computationally relevant n; there, use the finite test with the actual costs.
- **Arbitrary batch sizes: ACCEPT.** The cheapest ⌊n/(2L²)⌋ switches cost ≤ (n/(2L²))(L/n) = 1/(2L) ≤ 1/(2W). This gives D(G) ≥ d₂/2 > n/(4L²), so D(G) ≫ n/(log log n)². Correct.

### Coupling across switches ("external exact length")
**ACCEPT the pairing argument; mark the rest as sketch.** Pairing min(k, N−k) selected items with distinct unselected items gives independent exchange bits, affine masses, difference labels and injectivity (disjoint items), so the bound follows as before.

Gaps:
- "Fixed union removes the factor 2" holds only if the exchange preserves the union, for instance if "selected/unselected" means side P versus side Q. If it means in-the-pool versus out, an exchange changes the union and the factor 2 stays. State which.
- "Exact quotas in several classes", "alternating cycles in a matching" and "disjoint legal trades" are asserted, not proved. They are plausible (vertex-disjoint cycles flip independently), but injectivity and the cost budget need the same o(·) bookkeeping. Label them SKETCH, not PROVED.

---

## 2c. Counting bound for points of xy = 1 in an injective affine n-cube
**VERDICT: ACCEPT** (one rounding fix).

**Certified statement.** Let w : {0,1}^n → ℝ² be injective and affine. Then at most 2^{n−a} + 2^a·2^{(n−a)/2} vertices map into {x, y > 0, xy = 1}, where a = ⌊n/3⌋. This is at most 2·2^{2n/3+1/3} + … ≤ 2^{2n/3 + 1.1}, so it is 2^{2n/3+O(1)}. No closure of a legal family is needed.

**Proof check.** Split the coordinates into a row bits and n − a column bits, with R = 2^a and C = 2^{n−a}. Two rows and two columns give cells w₀+U_r+V_c, with u = U_{r'} − U_r ≠ 0 and v = V_{c'} − V_c ≠ 0 by injectivity. By 2a the four cells are not all successful, so the incidence matrix is K_{2,2}-free. Then Σ_j b_j(b_j − 1) ≤ R(R − 1). Cauchy–Schwarz gives E² ≤ C·Σb_j² ≤ C(E + R²), so E ≤ (C + √(C² + 4CR²))/2 ≤ C + R√C. Both terms are about 2^{2n/3}: n − a ≤ (2n+2)/3 and (n+a)/2 ≤ 2n/3. Correct.

**Computation.** The hyperbola condition actually forces more than rectangle-freeness. By 2a, the successful set S ⊂ {0,1}^n has no z₁ + z₄ = z₂ + z₃ with {z₁,z₄} ≠ {z₂,z₃}, so S is a Sidon set in ℤ^n. Exact maximum Sidon sets in {0,1}^n against the 2c bound:

| n | max Sidon | 2c bound |
|---|---|---|
| 1 | 2 | 3.4 |
| 2 | 3 | 6 |
| 3 | 5 | 8 |
| 4 | 7 | 13.7 |
| 5 | 12 | 24 |

No violation. **Remark (UNVERIFIED, not needed for acceptance):** the Sidon formulation may allow a better exponent than 2/3. I recall work by Lindström on B₂-sequences of 0–1 vectors, but did not check it. Simple entropy and counting arguments give only 0.75n or 0.79n, which is worse than 2/3.

**Fix.** Write a = ⌊n/3⌋ and the constant explicitly. The "For fixed union the bound is simply two" line is correct (see 2b).

---

## Comparison with Wright, Theorem 7.1(ii)
**VERDICT: ACCEPT WITH FIXES.** The citation is accurate. Checked against the paper's text: for a sequence A of n **non-identity** elements of multiplicative abelian G, there **exists** a nontrivial subgroup H. If s(G) < t < n − n(G), then for every h ∈ H, A has at least C(n−n(G), t−n(G)) / C(n, n(G)) distinct subsequences of length between t − n(G) and t with product h. Here s(G) = ⌈5λ(G)² Ω(λ(G)) log(3λ(G)Ω(|G|))⌉ and λ is the exponent. Wright cites "Lemma 6 of [14]" (Matomäki), so the theorem is secondhand there; I did not check Matomäki.

Asymptotic check: with d = o(n) and t = n/2, C(n−d, n/2−d)/C(n,d) = 2^{n−o(n)}, which beats 2^{2n/3}. Computed with d = √n, comparing log₂ of the Wright count against log₂ of the rectangle bound:

| n | Wright count | rectangle bound | Wright larger? |
|---|---|---|---|
| 60 | 20.6 | 41.0 | no |
| 120 | 58.9 | 81.0 | no |
| 300 | 187.0 | 201.0 | no |
| 1000 | 767.4 | 667.8 | yes |

So the contradiction is real asymptotically, but only appears around n of several hundred even for d = √n.

Fixes:
1. "The supplied subgroup" is wrong wording. H is produced by the theorem (existence), not chosen. The target h − g₀ must land in that H, which is an extra hypothesis.
2. "The theorem applies at t = ⌊n/2⌋" needs s(G) < n/2. s(G) grows like λ²·Ω(λ)·log(…), so d = o(n) does **not** imply it: λ ≤ D, but λ² can exceed n. State it as a separate hypothesis, for example λ(G)² log… = o(n).
3. The theorem needs non-identity labels. Switches with g_i = 0 must be removed first, or handled separately. Removal shrinks n.
4. The conclusion "fraction succeeding ≤ 2^{−n/3+o(n)}" is correct arithmetic, given that every counted hit is eligible (in the cap, legal) and successful. As the source notes, that is exactly what fails in practice. Keep the draft's own caveat attached.

---

## Summary
| Item | Verdict | Key issue |
|---|---|---|
| 2a | ACCEPT | Positivity essential (mixed-branch parallelogram exists) |
| 2b | ACCEPT WITH FIXES | d must be big Davenport D; d₂ ≤ 2(D−1) fails (Z2: d₂ = 4) |
| 2b size cap | ACCEPT (asymptotic only) | o(n) vacuous at realistic n: 18% discarded and mass 14× over budget at n = 10¹² |
| Coupling | Pairing ACCEPT; cycles/quotas SKETCH | Fixed-union factor-2 claim depends on the model |
| 2c | ACCEPT | Fine; Sidon reformulation might improve the exponent (unverified) |
| Wright comparison | ACCEPT WITH FIXES | H is existential; s(G) < n/2 and non-identity labels are extra hypotheses |

Not verified: Matomäki's Lemma 6 (the source of Wright 7.1); any Lindström-type improvement to 2c.
