# The arithmetic derivative modulo primes

Notation: for n ≥ 1, n′ is the arithmetic derivative, n′ = n·Σ_{p^e ∥ n} e/p. For m ≥ 1 put S(m) = m′/m = Σ_{p^e ∥ m} e/p ∈ ℚ. Then S(ab) = S(a) + S(b) for all a, b ≥ 1 (completely additive, no squarefree hypothesis). If ℓ ∤ m, the denominator of S(m) is prime to ℓ, so S(m) mod ℓ^k is well defined in ℤ_(ℓ)/ℓ^k.

## Theorem 1 (equidistribution)

For a prime ℓ, k ≥ 1 and r mod ℓ^k,

  #{m ≤ y : ℓ ∤ m, S(m) ≡ r (mod ℓ^k)} / y → (1/ℓ^k)(1 − 1/ℓ).

The error is O(y·exp(−c√log y)) for ℓ = 2, and for odd ℓ it is of exact order c·y·(log y)^{−1−1/(ℓ−1)} = c·y·(log y)^{−ℓ/(ℓ−1)} (an upper bound in general, sharp when G_j(1) ≠ 0 below).

**Proof.** By additive characters it suffices to show that, for each j ≢ 0 (mod ℓ^k), f_j(m) = 1_{ℓ∤m}·e(j·S(m)/ℓ^k) has mean 0.

1. f_j is completely multiplicative, with f_j(ℓ) = 0 and f_j(p) = g_j(p mod ℓ^k) for p ≠ ℓ, where g_j(a) = e(j·ā/ℓ^k) and ā is the inverse of a mod ℓ^k. A prime power p^e contributes e·p̄, so multiplicities enter correctly.
2. Expand g_j = Σ_χ b_χ χ over the characters of (ℤ/ℓ^k)^×. The principal coefficient is α_j = c_{ℓ^k}(j)/φ(ℓ^k), a Ramanujan sum (a ↦ ā is a bijection). If ℓ^i ∥ j with 0 ≤ i < k, then c = 0 for i < k−1 and c = −ℓ^{k−1} for i = k−1. Hence α_j ∈ {0, −1/(ℓ−1)}; it is real and never positive. For ℓ = 2, α_j = −1 occurs exactly when 2^{k−1} ∥ j, and then f_j = λ·1_{odd}, with λ the Liouville function.
3. Halász. For |τ| ≤ log y, the distance from f_j to p ↦ χ(p)p^{iτ} is controlled as follows. The non-principal χ contribute O_{ℓ^k}(log log(|τ|+3)) by the classical zero-free region (this uses L(1+iτ, χ) ≠ 0). The principal part contributes −Re(α_j·Σ_{p≤y} p^{−1−iτ}); as α_j ≤ 0 is real and Re Σ_{p≤y} p^{−1−iτ} ≥ −O(log log log y), the distance is at least log log y − O(log log log y), uniformly in τ. So Halász's theorem gives mean 0.
4. Rates. F_j(s) = Σ f_j(m)m^{−s} = ζ(s)^{α_j}·G_j(s) with G_j holomorphic and zero-free in the classical region (fixed modulus). Selberg–Delange gives Σ_{m≤y} f_j(m) = y(log y)^{α_j−1}(G_j(1)/Γ(α_j) + O(1/log y)). If α_j = 0, or α_j = −1 at ℓ = 2, then 1/Γ(α_j) = 0 and the sum is O(y·exp(−c√log y)). If α_j = −1/(ℓ−1), the error is of order y(log y)^{−1−1/(ℓ−1)}. At a fixed modulus Selberg–Delange already gives the mean-zero statement, so step 3 is redundant for the qualitative result. ∎

No uniformity in k is claimed.

## Corollary 1 (the densities)

For ℓ ∤ n, n′ = n·S(n), so ℓ | n′ ⇔ S(n) ≡ 0 (mod ℓ). By Theorem 1 with k = 1, the density of {n : ℓ ∤ n, ℓ | n′} is (1/ℓ)(1 − 1/ℓ). In OEIS terms:

| Sequence | Set | Mean | Status of the statement on OEIS |
|---|---|---|---|
| A369658 | 3 ∤ n, 3 ∣ n′ | 2/9 | open conjecture (A. Karttunen) |
| A369968 | 5 ∤ n, 5 ∣ n′ | 4/25 | open conjecture (A. Karttunen) |
| A369967 | 5 ∣ n′ | 1/5 | posed as a question (A. Karttunen); follows from Corollary 2 |
| A360109 | 4 ∤ n, 4 ∣ n′ | 1/8 | no conjecture posed |
| A359430 | 3 ∣ n′ | 1/3 | no conjecture posed; follows from Corollary 2 |
| A353557 | n odd, Ω(n) even (= 2 ∤ n, 2 ∣ n′) | 1/4 | no conjecture; classical |

