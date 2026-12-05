# Small multipliers for prime-reciprocal sums (a neighbour of Erdős #313)

Status: PROOF-UNREFEREED (claims C83–C86). Checks: `check.py`, output `check.out` (Python 3, standard library, a few seconds). Sieve count for C86: `li-sieve/` (Python 3 with numpy and scipy; outputs `out_*.txt`).

## Setup

For squarefree m > 1 let a(m) be the c in [1, m) with

    c · (m/q) ≡ −1 (mod q)   for every prime q | m.

By CRT, a(m) exists and is unique. Equivalent descriptions:

- a(m) is the least c ≥ 1 for which c · Σ_{q|m} 1/q + 1/m is an integer. (Clear denominators: q divides c·(m/q) + 1 for each q exactly when m divides c·Σ_{q|m} m/q + 1.)
- a(m) ≡ −(m′)⁻¹ (mod m), where m′ = Σ_{q|m} m/q is the arithmetic derivative.

a(m) = 1 says Σ_{q|m} 1/q + 1/m is an integer (weak primary pseudoperfect numbers). So "a(m) = 1 infinitely often" contains Erdős #313. For τ ≥ 0 write

    T(τ):  there are infinitely many squarefree m with a(m) ≤ m^τ.

T(0) is open, and so is T(τ) for every τ < 1/3 (see C84). This note records an unconditional exponent below 3/5 and an elementary line at 1/3.

## Lemma 1 (one prime over a core)

Let s > 1 be squarefree and x a prime not dividing s with

    x ≡ 1 − q (mod q²)   for every prime q | s.

Then s | x − 1 and a(sx) = (x − 1)/s.

*Proof.* Put c = (x − 1)/s, which is an integer since x ≡ 1 (mod q) for each q | s. Modulo x: c·s = x − 1 ≡ −1. Modulo q | s: c·(sx/q) = ((x − 1)/q)·x. Here (x − 1)/q ≡ −1 (mod q), because x − 1 ≡ −q (mod q²), and x ≡ 1 (mod q). So the product is ≡ −1. Also 1 ≤ c < sx. ∎

The classes 1 − q (mod q²) are chosen prime by prime. So for any finite set of primes 𝒫 there is one integer β, unique mod ∏_{p∈𝒫} p², with β ≡ 1 − p (mod p²) for all p ∈ 𝒫. It is coprime to every p ∈ 𝒫, and for every squarefree d composed of primes of 𝒫 it lies in the class required by Lemma 1 for s = d.

## Theorem (C83): T(2999/5001)

There are infinitely many squarefree m with a(m) < m^{2999/5001} (2999/5001 = 0.59968…).

*Input.* J. Merikoski, *On the largest square divisor of shifted primes*, arXiv:1907.02246 (v3, 2020). Fix ϖ = 1/4000, let X be large, D = X^{1/2+2ϖ}, K and dyadic intervals I_1, …, I_K as in his (2.1), and 𝒟 = {p_1²⋯p_K² : p_j ∈ I_j prime}. Let P_I be the product of all primes in ∪I_j. His Theorem 2 says that for a fixed integer a ≠ 0, for all but O(D^{1/2}X^{−η}) of the d² ∈ 𝒟, the sieve lower bound S(𝒜_d, 2√X) > 0.05·S(ℬ_d, 2√X) > 0 holds. Here 𝒜_d counts n ≍ X with n ≡ a (mod d²) free of prime factors below 2√X, so in particular primes.

*Uniformity in the class.* The theorem is stated for a fixed a, and we apply it with a = β, which depends on X. Reading the proofs, a enters only through its residue class mod d² (and mod the factors r², q² in §6) and the coprimality (a, P_I) = 1:

- Prop. 3 (§4) and Prop. 5 (§5.2) bound the class-a sum by a maximum over all classes b with (b, d²) = 1, respectively (b, P_I) = 1.
- Prop. 4 (§6) uses a through χ(a), through a mod r², and through (r, a) = 1 in the step leading to (6.9).
- The sieve of §2 uses only the congruence n ≡ a (mod d²).
- The parameters δ, η, K and the intervals do not depend on a. Neither |a|, the divisors of a, nor the sign of p − a occur.

So the theorem holds uniformly for all a with (a, P_I) = 1. β satisfies this by construction. The paper does not state this uniformity; it is the one step here that rests on reading the proofs.

*Proof of the Theorem.*

