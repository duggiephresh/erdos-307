# Review of claim C6 (heuristic constant), 2026-11-28
Independent, skeptical. Read heuristic-constant/REPORT.md and its code and logs, the earlier constant computation and the O_{−19} analysis, and Bonfioli's .tex. I recomputed
the numbers with code that shares nothing with the computation or the earlier computation (mc_fB.py, consts_ref.py, sabs2.py, logs mc_s11/22.log).

## Verdicts
| Claim | Verdict |
|---|---|
| K = 2.74e-88, log10 K = −87.562 ± 0.004 (as a computation inside the stated heuristic) | **VERIFIED** (one small bookkeeping slip, well inside the error bar: see 2c) |
| "the frame count is exactly Bonfioli's (local) model" | **VERIFIED for the per-prime law and so for f(1)**. **GAP** in the computation's wording: it overreaches if read as covering his whole count, and it credits him with an f(1) value he never computed |
| "his calibration used P(σ+σ′ ≥ 2) instead of f(1), about 70× too small" | **VERIFIED in substance, GAP in wording**: the factor is 67× against his printed figure and 70× against the converged value, and the substitution is in Remark rem:calibrated, not in Prop. prop:f1 |

## 1. Bookkeeping
Opposite-side frame: (Dp − M0B0)(Dq − A0N0) = (M0N0)², with D = M0N0 − A0B0. Only the divisor d = N0² (that is,
R = N0/M0) can give prime closers. A divisor with π | d for some π ∈ P0, or with v_π(d) < 2 for some π ∈ Q0, forces
π | p or π | q. The sign −N0² is ruled out by positivity. I checked this myself; it matches the earlier computation's R.
- **Blocking (A1)**: if π ∈ P0 then π | D ⇔ π | B0, and then the numerator M0B0 + N0² ≡ N0² ≢ 0 (mod π), so the
  closer is not integral. P(π | D) = 1/π, giving a cost of (1 − 1/π). Correct (it is also the O_{−19} analysis's Proved item 2).
- **Coprimality and boost (A2)**: when π ∤ D, p ≡ N0²/D (π ∈ P0) or p ≡ M0B0/D (π ∈ Q0) mod π. Both are units, and q
  behaves the same way. So an integral closer is automatically coprime to every base prime, and each closer gains
  (1 − 1/π)⁻¹. As a check I did the singular-series version: the local density at a base prime is
  E[#solutions mod π, coprime]/(1 − 1/π)² = (1 − 1/π)/(1 − 1/π)² = π/(π − 1). This is the same thing, not an extra
  assumption.
- Net (1/π)·(1 − 1/π)·(1 − 1/π)⁻² = 1/(π − 1). The identity is trivially correct.
- **1/(p+1) or 1/(p−1)? Both describe the same law.** Bonfioli (prop:f1, l.5634–5644) states the normalised
  probabilities: P(p ∈ a) = P(p ∈ a′) = 1/(p+1), neither (p−1)/(p+1). The a′ value comes from (1 − 1/(p+1))·(1/p).
  the computation's 1/(p−1) is the unnormalised weight w, and w/(1 + 2w) = 1/(p+1). Nothing to resolve; just say which
  normalisation is meant. The 1/(ℓ+1) at l.7044 is unrelated.
- **"Exactly Bonfioli's model"**: true for the per-prime law, and therefore f(1) is the same number. It is not true of
  the global count. Bonfioli counts a ≤ X, giving f(1)·δ·log X with δ = 0.3721 (l.5993, 5727). the computation counts by the
  third-largest prime, giving κ·e^{2γ}·(6/π²)·f(1)·ln Y. the computation says it did not re-derive his law.

## 2. Constants, recomputed
- **f_B(1)**: third method, tilted Monte Carlo with a kernel in σ only and Richardson extrapolation in h (two seeds,
  1e7 samples). log10 f_B(1) = −87.7395 ± 0.0018, against the computation's −87.7382. Independently reproduced: a = 1319.1834 and
  log10(Λe^{−2a}) = −88.051913 (my own sieve to 2e7). To 3 significant figures, log10 f = −87.74, confirmed.
- **P(B)** in the same law (1-D Laplace inversion, stable in T): 2.5945e-90. This matches the earlier computation's 2.594e-90.
  Bonfioli's sequence 4.09 → 3.01 → 2.74e-90 is still converging toward it.
- **κ**: Monte Carlo using the Dickman perpetuity U1 + U1U2 + … with 2e7 pairs gives 0.77705 ± 0.00003 (the computation: 0.77702).
  Why κ appears: it is the distribution of (ln M0, ln N0)/ln L. That distribution is weight-independent as L → ∞
  and unaffected by the tilt at r = 1, because the tilt only moves primes with ln p/ln L → 0. The function F itself
  was taken from the earlier computation; I did not re-derive it.
- **e^{2γ}·6/π² = 1.928478**: this comes from Mertens. ∏_{p<L}(1 + 2w) = (e^γ ln L)²·∏(1 + 2w)(1 − 1/p)², and the
  (ln L)² cancels against the primality factor. With w = 1/(p−1), each Euler factor is exactly 1 − 1/p², so 6/π² is
  an identity. **No squarefree density is inserted, so nothing is double-counted.**
- **S_abs (2c), the slip**: the factor 1/φ(D), giving +1/ℓ² per absent ℓ, is right by itself. But it is only half of
  the local factor at absent primes. Mod ℓ the closers satisfy a Möbius relation, so ℓ | p and ℓ | q are mutually
  exclusive, each with probability about 1/ℓ when ℓ ∤ D. The resulting factor (1 − 2/ℓ)/(1 − 1/ℓ)² ≈ 1 − 1/ℓ² cancels
  the +1/ℓ². Computed with the computation's tilt: 1.000568 × 0.999430 = 0.999997. So the full absent-prime factor is about 1, and
  "+0.06%" should be dropped or paired with this term. The effect is −2.5e-4 dex: K = 2.738e-88, log10 −87.5625.
  This changes nothing at the quoted precision.
- Assembly checks: 0.77702 × 1.8273e-88 × 1.928478 = 2.738e-88; ratio to the earlier computation = 4.780 × 2.1201 = 10.13;
  1/K = 3.65e87 = ln Y*.

## 3. The Bonfioli calibration claim, checked against his text
- He never computed f(1). Prop. prop:f1 gives P(B) = 2.74e-90 and says "f(1) ≤ C·P(B)", where C is the conditional
  density of r at 1 given B. Since r = 1 forces B (by AM–GM), this is actually an equality, with C = f(1)/P(B).
  He says a direct 2-D attempt at f(1) "converges to nothing" (l.5650) and chose P(B) because it is a stable tail
  probability (l.5646–5651).
- Rem. rem:calibrated (l.5726–5729) gives "about 10^-88 below the barrier" and "X of order 10^{4×10^89}". Both
  reproduce exactly from δ·P(B)·ln X: 0.3721 × 2.74e-90 × 260 = 2.7e-88, and ln X* = 9.8e89. **So the remark
  silently takes C = 1.**
- Corrected: C = 1.827e-88/2.74e-90 = **67** against his printed P(B), or **70.4** against the converged 2.59e-90.
  So "70× too small" is right against the converged value and should read "about 67–70×". With his own formula:
  about 1.8e-86 below the barrier, and X* ≈ 10^{6.4×10^87}. His qualitative conclusion ("predicts nothing at any
  reachable scale") stands.
- "Density vs tail probability" is a fair description; he draws that contrast himself. the computation's "his density f(1) = 1.83e-88
  is right" misattributes: write "the density f(1) defined by his model".
- His 10^{10^38} and > 10^{10^55} figures (l.2203–2208) come from a different, stratified Kubilius model. He
  explicitly declined to make a prediction from it. These are not his calibration, and a note to him should not call
  them errors.

## 4. Remaining heuristic inputs and plausible error
1. Independence of the archimedean and local parts, plus Cramér 1/ln for the closers, at scales ε ≪ 1/L. This is the
   core assumption, and it cannot be tested in the regime (Bonfioli's prop:nearmiss). The plausible error is an O(1)
   factor; it is not covered by ±0.004 dex.
2. Blocking independent across base primes, with uniform residues of B0 mod π. Toy data: 1.003–1.005. ≲ 0.5%.
3. Same-side frames: the corrections were not derived; they are 0.8% of κ. ±0.0035 dex, as the computation states.
4. Dickman L → ∞ limit: O(1/ln L), negligible at the relevant L. The asymptotic form K·ln Y is not accurate at small
   Y, for example at the barrier.
5. Absent-prime local factor: about 1 (see 2c). The leftover is O(Σ 1/ℓ³), below 1e-5.
6. Primality boost over Z: there is no direct data (the the O_{−19} analysis ring data is weak, about 6 clusters), but it is the
   standard local density, as solid as item 1.
7. Numerical error in f_B: about 1e-4 dex by two methods; mine agrees within 0.0013 ± 0.0018 dex.

## Suggested wording for C6 (to the author)
"Your Proposition prop:f1 law (each prime in a, in a′, or in neither with probabilities 1/(p+1), 1/(p+1), (p−1)/(p+1))
is exactly the per-prime weight that a frame-rule count over Z produces once two elementary facts are included (a base
prime dividing Δ makes the closer non-integral, and an integral closer is automatically coprime to every base prime);
in that law the density at 1 evaluates to f(1) = 1.83·10⁻⁸⁸ (three independent numerical methods agree to within
0.002 dex). Since r = 1 forces σ+σ′ ≥ 2, f(1) = C·P(B) with C ≈ 67 (≈ 70 against the converged P(B) = 2.59·10⁻⁹⁰), so
the figures in Remark rem:calibrated, which correspond to C = 1, understate the expected count by that factor (first
solution near 10^{6.4·10^87} rather than 10^{4·10^89} in your X), and the qualitative conclusion is unchanged."