Details. For A360109: if n is odd, 4 | n′ ⇔ S(n) ≡ 0 (mod 4), of density (1/2)(1/4); if n = 2m with m odd, n′ = m(1 + 2S(m)) is odd, so these n contribute density 0; the total is 1/8. For A353557: for odd n, n′ ≡ Ω(n) (mod 2), so the mean 1/4 says that the Liouville function λ has mean 0 on the odd integers, a classical consequence of the prime number theorem (Landau; equivalently Liouville's λ and the PNT). Theorem 1 at ℓ = 2 recovers it and is not new there.

## Corollary 2 (valuation of n′)

Let v_ℓ(n′) be the ℓ-adic valuation (n′ ≠ 0 for n ≥ 2). The density of {n : v_ℓ(n′) = k} is

  δ_ℓ(k) = ((ℓ−1)/ℓ^{k+2})·[(ℓ−1)(1 + ⌊k/ℓ⌋) + 1_{ℓ∤(k+1)}].

In particular δ_ℓ(0) = (ℓ−1)/ℓ and the density of {ℓ | n′} is 1/ℓ. Examples: 1/2 (A358680), 3/8 for 4 | n′ (A353494), 1/3 (A359430), 1/9 for 9 | n′ (A370118), 1/5 (A369967).

**Proof.** Write n = ℓ^a·m with ℓ ∤ m. Then n′ = ℓ^{a−1}·m·(a + ℓS(m)).
- a = 0: v = v_ℓ(S(m)).
- ℓ ∤ a, a ≥ 1: v = a − 1.
- a = ℓb: n′ = ℓ^a·m·(b + S(m)), so v = a + v_ℓ(b + S(m)); the shift b + S(m) is equidistributed at every level ℓ^j by Theorem 1.

Since P(v_ℓ(n) = a) = (1 − 1/ℓ)ℓ^{−a}, and Theorem 1 applies to m ≤ y/ℓ^a with conditional uniformity, the contributions to v = k are: a = 0 gives (ℓ−1)²/ℓ^{k+2}; a = k+1, when ℓ ∤ (k+1), gives (ℓ−1)/ℓ^{k+2}; each a = ℓb ≤ k gives (ℓ−1)²/ℓ^{k+2}, and there are ⌊k/ℓ⌋ such a. Only a ≤ k+1 can give v = k, so finitely many levels are involved and no tail estimate is needed. Summing gives δ_ℓ(k). The total over k is 1. ∎

## Numerics

`../reviews/derivative-mod-primes/numerics.py` computes n′ by a sieve (checked against sympy on 2000+ random n) and compares the empirical means to the predictions. At N = 10^8:

| Mean | Empirical | Predicted |
|---|---|---|
| A369658 | 0.218968 | 0.222222 |
| A369968 | 0.154577 | 0.16 |
| A360109 | 0.124972 | 0.125 |
| A353557 | 0.249943 | 0.25 |
| A359430 | 0.330079 | 1/3 |
| A369967 | 0.194577 | 0.2 |

The deviations for odd ℓ are of the size of the predicted (log N)^{−ℓ/(ℓ−1)} term (maximal relative deviation of S mod ℓ^k from uniform at 10^8: 0.0146 for ℓ = 3, 0.034 for ℓ = 5, against 0.0126 and 0.026). For ℓ = 3 the OEIS partial sums of A369658 to 10^10 give (mean − 2/9)(log N)^{3/2} = −0.314, −0.288, −0.270, −0.263, −0.257, −0.253, −0.250 for N = 10^4, …, 10^10, which is flat. Outputs: `../reviews/derivative-mod-primes/numerics_1e7.txt`, `numerics_1e8.txt`.

## Prior art and scope

- The conjectures for A369658 and A369968, and the question for A369967, are due to A. Karttunen (OEIS, 2024).
- The method (Halász; Selberg–Delange) is standard. Bonfioli applies Halász to a Jacobi-symbol twist of this setting, not to plain equidistribution of S mod ℓ^k.
- C42 proves the squarefree level-ℓ² case by the same method; it does not cover non-squarefree n.
- Checked: OEIS, arXiv, StackExchange. MathSciNet and zbMATH were not checked, so a proof in the printed literature is not excluded.
- Not covered: A369643 (whether the mean of n′/gcd(n, n′) ≡ 0 (mod 3) exists).
