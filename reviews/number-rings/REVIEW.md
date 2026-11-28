# Review of claims C4, C15–C19: #307 over imaginary quadratic rings (2026-11-28)

What was reviewed: REPORT.md, ring.py, extend.py, family*.py, famcert.py, famauto.py, and the output files.
Every proof was re-derived by hand. Every example was re-checked with independent code
(`ref_verify.py`, `ref_family.py` in this folder), which imports nothing from the code under review.
Notation: c_P = M_P0, c_Q = M_Q0, κ = ε0²η.

## Verdicts

| Claim | Verdict |
|---|---|
| Lemma 0 | VERIFIED |
| T1 extension | VERIFIED (one hypothesis to state explicitly); 2+2 corollary has a GAP (fixable) |
| T2 rigidity | VERIFIED; the corollary is correct only in a weaker, precise form |
| T3 positivity | VERIFIED, but NOT NEW |
| Examples (5 bases + 92 extensions) | VERIFIED |
| Conditional Z[ω] family (Hypothesis H) | VERIFIED |
| Conditional Z[i] family | VERIFIED as a conditional result, but MISLABELLED: it needs Hypothesis H, not a "Dickson-type" conjecture |

## Lemma 0
For π ∈ S, n_S ≡ M_S/π (mod π), and π does not divide M_S/π. So gcd(n_S, M_S) = 1 and n_S ≠ 0 when S is nonempty.
The product condition n_P·n_Q = M_P·M_Q then gives M_P | n_Q and M_Q | n_P, and the two cofactors multiply to 1.
A free consequence: the condition forces P and Q to share no associate primes, so that need not be assumed. Correct.

## T1 (extension theorem)
A cleaner derivation than the report's μ | μ' step. Apply Lemma 0 to the big solution:
- n_P = ε0·c_Q·M1 + n_P1·c_P = ε·c_Q·N1, so c_Q | n_P1. Write n_P1 = c_Q·a'.
- Likewise c_P | n_Q1. Write n_Q1 = c_P·b'.
- Eliminating N1 gives ε0⁻¹ε⁻¹·a'·c_P = −b'·c_Q. This forces a' = c_Q·μ and b' = η·c_P·μ with η = −ε0⁻¹ε⁻¹.
- What remains is exactly ε0·η·M_P1 + ε0⁻¹·M_Q1 + η·c_P·c_Q·μ = 0.

The only coprimality used is gcd(c_P, c_Q) = 1, which holds for the base solution. gcd(M_Q1, c_Q) = 1 is never needed.

The converse is a one-line identity: the cleared equation equals c_P²·c_Q²·μ·[unit equation].
It holds without any coprimality, but "is a solution" also needs P0∪P1 and Q0∪Q1 to be sets of pairwise non-associate primes. State that as a hypothesis. The code checks it.

Edge cases:
- P1 empty ⇔ μ = 0 ⇔ Q1 empty, so a proper extension adds primes to both sides.
- |P1| = 1 would give 1 = c_Q²·μ, so c_Q would be a unit: impossible. Hence |P1| ≥ 2, and likewise |Q1| ≥ 2.

Doubly exponential growth is a statement about sizes. In a general UFD only the divisibility c_Q² | n_P1 holds. In number rings it becomes |M_P1| ≳ |c_Q|²/|P1|.

**GAP (fixable).** The 2+2 case reduces in general to z² + κ·w² = η²c_P⁴μ² + κ·c_Q⁴μ² + 4ε0·η·c_P·c_Q·μ.
- It becomes (z−w)(z+w) = T only when κ = −1, or more generally when −κ is the square of a unit.
- extend.py hard-codes κ = −1.
- So "2+2 extensions ⇔ factorisations" is overstated. It misses the other κ: κ = +1 in Z and Z[√−2], κ = ±i in Z[i], and three of the six κ in Z[ω].
- The other κ give norm-form equations, which may have unsearched solutions. All the hits found have κ = −1.

## T2 (polynomial rigidity)
Use total degree on R(x1..xr): deg(f/g) = deg f − deg g.
- In a domain it is additive under multiplication, and deg(sum) ≤ max holds even when terms cancel.
- Each 1/π with π non-constant has degree ≤ −1, so A1 = Σ_P1 1/π has degree ≤ −1, or A1 = 0.
- Then A0·B0 − 1 equals a quantity of degree ≤ −1, so A0·B0 = 1.

