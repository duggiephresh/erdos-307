# Brief 7: a sieve that changes shape, for prime #307. Verdict (Fable2, 2026-11-28)

> **Not yet independently refereed.** This is a one-agent argument, copied as written. Read it as a claim to check.
> It builds on Bonfioli's paper throughout. Paths refer to the working project; `VERDICT.md` is included here.

**Reached: (iii), a sharp barrier, with the exact needed input identified (ii) and shown to be the count itself.
No conditional theorem (i) under any Hardy–Littlewood / Bateman–Horn-type hypothesis is possible in a non-circular
form.** No agent was needed: every step below is a short argument on top of results already in the repo. Statements
marked [PROVED] have their proof here or a pointer; [HEURISTIC] are estimates.

Notation: P, Q disjoint finite prime sets, M(·) product, A(·) = Σ M/p, σ = A/M. Solution ⟺ A(P) = M(Q) and
A(Q) = M(P) (Bonfioli thm:structure).

## 1. The key structural question: can it be one new prime per step? YES for every free choice, and that is not the wall
- **One-sided determinacy [PROVED, Bonfioli].** In a solution, P is exactly the set of prime divisors of A(Q). So a
  solution is one prime set Q such that A(Q) is squarefree and A(rad A(Q)) = M(Q). All of P is DETERMINED by Q.
- **Free choices cost one prime each, with no parity problem [PROVED, trivial].** For a prime set Q1 and any R coprime
  to M(Q1)·A(Q1): A(Q1 ∪ {z}) = A(Q1)·z + M(Q1), so R | A(Q1 ∪ {z}) ⟺ z ≡ −M(Q1)/A(Q1) (mod R). One residue class;
  Dirichlet gives infinitely many primes z. So which small primes land on the P side can be PRESCRIBED with a single
  free prime. The mass condition (σ(P) + σ(Q) ≥ 2, 59 small primes) is therefore not the obstruction to a sieve.
