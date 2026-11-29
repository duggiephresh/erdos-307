# Minimum size of a prime solution of #307

Setting. A prime solution is a pair of disjoint finite sets P, Q of primes solving #307 in the form of `CLAIMS.md` (C1–C3), with U = P ∪ Q, N = ∏U, A = ∏P, B = ∏Q. Three results are recorded here (Theorem B′ strengthens Theorem B). None decides #307.

Notation: T(U) = Σ_{u∈U} 1/u, σ_P = Σ_{p∈P} 1/p, σ_Q = Σ_{q∈Q} 1/q, N′ = Σ_{u∈U} N/u. All scripts run from this folder.

## Facts used

- **(R) Rigidity.** The numerator of σ_P in lowest terms is B, so σ_P = B/A and σ_Q = A/B. Hence N′ = A² + B², and T(U) = σ_P + σ_Q > 2 strictly (A ≠ B).
- **(Par) Parity.** If A and B are odd, the numerator Σ_{p∈P} A/p ≡ |P| (mod 2) is a sum of odd terms and equals B, which is odd. So |P| is odd, likewise |Q|, and |U| is even.
- **(L) Legendre condition.** For odd ℓ ∈ U every term of N′ except N/ℓ is divisible by ℓ, so N′ ≡ N/ℓ (mod ℓ). Since N′ = A² + B² and ℓ divides exactly one of A, B, the
  residue N′ is a nonzero square mod ℓ. Hence (N/ℓ | ℓ) = +1 for every odd ℓ ∈ U. This uses no assumption about 2.
- **(M) Mass.** T(U) > 2.

(R), (Par), (L) and (M) are Bonfioli's (see `CLAIMS.md` C3 and `PRIOR_ART.md`); they are restated because the proofs below use them in a particular combination.

## Theorem A (all-odd case)

**Statement.** If 2 ∉ P ∪ Q, then |P ∪ Q| ≥ 1414 and ∏P, ∏Q > 10^2523.9.

**Proof.**

1. *Mass level.* Let T_k be the sum of reciprocals of the first k odd primes. Exact rational arithmetic gives T_1411 = 1.99993587… < 2 < T_1412 = 2.00002069…. So (M) forces |U| ≥ 1412.
2. *Parity.* By (Par), |U| is even, so |U| = 1413 is impossible. It remains to exclude |U| = 1412.
3. *Forced primes.* Let |U| = 1412 = k. If p is one of the first k + 1 odd primes and p ∉ U, then T(U) ≤ T_{k+1} − 1/p. So p ∈ U whenever T_{k+1} − 1/p ≤ 2. This holds for
   exactly 1174 primes, the odd primes up to 9479 (an initial segment). Call this set F.
4. *Pool.* Every u ∈ U satisfies T_{k−1} + 1/u ≥ T(U) > 2, so u < 1/(2 − T_1411) = 15592.457. There are 1817 odd primes below this bound, of which 643 are not in F. Call them free.
5. *GF(2) system.* For ℓ ∈ F (so ℓ ∈ U), (L) says ∏_{p∈U, p≠ℓ} (p | ℓ) = +1. With x_p ∈ {0,1} the indicator of p ∈ U, this reads
   Σ_{p ∈ F∖{ℓ}} [(p|ℓ) = −1] + Σ_{p free} x_p·[(p|ℓ) = −1] ≡ 0 (mod 2).
   This is an affine equation over GF(2) in the 643 free indicators; primes outside the pool are not in U. The cardinality constraint Σ x_p = 238 is not used.
6. *Certificate.* A subset C ⊆ F of 326 primes (`allodd_cert_1412.json`) has the following property. Summing the 326 equations, the coefficient of every free prime is
   even (c(p) = Σ_{ℓ∈C, ℓ≠p} [(p|ℓ) = −1] ≡ 0 for all 643 free p), while the constant over F is odd. The sum reads 0 ≡ 1, a contradiction. So |U| = 1412 is impossible.
