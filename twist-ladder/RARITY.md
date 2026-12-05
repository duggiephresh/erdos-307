# How often is the small multiplier small? Upper bounds for N_τ(X)

Status: REFEREED, one independent pass (claims C89, C90). The referee's report and scripts are in
`../reviews/twist-ladder-rarity/referee-a/`; its repairs are applied below and were not re-checked by a second pass.
Not human-reviewed. Checks: `rarity/` (Python 3 with numpy; outputs `*.out`; run `census.py` first, the other
scripts read its output from `/tmp`).

## Prior art, first

**Yi Yu, "Erdős Problem 313: Divisibility-Sensitive Bounds Hold for Primary Pseudoperfect Counts in Intervals: Primary Pseudoperfect Numbers (OEIS A054377): A Logarithmic Saving in a Short-Interval Bound", Zenodo
record 24720979, v1, 1 December 2026** (self-described as not peer reviewed and not checked in Lean; the Zenodo
record is the only copy found). It treats Σ_{q|m} 1/q + 1/m = 1, the case c = 1 below (Erdős #313), and contains:

- the divisor congruence (our Lemma D for c = 1);
- the step q_i ≤ (k + 1)·D·R_{i−1} (our Lemma W′ for c = 1);
- the dense-divisor cover of the divisors of m (our Lemma S for c = 1);
- one more step: take the *least* divisor r ≥ u, which is rough (P⁻(r) > r/u), and apply a Selberg sieve. This saves a
  factor (log H)^{1/2} and proves that the number of primary pseudoperfect numbers in an interval of length H ⊂ [2, X]
  is O(1 + √(H log X)/log log X). Globally the count is O(√(X log X)/log log X).

So **the τ = 0 count (Erdős #313: W(X) ≪ (X log X/log log X)^{1/2}, and even the stronger form with the extra
(log log X)^{1/2}) and the dense-divisor lemma are Yu's, and are not claimed here.** Lemma D, Lemma W′ and Lemma S
below are stated "as in Yu"; for general c (and for the minus sign) the proofs are the same line by line, and are
written out only because the later statements use them with c > 0. The referee read Yu's argument at the level of a
sketch check and found no error. It is expected, not proved here, that Yu's sieve step carries over to c ≥ 1 and to
the minus sign; the bounds below do not use it and are weaker by the factor (log H)^{1/2}.

**Claimed here** (all "not found in the sources searched"; no systematic arXiv, zbMATH or MathSciNet scan was made):

1. the bounds for N_τ(X) with τ > 0 (Theorem B) and the power saving for every τ < 1/3;
2. N_{1/3}(X) ≪ X(log log X/log X)²;
3. the bounds for 1/3 < τ < 2/5 and for 2/5 ≤ τ < 1 (Corollary A);
4. the counting bound for weak Giuga numbers (Theorem G), which uses the minus-sign version of Lemma S with tolerance
   jc.

Other sources: Luca–Pomerance–Shparlinski, "On Giuga numbers", Int. J. Mod. Math. (2008), prove #G(x) = O(x^{1/2}/(log x)²)
for Giuga numbers (counterexamples to Giuga's conjecture, using the Carmichael-type condition p − 1 | n − 1) and
remark that the weak Giuga numbers (composite n with p² | n − p for every p | n, equivalently Σ_{p|n} 1/p − 1/n ∈ ℤ)
are "easily" O(x^{2/3}), without proof. Grau–Luca–Oller-Marcén (arXiv:1103.3428) and Grau–Oller-Marcén–Sondow
(arXiv:1309.7941) give density results for related sets and no counting bound. H. Wang (arXiv:2605.21518, May 2026)
adds two more primary pseudoperfect numbers and does not prove that there are infinitely many. Not reached:
erdosproblems.com/313 (HTTP 403; its statement was taken from a mirror), Tipu (Canad. Math. Bull. 2007) in full,
Butske–Jaje–Mayernik (2000), Brenton–Hill (1988), MathSciNet.

## Setting

For squarefree m > 1, a(m) is the c in [1, m) with c·(m/q) ≡ −1 (mod q) for every prime q | m; equivalently the least
c ≥ 1 for which K = c·Σ_{q|m} 1/q + 1/m is an integer (see `NOTE.md`). For a prime q, a(q) = q − 1. Write j = ω(m),
P⁻(m), P⁺(m) for the least and largest prime factor, and

    N(C; X) = #{m ≤ X squarefree, ω(m) ≥ 2 : a(m) ≤ C},    N_τ(X) = #{m ≤ X squarefree, ω(m) ≥ 2 : a(m) ≤ m^τ},
    J = J(X) = max_{m ≤ X} ω(m)  (J ≤ (1 + o(1)) log X/log log X).

Primes are left out: a(p) = p − 1 > p^τ for all but finitely many primes when τ < 1. For c = 1, N(1; X) counts the
weak primary pseudoperfect numbers m with Σ 1/q + 1/m ∈ ℤ.

## 1. Tools

**Lemma D (divisor congruence; as in Yu for c = 1).** Let m be squarefree, c = a(m), d | m with d > 1, and t = m/d.
Then gcd(c, d) = 1 and c·t ≡ a(d) (mod d). Hence, given d and c, the cofactor t lies in one residue class mod d,
and #{t ≤ X/d} ≤ X/d² + 1.

*Proof.* For a prime q | d: c·t·(d/q) = c·(m/q) ≡ −1 (mod q), and a(d)·(d/q) ≡ −1 (mod q). Since d/q is invertible
mod q, c·t ≡ a(d) (mod q). Combine over q | d by the Chinese remainder theorem. Also q ∤ c, since c·(m/q) ≡ −1. ∎

**Lemma P.** If p = P⁺(m) and s = m/p, then p ≤ a(m)·s + 1. Hence P⁺(m)² ≤ (a(m) + 1)·m.

*Proof.* The condition at p reads k·p = c·s + 1 with an integer k ≥ 1. Then p² ≤ c·m + p ≤ (c + 1)·m. ∎

**Lemma W′ (as in Yu for c = 1).** Let m be squarefree with primes p_1 < … < p_j, P_i = p_1⋯p_i, c = a(m). For every
proper divisor e of m,

    P⁻(m/e) ≤ (c·ω(m/e) + 1)·e.

In particular p_i ≤ ((j − i + 1)c + 1)·P_{i−1} ≤ (jc + 1)·P_{i−1}, and P⁻(m) ≤ cj + 1.

*Proof.* K = c·Σ_{q|m} 1/q + 1/m is an integer. Put R = K − c·Σ_{q|e} 1/q = c·Σ_{q|m/e} 1/q + 1/m. It is positive,
and its denominator divides e, so R ≥ 1/e. Also R ≤ c·ω(m/e)/P⁻(m/e) + 1/m ≤ (c·ω(m/e) + 1)/P⁻(m/e). ∎

**Lemma S (dense divisors; as in Yu for c = 1).** Let m be squarefree with j prime factors and a(m) = c. Then
consecutive divisors of m differ by a factor at most H := jc + 1. Equivalently, for every 1 ≤ Y ≤ m, m has a divisor
in (Y/H, Y].

*Proof.* Put x_i = log p_i, S_i = x_1 + … + x_i and L = log H. By Lemma W′ with e = P_{i−1}, x_i ≤ L + S_{i−1}. We show
by induction on i that the subset sums of x_1, …, x_i have gaps at most L on [0, S_i]. For i = 0 the set is {0}.
Passing to i adds the shifted copy x_i + Σ_{i−1}. If x_i > S_{i−1}, the only additional gap is x_i − S_{i−1} ≤ L. If
x_i ≤ S_{i−1}, the two ranges overlap; the junction at x_i is covered because 0 ∈ Σ_{i−1} puts x_i in the shifted
copy, and every point beyond S_{i−1} is ≥ x_i, hence covered by the shifted copy. The equivalent form: if δ is the
largest divisor ≤ Y and δ′ the next, then δ′ > Y and δ′ ≤ Hδ. ∎

## 2. Theorem B, and the range τ < 1/3

**Theorem B (C89).** For X ≥ 2, C ≥ 1 and H = JC + 1,

    N(C; X) ≤ (2C + 1)·√(XH) + C(H + 1) = (2C + 1)·√(XH) + O(JC²).

Hence, for every fixed τ < 1/3,

    N_τ(X) ≪ X^{1/2 + 3τ/2}·(log X)^{1/2},

a power saving over the trivial X. (For τ → 1/3 the exponent tends to 1; for τ = 1/4 it is 7/8.) The error term is
below the leading term as soon as JC ≤ X.

*Proof.* Let m ≤ X be counted, with a(m) = c ≤ C and ω(m) = j ≤ J, so H_m := jc + 1 ≤ H. Put Y = √(XH).
1. The m ≤ Y number at most Y.
2. For m > Y, Lemma S gives a divisor d | m with Y/H < d ≤ Y, that is √(X/H) < d ≤ √(XH). Since d < m, d > 1 and t = m/d > 1.
3. By Lemma D, for given (c, d) the cofactor t lies in one class mod d and t ≤ X/d, so there are at most 1 + X/d²
   choices of m.
4. The number of integers d in (√(X/H), √(XH)] is at most √(XH) + 1, and Σ_{d > √(X/H)} X/d² ≤ √(XH) + H. Summing over c ≤ C
   gives at most C(2√(XH) + H + 1). Adding step 1 yields the bound.

For N_τ, a(m) ≤ m^τ ≤ X^τ, so take C = X^τ and J ≪ log X. The error term is ≪ X^{2τ} log X, below the leading term
since JC ≤ X for τ < 1. ∎

For c = 1 this is Yu's global count at τ = 0 without his sieve step, weaker by a factor (log log X)^{1/2} (see Prior art);
only the cases C > 1 are claimed.

## 3. The range τ ≥ 1/3

**Lemma R (large largest prime).** The number of m ≤ X with a(m) ≤ C and P⁺(m) ∈ (Q, 2Q] is at most

    CX/Q + C²X/Q² + Q(1 + log C) + C.

*Proof.* Write m = q·t with q = P⁺(m), c = a(m). The condition at q is k·q = c·t + 1 with an integer k ≥ 1, and
k ≤ (cX/Q + 1)/Q = cX/Q² + 1. Given (c, k), q ≡ k⁻¹ (mod c), so q takes at most Q/c + 1 values in (Q, 2Q]; and (c, k, q)
determines m. Sum over c ≤ C and k. ∎

By Lemma P every counted m has P⁺(m) ≤ √(CX) + 1. Summing Lemma R over dyadic Q ≥ X^β, the m ≤ X with a(m) ≤ X^τ and
P⁺(m) > X^β number ≪ X^{1−β+τ} + X^{(1+τ)/2} log X, which is o(X) when β > τ and τ < 1.

**Structure lemma (stated once, for all m ≤ X).** Let 1/3 ≤ α ≤ 2/5, X large, and let m ≤ X be squarefree with
m > X^{2α}. Then at least one of the following holds.
- (I) P⁺(m) > X^α;
- (II) m has a divisor in [X^α, X^{1−α}];
- (III) m = e·q′·q with primes q′ < q, X^{1−2α} < q′ < q ≤ X^α, e < X^α and e·q′ > X^{1−α}.

*Proof.* Let i be the least index with P_i ≥ X^α (it exists since m > X^α). If P_i ≤ X^{1−α}, then P_i is a divisor as in
(II). Otherwise P_{i−1} < X^α gives p_i > X^{1−α}/X^α = X^{1−2α}, and w = m/P_i ≤ X/X^{1−α} = X^α has all prime factors
> p_i. Two of them would give w > X^{2−4α} ≥ X^α (as α ≤ 2/5), a contradiction; so w has at most one prime factor. If
w = 1, then P⁺(m) = p_i = m/P_{i−1} > m/X^α > X^α, which is (I). If w = q is prime, then q > p_i =: q′, and (III) holds
with e = P_{i−1}. ∎

(An earlier form of this lemma was stated on the dyadic range (X/2, X]; summing the ranges doubles the constant in (b)
below. Stating it for all m ≤ X with the fixed thresholds X^α and X^{1−α} is the repair that gives the constant ½.)

**Corollary A (C89).** Let ρ be Dickman's function.
- (a) N_{1/3}(X) ≪ X·(log log X/log X)².
- (b) For 1/3 < τ < 2/5, N_τ(X) ≤ (½·log²(τ/(1 − 2τ)) + o(1))·X. For example 0.0119·X at τ = 0.35 and 0.1056·X at τ = 0.38.
- (c) For 2/5 ≤ τ < 1, N_τ(X) ≤ (ρ(1/τ) + o(1))·X. For example ρ(2) = 1 − log 2 = 0.307 at τ = 1/2 and ρ(5/3) = 0.489 at τ = 0.6.

*Proof.* Take a counted m ≤ X (a(m) ≤ X^τ) and α = τ + ε. The m ≤ X^{2α} are o(X) when 2α < 1.
For (a) and (b) let m > X^{2α} and apply the structure lemma (with ε ≥ 0 small enough that α ≤ 2/5).
- Case (I) costs ≪ X^{1−α+τ} + X^{(1+τ)/2} log X = X^{1−ε} + o(X^{1−ε}) by Lemma R.
- Case (II): by Lemma D, for each c ≤ X^τ and each d ∈ [X^α, X^{1−α}] there are at most 1 + X/d² values of m, so
  at most X^τ(X^{1−α} + X^{1−α}) = 2X^{1−ε}.
- Case (III): at most X·Σ_{q′<q} 1/(q′q) ≤ (X/2)·(Σ_{X^{1−2α} < p ≤ X^α} 1/p)² members (e ≤ X/(q′q)).
  By Mertens the inner sum is log(α/(1 − 2α)) + O(1/log X).

For (b) let ε → 0 with ε log X → ∞ (so X^{−ε} = o(1)): the bound is (½·log²(τ/(1 − 2τ)) + o(1))·X.
For (a) take τ = 1/3, α = 1/3 + ε with ε = 2·log log X/log X. Cases (I), (II) cost ≪ X^{1−ε} = X/(log X)², and the
sum in (III) is log((1/3 + ε)/(1/3 − 2ε)) + O(1/log X) ≪ ε + 1/log X, giving ≪ X(log log X/log X)².
For (c) take β = τ + ε < 1: by Lemma R, the m with P⁺(m) > X^β are o(X), and the number of m ≤ X with
P⁺(m) ≤ X^β is (ρ(1/β) + o(1))·X, with ρ continuous. ∎

Nothing here gives a power saving, or even o(X), for any τ > 1/3.

**Remark (why 1/3; observed, not proved).** The three tools stop at the same place. Lemma S has tolerance H ≈ X^τ, and
the divisor count costs C·√(XH) = X^{1/2+3τ/2}, which reaches X at τ = 1/3. In the window-and-structure route the
configuration that survives is m = e·q′·q with all three factors near X^{1/3}; there the truth (about X^τ) and the
available bounds (about X) differ most, and passing it needs the conditions modulo e, q and q′ at once. This is the
same obstruction as in `NOTE.md`, Lemma 3 (C84), which concerns constructions rather than counts. That the two meet is an observation.

## 4. Weak Giuga numbers (C90)

Call a composite squarefree m a **weak Giuga number** if Σ_{q|m} 1/q − 1/m ∈ ℤ (Luca–Pomerance–Shparlinski's
definition, in the form p² | m − p for all p | m). Let b(m) ∈ [1, m) be defined by b·(m/q) ≡ +1 (mod q) for every
prime q | m; equivalently the least c ≥ 1 with c·Σ 1/q − 1/m ∈ ℤ. Then m is a weak Giuga number iff b(m) = 1. (Every
prime p has b(p) = 1, since Σ − 1/p = 0, so the statements below are for composite m.)

For composite squarefree m the three lemmas hold with the minus sign, with b in place of a, b(q) = 1 for a prime q, and
the tolerance **H = jc** (no "+1"):
- *Lemma D⁻*: for d | m, d > 1: b(m)·(m/d) ≡ b(d) (mod d), gcd(b, d) = 1. Same proof with +1 in place of −1.
- *Lemma W′⁻*: P⁻(m/e) ≤ c·ω(m/e)·e for every proper divisor e of the composite m, with c = b(m). Proof: K = c·Σ 1/q − 1/m
  is an integer and positive, since some q | m has q < m; R = K − c·Σ_{q|e} 1/q = c·Σ_{q|m/e} 1/q − 1/m is positive,
  because any q | m/e has q < m (m is composite), so c/q > 1/m; it lies in (1/e)ℤ, hence R ≥ 1/e; and R ≤ c·ω(m/e)/P⁻(m/e).
- *Lemma S⁻*: consecutive divisors of m differ by a factor at most jc. Same induction as for Lemma S, with L = log(jc).

**Theorem G (C90).** Let J = max_{m ≤ x} ω(m). The number of weak Giuga numbers m ≤ x is at most 3√(xJ) + O(J), hence

    ≪ (x log x/log log x)^{1/2}.

More generally #{composite squarefree m ≤ x : b(m) ≤ C} ≤ (2C + 1)·√(xH) + C(H + 1) with H = JC.

*Proof.* As Theorem B, with Lemma D⁻ and Lemma S⁻: for m > √(xH) take a divisor d ∈ (√(x/H), √(xH)]; for given (b, d) the
cofactor t is determined mod d; sum. With C = 1, H = J. ∎

This is a counting bound with exponent 1/2 (and a power of log x), compared with the O(x^{2/3}) that Luca–Pomerance–Shparlinski
state without proof. The inequality in Lemma S⁻ is tight: for m = p(p + 2) with p and p + 2 twin primes, b(m) = (p + 1)/2
and the divisors 1 < p of m differ by the factor p, which is p/(p + 1) of the tolerance jc = p + 1 (the worst value found is 0.999 of H).

## 5. Census to 10⁷ against random models

Exact a(m) for all 5,414,711 squarefree composite m ≤ 10⁷ (`rarity/census.py`, `rarity/ref_census.py`, two independent
implementations of the closed form a = −(Σ m/q)⁻¹ mod m: a vectorised extended Euclid, and Python's modular inverse;
the first is also checked against the definition on 2,000 values).
Model U (HEURISTIC): a(m) uniform on [1, m), giving N_τ(X) ≈ Σ ⌊m^τ⌋/(m − 1). Model R1 (HEURISTIC): with m = s·p,
p = P⁺(m), a(m) ≤ C iff k = (a·s + 1)/p is a positive integer ≤ (Cs + 1)/p lying in one class mod s², with that class
treated as uniform, giving probability ⌊(Cs + 1)/p⌋/s² (zero when p > Cs + 1, which Lemma P proves).

| X | τ | data | U | R1 |
|---|---|---|---|---|
| 10⁴ | 1/4 | 7 | 13.6 | 4.7 |
| 10⁵ | 1/4 | 10 | 29.0 | 10.7 |
| 10⁶ | 1/4 | 17 | 57.7 | 22.8 |
| 10⁷ | 1/4 | 32 | 110.4 | 45.9 |
| 10⁴ | 1/3 | 14 | 25.6 | 11.0 |
| 10⁵ | 1/3 | 26 | 63.3 | 28.8 |
| 10⁶ | 1/3 | 55 | 147.8 | 70.7 |
| 10⁷ | 1/3 | 134 | 334.8 | 166.7 |
| 10⁴ | 1/2 | 60 | 90.2 | 52.1 |
| 10⁵ | 1/2 | 186 | 311.6 | 188.2 |
| 10⁶ | 1/2 | 593 | 1036.0 | 648.8 |
| 10⁷ | 1/2 | 2021 | 3379.2 | 2166.3 |
| 10⁴ | 0.6 | 143 | 194.9 | 131.0 |
| 10⁵ | 0.6 | 574 | 835.3 | 576.2 |
| 10⁶ | 0.6 | 2414 | 3470.2 | 2449.7 |
| 10⁷ | 0.6 | 9927 | 14193.1 | 10181.2 |

Observations (data, not theorems):
- The growth from one decade to the next follows X^τ (at τ = 1/2: 3.1 to 3.4 against 3.16), and data/U drifts from 0.29 to
  0.70 as τ rises from 1/4 to 0.6. The 134 hits with a(m)³ ≤ m below 10⁷ are in `rarity/hits13_10000000.txt`.
- By number of prime factors at X = 10⁷ (data/U) at τ = 1/2: 249/1258 (ω = 2), 933/1305 (ω = 3), 662/646 (ω = 4),
  158/155 (ω = 5). U is right for ω ≥ 4; the whole deficit sits in ω = 2, 3. R1 is within 3% of the data for τ ≥ 1/2.
- The m with a(m) = 1 up to 10⁷ are 6, 42, 1806, 47058. The weak Giuga numbers up to 10⁷ (b(m) = 1) are 30, 858, 1722, 66198.
- N(C; 10⁷) for C = 1, 2, 10, 100, 1000 is 4, 7, 24, 379, 3801 (plus sign) and 4, 8, 47, 573, 5187 (minus sign).
  Theorem B (J = 8) gives, for C = 1, 10, 100: 28,470, 598,490, 18,069,419 (plus sign); 26,842, 594,780, 18,058,087 (minus sign,
  with H = JC). The bounds are far above the data, as expected.
- Heuristic reading: N_τ(X) = X^{τ + o(1)}, with a constant between about 0.3 and 0.7 of (6/π²)X^τ/τ in this range.
  The proved bounds are at X^{1/2+3τ/2} for τ < 1/3.

## 6. A remark on linear forms in primes

Let ψ_1, …, ψ_k be integer affine forms in n ∈ ℤ^d with non-constant linear parts, s ≥ 1 a fixed integer, and
m(n) = s·∏ψ_i(n), over the n ∈ [−N, N]^d at which every ψ_i(n) is a prime not dividing s (the set whose expected size is
≍ N^d/(log N)^k).

**Proposition (fixed c is thin; C89).** If the linear parts of the ψ_i have rank at least 2, then for each fixed c
the number of such n with a(m(n)) = c is O_c(N^{d−1+o(1)}), uniformly for c ≤ N^{O(1)}. Hence the number of n with
a(m(n)) ≤ m(n)^τ is O(N^{d−1+kτ+o(1)}), which is o(N^d/(log N)^k) when kτ < 1.

*Proof.* The condition at the prime q = ψ_i(n) gives ψ_i(n) | F_i(n) := c·s·∏_{j≠i}ψ_j(n) + 1. Write ψ_i = α·n_l + β(n′)
with α ≠ 0, n′ the other d − 1 variables. Dividing α^{k−1}F_i by ψ_i as polynomials in n_l, ψ_i(n) divides the
remainder R_i(n′) = α^{k−1}·F_i(n_l = −β(n′)/α), an integer polynomial in n′. R_i ≡ 0 iff ∏_{j≠i}ψ_j is constant on the
hyperplane ψ_i = 0, which forces every ψ_j (j ≠ i) to have linear part proportional to that of ψ_i. If this held for every i
(k ≥ 2) the rank would be 1; so some i has R_i ≢ 0. Then the n′ with R_i(n′) = 0 number O(N^{d−2}), so they account
for O(N^{d−1}) points n; for every other n′, ψ_i(n) is a prime divisor of R_i(n′) ≠ 0, a nonzero integer of size
(cN)^{O(1)}, so n_l has at most τ(R_i(n′)) = N^{o(1)} choices. Sum over c ≤ N^{kτ}: m(n) ≪ N^k. ∎

**Containment (trivial).** With ψ_i(n) = n_i (d = k) the system contains every squarefree m with k prime factors,
so "some linear system contains infinitely many m with a(m) < m^{1/3−ε}" is the statement T(1/3 − ε) for some number of
primes. It is open (C84, C85).

**Remark, not a claim.** An asymptotic for such a system with an error term o(leading term) and a leading term made of local
and archimedean densities cannot certify that a subset of relative density o(1) is non-empty, and "a(m) small" is a
congruence modulo the values ψ_i(n) themselves, which is neither local nor archimedean. This is a statement about the
method, not a theorem. The density-zero statement above is not proved for systems with small d and large k at τ near 1/3.

## 7. Checks (`rarity/`)

Python 3 with numpy. `census.py 10000000` writes `/tmp/census_10000000.npz` (7 s) and `hits13_10000000.txt`;
`model.py`, `model2.py`, `check.py`, `check2.py` read the `.npz`. `ref_census.py 10000000` writes a pickle in `/tmp`
that `ref_tests.py` reads.

- `check.out`: Lemma D on 59,299 pairs (m, d), m ≤ 2·10⁴, 0 failures; Lemma P and Lemma W′ (including P⁻(m) ≤ cj + 1)
  on 51,201 values of m, 0 failures; the structure lemma on all 2.72·10⁶ squarefree m ∈ (5·10⁶, 10⁷] at
  α = 0.4, 0.35, 1/3: every m falls in a region, none in "none"; Lemma S on 103,596 squarefree m ≤ 2·10⁵ (worst ratio/(jc + 1) = 0.8378)
  and on the 134 hits, 0 violations. (The script also tests an identity for pairs of primes of m that is not used here.)
- `check2.out`, `model*.out`, `census.out`: the counts above.
- `ref_tests.out` (independent census, both signs): Lemma D on 908,440 pairs (every m ≤ 2·10⁵ plus 20,000 random m ≤ 10⁷),
  0 failures; Lemma P, W′, S on all 1,066,943 squarefree composite m ≤ 2·10⁶, 0 failures, for the plus sign (worst
  ratio/H = 0.838) and the minus sign (worst ratio/H = 0.999); the definition cross-checked against the least c by brute
  force for m < 3000; the counts of Section 5 and Theorem B's bound against them.

## 8. Status

REFEREED (one pass): Lemmas D, P, W′, S, R, the structure lemma, Theorem B, Corollary A (a)–(c), Theorem G, and the
Proposition of Section 6, in the forms stated above. The referee's repairs are all applied: the error term of Theorem B
(the sum Σ X/d² over d > √(X/H) is √(XH) + H, not O(1)); the structure lemma stated for all m ≤ X; the weak Giuga
statement restricted to composite m, with tolerance jc. The Section 6 "cannot detect" paragraph is a remark and is
not claimed. The τ = 0 / Erdős #313 count and Lemma S are Yu's.