Hence P0 and Q0 are nonempty and form a solution over R. Primes of R stay prime in R[x], and the units are the same.
- R infinite or characteristic 0: not needed. Zero divisors cannot occur.
- deg μ = deg n_P1 ≤ D_P − 1, so the unit equation forces D_P = D_Q and LF(M_Q1) = −κ·LF(M_P1).
- Only the products of the leading forms are proved to match. Individual leading forms are not.

**Corollary, precise form.** For a linear family, unique factorisation of products of linear forms makes every new Q-element's linear part K-proportional to some new P-element's linear part.
- Two forms with proportional linear parts already put the system outside the finite-complexity hypothesis of Green–Tao–Ziegler and Kai (that hypothesis requires pairwise non-proportional linear parts). So that route is blocked, which is correct.
- "Infinite complexity" should be read as "beyond current methods (twin-prime type)", not as impossibility.
- The corollary only has content for multi-parameter families. Any one-parameter linear system is already of infinite complexity.
- Families of degree ≥ 2 (such as the Z[ω] family) are outside GTZ anyway. They are Hypothesis H territory.

## T3 (positivity)
Over Z with positive terms, if (P0,Q0) is properly contained in (P,Q), at least one of the two sums strictly increases, so the product exceeds 1. The swapped containment behaves the same way. Correct and strict.

## Overlap with earlier notes
- **T3's corollary is not new.** Lean `no_unbounded_family_coprime307` (erdos-307/lean/Erdos307/Round10NoGo.lean:1932) is strictly stronger. It covers any positive functions that are constant or tend to ∞, holding for infinitely many t, with no need for primality or polynomials.
- **T2's first half, over Z, is the statement that a bounded-deviation family has a constant part that is a solution**.
- `no_bounded_card_giuga_family` (R15GiugaP9General.lean:291) concerns Giuga sequences and does not overlap.

**New:**
- (a) T1: the exact extension criterion with c_Q² | n_P1, c_P² | n_Q1 and the unit equation, in any UFD.
- (b) T2 as an algebraic theorem over any UFD, multivariate, with leading-form matching. It applies to number rings, where the positivity-based Lean proof fails.
- (c) The examples over imaginary quadratic rings and the conditional families.

## Examples (re-verified exactly)
Method: primality via a prime norm, or norm p² with p inert (Legendre symbol) and the element associate to p. Non-associativity via an explicit unit list. Product = 1 in exact Q(√D) arithmetic.

All pass:
- Z[√−2] base (P = {1−√−2, −1−√−2, 5, 5−3√−2}; 5 is inert).
- Z[(1+√−7)/2] with |P| = 2.
- Z[(1+√−11)/2] base, Z[ω] base, Z[i] base.
- All 80 distinct Z[ω] extensions and all 12 Z[i] extensions (0 failures).
- The d11 and m2 extension instances.

On the Z[ω], d11 and m2 instances I also checked the T1 relations directly: ε0 is a unit, μ is integral, η is a unit, the unit equation equals 0, and κ = −1.

## Conditional families
**Z[ω] family:** μ = (x−2) − 2ω, d = 1+ω.
- The report does not state the offset μ1 = (−2,−2). I recovered it from the hits. Without it the norm contents are 4 or 16, which is a fixed prime 2.
- With it, the product identity holds symbolically for all x.
- On each odd class mod 8, the four norm quartics in y are integral with content 1, irreducible over Q, have positive leading coefficient, and are pairwise distinct.
- No fixed prime divisor: checked all p ≤ 16 by evaluation, and p > 16 cannot be one because the product's content is 1.
- So Hypothesis H gives infinitely many y with all four norms prime. Prime norm ⇒ prime element, and distinct large norms ⇒ the new primes are non-associate to each other and to the base. Infinitely many solutions follow. The four listed hits are all verified.

**Z[i] family:** linear in x, d = i·μ.
- Same certificate, valid on classes 2 and 6 mod 8. Classes 0 and 4 have the fixed prime 2. The hit at x = −80790 is verified.
- **But** the norms are four quadratics in one integer variable. That is Hypothesis H (Bunyakovsky type, at least as hard as n²+1), not a Dickson-type statement. Relabel it.

**Method note.** famauto.py's "irreducible" test ignores content, and it checks fixed primes only up to deg+1. That is sound only if the content is checked separately. famcert.py prints contents. I confirmed the contents are 1 here.

## Prior art (quick search)
- Found no work on #307-type product equations over number rings.
- Closest: unit fractions (Erdős–Straus type) in norm-Euclidean rings, arXiv:1405.4025, and Gaussian-integer Egyptian fractions (Eppstein's blog).
- erdosproblems/307 and DeepMind formal-conjectures list #307 over Z only.