7. *Coverage.* |U| ≤ 1411 is excluded by mass (step 1), 1412 by the certificate, 1413 by parity. Hence |U| ≥ 1414.
8. *Size.* A² = N·σ_Q and σ_Q = 1/σ_P > 1/T(U), so A² > N/T(U); the same holds for B. For |U| = k the quantity N/T(U) is at least Π_k/T_k (Π_k = product of the first k odd primes),
   and Π_k/T_k increases with k. So the minimum over |U| ≥ 1414 is at k = 1414, where log₁₀ √(Π_1414/T_1414) = 2523.9577 > 2523.9.

**Scripts and outputs.**

- `allodd_level.py` (exact `Fraction` mass comparisons) builds the system and finds the certificate by Gaussian elimination with tracking, and re-checks it from the Legendre symbols.
  It writes `allodd_cert_1412.json`.
- `verify_allodd_cert.py` re-checks the certificate with different code (sympy Legendre symbols, integer mass comparisons); output `verify_allodd_cert.out`, about 10 s. Requires Python 3 with sympy.
- The independent verifier `reviews/min-size/ref_verify_cert.py` also reproduces the figure 2523.9577.
- The certificate is small enough to state in a proof assistant (326 equations over 1817 primes); no formalisation has been done.

**Relation to the literature.** Bonfioli has |U| ≥ 1412 and min(A, B) > 10^2519 in the all-odd case. The mass bound, (L) and (Par) are his. What is new here is combining the Legendre conditions of
all forced primes into one linear system over GF(2) on the whole support.

## Theorem B (largest prime)

**Statement.** Every prime solution has max(P ∪ Q) ≥ 503.

**Reduction.** The odd primes up to 500 have Σ 1/p = 1.5967 < 2, so by (M) a support inside the primes ≤ 500 must contain 2. Hence it is enough to show that no set U with
2 ∈ U ⊆ {primes ≤ 500} satisfies (M) and (L); the next prime after 499 is 503.

**Search (`maxprime.c`, with Python version `maxprime.py`).** A complete depth-first search over subsets U ⊇ {2} of the 95 primes ≤ 500, deciding the odd primes in increasing order. Two prunes:

- *Mass.* A node is discarded when (mass so far) + (sum of reciprocals of the undecided primes) < 2 − 10⁻⁹. This is floating point over at most 95 terms (rounding error about 10⁻¹⁴), so a discarded node
  has true mass < 2 and the prune is sound. A leaf that survives would be re-checked in exact arithmetic by `verify_leaves.py`.
- *Legendre / GF(2).* Whenever an odd prime ℓ is put into U, its condition (L) is added as an affine equation over GF(2) in the indicators of the primes still undecided, with the contribution of the
  already decided primes (2 included) in the constant. The equations are kept in echelon form with pivot at the lowest undecided index; deciding a variable substitutes it and re-inserts the remaining
  rows. A row reduced to 0 = 1 prunes the node. Rows always involve only undecided variables.

The masks are 128-bit, enough for 94 odd primes. All Legendre arithmetic is exact (powers modulo numbers below 500²).

**Sharding.** The tree above depth 40 is the same in every shard. Each depth-40 node gets a counter, and shard i of 3 takes the nodes whose counter is ≡ i (mod 3); the shards partition the space.

**Result.** At X = 500: 8,732,004,900 + 8,733,336,956 + 8,730,453,870 = 26,195,795,726 nodes in the three shards (`run500_0..2.out`, `.err`), every shard finished, zero leaves; no
leaf reached the exact mass check. Hence no solution has max(P ∪ Q) ≤ 500, i.e. max(P ∪ Q) ≥ 503.

**Cross-checks.**

- `test_maxprime.py` compares the Python search with exhaustive enumeration on five small cases with a lowered mass target (output `test_maxprime.out`): leaf counts 7, 6, 43, 14, 37 agree.
- The C and Python node counts agree at X = 350 and 400 (1,630,047 nodes at X = 400).
- `reviews/min-size/brute.c` is an independent brute force: it enumerates every omitted set whose reciprocal sum is below the slack, then tests (N/ℓ | ℓ) = 1 for each odd ℓ ∈ U directly. At target 2 it gives
  1,210 candidates (X = 300), 655,673 (X = 330) and 125,694,040 (X = 350), all with zero survivors, as `maxprime.c` does. With the target lowered (`mp_tgt.c` makes it a parameter) the leaf sets of the two
  programs coincide in ten cases, for example 25 leaves at X = 60, target 1.3, and 316 at X = 140, target 1.6. Output: `reviews/min-size/brute_check.out`.