1. Fix large X. Take β as above for 𝒫 = the primes in ∪I_j. Because the exceptional set O(D^{1/2}X^{−η}) is smaller than #𝒟 ≫ D^{1/2}(log X)^{−K}, there is d² ∈ 𝒟 and a prime x ∈ [X, 2X] with x ≡ β (mod d²).
2. d = p_1⋯p_K is squarefree, and x ∤ d.
3. Lemma 1 gives a(dx) = (x − 1)/d.
4. Since p_j > 2^{j−1}D^{1/(2K)}, we get d > 2^{K(K−1)/2}D^{1/2} ≥ 2X^{θ/2} with θ = 1/2 + 2ϖ = 1001/2000 (K ≥ 2).
5. Hence a(dx) < 2X/(2X^{θ/2}) = X^{1−θ/2}. Also m = dx > X^{1+θ/2}, so a(m) < m^{(2−θ)/(2+θ)} = m^{2999/5001}.
6. Letting X → ∞ gives infinitely many m. ∎

*Context.*
- The same argument with Baker's Bombieri–Vinogradov theorem for square moduli (R. C. Baker, *Primes in arithmetic progressions to spaced moduli III*, Acta Arith. 179 (2017), arXiv:1602.03500) gives T(3/5 + ε).
- With Linnik's theorem (least prime ≪ q^L, L = 5, Xylouris 2011) it gives T(9/11) for every core s.
- With Chang's L = 12/5 + o(1) for moduli with small prime factors (*Short character sums for composite moduli*, J. Anal. Math. 2014, Cor. 11) it gives T(19/29) for every such core.
- In general an exponent θ for square divisors gives τ = (2 − θ)/(2 + θ).
- R. Li (arXiv:2505.23779) improves Merikoski's θ to 1/2 + 1/700, which gives 1049/1751; see C86 below.
- An exponent pair (2/7, 4/7) for Merikoski's Type II sums to square moduli (`square-moduli/NOTE.md`, C87) relaxes his condition (6.13) to 18σ + 80ϖ + Cδ < 1; Li's sieve rerun at ϖ = 1/950 then gives θ = 1/2 + 1/475, and the argument of C83 gives T(1423/2377) (C88).

## Theorem (C86): T(1049/1751)

There are infinitely many squarefree m with a(m) < m^{1049/1751} (1049/1751 = 0.59908…).

*Proof.* As for C83, with R. Li, *Largest square divisors of shifted primes* (arXiv:2505.23779 v2), in place of Merikoski's Theorem 2: Li takes σ = 1/20.31, ϖ = 1/1400, keeps Merikoski's Type I and Type II estimates (his Lemmas 2.1–2.3 are Merikoski's Props 3–7), and replaces the sieve by a Harman-type decomposition. That gives θ = 1/2 + 2ϖ = 1/2 + 1/700, and (2 − θ)/(2 + θ) = 1049/1751. The uniformity in the class a is the same reading of the same Type I/II proofs as in C83.

*The sieve count.* Li's argument needs the total sieve loss to be below 1. Two points about it:

1. **Li's printed partial losses do not reproduce.** Li prints C = 0.990258, A = 0.002515, B = 0.006249 (total 0.999022). Recomputing his regions (`li-sieve/`) gives different partial values; only "total < 1" survives.
2. **Which three-or-more-variable terms count as Type II.** Li discards a term "if it can be partitioned into (m, n) in II". Read literally (all explicit variables split into two groups, one group in the Type II range), the recomputed total is 1.0632 ± 0.0002 > 1, and the argument fails. Read as "some nonempty subset of the explicit primes has exponent sum in the Type II range", the total is 0.99636 ± 0.00011 < 1.

The second reading is valid. Merikoski's Type II estimate (his Prop. 4, Li's Lemma 2.3) asks only for MN = X with M, N in the Type II range outside the gap, divisor-bounded coefficients α, β, dyadic ranges and the smooth weight; it has no Siegel–Walfisz condition and no primality or support condition, and it is averaged over d² with absolute values. So for a subset S of the explicit primes whose exponent sum lies in the lower range, take m = ∏_S p_i (coefficient ≤ k!·τ_k(m)) and let n be the rest, the other explicit primes times the rough part (coefficient ≤ τ_{k+1}); if the sum lies in the upper range, swap the roles. Cross-conditions between the two groups (orderings, the roughness of the remaining part relative to primes in m) are removed by Perron's formula in the standard way, as Merikoski does in his proof of Prop. 6. Merikoski's own deficiency sets (§2.1.1) also exclude every subset sum from his Type II range, so this is his convention.

*Numerics.* ω(u) from the delay equation (matches the closed forms on [1, 4) to 2·10⁻¹¹); integrals by randomized quasi-Monte Carlo (16 scrambled Sobol replicates, error = one standard error); the two-dimensional term cross-checked by deterministic Gauss–Legendre (1.1360329 against 1.1360399 ± 4·10⁻⁶); the integrator reproduces Merikoski's printed deficiencies (0.7084 against his bound 0.71153; 0.1547 against his < 0.155). The margin, 0.0036, is about 30 standard errors. As in Li's and Merikoski's papers, the integrals are numerical, not interval-certified.

