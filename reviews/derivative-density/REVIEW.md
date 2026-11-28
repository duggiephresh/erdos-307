# Review of claims C30, C31: Theorem 1 (squarefree values of the arithmetic derivative)

Date 2026-11-28. Scope: DESIGN.md §5 Theorem 1 and its corollary only. The θ > 1/3 extension and Theorems 2–3 were not refereed.
Files: `referee_check.py` (an independent direct enumeration, m > 1 only), `run_1e8.txt`, `run_1e9.txt`.

## Verdict
- **Proof: VERIFIED.** Small wording fixes are listed below; none of them is a gap.
- **Novelty: LIKELY NEW as a stated theorem.** The method is classical (Mirsky 1949 / Estermann-type squarefree
  sieve on a linear form in primes, run uniformly in the coefficients). A referee could call it routine.

## 1. Re-derivation
Setup: n = m·p with p = P⁺(n) > X^θ, m squarefree, 1 < m ≤ X^{1−θ} < X^θ < p. So p ∤ m, n is squarefree,
ω(n) ≥ 2, and z = n′ = m′p + m. Expand μ²(z) = Σ_{d²|z} μ(d), with d ≤ √(m′X/m + m).

**Local factors (checked).**
- **ℓ | m:** we have m′ ≡ m/ℓ ≢ 0 (mod ℓ), so gcd(m, m′) = 1. Then z ≡ m′p ≢ 0, since p ≠ ℓ.
- **ℓ | m′:** z ≡ m ≢ 0 (mod ℓ).
- **ℓ ∤ mm′:** ℓ² | z exactly when p ≡ −m·m′⁻¹ (mod ℓ²). That is a single class, and it is a unit class, so its
  prime density is 1/φ(ℓ²) = 1/(ℓ(ℓ−1)). This includes ℓ = 2, with factor 1/2.
- Primes ℓ | d with ℓ | mm′ contribute nothing.
- So Σ_{(d,mm′)=1} μ(d)/φ(d²) = Π_{ℓ∤mm′}(1 − 1/(ℓ(ℓ−1))) = 𝔄·h(mm′), with h(r) = Π_{ℓ|r} ℓ(ℓ−1)/(ℓ²−ℓ−1).
  h depends only on rad(mm′). **h is correct.**

**Ranges of d (x := X/m ≥ X^θ, so log x ≍_θ log X uniformly in m).**
- **d ≤ D = (log X)^{A′}:** Siegel–Walfisz for moduli d² ≤ (log x)^{2A′}. Completing the main term costs
  Σ_{d>D} x/(φ(d²) log x) ≪ x/(D log x). Summed over m this is ≪ X/D.
  - Bombieri–Vinogradov is **not needed**. Siegel–Walfisz suffices, and the constant is ineffective.
- **D < d ≤ x^{1/2−ε}:** Brun–Titchmarsh, with log(x/d²) ≥ 2ε log x, gives ≪ x/(φ(d²) ε log x). The sum over m is
  ≪ X/(εD). Only absolute values are needed here, so μ(d) cancellation is never used.
- **x^{1/2−ε} < d ≤ x^{1/2}:** ≤ x/d² + 1 each, so ≪ x^{1/2+ε} in total. Summed over m this is
  X^{1−θ/2+O(ε)} = o(X).
- **Tail d > x^{1/2}:** d² > x ≥ p, so each class mod d² holds at most one p, and the count is ≤ √(m′x + m) ≪ √(σ(m)X).
  - Since Σ_{m≤M} σ(m) ≪ M (the mean of σ is Σ_q 1/q² < ∞), Cauchy–Schwarz gives a total ≪ X^{3/2−θ}.
  - The (log log X)^{1/2} factor in DESIGN.md is harmless and over-cautious.
  - This is o(X/log^A X) **iff θ > 1/2**. Per m the condition is m ≤ X^{1/2}/polylog, exactly the threshold where
    "one prime per class" beats x/log x. So θ > 1/2 is precisely what the trivial tail needs. **Confirmed.**
- **Uniformity in m:** every bound above depends on m only through x = X/m ≥ X^θ and through σ(m). The m-sums
  converge as computed. **Confirmed.**

