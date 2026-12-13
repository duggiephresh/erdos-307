# A prime solution of (Σ_P 1/p)(Σ_Q 1/q) = 1/2, and how it closes

Status: the solution of §1 is claim C98 in `CLAIMS.md` (LEAN, `lean/CloseCert/Half.lean`). Everything else here is
working material in the sense of `CLAIMS.md`: the identities and lemmas are proved below but have not been refereed.
Labels: **LEAN** (kernel-checked), **COMPUTED** (exact integer or rational arithmetic, reproduced by `half_check.py`),
**PROVED** (short proof given here; identities also checked symbolically in sympy), **HEURISTIC** (a size or
probability model, not a theorem), **CITED** (with what was read). This note does not bear on the problem at ratio 1
(§5).
Check: `python3 half_check.py > half_check.out` (standard library; sympy optional; PARI/GP `gp` used if present for
the one number above 3.3·10²⁴; reads `solutions.csv`; about a second).

## 1. The solution

Let

    P = {2, 5, 13, 37691, 627920955477149},
    Q = {3, 7, 11, 23, 43, 103, 101585879582567}.

Then

    (1/2 + 1/5 + 1/13 + 1/37691 + 1/627920955477149) · (1/3 + 1/7 + 1/11 + 1/23 + 1/43 + 1/103 + 1/101585879582567) = 1/2.

In lowest terms

    Σ_P 1/p = 2390445471746028448059 / 3076705935275598984670,
    Σ_Q 1/q = 1538352967637799492335 / 2390445471746028448059,

