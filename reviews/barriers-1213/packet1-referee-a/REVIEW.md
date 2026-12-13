# Packet 1 referee report (referee A), 13 December 2026

Reviews claims C119, C120 of section N (packet 1 items 1a-1c (fixed covers, zero-sum certificates, the factorial-barrier remark); statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../barriers/NOTE-5.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Scope: items 1a, 1b, 1c of the packet text. Sources read: the draft (AGP audit) (§1, §2, §3 "other ratios"), the independent write-up (T1, T2, T4). Every proof below was reconstructed independently. Scripts were run under `nice -n 15` with the erdos-307 venv; they live only in a scratch folder (mass.py, chk.py, chk2.py) and are summarized here.

Standing facts used (both proved in-line, standard): for nonempty P, gcd(A, M) = 1, since A ≡ M/p ≢ 0 (mod p) for each p in P; likewise gcd(B, N) = 1.

---

## 1a. Fixed-modulus collapse

**VERDICT: ACCEPT WITH FIXES** (the statements are true; the ratio a/b clause is correct but stated more weakly than the setting needs, and one sentence needs a hypothesis spelled out).

### Ratio-1 / integer part. Certified as stated.
Let N | A, M | B, A = uN, B = vM (u, v ≥ 1 because A, B > 0). If R | A and T | B, put g = gcd(R, N). Then R | uN gives (R/g) | u(N/g), and gcd(R/g, N/g) = 1, so R/g | u. Likewise T/gcd(T, M) | v. Multiplying gives the claim, and s_P·s_Q = uv. At ratio 1, uv = 1 forces R | N and T | M. "uv < 2 ⇔ uv = 1" holds because uv is a positive integer. Correct.

Remark (not an error): at ratio 1 the hypothesis N | A, M | B is automatic (AB = MN with gcd(A, M) = gcd(B, N) = 1). For any other integer ratio it is a genuine assumption. In the exhaustive range below it is never satisfied (0 of 28,501 pairs), so the non-ratio-1 integer case is vacuous there.

### Reduced ratio a/b. Correct, with one fix and one sharpening.
Proof check. bAB = aMN, so MN | bAB. Since gcd(N, B) = 1, N | bA; since gcd(M, A) = 1, M | bB. Put bA = uN and bB = vM. Then uv = b²AB/(MN) = ab. If N | R | bA then R/N | u, and similarly T/M | v. So (R/N)(T/M) | ab. Correct.

**Fix 1 (state the hypothesis that makes "ab" the right bound, or sharpen to a).** In the AGP setting the cover R is built from Q-side primes and is coprime to M, and T is coprime to N. Under that hypothesis the bound sharpens to

> (R/N)(T/M) divides a.

Proof: b is squarefree (b | MN). Write b = b_P·b_Q with b_P = gcd(b, M) and b_Q = gcd(b, N). Put N' = N/b_Q and M' = M/b_P. A prime ℓ | b_Q satisfies ℓ ∤ A (otherwise ℓ would cancel from AB/MN), so N' | A, and likewise M' | B. Then u = b_P·(A/N') and v = b_Q·(B/M'), and (A/N')(B/M') = AB·b/(MN) = a. If gcd(R, M) = 1, then R/N is coprime to b_P, so R/N | A/N'. Likewise T/M | B/M'. Hence (R/N)(T/M) | a. This is the independent write-up's formula (2) in T1.2, and it is the correct statement for disjoint-pool covers. The consequence: for every unit-fraction ratio 1/b, including 1/2, no prime may be omitted.

**ab is sharp without the coprimality hypothesis** (so the packet's statement is not wrong, only weaker). Take Q = {2}, P = {3, 5}. Then A = 8, M = 15, N = 2, B = 1, and the ratio is 4/15, so a = 4 and b = 15. With R = 6 (N | 6 | bA = 120) and T = 15, we get (R/N)(T/M) = 3. This divides ab = 60 but not a = 4. Here R contains the P-prime 3, which no fixed cover of the Q-pool would contain.

**Fix 2 (wording in the draft).** The audit (§3) says "Only primes of ab can be optional, giving at most τ(ab) ordered omission pairs" and "For 1/2 at most one factor 2 can be omitted". Under the disjoint-cover hypothesis the correct statements are "only primes of a", at most τ(a) pairs, and **no** omission at 1/2. That is a strict improvement, and the "1/2 allows one omitted 2" sentence is then false as a description of what disjoint covers allow. Replace it.

**Computation.** I enumerated all 28,501 unordered disjoint nonempty pairs (P, Q) from the primes ≤ 29, assigning each prime to P, Q, or neither. For every pair I checked gcd(A, M) = gcd(B, N) = 1, N | bA, M | bB, uv = ab, b = b_P·b_Q, N' | A, M' | B, and (A/N')(B/M') = a exactly. There were 0 failures. the independent write-up's T2 table (0 violations of the a-divisibility over 52 hits with L, L' ≤ 50,000) is consistent with this, but I did not rerun it. The 2/15 example was checked by hand: (1/3 + 1/263)(1/5 + 1/7 + 1/19) = (266/789)(263/665) = 2/15, and the omitted 2 divides a = 2.

**Certifiable statement 1a.** (i) If N | A, M | B, R | A and T | B, then (R/gcd(R,N))·(T/gcd(T,M)) | s_P·s_Q. At ratio 1 this gives R | N and T | M. (ii) At reduced ratio a/b with N | R | bA and M | T | bB, (R/N)(T/M) | ab. If moreover gcd(R, M) = gcd(T, N) = 1, then (R/N)(T/M) | a.

---

## 1b. AGP barrier theorem

**VERDICT: ACCEPT WITH FIXES.** The mass claim holds for all n with a large margin: the maximum is 0.5333 < 1, at n = 2. The hypothesis has to be stated precisely, and it has to cover one-sided selections. Otherwise the bound drops by one.

### Reconstructed proof
Let C be the set of candidates that exceed n. At most π(n) distinct primes are ≤ n, so |C| ≥ n − π(n). Let T ⊆ C be any n − π(n) of them. Suppose T contained a nonempty zero-sum subsequence T'. Every split of T' has product ≤ (m/2)² by AM–GM, where m is the reciprocal mass of T' and m ≤ mass(T). If mass(T) < 2, that product is < 1 < 2. The hypothesis then makes T' a solution, which is impossible because its product ≠ 1. So the labels on T form a zero-sum-free sequence of length n − π(n), and d(G) ≥ n − π(n) + 1. That is the stated d(G) > n − π(n).

**Note: the needed threshold is mass < 2, not < 1.** The packet's "< 1, hence product < 1/4" is true but stronger than required.

### Mass claim for ALL n
Claim: for every n ≥ 1, S(n) := Σ 1/p over the **n** smallest primes > n satisfies S(n) < 1. In fact S(n) ≤ 8/15 = 0.5333. This bounds the mass of all candidates above n in any pool of n primes. Since n − π(n) ≤ n, it also bounds T.

- **Computed exactly in floating point for every n ≤ 10⁶** using a sieve to 4·10⁷ and prefix sums: max S(n) = 0.53333 at n = 2 (primes 3, 5). Sample values: S(1) = 0.5, S(3) = 0.434, S(4) = 0.511, S(10) = 0.464, S(100) = 0.344, S(286) = 0.303, S(10⁶) = 0.186. The mass of the n − π(n) smallest primes > n peaks at 0.5 (n = 1).
- **Analytic bound for n ≥ 286.** The n smallest primes > n are among p_1, …, p_{π(n)+n} ⊆ p_1, …, p_{2n}, so they are ≤ y := 2n(log 2n + log log 2n) (Rosser–Schoenfeld 1962, p_k < k(log k + log log k) for k ≥ 6). By Rosser–Schoenfeld (3.18) and (3.20), Σ_{p≤x} 1/p lies within 1/(2 log² x) of log log x + B, the lower bound for x > 1 and the upper bound for x ≥ 286. Hence
  S(n) ≤ log(log y / log n) + 1/(2 log² y) + 1/(2 log² n) ≤ log(8 log n)/log n + 1/log² n.
  The last step uses log y − log n ≤ log(4 log 2n) ≤ log(8 log n) and log(1 + x) ≤ x. The function t ↦ log(8t)/t is decreasing for 8t > e. At n = 286 the right side is 0.674 + 0.031 < 0.71, so S(n) < 0.71 for all n ≥ 286. The sharper unsimplified form gives 0.424 at n = 286 and 0.232 at n = 10⁶. **Label:** the two Rosser–Schoenfeld inequalities are quoted from memory of the standard paper (Illinois J. Math 6, 1962), not re-checked against the PDF. The finite computation covers n ≤ 10⁶ independently, so the citation is only needed beyond 10⁶, and there the margin is large (bound ≤ 0.43).

So the mass claim holds for all n ≥ 1, with no small-n exception.

### Gaps and required fixes to the statement
1. **Who chooses the split.** The packet's phrase "whose split into two sides" is ambiguous. Either reading works: sides fixed per candidate in advance, or any split after selection (sufficiency then means "some split with product < 2 is a solution"). The proof uses only that every split has product < 1. State one reading explicitly.
2. **One-sided selections (the real gap).** If a zero-sum subset T' lies entirely on one side (fixed sides), its product is 0. The hypothesis must then require such a selection to be a solution, which is impossible, so a one-sided zero sum also gives a contradiction. **If the test is only claimed sufficient for two-sided selections, the proof fails.** With fixed sides, all of C may sit on one side and its zero sums say nothing. The audit (§1) flags this: "If the rule exempts one-sided outputs, it must separately guarantee both sides." The corrected statements are:
   - Fixed sides: the hypothesis must include one-sided selections (product 0 < 2). Otherwise no bound follows from this argument.
   - Free split after selection, two-sided only: any zero-sum T' with |T'| ≥ 2 can be split two-sided and gives a contradiction. A zero-sum singleton (label 0) cannot be split two-sided and escapes. Two label-0 elements together form a two-element zero sum, so at most one element of T has label 0. Removing it leaves a zero-sum-free sequence, and the conclusion weakens to **d(G) ≥ n − π(n)**, i.e. d(G) > n − π(n) − 1.
3. **"Distinct candidate primes" with no other restriction** is what the proof uses. Primes are arbitrary, and the pool and G may depend on n. Correct as stated. With batches instead of single primes the threshold changes; see the audit's "bounded batch sizes" remark, which I did not referee.
4. The hypothesis is a hypothetical sufficiency property of a test, so the theorem is a barrier ("no such test exists with d(G) ≤ n − π(n)"). It is not a statement about #307 solutions. When the hypothesis fails it holds vacuously; e.g. trivial G with n = 1 makes the hypothesis false. That is fine.

**Certifiable statement 1b.** Let G be a finite abelian group and let n ≥ 1 distinct primes carry arbitrary labels in G, each prime assigned to side P or side Q (in advance, or by any rule applied after selection). Suppose every nonempty selection whose labels sum to 0 and whose resulting product s_P·s_Q is < 2 is a solution of #307 (both sides nonempty, product 1). One-sided selections count, with product 0. Then d(G) > n − π(n). If one-sided selections are exempt and the split is free after selection, then d(G) ≥ n − π(n). If one-sided selections are exempt and sides are fixed in advance, no bound follows from this argument. Supporting fact: for all n ≥ 1, the n smallest primes > n have reciprocal sum ≤ 8/15 < 1. Hence d(G) > n − π(n) ≥ n − o(n).

---

## 1c. The factorial barrier concerns a non-equivalent condition

**VERDICT: ACCEPT.**

- **Equivalence of the column condition and the split** (checked by hand). At the coordinate of p ∈ P, ∏ c_j^{±1} = 1 reads (M/p)·N⁻¹ ≡ 1 (mod p). Since A ≡ M/p (mod p), this is p | A − N. At q ∈ Q it reads M·(N/q)⁻¹ ≡ 1, i.e. q | B − M. Squarefreeness gives M | A − N and N | B − M. Correct.
- **Necessity:** at a solution, A = N and B = M, so the split holds. **Not sufficient:** for P = {2, 3, 7}, Q = {41}, M = 42, A = 41, N = 41, B = 1. Then A − N = 0 and B − M = −41 ≡ 0 (mod 41), and the product is (41/42)(1/41) = 1/42. All of this was verified by computation.
- **Simpler counterexample found:** P = {2, 3}, Q = {5} gives A = 5 = N and B − M = −5, with product 1/6. In the exhaustive search over the primes ≤ 29 (28,501 unordered pairs), the split holds for exactly 3 unordered pairs: ({2,3},{5}) with ratio 1/6, ({2,11},{3,19}) with ratio 13/57, and ({2,3,7},{13,29}) with ratio 41/377. None has ratio 1. Note that 1/6 is the audit's own §2 partial-cover example.
- **Side claims in the draft** (not in the packet, checked anyway). For the union {3, 5, 13}, the column image has order 48, half of the Cartesian product (96), and the squares have image of order 12. For {2, 3, 5}, the image is the full group of order 8 and the squares have image of order 2 < 3! = 6. Both match the audit's §2 claims. The point that the n! bound applies to the product of projections and not to the joint image is correct.

**Certifiable statement 1c.** The conditions M | A − N and N | B − M are necessary for #307 but not sufficient. Counterexamples: ({2,3},{5}) with product 1/6 and ({2,3,7},{41}) with product 1/42. So no barrier proved for this split transfers to #307 automatically. Moreover the factorial bound is proved only for ∏|H_i|, not for the joint image.

---

## Summary
| Item | Verdict | Key point |
|---|---|---|
| 1a | ACCEPT WITH FIXES | True as stated. For disjoint covers (gcd(R,M) = gcd(T,N) = 1) the omitted product divides **a**, not just ab. The audit's "1/2 allows one omitted 2" is then wrong: zero omissions at every 1/b. ab is sharp without disjointness (Q={2}, P={3,5}, R=6). |
| 1b | ACCEPT WITH FIXES | Mass claim holds for all n (max 8/15 at n=2; checked to 10⁶, Rosser–Schoenfeld bound beyond). The threshold needed is < 2. The hypothesis must cover one-sided selections; otherwise the bound drops to d ≥ n − π(n) (free split) or disappears (fixed sides). |
| 1c | ACCEPT | Verified. A smaller counterexample is ({2,3},{5}), product 1/6. |

Not verified: the independent write-up's T2 large scans (not rerun); the exact text of the Rosser–Schoenfeld inequalities (quoted from memory; only needed for n > 10⁶).