**Cost.** The search grows by about a factor 100–150 for every +50 in X; X = 550 would take on the order of several core-days.

**Scope.** Theorem B bounds the largest prime from below by a finite computation. It is not a statement about the structure of solutions, and it uses only (M) and (L).

## Theorem B′ (largest prime ≥ 577)

**Statement.** Every prime solution has max(P ∪ Q) ≥ 577.

**Reduction.** The odd primes up to 571 have Σ 1/p = 1.61525 < 2 (exact), so by (M) a support inside the primes ≤ 571 contains 2.
It is enough to show that no set U with 2 ∈ U ⊆ {primes ≤ 571} satisfies (M), (L) and the mod-4 rule below; the next prime
after 571 is 577.

**Mod-4 rule.** If 2 ∈ U, then c := #{odd p ∈ U : p ≡ 1 (mod 4)} ≡ 2 (mod 4). Proof (`reviews/min-size-577/REVIEW.md`, §2):
by (R), N′ = A² + B² ≡ 4 + 1 = 5 (mod 8) with A even; with N = 2M one has N′ ≡ M(1 + 2Σ_{odd p∈U} p) (mod 8); the product of all
the conditions (L), with quadratic reciprocity, fixes M mod 8 in terms of the counts of primes in each class mod 8; solving
gives 2c ≡ 4 (mod 8). Checked over all residue-count classes by `reviews/min-size-577/check_mod4_rule.py` (output `mod4_rule.txt`:
0 violating classes). This condition is not implied by the Legendre system.

**Search (`maxprime_mod4.c`).** A complete depth-first search over U = {2} ∪ S, S any subset of the 104 odd primes ≤ 571 (it covers
max U ≤ X, not only max U = X). Prunes: *mass* in exact integer arithmetic (w_p = ⌈10^16/p⌉, target ⌊10^16(2 − ½)⌋ for the odd
part, so a pruned node has T(U) < 2); *Legendre* conditions (L) as GF(2) equations with high-bit pivoting; the *mod-4* rule as a
parity row at the root and in full at each leaf. Surviving leaves are printed and checked exactly.

**Run record (`run571.out`).** Command `./maxprime_mod4 571 --threads 14 --split-depth 25`;
`DONE X=571 mod4=1 shard=0/1 nodes=3485326143838 leaves=2 time=18833.934s` (3,485,326,143,838 nodes, 2 leaves). The two leaves
(|U| = 73, max 563; |U| = 70, max 569) pass (M), (L) and the mod-4 rule, but for neither is N′ − 2N or N′ + 2N a square
(`check_run571_leaves.py run571.out`, output `check_run571_leaves.out`), whereas a solution has N′ ± 2N = (A ± B)². Hence no solution
has max(P ∪ Q) ≤ 571.

**Review.** `reviews/min-size-577/REVIEW.md`: SOUND. Cross-checked against `maxprime.c` (with a lowered target) and the
independent brute force `reviews/min-size/brute.c` on nine cases (identical leaf sets), shards and threads (identical), UBSan,
assertions and ThreadSanitizer (clean); at X = 500 it reproduces Theorem B (0 leaves). Two minor defects, neither affecting the
X = 571 run: (1) a shift by 64 bits (undefined behaviour) in `check_full_64`, reachable only at a lowered mass target, since at
X = 571 with target 2 the mass check fails first; (2) no NULL check after `realloc` (a failure would crash, not skip work).
`maxprime_mod4_fixed.c` applies the one-line fix of (1); the run record was produced by `maxprime_mod4.c` as published.
`verify_leaves.py` reads file arguments, not standard input.