and the product is 1/2 exactly. All twelve numbers are prime and P ∩ Q = ∅. **COMPUTED** (exact `Fraction`;
deterministic Miller–Rabin with the first 13 prime bases, valid below 3.3·10²⁴, and sympy's `isprime`).

**LEAN.** `CloseCert.half_solution : IsSolution 1 2 {2, 5, 13, 37691, 627920955477149}
{3, 7, 11, 23, 43, 103, 101585879582567}` (`lean/CloseCert/Half.lean`; definitions and soundness lemma in
`lean/CloseCert/Basic.lean`, tactic in `lean/CloseCert/Tactic.lean`), where

    IsSolution a b P Q := (∀ p ∈ P, p.Prime) ∧ (∀ q ∈ Q, q.Prime) ∧ Disjoint P Q ∧
                          (Σ_{p∈P} (1:ℚ)/p) · (Σ_{q∈Q} (1:ℚ)/q) = a/b.

So the theorem certifies all three things: primality of every element, disjointness, and the rational identity.
How: a soundness lemma (`CloseCert.isSolution_of_check`) reduces the identity to the natural-number test
b·A(P)·A(Q) = a·M(P)·M(Q) with M = ∏, A = Σ M/s, plus 0 ∉ P ∪ Q and disjointness; that test is evaluated by the
kernel (`decide +kernel`, no native code). Primality is proved by the `prime_cert` tactic of B. Mehta's PrimeCert
library with Pocklington-type certificates (cube-root variant: a fully factored part F of p − 1 with F³ > p), chained
down to primes below 3000, which are checked directly. The chain for the closers is
627920955477149 ← 3375569 ← 30139 ← 5023 and 101585879582567 ← 695793695771; for 37691 it is 37691 ← 3769.
`#print axioms` gives only `propext`, `Classical.choice`, `Quot.sound`. Toolchain Lean v4.36.0, Mathlib v4.36.0,
PrimeCert rev d84a15c.

**An equivalent form.** Write M = ∏P, N = ∏Q, and A, B for the numerators of Σ_P 1/p = A/M, Σ_Q 1/q = B/N. Here
A = N and 2B = M (**COMPUTED**). Since for squarefree m the arithmetic derivative is m′ = m·Σ_{p|m} 1/p, this says:
m = M and n = N are squarefree, coprime, and

    m′ = n,   n′ = m/2.

The equation with ratio 1 is the 2-cycle m′ = n, n′ = m, which is Conjecture 4 of Ufnarovski–Åhlander (2003) (read);
that #307 is this conjecture is noted by V. Bonfioli (read).

## 2. Setting and closing identities

Fix r = a/b in lowest terms. For finite disjoint prime sets (a *state*) put

    M = ∏_P p,  N = ∏_Q q,  A = M·σ_P,  B = N·σ_Q   (σ_P = Σ_P 1/p, σ_Q = Σ_Q 1/q),
    σ_P σ_Q = AB/(MN),   D = aMN − bAB.

σ_P = A/M is in lowest terms (A ≡ M/p ≢ 0 mod p for each p ∈ P), as is B/N; this is the starting point of
Bonfioli's frame. A solution is a state with D = 0. For a state with D > 0 write the *spots*
z_P = bMB/D, z_Q = bAN/D. Every identity below is **PROVED** by expanding and using bAB = aMN − D; each is checked
symbolically by `half_check.py` (section 2 of its output).

**(2.1) One step.** Adding a prime t to P, resp. Q, gives the gap

    D′ = tD − bMB = D(t − z_P),     resp.   D′ = tD − bAN = D(t − z_Q).

So a step lowers D (0 < D′ < D) exactly when z < t < z + 1; call a step a *lowering step* when t is the least prime
above a spot that exceeds every prime already used. A state closes in one step iff z_P or z_Q is a prime not yet used.

**(2.2) Two steps, opposite sides.** Write g_P(t) = tD − bMB and g_Q(t) = tD − bAN (the gap one step would leave).
Adding x to P and y to Q, in either order, leaves a gap D₂ with

    g_P(x) · g_Q(y) = ab(MN)² + D·D₂.

In particular (D₂ = 0) the state closes with one prime on each side iff

    (Dx − bMB)(Dy − bAN) = ab(MN)²,

i.e. iff ab(MN)² = g·h with g ≡ −bMB and h ≡ −bAN (mod D) and both quotients x = (g + bMB)/D, y = (h + bAN)/D prime and
not already used. On this curve (x/z_P − 1)(y/z_Q − 1) = 1 + D/(bAB) (2.5).

**(2.3) Two steps, same side.** g_P(t₁) g_P(t₂) = (bMB)² + D·D₂ and g_Q(t₁) g_Q(t₂) = (bAN)² + D·D₂.

Reading (2.2) with D₂ = d fixed: a two-step move from a state with gap D₀ lands on gap d iff the intermediate gap
D₁ = g(t₁) is a divisor of F_d = ab(MN)² + dD₀ in the residue class −bAN or −bMB (mod D₀), with the cofactor in the
other class. Once every prime of b is in P ∪ Q, b divides MN and hence D, so d = b is the smallest positive gap
reachable from then on; a landing on d = b is a *floor* landing.

**(2.4) The AM-GM wall.** With S = σ_P + σ_Q,

    S² − 4a/b = (σ_P − σ_Q)² − 4D/(bMN),   i.e.   b(AN + MB)² − 4a(MN)² = b(AN − MB)² − 4D·MN.

A solution has S ≥ 2√(a/b) (AM-GM on σ_Pσ_Q = a/b), and S only grows as primes are added, so every build of a solution
crosses the *wall* S = 2√(a/b). A state is past the wall iff D ≤ (b/4)·MN(σ_P − σ_Q)².

**(2.6) A linear link between the closers.** If the factor pair in (2.2) is g = bN², h = aM², the closers satisfy

    Ny − Ax = M,   aMx − bBy = bN,

i.e. (x, y) is the Cramer solution of this 2×2 system. For r = 1/2 this is Ny − Ax = M, Mx − 2By = 2N.

## 3. Anatomy of the solution

All numbers in this section are **COMPUTED** (section 3 of `half_check.out`). Build the solution by adding its primes
in increasing order; the empty state has M = N = 1, A = B = 0, D = a = 1.

| step | prime | side | D before → after | spot z | remark |
|---|---|---|---|---|---|
| 0–5 | 2, 3, 5, 7, 11, 13 | P, Q, P, Q, Q, P | 1 → 2 → 4 → 16 → 70 → 476 → 3568 | below the previous prime | consecutive small primes |
| 6 | 23 | Q | 3568 → 35402 | 13.08 | skips 17, 19 |
| 7 | 43 | Q | 35402 → 449060 | 30.32 | skips 31, 37, 41 |
| 8 | 103 | Q | 449060 → 104462 | z_Q = 102.767376 | lowering step; crosses the wall |
| 9 | 37691 | P | 104462 → 2 | z_P = 1968638620/52231 = 37690.99998… | lowering step onto the floor D = b |
| 10 | 101585879582567 | Q | 2 → 24008334028900 | z_Q = 89581712568117 | closer |
| 11 | 627920955477149 | P | → 0 | z_P (exact) | closer |

Call S₀, S₁, S₂ the states after 43, 103, 37691.

| | S₀ | S₁ | S₂ |
|---|---|---|---|
| P / Q | {2,5,13} / {3,7,11,23,43} | Q + 103 | P + 37691 |
| M, N | 130, 228459 | 130, 23531277 | 4899830, 23531277 |
| A, B | 101, 144805 = 5·28961 | 101, 15143374 = 2·7571687 | 3806921 = 1171·3251, 15143374 |
| D | 449060 = 2²·5·22453 | 104462 = 2·19·2749 | 2 = b |
| D/MN | 1.51·10⁻² | 3.42·10⁻⁵ | 1.7·10⁻¹⁴ |
| ln D / ln MN | 0.756 | 0.529 | – |
| S | 1.410757 | 1.420465 | 1.420492 |

**The step 103 (the wall).** 2√(1/2) = 1.414214. At S₀, S = 1.410757 is below the wall; by (2.4) the bound is
(b/4)MN(σ_P − σ_Q)² = 304044.2 < D = 449060. The Q-spot is 102.767376 and 103 is prime, so (2.1) gives
D₁ = (103 − z_Q)D₀ = 0.232624·D₀ = 104462. At S₁, S = 1.420465 is past the wall (bound 27211019.8 > D = 104462).
So the one step 103 both lowers D by a factor 4.3 and crosses the wall. (At ratio 1/2 at least 8 primes are needed
before the wall can be crossed at all: the reciprocals of the first 7 primes sum to 1.402846 < 1.414214, of the
first 8 to 1.455478. The solution crosses at its 9th prime.)

**The step 37691 (the floor).** From S₁, z_P = 1968638620/52231 = 37690.99998085, and 37691 is prime:

    37691 · 104462 = 2(M₁B₁ + 1),   M₁B₁ + 1 = 1968638621 = 19 · 2749 · 37691,

so D₂ = 37691·D₁ − 2M₁B₁ = 2 = b. This is a Euclid-type step: the added prime divides M₁B₁ + 1 and the cofactor is
D₁/b = 52231 = 19·2749.

**Seen from S₀ as one two-step move.** By (2.2) with d = b, the pair (103 into Q, 37691 into P) corresponds to a
divisor of

    F = ab(M₀N₀)² + bD₀ = 2((M₀N₀)² + D₀) = 1764140797115920 = 2⁴ · 5 · 19 · 2749 · 422196779,

which has τ(F) = 80 divisors. Exactly one divisor pair of F, {104462, 16887871160}, lies in the required classes
(either order), and it gives 103 into Q and 37691 into P. The same-side forms (bM₀B₀)² + bD₀ = 2³·5·12373·32203·88937
and (bA₀N₀)² + bD₀ = 2²·499·5923·5987·30089 have no divisor in the required class. So S₀ admits exactly one two-step
landing on the floor, and the solution takes it. **HEURISTIC:** if F mod a candidate divisor were uniform, such a
landing would occur with chance about τ(F)/D₀ = 80/449060 ≈ 1/5600.

**The forced pair of closers.** At S₂ (D = 2), (2.2) reads (2x − 2M₂B₂)(2y − 2A₂N₂) = 2(M₂N₂)². The number 2(M₂N₂)²
has 78732 divisors; 39366 factor pairs give integer x, y. **PROVED:** exactly one of them gives x and y prime to
every prime of S₂. Indeed, with g = 2x − 2MB and h = 2y − 2AN: for an odd p ∈ P, x ≡ g/2 (mod p), so p ∤ g and
p² | h; for q ∈ Q, y ≡ h/2 (mod q), so q² | g; and x odd forces v₂(g) = 1. Hence g = 2N², h = M² and

    x = M₂B₂ + N₂² = 627920955477149  (into P),     y = N₂A₂ + M₂²/2 = 101585879582567  (into Q).

(**COMPUTED** as well, by enumerating all 39366 pairs.) This is the key pair of (2.6) with a = 1, b = 2, so
Ny − Ax = M and Mx − 2By = 2N hold. The spots are z_P = 74199958226420, z_Q = 89581712568117 (integers, as they must
be at D = b); x/z_P − 1 = 7.4626 and y/z_Q − 1 = 0.1340, with product 1 + D/(bAB) by (2.5). Both being prime is the
remaining event, of size about 1/(ln x · ln y) ≈ 1/1100 before small-prime corrections (**HEURISTIC**).

**Residue fingerprints.** From the closer formulas, N₂² ≡ −M₂B₂ (mod x) and M₂² ≡ −2N₂A₂ (mod y), so the Jacobi
symbols (−M₂B₂ | x) and (−2N₂A₂ | y) equal 1 (**COMPUTED**). These are forced by the formulas and hold equally for
composite x, y, so they carry no information about primality.

## 4. Other ratios, and which denominators occur

**Table (COMPUTED).** A collection of 101 prime solutions of σ_Pσ_Q = a/b, at 68 distinct ratios in (0, 1/2], was
rechecked exactly (product equal to r as a `Fraction`, P ∩ Q = ∅, every element prime). The full list is Appendix A.
All elements are below 3.3·10²⁴ (deterministic Miller–Rabin and sympy) except one 32-digit number in row 82,
13531633831972685617165397871137, which is proved prime (PARI/GP isprime). The solutions with r ≥ 0.4, and three others:

| r | primes | P | Q |
|---|---|---|---|
| 1/2 | 12 | 2 5 13 37691 627920955477149 | 3 7 11 23 43 103 101585879582567 |
| 37/77 | 9 | 2 5 11 19 41 | 3 7 13 1907 |
| 10/21 | 8 | 2 5 11 13 | 3 7 17 73 |
| 151/330 | 9 | 2 7 37 8192923 | 3 5 11 17 1107497 |
| 149/330 | 9 | 2 1251861791 | 3 5 7 11 13 17 5431 |
| 24/55 | 8 | 2 7 11 853 | 3 5 17 631 |
| 13/31 | 9 | 2 5 17 31 1493 | 3 7 19 1201 |
| 12/29 | 9 | 2 5 11 53 1993 | 3 7 29 149441 |
| 9/22 | 6 | 2 11 71 | 3 5 7 |
| 9/22 | 7 | 2 11 13 19 | 3 5 29 |
| 2/5 | 7 | 2 11 3767 | 3 5 7 2333 |
| 16/43 | 10 | 2 5 7 841074513008473 | 3 13 43 151 751 11220313543 |
| 29/139 | 9 | 2 79 139 4454293 218248013876527 | 3 17 109 1996570251623668517453 |
| 1/5 | 5 | 2 3 11 | 5 61 |

**Proposition 4.1 (PROVED).** If σ_Pσ_Q = a/b in lowest terms, then b divides MN; in particular b is squarefree and
every prime of b lies in P ∪ Q.
*Proof.* σ_Pσ_Q = AB/(MN), and reducing a fraction only divides its denominator, so b | MN. MN is a product of
distinct primes since P ∩ Q = ∅. ∎
So no ratio with a square factor in its denominator occurs: 3/4, 5/8, 5/9, 7/9, … have no prime solution. All 101
rows satisfy b | MN (**COMPUTED**).

**Remark 4.2 (PROVED).** Every composite squarefree b with Σ_{p|b} 1/p < 2 is the denominator of a ratio in (0, 1).
*Proof.* Take P = primes(b), so σ_P = A_b/b with A_b = Σ_{p|b} b/p, in lowest terms. A_b ≥ ω(b) ≥ 2, so A_b has a
prime factor q, and q ∉ P because gcd(A_b, b) = 1. With Q = {q}, σ_Pσ_Q = (A_b/q)/b in lowest terms, and it is < 1
because q ≥ 2 > σ_P. ∎ (Checked by construction for all 4853 composite squarefree b ≤ 10⁴, **COMPUTED**.) Whether
every prime b occurs, and which numerators a occur, is not settled here.

## 5. Limits

- **Nothing here bears directly on r = 1.** The mechanism of §3 is available at every ratio: build to a state past
  the wall with small D, land on the floor by a two-step divisor event, then close with the forced pair. Its price
  is the divisor event, of order τ(F)/D₀ at the state where the move starts. Here D₀ = 449060 ≈ 10^5.7.
  At r = 1 the wall S ≥ 2 cannot be crossed with fewer than 59 primes (the reciprocals of the first 58 primes sum
  to 1.998740, of the first 59 to 2.002350; **COMPUTED**; Bonfioli's barrier, CITED, gives ≥ 60 for a solution), so
  MN ≥ 277# ≈ 10^112.9 at any state past the wall. How rare solutions at r = 1 are
  expected to be is the heuristic of claim C6 (`heuristic-constant/REPORT.md`, after Bonfioli's model); nothing in
  this note changes it.
- **No transfer from ratio 1/2 to ratio 1 (PROVED).** (i) A prime set's reciprocal sum determines the set (its reduced
  denominator is the product). So no set has reciprocal sum 2σ_P: if 2 ∉ P the denominator would force the set to be P,
  and if 2 ∈ P it would force P \ {2}, whose sum σ_P − 1/2 ≠ 2σ_P. (ii) If σ_Pσ_Q = 1/2 and R is disjoint from P ∪ Q,
  then (σ_P + σ_R)σ_Q = 1 forces σ_R = σ_P, hence R = P, a contradiction; likewise on the Q side. Extending both sides
  is the r = 1 problem itself, with no reduction.
- **The wall crossing at a lowering step is not typical (COMPUTED).** Among the 101 tabled solutions, built in increasing
  order, the wall is first crossed at the third-from-last prime (as with 103 here) in 23, earlier in 45, and at one of
  the last two primes in 33. The crossing step is a lowering step in 43 of 101.
- **Prior art.** The problem is Erdős–Graham (1980), p. 38, Erdős Problem #307 (erdosproblems.com/307 and its forum
  thread could not be fetched; contents known second-hand). For ratio 1 with 1 allowed, Cambie's examples are reported
  there (second-hand). Prime solutions at other ratios were not found in the sources searched: web searches (December 2026) for the
  two 15-digit closers and for the weighted 2-cycle m′ = n, n′ = m/2 returned nothing relevant, and the repositories
  and papers on #307 read (Bonfioli; Ufnarovski–Åhlander; Kovič, J. Integer Seq. 15 (2012)) treat ratio 1 only. A
  general web engine is not an exact-match search, so this is weak evidence.

**Open questions.**
1. How often is a floor landing followed by a forced closer pair, as a function of r? In the table, the state before the last two
   primes (increasing order) has D = b in 36 of 101 solutions (**COMPUTED**).
2. At the floor D = b the admissible key pairs (g, h) are few when a = 1 (here exactly one). What is the structure of
   the key set for general a, and how does it bound the number of closings per floor state?
3. Is every squarefree b ≥ 2 a denominator of a ratio in (0, 1)? For prime b this seems to need control of the
   prime factors of b + ℓ for small ℓ.
4. Which ratios above 1/2 have prime solutions? None is in the table.

## Appendix A. The 101 rechecked solutions (n | r | number of primes | P | Q)

Row numbers are those of `solutions.csv`. Generated from `half_check.out`.

| n | r | primes | P | Q |
|---|---|---|---|---|
| 1 | 1/29 | 6 | 2 3 7 71 | 29 2953 |
| 2 | 1/19 | 6 | 2 3 7 61 | 19 2543 |
| 3 | 1/19 | 6 | 2 3 11 17 | 19 1103 |
| 4 | 1/19 | 6 | 5 7 61 | 13 19 59 |
| 5 | 1/13 | 6 | 3 61 4297 | 7 13 39313 |
| 6 | 1/11 | 7 | 2 3 7 67 113 | 11 317971 |
| 7 | 1/11 | 8 | 2 5 31 238072949 | 11 41 113 11664701 |
| 8 | 3/26 | 8 | 2 5 7 11 71 | 13 23 751 |
| 9 | 3/23 | 6 | 2 11 23 59 | 5 3889 |
| 10 | 3/23 | 7 | 2 521 8318291 | 5 23 61 4754609 |
| 11 | 3/22 | 8 | 2 3 13 3079 7517 | 11 17 96712373 |
| 12 | 3/22 | 10 | 2 3 5 7 94724686573626100679 | 11 41 1627 43991 7973057315879 |
| 13 | 4/29 | 7 | 2 3 11 29 151 | 7 39857 |
| 14 | 1/7 | 7 | 2 113 1153 | 7 13 17 601 |
| 15 | 2/13 | 7 | 2 19 152078567 | 5 13 683 935183 |
| 16 | 5/29 | 8 | 2 3 53 859823 | 11 13 29 1629457 |
| 17 | 4/23 | 8 | 2 13 19 1831 | 5 23 31 3677 |
| 18 | 2/11 | 6 | 2 3 5 11 | 7 53 |
| 101 | 1/5 | 5 | 2 3 11 | 5 61 |
| 19 | 29/139 | 9 | 2 79 139 4454293 218248013876527 | 3 17 109 1996570251623668517453 |
| 20 | 4/19 | 7 | 2 31 39581 | 5 7 19 37321 |
| 21 | 4/19 | 7 | 2 1433 49667 | 3 19 29 819253 |
| 22 | 5/23 | 6 | 2 3739 | 3 23 29 43 |
| 23 | 5/23 | 8 | 2 3 17 78744788053 | 5 23 5233 54773749 |
| 24 | 5/23 | 9 | 2 3 17 14957381 1102457831831 | 5 23 5233 11470126953724993 |
| 25 | 5/22 | 6 | 2 29 911 | 3 11 9433 |
| 26 | 5/22 | 8 | 2 7 27487248479 | 5 11 17 263 2213243 |
| 27 | 7/30 | 6 | 2 3 953 | 5 13 367 |
| 28 | 7/30 | 6 | 2 3 983 | 5 19 37 |
| 29 | 7/30 | 8 | 2 3 5 47 433 | 7 13 1013 |
| 30 | 4/17 | 6 | 2 1999 | 3 17 23 29 |
| 31 | 15/59 | 5 | 2 5 59 | 3 47 |
| 32 | 15/59 | 7 | 2 47 53 | 3 13 23 59 |
| 33 | 15/59 | 8 | 2 19 59 919 | 3 17 29 53 |
| 34 | 10/39 | 6 | 2 3 7 13 | 5 23 |
| 35 | 10/39 | 7 | 2 7 13 29 67 | 3 54401 |
| 36 | 15/58 | 6 | 2 5 1103 | 3 29 859 |
| 37 | 6/23 | 6 | 2 30931 | 3 7 23 491 |
| 38 | 11/42 | 5 | 2 41 | 3 7 43 |
| 39 | 11/42 | 5 | 2 251 | 3 7 23 |
| 40 | 11/42 | 7 | 2 37 71 113 | 3 7 29683 |
| 41 | 5/19 | 4 | 2 19 | 3 7 |
| 42 | 4/15 | 3 | 2 | 3 5 |
| 43 | 4/15 | 5 | 2 5 13 | 3 101 |
| 44 | 4/15 | 6 | 2 5 11 113 | 3 9941 |
| 45 | 11/41 | 7 | 2 5 13 41 281 | 3 401827 |
| 46 | 3/11 | 4 | 2 7 | 3 11 |
| 47 | 14/51 | 4 | 2 5 | 3 17 |
| 48 | 12/43 | 4 | 2 43 | 3 5 |
| 49 | 13/46 | 6 | 2 5 227 | 3 23 41 |
| 50 | 2/7 | 4 | 2 3 | 5 7 |
| 51 | 2/7 | 7 | 2 11 38729 | 3 7 157 1069 |
| 52 | 9/31 | 6 | 2 9043 | 3 5 31 67 |
| 53 | 16/55 | 5 | 2 5 11 | 3 29 |
| 54 | 5/17 | 6 | 2 1993 | 3 7 17 19 |
| 55 | 11/37 | 6 | 2 2539 | 3 7 11 37 |
| 56 | 3/10 | 5 | 2 151 | 3 5 17 |
| 57 | 3/10 | 6 | 2 5 3407 | 3 11 241 |
| 58 | 3/10 | 8 | 2 5 7 71 1511 | 3 61 11731 |
| 59 | 3/10 | 8 | 2 3 76039210649 | 5 7 79 223 3083029 |
| 60 | 13/43 | 8 | 2 41 43 199 | 3 5 103 251 |
| 61 | 10/33 | 7 | 2 5 10069 | 3 11 157 449 |
| 62 | 10/33 | 7 | 2 5 23929 | 3 11 127 1319 |
| 63 | 10/33 | 7 | 2 7 311 | 3 11 29 97 |
| 64 | 10/33 | 8 | 2 11 53 251 | 3 7 67 383 |
| 65 | 4/13 | 4 | 2 13 | 3 5 |
| 66 | 4/13 | 6 | 2 3163 | 3 5 13 211 |
| 67 | 13/42 | 7 | 2 3 29 31 | 5 7 971 |
| 68 | 13/42 | 7 | 2 11 17 4013 | 3 7 75041 |
| 69 | 7/22 | 5 | 2 103 | 3 5 11 |
| 70 | 7/22 | 6 | 2 11 401 | 3 5 349 |
| 71 | 7/22 | 7 | 2 17067703 | 3 5 11 83 13709 |
| 72 | 12/37 | 8 | 2 3 23 111427 | 5 7 37 385223 |
| 73 | 18/55 | 7 | 2 5 7 11 23 | 3 641 |
| 74 | 19/58 | 5 | 2 13 | 3 5 29 |
| 75 | 1/3 | 4 | 2 5 | 3 7 |
| 76 | 12/35 | 4 | 2 7 | 3 5 |
| 77 | 19/55 | 8 | 2 3 5 137 | 7 11 13 47 |
| 78 | 9/26 | 8 | 2 5 1299821 | 3 13 17 43 461 |
| 79 | 9/26 | 8 | 2 17 313214969 | 3 5 13 109 404423 |
| 80 | 11/31 | 6 | 2 1153 | 3 5 7 31 |
| 81 | 5/14 | 7 | 2 224473 | 3 5 7 41 73 |
| 82 | 5/14 | 10 | 2 37 1198751 4316428072331 3434894629779953 | 3 5 7 683 13531633831972685617165397871137 |
| 83 | 21/58 | 6 | 2 17 29 | 3 5 13 |
| 84 | 4/11 | 8 | 2 5 19 11443 | 3 11 17 32089 |
| 85 | 4/11 | 9 | 2 3 11 17 96281 | 5 7 37 82007 |
| 86 | 11/30 | 9 | 2 7 23 859 2881897 9530551 | 3 5 5222978073635196671 |
| 87 | 17/46 | 9 | 2 11 13 571 | 3 7 23 41 127 |
| 88 | 16/43 | 10 | 2 5 7 841074513008473 | 3 13 43 151 751 11220313543 |
| 89 | 5/13 | 11 | 2 3 23 14554979 18658468079547557159 | 5 7 13 53 245209 14448496161830454299 |
| 90 | 2/5 | 7 | 2 11 3767 | 3 5 7 2333 |
| 91 | 9/22 | 6 | 2 11 71 | 3 5 7 |
| 92 | 9/22 | 7 | 2 11 13 19 | 3 5 29 |
| 93 | 12/29 | 9 | 2 5 11 53 1993 | 3 7 29 149441 |
| 94 | 13/31 | 9 | 2 5 17 31 1493 | 3 7 19 1201 |
| 95 | 24/55 | 8 | 2 7 11 853 | 3 5 17 631 |
| 96 | 149/330 | 9 | 2 1251861791 | 3 5 7 11 13 17 5431 |
| 97 | 151/330 | 9 | 2 7 37 8192923 | 3 5 11 17 1107497 |
| 98 | 10/21 | 8 | 2 5 11 13 | 3 7 17 73 |
| 99 | 37/77 | 9 | 2 5 11 19 41 | 3 7 13 1907 |
| 100 | 1/2 | 12 | 2 5 13 37691 627920955477149 | 3 7 11 23 43 103 101585879582567 |