- **What remains is not a prime-detection event.** After the free choices, the rest of the solution is determined, and
  the condition is an exact coincidence: in frame form, Δ | M0·A(Q0) + N0² with Δ = M0·N0·(1 − σσ') and the quotient p
  prime (and the same for q). The modulus Δ is as large as the number it must divide, up to the factor p. Sieves,
  Chen's method, Maynard–Tao and Zhang all detect events of probability about 1/log; parity is a statement about
  that regime. Here the event has probability about 1/Δ ≤ 10^-58 (Bonfioli: min(ΠP, ΠQ) ≥ 5.89·10^58). **The barrier
  is the size of the modulus (level of distribution 1 for a single moving modulus), not parity.**

## 2. Why the shape must change, and why that defeats every uniform Hardy–Littlewood hypothesis
- **Fixed base + one free prime gives finitely many trials [PROVED].** Fix (P0, Q0) and let z be a free prime added to
  one side. The closers p(z), q(z) are rational functions of z with denominator Δ(z) = Δ1·z − c (linear). Integrality
  forces Δ(z) to divide a fixed integer K(P0, Q0) (the resultant), which is non-zero by Bonfioli prop:nofamily. So at
  most τ(K) values of z, each a divisor of K in a fixed class mod Δ1.
- **Any fixed number of free primes: finitely many solutions [PROVED, prop:levelfinite / compactness].**
- Hence an infinite supply of trials exists only across bases of growing size: each trial is a different system with
  ONE evaluation point. Hardy–Littlewood, Bateman–Horn, Dickson, Schinzel, and their uniform or on-average versions
  (Skorobogatov–Sofos, Browning–Sofos–Teräväinen; `sprint/antigravity/search4/bh_on_average.md`) all count prime
  values of polynomial tuples over many evaluation points n ≤ X with integrality automatic. Here integrality is the
  rare event and each system is evaluated once. **No hypothesis of that type implies existence;** a hypothesis that
  does is the statement "the frame residues num_B mod Δ_B are Poisson at scale 1/Δ_B over bases", which is the
  expected count itself (V3: 2.70·10^-89·ln Y) and the averaging problem already closed in rounds R4-B / R6-B.
  This is the exact input (ii), and it is circular.
- Elliott–Halberstam does not help either: it averages one residue class over MANY moduli for consecutive integers;
  here there is one modulus per trial and the trials are not consecutive integers.

## 3. Birch / Cook–Magyar [PROVED]
Clearing denominators: F = e_k(x)·e_l(y) − e_{k−1}(x)·e_{l−1}(y), n = k + l variables, multilinear.
- Degree d = n, top form the single monomial x_1···x_k·y_1···y_l, whose singular locus (two coordinates zero) has
  dimension n − 2. Birch needs n − dim Sing > (d − 1)·2^d; here 2 against (n − 1)·2^n. Cook–Magyar (prime variables)
  needs more.
- Worse, the real density is zero in every expanding box: if all variables exceed T > √(kl) then
  σ(P)σ(Q) ≤ kl/T² < 1. So the singular integral vanishes; solutions exist only with about 59 coordinates bounded
  by a few hundred. The circle method has no main term to offer. Fixing most variables and counting the last few is
  the frame equation again (two variables: a divisor problem with one admissible divisor).

## 4. One-sided progress (primes on one side, pairwise-coprime integers on the other)
- **No descent is possible [PROVED].** With Q a prime set and P pairwise coprime, σ(P) is in lowest terms with
  denominator M(P), so M(P) = A(Q): P is a factorization of the fixed integer A(Q) into pairwise-coprime parts. The
  only freedom is how the prime powers of A(Q) are grouped.
- **Count [HEURISTIC, unverified].** Engineer R | A(Q) with one free prime z as in §1 (R the product of the ~59 small
  primes not in Q1, about 10^124). The groupings number about Bell(59) ≈ 10^58, against an exact equality of integers
  of size about R·c. Expected hits ≈ (Bell(59)/R)·Σ 1/k ≈ 10^-66·log. Better than 10^-88, equally out of reach.
  Not a stated problem. Almost-prime versions (P_2 on one side) fail for the same reason: Chen-type sieves give
  1/log-probability events, not exact divisibility.
- A prime-only DESCENT fails for a related reason already logged (R4-C): the step element is ⌈E/D⌉ + k, and keeping
  D' ≤ D needs that one specific integer to be prime; with prime gaps the deviation grows by log s per step.

## 5. What a "sieve that changes shape" would have to be
A theorem giving Poisson statistics, at the finest scale 1/Δ, for the residues of a multiplicative-derivative
quantity modulo a modulus built from the same variables, across a family whose dimension grows. Nearest known
analogues are equally open: amicable pairs and sociable cycles (no method proves a cycle exists except by
exhibiting one), Wieferich and Wall–Sun–Sun primes. #307 with primes asks for a 2-cycle of the arithmetic derivative,
and the first one is expected near 10^(10^88).

## Two later inputs (main session, 2026-11-28)
- Quantitative form of §1: by Linnik (Xylouris, L = 5; statement not re-verified here) the free prime z can be taken
  ≪ R^5, so prescribing the small primes costs one prime of explicit size. It does not touch §2.
- #307 over Z[i] and Z[ω] has small solutions when units are free (pipeline/explore307_gaussian/REPORT.md). This
  fits the picture: mass is what forces 59 or more primes over Z, and that is what makes Δ ≥ 10^58. Remove the
  positivity constraint and the same exact-divisibility event has a small modulus and is found by search. So the
  two statements "mass is the obstruction" and "exact divisibility by a huge modulus is the barrier to a sieve" are
  the same fact seen from the two sides: mass is free to ARRANGE (one prime), but it fixes the SIZE of the coincidence.

## Prior work checked
VERDICT.md (Brief 3), V3, pipeline/explore307/REPORT.md, sprint/antigravity/search4/*, docs/SPRINT.md (R4-B, R4-C,
R6-B, F3-306), loop/LEDGER.md (prime-step tricks, last-three-primes solver), Bonfioli (structure, nofamily,
levelfinite, his hypothesis (H) at l.2972). New here: §1's "one prime per step is free, so parity is not the
barrier", §2's finiteness with one free prime and the non-applicability argument, §3's vanishing singular integral,
§4's F4 argument and estimate. Not checked against Cook–Magyar's paper text (the variable count alone decides).