**Wording fixes (not gaps).**
- (a) Name Siegel–Walfisz plus Brun–Titchmarsh, not Bombieri–Vinogradov. DESIGN already does.
- (b) State that the O-constant is ineffective, because Siegel–Walfisz is.
- (c) Replace the per-m "≪ (Xσ(m))^{1/2}" sum with the Cauchy–Schwarz / mean-of-σ remark.

## 2. Corollary (positive lower density)
- Σ_{1<m≤X^{1−θ}} μ²(m)(π(X/m) − π(X^θ)) = (6/π² + o(1))·X·log(1/θ).
  - Write m = X^u. Then Σ μ²(m)/m contributes (6/π²) log X du, and π(X/m) ≈ X/(m(1−u) log X), so the sum is
    (6/π²) X ∫₀^{1−θ} du/(1−u).
  - The π(X^θ) part is O(X/log X).
  - This is the squarefree share of the count 1 − ρ(1/θ) = log(1/θ) for θ > 1/2.
- Since h ≥ 1, S(X) ≥ (𝔄·(6/π²)·log(1/θ) − o(1))X. Letting θ ↓ 1/2 gives 0.37396 × 0.60793 × 0.69315 = **0.1576**.
  **Verified.**
- The real constant is larger, because the average of h is above 1.
  - At X = 10⁹, θ = 0.55, the m > 1 count is 0.2257X, against 0.1254X from the bound with h = 1.
  - The h = 1 limit at θ = 0.55 is 0.1359. The finite-X value converges slowly, as 1/log X.

## 3. Numerics
- **Original script at X = 10⁷:** reproduced exactly: 2,818,662 / 2,449,614 / 1,799,273 observed.
  - Its "prediction" includes the m = 1 terms (primes, n′ = 1) at weight 1, which is about 664k exact matches. That
    makes the ratio look better than the theorem's real content. The m > 1 numbers below are the fair test.
- **Independent direct enumeration, m > 1 only (observed vs predicted):**

| X | θ=0.55 | θ=0.6 | θ=0.7 |
|---|---|---|---|
| 10⁷ | 2,154,992 vs 2,155,014.7 (−1.1e−5) | 1,786,882 vs 1,786,944.7 (−3.5e−5) | 1,142,479 vs 1,142,348.0 (+1.1e−4) |
| 10⁸ | 22,141,540 vs 22,141,278.4 (+1.2e−5) | 18,426,529 vs 18,426,560.4 (−1.7e−6) | 11,888,139 vs 11,888,366.5 (−1.9e−5) |
| 10⁹ | 225,742,215 vs 225,743,285.2 (−4.7e−6) | 188,441,028 vs 188,441,214.5 (−9.9e−7) | 122,648,007 vs 122,648,310.1 (−2.5e−6) |

- The differences are of size √(count). They are consistent with the asymptotic and show no bias.

## 4. Novelty
- **Checked, with no density or asymptotic result for {n : n′ squarefree} found:**
  - OEIS A328393 and A328234: no density or asymptotic, and no reference section; only a b-file.
  - OEIS A003415, the full reference and link list (Barbeau 1961, Kovič 2012, HMMT 2013/2016, HMT 2020 on the
    partial sums of n′/n^s, Grau–Oller-Marcén, Emmons–Xiao, Westrick 2003): none touches squarefree values of n′,
    judging by titles and the OEIS listing.
  - Ufnarovski–Åhlander 2003 (full text read): only Cor. 2, that n is squarefree ⇔ (n, n′) = 1, plus
    Conjectures 1–16. There is no density statement for squarefree n′.
  - Pasten (arXiv 2106.16165): a different object, abc-type "derivatives".
  - Bonfioli paper_erdos307.tex (grep for squarefree / density / Artin): uses the squarefreeness of cycle members and
    "density zero on the squarefree stratum" for the Pythagorean layers. There is no Artin constant and no density
    of squarefree n′.
  - Web and MathOverflow searches: nothing.
- **Not reachable here, so novelty is not certified:**
  - MathSciNet / zbMATH full-text search.
  - The full texts of Barbeau 1961, Westrick 2003, Kovič 2012 and HMT 2023.
  - The Balzarotti–Lava book (2013).
- **Assessment: LIKELY NEW as an explicit statement.**
  - The proof technique is the textbook squarefree-shifted-primes sieve (Mirsky 1949), so the contribution is the
    observation that n′ is linear in P⁺(n), plus the bookkeeping for uniformity.
  - Phrase any claim as "we could not find this in the literature", and cite Mirsky.
