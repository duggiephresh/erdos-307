# erdos-307-notes

What we learned about Erdős Problem #307 for primes, mostly negative, with each item labelled by how solid it is.

**Status: notes from an AI-agent research effort. Nothing here solves the problem. No human mathematician has reviewed
any of it. Several items are heuristic, and one is explicitly not yet independently refereed.**

## What the problem is

Erdős #307 asks whether there are finite sets P and Q of distinct primes, with P and Q disjoint, such that

    (sum over p in P of 1/p) * (sum over q in Q of 1/q) = 1.

No example is known and no proof that none exists is known. Variants do have solutions: if the element 1 is allowed
there are examples (Cambie), and for a coprime variant with 1 excluded (arbitrary pairwise-coprime integers instead of
primes) we found one with 973 integers, in a separate repository
([unit-fraction-solutions](https://github.com/duggiephresh/unit-fraction-solutions)). The prime version stays open.
This repository does not solve it. It records what we tried, what the numbers say, and which routes are closed.

## Why anyone would care

The problem is simple to state and is listed as open (Erdős and Graham). The notes may save someone time: they say
which natural approaches fail and why, and give a computed estimate of how large the first solution would have to be
if one exists.

## Credit first

This work is built on **V. Bonfioli's paper and repository**, *On the equation n″ = n and Erdős Problem #307*
([ElVec1o/erdos307](https://github.com/ElVec1o/erdos307)); we read version 1.76.2 (18 October 2026).
The exact structural results, the lower bounds on the number of primes, the "no family" results, the frame equations
and the analysis of #307 over number rings (item 6) are his. What we add is listed item by item, and in several places
we only re-derive or re-compute something of his. For the prime-sum identities that equal 1 (sums of 1/(pq) for
distinct semiprimes), see MathOverflow question 320838, Barbeau (1977) and A. W. Johnson's 48-term set. The original
problem is from Erdős and Graham.

## The items, with status

Status labels:
**proved** = a written argument that at least one other agent re-read and found sound; no human check.
**computer-verified** = exact arithmetic or interval arithmetic; the code is in the repository.
**heuristic** = an estimate in a stated model, not a theorem.
**not yet refereed** = written by one agent and not checked by another.

### 1. The exact frame (proved, Bonfioli's)

Write M(S) for the product of a set S of primes and A(S) for the sum of M(S)/p over p in S. Then a solution is exactly a
pair with A(P) = M(Q) and A(Q) = M(P) (Bonfioli, theorem "structure"). So P is determined by Q: P is the set of prime
factors of A(Q), which must be squarefree. Our engine reproduces the known examples that use the number 1 (Cambie's) and
a signed solution with sum exactly 1/17. This part was already in his paper; we only used it.

### 2. Structured prime sets and near-misses (computer-verified data; summary only)

- 244 structured prime sets from about 35 families (Giuga-type, primary pseudoperfect, Sylvester, Carmichael, and
  others) were tested. No hit. The best relative defect was 0.28. No family beats random sets on the number of prime
  factors of A, on squarefreeness, or on usable primes.
- Near-misses over exhaustive pools of size up to 20 (202 trials) match the random model of item 4 (Kolmogorov–Smirnov
  D = 0.044 against a critical value of 0.096). Larger primes are slightly worse than random. There is no
  better-than-random structure.
- Loosened versions: unsigned prime-only sums with product at least 1/2 give no hits in the range searched. Three sets,
  prime powers, signs and one composite give no product of exactly 1 (the composite hits reduce to 1/2 + 1/3 + 1/6). The
  only cheap way to get product 1 is to allow an element of weight at least 1 (Cambie).
- Not done: a model comparison for two published near-miss records (6.5e-9 at 144 primes, 4.9e-10 at 60 primes).
- Source: `explore307/REPORT.md`. This is a summary saved by the main session; the agent's full text is not in the
  repository, so treat the numbers as reported.

### 3. What the obstruction is (heuristic interpretation, with a proved piece)

Two things stand in the way, in this order.
- **Mass.** The two sums must multiply to 1, which forces the total of all the reciprocals to be at least 2, which
  needs at least 59 primes (Bonfioli's lower bound; proved).
- **Exact equality.** Once enough primes are present, the problem is an exact equality between two huge integers,
  A(P) = M(Q) and A(Q) = M(P). Congruence conditions do not obstruct it.

The item-2 data are consistent with this picture. It is an interpretation, not a theorem.

### 4. The heuristic constant, and when the first solution would appear (heuristic)

In a probabilistic model where each prime goes to P, to Q, or to neither, with weights proportional to 1/p, the density of
the product of the two sums at exactly 1 is f(1), and

    log10 f(1) = −88.4176  (numerical error about 0.0001)

computed by two independent methods (a Fourier method and a grid method) that agree to 3e-5, with the cutoff on
exactly-summed primes varied without effect, and with an exact brute-force check on toy cases (agreement to 1e-10
relative). On Bonfioli's own normalisation the value is log10 f = −87.74. The expected number of solutions grows like
2.7e-89 · ln Y, so the first solution, if the model is right, has third-largest prime of order 10^(10^88.2).
Both directions of #307 stay open. This is a statement about a model.

**Relation to Bonfioli's calibration.** Our computed constant differs from his published calibration; we are checking
this with him. Bonfioli himself treats his stratified size estimates as unstable and records no numerical prediction.

What the model assumes and what is not shown: equidistribution at the finest scales, and the integrality and primality
probabilities, are inputs to the model and not proved. The code was written and run by one agent and **not re-run by a
second agent**; the toy check was verified by the agent that wrote it. Source: `heuristic-constant/REPORT.md`, files
`core.py`, `density.py`, `toy.py`.

### 5. Why a sieve does not obviously help (reasoned, not yet independently refereed)

This item is a one-agent argument with short proofs on top of results in Bonfioli's paper and our earlier notes.
**It has not been independently refereed.** Please read it as a claim to check.

- **One free prime per step is enough to prescribe small primes (proved, elementary).** To make a chosen modulus R divide
  A(Q ∪ {z}) = A(Q)·z + M(Q), z has to lie in one residue class mod R, and Dirichlet gives infinitely many such primes.
  So the "mass" condition does not stop a sieve from steering which small primes appear.
- **Where it breaks.** After those free choices the rest is determined, and what is left is an exact divisibility
  by a modulus Δ that is as large as the quantity it divides. Sieve methods detect events of probability about 1/log.
  Here the event has probability about 1/Δ, and Δ is at least about 10^58 (from Bonfioli's lower bound on the product
  of the primes). We read this as the barrier: the size of the modulus, not parity.
- **No non-circular conditional theorem.** With a fixed base and one free prime there are only finitely many trials,
  and with any fixed number of free primes there are finitely many solutions (Bonfioli's compactness result). Infinitely
  many trials require bases of growing size, with one evaluation point per system. Hardy–Littlewood, Bateman–Horn,
  Dickson, Schinzel and their on-average forms count prime values over many evaluation points where integrality is
  automatic. Here integrality is the rare event. The hypothesis that would imply existence is the same statement as the
  expected count of item 4, so it is circular. Elliott–Halberstam does not help for a similar reason. (Bonfioli's
  "No polynomial families" already rules out reducing #307 to Bunyakovsky, Schinzel or Bateman–Horn by a fixed-shape
  family.)
- **The circle method has no main term.** After clearing denominators the equation is multilinear in n = k + l
  variables, of degree n, with top form a single monomial. Birch's criterion needs n minus the dimension of the
  singular locus to exceed (d − 1)·2^d; here that is 2 against (n − 1)·2^n. The singular integral is zero in every
  expanding box, because if all variables exceed T > sqrt(kl) then the product of the two sums is below 1. We did not
  read Cook and Magyar's paper text; the variable count alone decides the Birch case.
- **One side prime, the other side pairwise coprime integers.** Then P is a factorisation of the fixed integer A(Q), so
  there is no descent. A rough count gives an expected 10^-66 times a log factor. This is a heuristic, unverified, and
  not a stated problem.
- A quantitative form uses Linnik's theorem with Xylouris's exponent L = 5 to bound the free prime. That statement was
  not re-verified.

Source: `sieve-barrier/BRIEF7_shape_sieve.md` (with `VERDICT.md`, which it cites).

### 6. #307 over imaginary quadratic rings (building on Bonfioli's ring analysis)

**What is Bonfioli's.** His paper already treats #307 as two-cycles of twisted derivatives over Z[i], Z[√−2], Z[ω] and
real quadratic rings. He exhibits solutions over all of these (sixteen genuine Gaussian cycles, a sign-twisted cycle
over Z[√−2], Eisenstein cycles), gives the exact descent of conjugation-stable cycles to Z, the unit-rank dichotomy
(finite unit group: isolated solutions; positive unit rank: curves), and proves that cycles do not breed (no
multiplicative transport (ca, cb)). He also notes that infinitude in the rank-zero rings would need a
Bateman–Horn/Schinzel-type recurrence. **Existence of solutions over Z[i], Z[√−2] and Z[ω] is his result, not ours.**

Two of our examples are his cycles, re-found independently by our searches and re-verified exactly:

    Z[i]:     Q = {1+i, 2+7i, 6+11i},       P = {−3i, 1−2i, 2−i, 6+5i}
    Z[√−2]:   Q = {√−2, 3+√−2, −3+16√−2},   P = {1−√−2, −1−√−2, 5, 5−3√−2}   (5 is inert)

The Z[√−2] example is worth seeing because that ring's only units are ±1, the same twisting freedom as Z: the complex
embedding alone carries the phenomenon (Bonfioli makes the same point).

**What we add, novelty "as far as checked against Bonfioli's paper".** All proofs below were re-derived by an
independent referee agent (`number-rings/rings/REVIEW/REVIEW.md`), whose corrections are applied here.
- **Additive extension theorem (proved, any UFD).** If a solution (P, Q) properly contains a sub-solution (P₀, Q₀),
  then it adds at least two primes to each side. With c_P = M(P₀), c_Q = M(Q₀), the new numerators satisfy
  c_Q² | n(P₁) and c_P² | n(Q₁), and the new primes satisfy one unit equation ε₀η·M(P₁) + ε₀⁻¹·M(Q₁) + η·c_P·c_Q·μ = 0.
  The converse holds when P₀ ∪ P₁ and Q₀ ∪ Q₁ are sets of pairwise non-associate primes. In number rings this means
  the added primes grow roughly like the square of the old product. This is about adding primes to both sides; it is
  different from Bonfioli's multiplicative non-transport. **Correction applied:** for 2 + 2 extensions the equation
  becomes z² + κw² = (stated right side) with κ = ε₀²η. It is a factorisation (z − w)(z + w) only when −κ is the square
  of a unit (for example κ = −1). Our search covered only κ = −1; the other κ give norm-form equations that were not
  searched.
- **Polynomial rigidity (proved, any UFD, multivariate).** Every polynomial family of solutions contains a constant
  sub-solution, and the products of the leading forms of the new primes on the two sides agree up to a unit. For linear
  families this makes each new Q-element's linear part proportional to some new P-element's, which puts the system
  outside the Green–Tao–Ziegler and Kai finite-complexity hypotheses (twin-prime type: beyond current methods, not
  impossible). This needs no positivity, so it applies in number rings, where positivity arguments fail.
- **Positivity over Z (proved, not new).** Over Z with positive terms no solution contains another, so there is no
  polynomial family or continuation for prime #307. This is Bonfioli's "No polynomial families" (and its any-shape
  strengthening), and our earlier Lean theorem `no_unbounded_family_coprime307` proves a version for the coprime
  variant. We list it only for completeness.
- **Explicit conditional families (computer-certified).** Under Schinzel's Hypothesis H there are infinitely many
  solutions over Z[ω] (an explicit quadratic family; the referee recovered and confirmed the needed offset
  μ₁ = (−2, −2)) and over Z[i] (a family linear in x whose four norms are quadratics, so it also needs Hypothesis H,
  not a Dickson-type statement; valid on x ≡ 2, 6 mod 8). The certificates check that the norm polynomials are
  irreducible, have content 1, have positive leading coefficient, are pairwise distinct, and have no fixed prime
  divisor. As far as we found, Bonfioli gives no certified family of this kind. Files: `family.py`, `famcert.py`,
  `fam_*.txt`, and the referee's `REVIEW/ref_family.py`.
- **Examples in two more rings (computer-verified).** Solutions over O₋₇ = Z[(1+√−7)/2] (one with |P| = 2) and over
  O₋₁₁ = Z[(1+√−11)/2], which Bonfioli does not list. A small Z[ω] example, Q = {1+2ω, 2ω, 4+7ω},
  P = {−2−3ω, −3−2ω, 1−3ω}. Also 80 distinct extensions of the Z[ω] base, 12 of the Z[i] base, and extensions over
  O₋₁₁ and Z[√−2]. All were re-verified exactly by the referee's own script (`REVIEW/ref_verify.py`, needs sympy).
- **Mass bound m(d) (proved, elementary; table computer-checked).** Since |1/π| = N(π)^(−1/2), a solution over O_d needs
  (Σ_P N(π)^(−1/2))·(Σ_Q N(ρ)^(−1/2)) ≥ 1, so it uses at least m(d) primes in total:

  | d | −1 | −2 | −3 | −7 | −11 | −19 | −43 | −67 | −163 |
  |---|---|---|---|---|---|---|---|---|---|
  | m(d) | 5 | 4 | 5 | 4 | 4 | 5 | 7 | 8 | 10 |

  This helps explain why no small solutions turned up for d = −43, −67, −163 in windows of few primes (fully so for
  −163). It does not explain d = −19.
- **d = −19 (computer search, exhaustive in its box).** Over O₋₁₉ there is no solution using only primes of norm at most
  61 (19 prime classes, every signed assignment tested by a meet-in-the-middle search; the final run hashed 581,130,733
  entries and found 0 hits; the method re-finds the known O₋₁₁ and Z[√−2] solutions). An earlier run to norm 47
  (17 classes, 64,570,081 signed subsets) was also empty. Files: `number-rings/rings/d19/`. This is a finite search, so
  it says nothing about larger primes. Why d = −19 is empty this far is open.
- **A tiny O₋₁₁ solution (computer-verified by hand and by script).** Let θ = (1+√−11)/2, so θ² = θ − 3. Then
  P = {θ, 1+θ} and Q = {1−θ, 2−θ} is a solution: (1/θ + 1/(1+θ))(1/(1−θ) + 1/(2−θ)) = 1, because
  (1+2θ)(3−2θ) = 15 and θ(1+θ)(1−θ)(2−θ) = 15. The norms are 3, 5, 3, 5. Q is the complex conjugate of P, so this is a
  conjugation-stable solution, and that class is inside Bonfioli's framework (his exact descent of conjugation-stable
  cycles to Z). We did not find this particular solution in his paper. Treat "not listed there" as unchecked beyond a
  read of his examples.

**Searches in normal form.** When each prime is fixed to a normalised associate (primary primes in Z[i], primes congruent
to 2 mod 3 in Z[ω]), nothing was found in the ranges in `number-rings/gaussian/REPORT.md` (for example Q-norm at most
1000 with |Q| ≤ 3). A heuristic count says the expected number in the searched box is below one, so this is not
evidence of absence. Bonfioli reports the same for his strict normalisation, to much larger norms.

**Where this stands (softened).** We no longer conjecture that every class-number-one ring has a solution. Solutions
exist for d = −1, −2, −3, −7, −11 (the first three are Bonfioli's, the last two are ours, see above). For d = −19 the
search is empty to norm 61 and the question is open. For d = −43, −67, −163 it is open too; the mass bound m(d) above
(7, 8 and 10 primes needed) explains why small windows of primes find nothing, so their absence is no evidence either
way. Whether a solution exists in each of these four rings is not known to us.

### 7. Tiling the unit square by 1/p × 1/q rectangles (proved by one agent, plus a main-session re-check of the unit-square case; computer search)

**Question.** Can rectangles of side lengths 1/p by 1/q, with p and q prime and every size used once, tile the unit
square? Erdős #307 is the corresponding grid tiling of a different rectangle, not of the unit square.

**Theorem.** No. If every rectangle has a different unordered pair of sides {p, q} (squares p = q allowed, once each),
the unit square cannot be tiled.

**Proof sketch.** In a tiling of an a × b rectangle with ab = 1, take a prime p and a horizontal line crossing m tiles of
width 1/p. All other widths have non-negative p-adic valuation, so m/p plus a p-integral number equals a. When a = 1
that forces m to be a multiple of p, so a line through any width-1/p tile crosses at least p such tiles. Now let M be
the largest prime used. At least M tiles of width 1/M would need M different partners q ≤ M, but only π(M) ≤ M − 1
exist, a contradiction.

**Orientation lemma** (more general). For any tiling by these rectangles of an area-1 rectangle, each prime p that
appears on fewer than p tiles must have all its sides horizontal or all vertical. So the primes split into a
horizontal group and a vertical group, and every tile joins one from each: the tiles form a bipartite graph.

**Johnson's set fails.** A. W. Johnson's 48 distinct semiprimes with reciprocal sum 1 (verified exactly with fractions)
contains 11·17, 11·19 and 17·19, an odd cycle among large primes. By the orientation lemma it cannot tile any rectangle
of area 1. No placement search was needed.

**Computer search.** Exhaustively over all sets of distinct p ≠ q rectangles with primes up to 41, there is no set of
total area 1 at all, so there is nothing to place (4.5 million search nodes, complete). A run to 43 hit its time cap
without finding a solution and is not complete.

**Status.** The theorem and lemma come from one agent plus a main-session re-check of the unit-square case. No
independent referee has checked the orientation lemma, and no human has. The small-prime search is computer-verified.
**Prior art:** this tiling variant is not stated anywhere we could find. Related and different: the Meir–Moser problem
(1/n × 1/(n+1) rectangles in the unit square; Paulhus, Tao, Januszewski–Zielonka, Zhu–Joos and others), which uses
consecutive sizes. Source: `prime-tiling/REPORT.md`, files `johnson.py`, `desc.py`, `area.py`.

### 8. A density theorem for the arithmetic derivative (proved by one agent, independently refereed; not human-reviewed)

**Setting.** The arithmetic derivative is n′ = Σ n/p over the primes p dividing n, for squarefree n. In this language a
prime solution of #307 is a squarefree n with n′ squarefree and n″ = n. So #307 has two layers: n′ must be squarefree
(call it frame-1), and then one exact equation must hold (n″ = n). This item is about frame-1 only.

**Theorem 1.** Fix θ in (1/2, 1). Let 𝔄 = ∏ over primes ℓ of (1 − 1/(ℓ(ℓ−1))) = 0.37395… be Artin's constant, and
h(r) = ∏ over primes ℓ dividing r of ℓ(ℓ−1)/(ℓ²−ℓ−1). Let S_θ(X) count the squarefree n ≤ X with ω(n) ≥ 2,
largest prime factor P⁺(n) > X^θ, and n′ squarefree. Then

    S_θ(X) = 𝔄 · Σ over squarefree 1 < m ≤ X^(1−θ) of h(m·m′) · (π(X/m) − π(X^θ)) + O(X (log X)^(−A))

for every A > 0, with an ineffective implied constant (it comes from Siegel–Walfisz).

**Corollary.** #{n ≤ X : n and n′ both squarefree} ≥ (0.1576 − o(1)) X. The constant is 𝔄 · (6/π²) · log 2 =
0.37396 × 0.60793 × 0.69315, taking θ down to 1/2 and h ≥ 1. The true density is larger (numerically about 0.44 at
X = 10⁷, and 72% of squarefree n have n′ squarefree there).

**Proof outline.** Write n = m·p with p = P⁺(n) > X^θ. Then n′ = m′p + m, which is linear in p, and p runs over a long
range. Expand μ²(n′) as a sum of μ(d) over d with d² dividing n′. For each prime ℓ the condition ℓ² | n′ picks out one
residue class of p mod ℓ² (and none if ℓ divides m or m′), which gives the local factor and the constant 𝔄·h(m·m′).
Small d (up to a power of log X) use Siegel–Walfisz. Medium d use Brun–Titchmarsh with absolute values only. For very
large d each residue class mod d² holds at most one prime p ≤ X/m, so the count is at most about the square root of
σ(m)X, and the sum over m is o(X) exactly when θ > 1/2. Averaging σ(m) over m is what makes the bound uniform in m.
Bombieri–Vinogradov is not needed.

**Numerics (computer-verified, independent script).** Direct enumeration with m > 1 up to X = 10⁹ agrees with the
formula to a relative error of about 10⁻⁵ to 10⁻⁶ (for example 225,742,215 observed against 225,743,285 predicted at
X = 10⁹, θ = 0.55). The scripts are `frame1_count.py` and the referee's `referee_check.py` in the working repository
(`pipeline/tool_T1/`).

**Status.** Proved by one agent; a second agent refereed it (verdict: proof verified, with three wording fixes, which are
applied above). The design note's θ > 1/3 extension and its other theorems were not refereed. No human has read any of
it. A referee could call the result routine.

**Novelty.** Not found in the literature (OEIS A328393, Ufnarovski–Åhlander, Pasten, Haukkanen–Merikoski–Tossavainen,
Bonfioli). Checked: OEIS A328393 (the sequence of n with n′ squarefree, no density) and A003415, Ufnarovski–Åhlander
(2003, full text), Pasten (arXiv 2106.16165, a different object), the Haukkanen–Merikoski–Tossavainen papers listed in
OEIS, Bonfioli's paper, and web and MathOverflow searches. Not reached: MathSciNet and zbMATH full text, and the full
texts of Barbeau (1961), Westrick (2003), Kovič (2012). The method is Mirsky's 1949 sieve for squarefree shifted primes.
What is new, if anything, is noticing that n′ is linear in the largest prime of n and doing the bookkeeping uniformly
in m.

**Why it matters for #307.** Frame-1 (n′ squarefree, so that its prime factors form a valid new set Q) is one of the
two conditions in the problem, and until now we had only heuristics for how often it holds. It is a positive-density
event, not a rare one, so the whole difficulty of #307 sits in the second equation. That is a clean separation: the
first layer is now a theorem, and the second layer is an exact coincidence of probability about 1/Δ, where Δ is as large
as the family. The same design note explains why the methods behind Theorem 1 do not reach it: every fixed-base regime
has a bounded box, and the base families are thin. This theorem does not move #307 toward a solution. It shows where
the obstruction is.

### 9. Tools toward #307 (every line labelled)

A running list of what the agents built or proved that bears on the problem. None of it solves #307. Sources:
`docs/TOOLS.md` and the "tools toward #307" list in `sprint/fable2-conjectures/CONJECTURES.md` in the working repository.

- **Squarefree derivative density.** Item 8. Proved (one agent), refereed, not human-reviewed. Not found in the
  literature.
- **Theorem M (moment and CRT density bound).** For the N primes in (Y, 2Y] and S(h) = Σ ‖h/p‖²: if
  (2m + 1) log 2Y ≤ log T and m ≤ 0.4N, then #{h ≤ T : S(h) < N/24} ≤ 4.4 · T · (26m/N)^m. The exponent η in T^(−η)
  approaches 1/2 but stays below it, and the last T^(1/2) is invisible to k-wise independence.
  *Status: proved by one agent, independently refereed (no false step found), not human-reviewed. Novelty: modest,
  close to folklore.* The referee's corrections, applied here: the measure bound is 1 + 4.4(T + 1)T^(−η) (so use
  4.5 · T^(1−η)) and needs Y ≥ 300, not 30; the claim η ≥ ε/2 needs L/log Y → ∞ as an extra hypothesis; one corollary
  has a factor 2 slip in ε; and the remark that k-wise independent models cannot beat (k/N)^(k/2) is not proved by the
  construction given (nothing else uses it). It does not extend the range of the local limit theorem below.
- **Near-miss local limit theorem (analytic_llt).** For a uniformly random subset of the primes in (Y, 2Y], the sum of
  1/p is Gaussian to relative error 14/N down to precision δ₀ ≈ exp(−0.084 N^(1/3)) (Y ≥ 3·10⁸).
  *Status: proved by one agent, every inequality hand-checked by that agent, not independently refereed at the time of
  writing. Novelty: modest extension of known methods* (the divisors-in-a-short-interval trick of Bettin–Molteni–Sanna,
  the random-sign theorem of Gambini–Tonon–Zaccagnini, Klurman–Munsch–Sun). The new part is the 0/1 subset version with
  explicit constants, and its application to #307.
- **The three-scales floor.** Three quantities in decreasing order: the precision δ₀ the local limit theorem reaches,
  then the atom spacing 2^(−N) of the subset sums (about e^(−0.69 Y/log Y)), then the scale of an exact solution (at
  most e^(−Y/4)). So any method that only controls distributions stops at the middle scale, well above where an exact
  solution lives. The barrier is integrality, not equidistribution.
  *Status: an argument built on the local limit theorem plus a counting remark, by one agent, not refereed.* Pushing δ₀
  past N^(1/3) would need a short-range Bohr-set bound.
- **Reciprocity sum rule and mod-8 laws.** For odd pairwise-coprime terms, a Jacobi-symbol identity and the equation
  mod 8 give length congruences. *Lean-checked (one agent), not human-reviewed. Prior art:* the prime-factor-set case is
  Hughes (Palomar 2026-11-26-000006) and Mavrotheris (Zenodo, 2026). Neither states it for non-prime terms, as checked
  in their primary sources. It is one bit of information: it constrains residue counts and cannot give existence.
- **Frame rule and one-free-prime lemma.** A solution is determined by one side (Bonfioli); any prescribed small primes
  can be forced onto the other side with one free prime in a residue class. *Proved; the frame rule is Bonfioli's.* The
  remaining event is exact divisibility by a modulus of at least 10⁵⁸.
- **Mass lemma.** An archimedean lower bound on the number of primes, with the table m(d) in item 6.
  *Proved, elementary.*
- **Heuristic constant.** Item 4: the expected number of prime solutions is about 2.70·10⁻⁸⁹ · ln Y. *Heuristic.*
- **Uniform 2+1 bound.** For a base with large enough deficit, the number of completions (two new primes on one side,
  one on the other) is O(1) uniformly (Lenstra; Coppersmith–Howgrave-Graham–Nagaraj). *Proved given those theorems, in
  the design note; not refereed.* It gives upper bounds only.
- **Killed on paper:** "#307 at an integer value t ≥ 2". A pair with product t needs total mass at least 2√t, about
  38,000 primes for t = 2.
- **Tools that live elsewhere:** residue-steered descent (builds the coprime-variant solutions), the two-zone prover
  with a Lean interval checker, and the counterexample searchers. See `docs/TOOLS.md`. They solved other problems, not
  this one, and the descent fails when terms must be prime (item 5).

## What is not here

A solution, a proof that none exists, or any claim about the original problem beyond the items above.

## Prior work and attribution

- **V. Bonfioli**, [ElVec1o/erdos307](https://github.com/ElVec1o/erdos307): structure theorem, lower bounds (at least
  59 primes), the "no family" results, compactness, the frame equations, and #307 over number rings (twisted-derivative
  cycles over Z[i], Z[√−2], Z[ω] and real quadratic rings, the conjugation descent, the unit-rank dichotomy, no
  multiplicative transport). Most of this work builds on that paper. We do not redistribute his files.
- **Cambie**: examples that use the element 1, posted on erdosproblems.com/307 (read second-hand; the page was not
  directly reachable when we checked).
- **Erdős and Graham** (posed the problem); **Barbeau** (1977) and **A. W. Johnson** (48 semiprimes) via MathOverflow
  320838.
- All mathematics and code in these notes came from AI agents (Claude, Gemini and others) directed by Doug Phillips,
  who is not a mathematician. If you are one, and you see a mistake or missing credit, please open an issue.

## How to reproduce

Each item has its code and raw output next to its report. The reports are the agents' working notes, copied as they
were with a short note at the top where something needed correcting. Paths inside them refer to the working project
and are not all in this repository. The commands below were not re-run for this README unless stated.

| Item | Folder | Entry point |
|---|---|---|
| 2 | `explore307/` | `part1.py`, `part2.py`, `part3a.py`, `det.py` |
| 4 | `heuristic-constant/` | `python3 run_main.py` (numpy); `toy.py` for the brute-force check |
| 5 | `sieve-barrier/` | text only |
| 6 | `number-rings/rings/` | `REVIEW/ref_verify.py` (sympy; re-run for this README, all examples OK), `extend.py`, `famcert.py`, `d19/mim.c` |
| 6 | `number-rings/gaussian/` | `search.py`, `brute.py`, `runall.sh` |
| 7 | `prime-tiling/` | `johnson.py`, `desc.py`, `area.py` |

## License

Code (`*.py`, `*.c`, `*.sh`) is under the Apache License 2.0 (`LICENSE`). Data and documentation (`*.txt`, `*.md`,
`*.json`, `*.jsonl`, `*.log`) are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
