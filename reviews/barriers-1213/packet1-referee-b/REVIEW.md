# Packet 1 referee report (referee B), 2026-12-13

Reviews claims C119, C120 of section N (packet 1 items 1a-1c (fixed covers, zero-sum certificates, the factorial-barrier remark); statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../barriers/NOTE-5.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Sources read: the packet text (notation + Packet 1), the draft (AGP audit), the independent write-up. No other referee report was read. Scripts (scratch, not kept in repo): exact-integer Python, sympy, `nice -n 15`, one process.

Summary: 1a ACCEPT WITH FIXES (true; at ratio 1 it is trivial, and the a/b form is weaker than what is true). 1b ACCEPT WITH FIXES (false as worded in the packet: the hypothesis must cover one-sided selections; with that fix the proof is right, the mass claim holds for every n by a one-line argument, and the bound can be improved). 1c ACCEPT (counterexample checked; the attribution to the lab's earlier barrier is not checked against a primary lab file).

---

## 1a. Fixed-modulus collapse

**VERDICT: ACCEPT WITH FIXES.**

**Proof check (PROVED, reconstructed).**
- gcd(A, M) = 1: modulo p in P, every term M/p' with p' ≠ p is divisible by p, and M/p is not. Same for gcd(B, N) = 1. Needs P, Q nonempty, squarefree (distinct primes).
- R | A = uN. Let g = gcd(R, N). Then R/g | u·(N/g), and gcd(R/g, N/g) = 1, so R/g | u. Same for T/gcd(T, M) | v. If x | u and y | v then xy | uv. Correct.
- s_P·s_Q = (A/M)(B/N) = uN·vM/(MN) = uv, so a ratio-1 solution means uv = 1 and both excess factors are 1, i.e. R | N and T | M. Correct.
- Ratio a/b (lowest terms): bAB = aMN. N | bAB and gcd(B, N) = 1 give N | bA; likewise M | bB. With bA = uN, bB = vM: uv·MN = b²AB = abMN, so uv = ab. If N | R | bA then R/N | u; if M | T | bB then T/M | v; so (R/N)(T/M) | ab. Correct.

**Gaps / fixes.**
1. *The hypothesis "N | A and M | B" is automatic at ratio 1.* AB = MN with gcd(A, M) = gcd(B, N) = 1 forces A = N and B = M. So at ratio 1 the conclusion "R | A implies R | N" is immediate (A = N). The statement should say so; as worded it reads as if a nontrivial collapse were being proved at ratio 1. The general (u, v) lemma is the useful content, and it matters off ratio 1 and for certificates that only guarantee divisibility.
2. *The a/b form is weaker than what is true, and its "excess" is not "omitted pool primes".* Under the packet's hypotheses the excess (R/N)(T/M) can contain primes of b, which are primes of the other side, not omitted primes. Example: P = {2}, Q = {3}, ratio 1/6, R = 3, T = 6: T/M = 3 is the Q prime 3. In my scan, 504,049 of 524,242 (R, T) pairs had excess sharing a prime with b. If the covers are drawn from their own side's pool, the right statement is sharper:
   **Tightened 1a′ (PROVED).** If R is squarefree with gcd(R, M) = 1, T is squarefree with gcd(T, N) = 1, N | R | bA and M | T | bB, then (R/N)(T/M) divides **a**. Proof: R/N is squarefree and coprime to MN, and b | MN (from bAB = aMN, gcd(a, b) = 1), so the excess is coprime to b; it divides ab, hence divides a. In particular for every unit-fraction ratio 1/b own-side covers are exact (no omission at all), not merely "at most a factor 2 omitted" at 1/2 as AGP-audit §3 says. This matches the independent write-up's (2).
   The packet should either state 1a′ or say explicitly that its "divides ab" allows cross-side primes.
3. Minor: "equivalently uv < 2" is fine because uv is a positive integer equal to the product.

**Certifiable statement.** Let P, Q be disjoint nonempty finite sets of primes, s_P s_Q = a/b in lowest terms, bA = uN, bB = vM (these are integers). Then uv = ab, and for any positive integers R | bA, T | bB: (R/gcd(R,N))·(T/gcd(T,M)) | ab. At ratio 1, A = N and B = M, so any R | A has R | N and any T | B has T | M. Plus 1a′ above.

**Computation (COMPUTED).** All disjoint nonempty (P, Q) with P ∪ Q among the first 8 primes (2..19), 2 to 6 primes, unordered: asserted gcd(A,M) = gcd(B,N) = 1, N | bA, M | bB, uv = ab in every case; for every divisor pair N | R | bA, M | T | bB (524,242 pairs) the excess divides ab: 0 violations. Own-side squarefree covers: 21,756 pairs, 16,968 with nontrivial excess, 0 violations of "excess | a". No ratio-1 pairs occur in this range (as expected).

---

## 1b. AGP barrier theorem

**VERDICT: ACCEPT WITH FIXES.** As written in the packet the statement is **false** under a natural reading; the fix is one hypothesis.

**The hypothesis gap (counterexample).** The packet says "every nonempty selection ... whose split into two sides has product below 2 is a solution". A solution needs P and Q nonempty. If sides are assigned in advance (as in AGP-style pools and in AGP-audit §1) and selections that land on only one side are outside the hypothesis, the argument breaks: a zero-sum set of large candidates may lie on one side and then nothing is contradicted. Counterexample: G = Z/2 (d = 2). Put one candidate q on side Q with label 1, and n − 1 candidates on side P with label 0. Every two-sided selection contains q and has label sum 1 ≠ 0, so the hypothesis holds vacuously. For n = 10, d = 2 but n − π(n) = 6. (Even more degenerately: everything on one side, G trivial.)
The draft flags this in AGP-audit §1 ("If the rule exempts one-sided outputs, it must separately guarantee both sides"); the packet dropped it.

**Fix.** State the hypothesis as: each candidate has a side fixed in advance (or the rule assigns sides to any selection), and every nonempty zero-sum selection with product < 2 **counting one-sided selections, whose product is 0**, is a solution. Equivalently: every nonempty zero-sum selection is either a solution or has product ≥ 2. With that, one-sided zero sums are forbidden and the proof goes through.

(Other reading, for the record: if "split" means *every* two-sided split of the selection must be a solution, the hypothesis is far stronger: any zero-sum selection of size ≥ 2 has a non-solution split, so at most one label is 0 and the other n − 1 are zero-sum-free, giving d ≥ n with no mass argument. Size-1 selections then escape, so the strict bound comes only from the side-fixed reading above. The packet should commit to one reading.)

**Proof check under the fix (PROVED).**
- At most π(n) candidates are ≤ n, so k ≥ n − π(n) candidates are > n.
- **Mass claim, all n, no prime estimates:** there are at most n candidates above n, each with 1/p < 1/n, so their total mass is < 1. That settles "check the mass claim for ALL n" in one line. (the draft's "for n ≥ 2" restriction and the Euler-product remark are not needed for this bound.)
- Any subset S of them, any split with masses x, y: x + y < 1 so xy ≤ (x+y)²/4 < 1/4; one-sided gives 0. Product < 2, not 1, so not a solution. Hence no nonempty zero-sum subsequence among these k labels: they are zero-sum-free, so d(G) ≥ k + 1 > n − π(n). Correct, including n = 1 (the single candidate's label must be nonzero, so d ≥ 2).
- Notation warning: d(G) here is the *large* Davenport constant (least length forcing a zero sum; usually written D(G)). In the Geroldinger–Halter-Koch convention d(G) = D(G) − 1 is the maximal zero-sum-free length, and the conclusion would read d(G) ≥ n − π(n). Write D(G) and define it.

**Tightening (PROVED).** The proof only needs every split product to be < 1, i.e. total mass < 2 (AM-GM gives xy < 1; x = y = 1 is excluded by strict inequality). Candidates above n/2 number ≥ n − π(⌊n/2⌋), are at most n, and each has 1/p < 2/n, so their mass is < 2. Hence
  **D(G) > n − π(⌊n/2⌋)**, and in general D(G) > the largest number of candidates whose reciprocal sum is < 2.
Examples: n = 10: 6 → 7; n = 100: 75 → 85; n = 1000: 832 → 905.

**Scope note (not an error).** The theorem constrains only certificates that are *sufficient on every subset* under the cap. It says nothing about a rule with an extra filter (lower cutoff, exact length, compulsory seed), as AGP-audit §1 "scope" says; the release text should carry that sentence.

**Computation (COMPUTED).** For n = 1..2999 and every 499th n up to 200,000: the n smallest primes > n have mass at most 0.5333 (max at n = 2: 1/3 + 1/5), and the n smallest primes > n/2 have mass at most 1.0333 (n = 3), consistent with the < 1 and < 2 bounds (which are proved anyway). Counterexample above checked by hand (every two-sided selection contains q, label sum 1).

---

## 1c. The n! barrier is for a different condition

**VERDICT: ACCEPT.**

- P = {2,3,7}, Q = {41}: M = 42, A = 21 + 14 + 6 = 41, N = 41, B = 1. A − N = 0, divisible by M; B − M = −41, divisible by N. s_P·s_Q = (41/42)(1/41) = 1/42. (COMPUTED and by hand.)
- The two congruences are necessary for a solution (a solution has A = N, B = M) and are equivalent to M/p ≡ N (mod p), N/q ≡ M (mod q) for p in P, q in Q, which is the column/sign condition in AGP-audit §2. The example shows they are not sufficient even under the cap < 2. Correct.
- The extra AGP-audit point (n! bounds the Cartesian product of the projections, not the joint image; e.g. {3,5,13} quadratic characters agree) I checked by hand for 13 ≡ 1 mod 3 and 4² ≡ 3 mod 13; consistent, but it is not part of the packet statement.
- **Not verified:** that the lab's earlier "n! barrier" was stated for exactly this split. I did not find or read the original barrier text; this attribution rests on the draft and the AGP audit only.

---

## Most serious issue
1b as stated in the packet is false: without requiring that one-sided zero-sum selections fall under the hypothesis (product 0 < 2, not a solution), sides fixed in advance give counterexamples (G = Z/2, n = 10). With that hypothesis added, the proof is correct for every n, and the bound improves to D(G) > n − π(⌊n/2⌋).
