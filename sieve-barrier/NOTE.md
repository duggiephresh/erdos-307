# Sieve barriers for prime Erdős #307: one free prime per step, finiteness, and the size of the modulus

Status: PROOF-UNREFEREED for the statements marked [PROVED]; [HEURISTIC] for the estimates. Builds on V. Bonfioli's
paper (*On the equation n″ = n and Erdős Problem #307*, github.com/ElVec1o/erdos307) throughout. Claims C7, C8.

**Summary.** Prescribing which small primes occur costs one free prime per step, with no parity obstruction (§1).
What remains is an exact divisibility event modulo Δ, where Δ is as large as the quantity it divides, so the barrier
to a sieve is the size of the modulus, not parity. Any fixed number of free primes gives finitely many solutions (§2),
so no Hardy–Littlewood, Bateman–Horn, Dickson or Schinzel-type hypothesis implies existence in a non-circular form
(§2), and the circle method has no main term (§3). §6 records the three global routes (nonexistence, existence by
family, barrier theorem) and why each is closed or already in the literature.

Notation: P, Q disjoint finite prime sets, M(·) the product, A(·) = Σ M/p, σ = A/M. A solution is equivalent to
A(P) = M(Q) and A(Q) = M(P) (Bonfioli, thm:structure).

## 1. One new prime per step is free, and that is not the wall
- **One-sided determinacy [PROVED, Bonfioli].** In a solution P is exactly the set of prime divisors of A(Q). So a
  solution is a prime set Q such that A(Q) is squarefree and A(rad A(Q)) = M(Q). All of P is determined by Q.
- **Free choices cost one prime each [PROVED].** For a prime set Q₁ and any R coprime to M(Q₁)·A(Q₁):
  A(Q₁ ∪ {z}) = A(Q₁)·z + M(Q₁), so R | A(Q₁ ∪ {z}) ⟺ z ≡ −M(Q₁)/A(Q₁) (mod R). This is one residue class, and
  Dirichlet gives infinitely many primes z. Hence which small primes land on the P side can be prescribed with a
  single free prime. The mass condition (σ(P) + σ(Q) ≥ 2, forcing at least 59 small primes) is not an obstruction to
  a sieve. Quantitatively, by Linnik's theorem (Xylouris, exponent L = 5; statement not re-verified here) the free
  prime can be taken ≪ R⁵.
- **What remains is not a prime-detection event.** After the free choices the rest of the solution is determined, and
  the condition is an exact coincidence: in frame form, Δ | M₀·A(Q₀) + N₀² with Δ = M₀·N₀·(1 − σσ′) and the quotient
  p prime (and the same for q). The modulus Δ is as large as the number it must divide, up to the factor p. Sieves,
  Chen's method, Maynard–Tao and Zhang detect events of probability about 1/log; parity is a statement about that
  regime. Here the event has probability about 1/Δ ≤ 10⁻⁵⁸ (Bonfioli: min(ΠP, ΠQ) ≥ 5.89·10⁵⁸). **The barrier is
  the size of the modulus (level of distribution 1 for a single moving modulus), not parity.**

## 2. Finiteness, and why uniform Hardy–Littlewood hypotheses do not apply
- **Fixed base plus one free prime gives finitely many trials [PROVED].** Fix (P₀, Q₀) and let z be a free prime added
  to one side. The closers p(z), q(z) are rational functions of z with denominator Δ(z) = Δ₁·z − c (linear).
  Integrality forces Δ(z) to divide a fixed integer K(P₀, Q₀) (the resultant), which is non-zero by Bonfioli
  prop:nofamily. So there are at most τ(K) admissible values of z, each a divisor of K in a fixed class mod Δ₁.
- **Any fixed number of free primes: finitely many solutions [PROVED, Bonfioli prop:levelfinite, compactness].**
- An infinite supply of trials therefore exists only across bases of growing size: each trial is a different system
  with one evaluation point. Hardy–Littlewood, Bateman–Horn, Dickson, Schinzel, and their uniform or on-average
  versions (Skorobogatov–Sofos, Browning–Sofos–Teräväinen) count prime values of polynomial tuples over many
  evaluation points n ≤ X with integrality automatic. Here integrality is the rare event and each system is
  evaluated once. **No hypothesis of that type implies existence.** A hypothesis that does is the statement that the
  frame residues num_B mod Δ_B are Poisson at scale 1/Δ_B over bases, which is the expected count itself (C6:
  2.70·10⁻⁸⁹·ln Y), so that input is circular.
- Elliott–Halberstam does not help either: it averages one residue class over many moduli for consecutive integers;
  here there is one modulus per trial and the trials are not consecutive integers.

## 3. Birch and Cook–Magyar [PROVED]
Clearing denominators: F = e_k(x)·e_l(y) − e_{k−1}(x)·e_{l−1}(y), n = k + l variables, multilinear.
- Degree d = n, top form the single monomial x₁···x_k·y₁···y_l, whose singular locus (two coordinates zero) has
  dimension n − 2. Birch needs n − dim Sing > (d − 1)·2^d; here 2 against (n − 1)·2ⁿ. Cook–Magyar (prime
  variables) needs more. (Not checked against the text of Cook–Magyar; the variable count alone decides.)
- The real density is zero in every expanding box: if all variables exceed T > √(kl) then σ(P)σ(Q) ≤ kl/T² < 1. So
  the singular integral vanishes; solutions exist only with about 59 coordinates bounded by a few hundred. The
  circle method has no main term to offer. Fixing most variables and counting the last few is the frame equation
  again (two variables: a divisor problem with one admissible divisor).

## 4. One-sided variants (primes on one side, pairwise-coprime integers on the other)
- **No descent [PROVED].** With Q a prime set and P pairwise coprime, σ(P) is in lowest terms with denominator M(P),
  so M(P) = A(Q): P is a factorisation of the fixed integer A(Q) into pairwise-coprime parts. The only freedom is how
  the prime powers of A(Q) are grouped.
- **Count [HEURISTIC, unverified].** Arrange R | A(Q) with one free prime z as in §1 (R the product of the about 59
  small primes not in Q₁, about 10¹²⁴). The groupings number about Bell(59) ≈ 10⁵⁸, against an exact equality of
  integers of size about R·c. Expected hits ≈ (Bell(59)/R)·Σ 1/k ≈ 10⁻⁶⁶·log. This is better than 10⁻⁸⁸ and equally
  out of reach. Almost-prime versions (P₂ on one side) fail for the same reason: Chen-type sieves give
  1/log-probability events, not exact divisibility.
- A prime-only descent fails for a related reason: the step element is ⌈E/D⌉ + k, and keeping D′ ≤ D needs that one
  specific integer to be prime; with prime gaps the deviation grows by log s per step.

## 5. What a sieve that changes shape would have to be
A theorem giving Poisson statistics, at the finest scale 1/Δ, for the residues of a multiplicative-derivative
quantity modulo a modulus built from the same variables, across a family whose dimension grows. The nearest known
analogues are equally open: amicable pairs and sociable cycles (no method proves a cycle exists except by exhibiting
one), Wieferich and Wall–Sun–Sun primes. #307 with primes asks for a 2-cycle of the arithmetic derivative, and the
first one is expected near 10^(10^88).

Consistency with the ring case: over ℤ[i] and ℤ[ω] there are small solutions when units are free
(`../number-rings/gaussian/REPORT.md`). Mass is what forces 59 or more primes over ℤ, and that makes Δ ≥ 10⁵⁸. Remove
the positivity constraint and the same exact-divisibility event has a small modulus and is found by search. So "mass
is the obstruction" and "exact divisibility by a huge modulus is the barrier to a sieve" are one fact seen from two
sides: mass is free to arrange (one prime), but it fixes the size of the coincidence.

## 6. Three global routes
All three are closed or already in Bonfioli's paper (PB). Derivations below were obtained independently and then
found there; this is corroboration, not novelty.

**Route 1, global nonexistence: not available (heuristically false).**
- A solution is a base (P₀, Q₀) plus two primes p, q fixed by a 2×2 linear system with determinant
  Δ = M₀·N₀·(1 − σ(P₀)σ(Q₀)) (PB, Frame Rule). There is one candidate per base, integral with chance about 1/Δ.
- Summing over bases: the expected number of solutions with third-largest prime ≤ Y is about 2G·log Y, where G is
  the density at 0 of 1 − σ(P₀)σ(Q₀) under the weight 1/(M₀N₀). The primality cost 1/(log p·log q) is absorbed by the
  integral over Δ; the growth comes from Σ (log L)/L over the largest base prime L. So the count diverges, with a
  constant of order 10⁻⁸⁸ because the mass must exceed 2 (59 small primes forced). The constant is computed in
  `../heuristic-constant/REPORT.md`, where "E ≈ 2G ln Y" is corrected to hold with G read as f·C_Z (and κ = 1 in the
  cruder model).
- Consequence: a nonexistence proof would contradict the only available heuristic, and a lifting no-go is exactly
  what that heuristic predicts (no local obstruction can exist if solutions exist). #307 is in the class of
  divergent-but-sparse coincidence problems (Wieferich, Wall–Sun–Sun, odd Giuga): neither direction is in reach.
- A conditional NO exists: Ufnarovski–Åhlander's conjecture (all cycles of the arithmetic derivative have period 1)
  implies NO (PB, corollary). It is not plausible given the divergent count.

**Route 2, existence by construction or conditional on Hypothesis H: impossible.**
- Compactness: along any infinite family with a fixed number of members, split constant members from those tending
  to infinity; the limit gives A_P·A_Q = 1 on the constants and the remainder is strictly positive. So there is no
  infinite family of fixed shape, polynomial or exponential (PB prop:nopoly, prop:nofamily, prop:levelfinite).
- Hence Bunyakovsky, Dickson, Schinzel's Hypothesis H and Bateman–Horn cannot yield existence: they need a family,
  and a family needs a solution already. PB states its own conditional (H) for a non-polynomial candidate family and
  notes that no named conjecture implies it.
- Search is out of reach by the count above (10⁻⁸⁸ below any reachable height; first solution near exp(10⁸⁸)).
- Analytic existence (Croot–Bloom circle method, Tang's #306) needs smooth denominators or a full-rank
  configuration; #307 is rank one with prime denominators.

**Route 3, a barrier theorem: already in PB** (prop:levelbarrier, prop:levelfinite, prop:nofamily, prop:nearmiss, and
the function-field remark that the obstruction lives at the archimedean place).

**The density ρ_crit ≈ 0.457** of the arithmetic-derivative descent is not a new handle. For a prime-only descent the
eligible density at scale n is at most 1/ln n, below 0.457 for every n > 9, so the walk is subcritical everywhere
(about 7·10⁻⁵ expected at the seed). It restates the wall.

**Open refinement.** G can be computed deterministically (a 2-D convolution of the weight over (σ(P₀), σ(Q₀)), no
Monte Carlo), replacing PB's unstable estimate by a number; this is done in `../heuristic-constant/REPORT.md`.

## References
- V. Bonfioli, *On the equation n″ = n and Erdős Problem #307*, github.com/ElVec1o/erdos307 (structure,
  nofamily, levelfinite, levelbarrier, nearmiss, Frame Rule, Hypothesis (H)).
- Skorobogatov–Sofos; Browning–Sofos–Teräväinen (Hardy–Littlewood on average); Birch (1962); Cook–Magyar; Xylouris
  (Linnik with L = 5); Ufnarovski–Åhlander (2003).
