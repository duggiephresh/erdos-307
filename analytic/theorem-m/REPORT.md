# K2: a measure version of the short-range Bohr bound (Theorem M). Saved by Fable2 from the agent's hand-back, 2026-11-28.
Full proof: PROOF.md in this folder. NOT yet refereed; Fable2 checked the outline and the exponent arithmetic only.

VERDICT: PROVED, with a smooth weight. The lead's sketch with a sharp cutoff loses (boundary errors over N^{2m}
tuples force m ≈ L/(3 log Y), η → 1/3); a Gaussian weight and Poisson summation restore η → 1/2.

**Theorem M.** 𝒫 = primes in (Y, 2Y], N = |𝒫|, S(h) = Σ_{p∈𝒫} ‖h/p‖². Let Y ≥ 30 and m ≥ 1 an integer with
(2m + 1)·log 2Y ≤ L = log T and m ≤ 0.4N. Then
  #{1 ≤ h ≤ T : S(h) < N/24} ≤ 4.4·T·(26m/N)^m.
For any threshold κN, κ < 1/12, the same with C_κ = 2/(45(1/12 − κ − 1/(12Y²))²). Exponent: 4.4·T^{1−η},
η = m·log(N/26m)/L; η → 1/2 for L = N^{o(1)}, η ≥ ε/2 − o(1) for L ≤ N^{1−ε}·log 2Y. Real ν: the measure of
{ν ≤ T : S(ν) < N/25} is ≤ 1 + 4.4(T + 1)(26m/N)^m for Y ≥ 300.
Proof outline: X_p = ‖h/p‖² − E_p has Fourier ℓ¹ norm ≤ 1/6 and variance < 1/180; expand the 2m-th moment into
characters e(hθ), θ = Σ K_q/q; integer θ (⇔ q | K_q for all q, by CRT) give exactly the independent-model moment
≤ 2(2mN/45)^m; other θ have ‖θ‖ ≥ (2Y)^{−2m} and cost ≤ 6e^{−4πY²} each under the Gaussian weight; Markov.
Second proof via Halász's level-set argument for real t.

Optimality: η < 1/2 always; k-wise independence alone cannot do better (explicit construction; Markov–Krein
extremal mass cited from memory). Same root as the size barrier of analytic_bohr §3 (K + 1 primes of 𝒫 exceed T),
but a different barrier: pointwise stops at L ≍ N^{1/3}, density at T^{−1/2}.

Consequences: (a) |φ(ν)| ≤ e^{−0.197N} outside a set of measure ≤ 4.4·T^{1−η}. It does NOT improve the pointwise
LLT range (only the constant in L*, by ≤ 1.10). **Corollary C (power-type small-ball bound):**
P(|X − X′| ≤ ε) ≪ ε^η + e^{−0.39N}, so Q(X; ε) ≪ ε^{η/2}; beats Theorem A once log(1/ε) ≳ 0.17·N^{1/3}/η and is
non-trivial up to log(1/ε) ≈ N^{1−ε′} log Y. (b) **Corollary W (windows):** for 1/Y ≤ t ≤ 1/20, the number of h ≤ T
whose window [h − tY, h + tY] has ≥ N/2 primes of 𝒫 dividing some member is ≤ 4.4·T·(1320·t·m/N)^m (Fejér-kernel
test function; the route through S alone is wrong).

Prior work: analytic_bohr §4.1 sketches the method without proof and with exponent (1 − α)/4; this makes it rigorous
with exponent (1 − α)/2. The argument is Halász's level-set lemma made uniform in k ≍ L/log Y. GTZ and KMS have
only pointwise bounds. New content is modest: explicit uniform constants, the Gaussian-weight fix, the corrected
exponent, Corollaries C and W (C probably folklore).
Numerics (tail_probe.py, T = 10^7, Y = 200 and 1000): moments match the independent model; the theorem's range
(T ≥ (2Y)³) is outside these sizes.

## Referee corrections (main session, ../../reviews/theorem-m/REVIEW.md, 2026-11-28): VERIFIED, nothing false; fold these in before any public use
1. "η ≥ ε/2" also needs L/log Y → ∞ (at m = 1 the floor gives η ≈ 1/5).
2. The φ corollary reads 4.5·T^{1−η} and needs Y ≥ 300 (not 4.4 with Y ≥ 30).
3. Corollary C uses P(|X − X′| ≤ 2ε)^{1/2}.
4. The "elementary" optimality construction in §5(b) only gives T^{−1}; the T^{−1/2} optimality rests on Markov–Krein (not load-bearing).
Novelty per referee: modest / folklore; new are the explicit constants, the sharp-cutoff 1/3 observation, and Corollaries C and W.