*Sensitivity.* The total rises with the small parameters ε, η (all set equal, in the pessimistic direction): 0.99655 ± 0.00017 at 3·10⁻⁶, 0.99680 at 10⁻⁵, 1.0018 at 10⁻⁴. Merikoski's condition 19σ + 90ϖ + 71δ < 1 already forces these below 3·10⁻⁶ at Li's σ, ϖ (19σ + 90ϖ = 0.999786), so the argument goes through, but with little room.

*Not re-derived here:* Merikoski's Props. 3–5 at Li's larger ϖ. His stated conditions all hold there: 19σ + 90ϖ < 1, 10σ + 40ϖ < 1, 30ϖ ≤ 1/2, σ/2 > 3ϖ.

## Lemma 3 (C84): the line at 1/3

Let m be squarefree with at least two prime factors, p = P⁺(m) its largest prime factor, s = m/p and c = a(m). If c³ ≤ m then c < s and p < s².

*Proof.*
1. The condition at p reads c·s ≡ −1 (mod p), so kp = cs + 1 for an integer k ≥ 1.
2. The condition at each q | s gives q ∤ c, so s ∤ c.
3. Suppose c > s, i.e. c ≥ s + 1. Then c³ ≥ (s + 1)²c > cs² + s ≥ (cs² + s)/k = m, a contradiction. So c < s.
4. Then p = (cs + 1)/k ≤ (s − 1)s + 1 < s². ∎

*Consequence.* Any construction that puts the largest prime in a fixed class mod s² and above s² (Linnik, Bombieri–Vinogradov for square moduli, Merikoski) has a(m)³ > m. So it cannot reach any τ < 1/3. Below 1/3 the largest prime has to lie below s², where a class mod s² holds at most one candidate.

Computation (`check.py`): the 55 squarefree m ≤ 10⁶ with a(m)³ ≤ m all satisfy the conclusion.

## Remark (conditional): below 1/3

*Tower.* Fix n ≥ 2 and put x_0 = n, x_{k+1} = x_k² − x_k + 1. If x_0, …, x_{j−1} are all prime and m = x_0⋯x_{j−1}, then a(m) = n − 1.

*Proof.* By induction x_k − 1 = (n − 1)·x_0⋯x_{k−1}, because x_{k+1} − 1 = x_k(x_k − 1). For i > k we have x_i ≡ 1 (mod x_k). So, with c = n − 1, c·(m/x_k) ≡ c·x_0⋯x_{k−1} = x_k − 1 ≡ −1 (mod x_k). ∎

Since m ≍ n^{2^j − 1}, Schinzel's Hypothesis H applied to the polynomials x_0(n), …, x_{j−1}(n) would give T(1/(2^j − 1)) for every j. With n = 2 the tower is 2, 3, 7, 43 (Sylvester's sequence).

*Lemma W.* If m = p_1⋯p_j is squarefree with p_1 < … < p_j and c = a(m), then m ≤ (j(c + 1))^{2^j − 1}.

*Proof.* K = c·Σ1/p_l + 1/m is a positive integer. For each i, R_i = K − c·Σ_{l<i} 1/p_l is positive with denominator dividing P_{i−1} = p_1⋯p_{i−1}, so R_i ≥ 1/P_{i−1}. Also R_i = c·Σ_{l≥i} 1/p_l + 1/m ≤ ((j − i + 1)c + 1)/p_i. Hence p_i ≤ j(c + 1)·P_{i−1}, so P_i ≤ j(c + 1)·P_{i−1}², and induction gives the bound. ∎

The exponent 2^j − 1 is attained by the tower. So a fixed τ < 1/(2^{j−1} − 1) needs more than j − 1 primes: τ < 1/3 needs at least three, τ < 1/7 at least four. (With two primes, a(m) < m^{1/3} does happen, for example m = 6, 21, 301, 2041, but a(m)/m^{1/3} → 1 along the tower, and the lemma gives a(m) + 1 ≥ m^{1/3}/2 for every m with two prime factors.)

## Checks (`check.out`)

1. The integer form, on all 9,897 squarefree m ≤ 20,000 with at least two prime factors: 0 failures.
2. Lemma 1, on 4,205 pairs (s, x) for the cores s ∈ {6, 10, 15, 30, 42, 105, 2310} and x < 4·10⁵: 0 failures.
3. Lemma 3, on all squarefree m ≤ 10⁶: 55 cases with a(m)³ ≤ m, 0 violations.
4. Lemma W, on all 529,427 squarefree m ≤ 10⁶ with at least two prime factors: 0 violations.
5. Tower, for n < 10⁵: 695, 41 and 2 cases with j = 2, 3, 4 primes; a(m) = n − 1 in every case.
6. C86 sieve count (`li-sieve/`): `python3 li_sieve.py 18` prints the regions under both readings; `extra_runs.py M generous` (with `LI_EPS` set) prints the totals in `out_generous_eps*.txt` and `out_literal_eps0.txt`; `validate_merikoski.py` is the control; `c1_deterministic.py` the deterministic cross-check.
