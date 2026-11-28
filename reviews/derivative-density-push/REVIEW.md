# Review of claims C42–C47: upper density, n′ prime, 2-adic lemma, triple density (`derivative-density/push/NOTES.md`)

Date 2026-11-28. Independent, skeptical read. Every step was re-derived by hand and re-counted with separate numpy code that shares none
with `pcount.c` / `triple.c`. Check scripts in this folder: `ref_check.py` (+ `ref_run_1e8.txt`), `ref_sing.py` (+ `ref_sing_3e6.txt`),
`ref_mod9.py` (+ `ref_mod9.txt`).

## Verdicts
| # | claim | verdict |
|---|---|---|
| 1 | Theorem U: limsup S/X ≤ c | **VERIFIED** (mod Halász, used as stated) |
| 2a | Ω(n′) ≤ 4, n and n′ squarefree, ≫ X/log X | **VERIFIED** (mod BV + linear sieve) |
| 2b | Ω(n′) ≤ 2 for ≫ X/log² X | **VERIFIED** (mod Chen) |
| 2c | P(X) ≪ X(log log X)²/log X | **VERIFIED** (one trivial omission, fixed below) |
| 3 | E𝔖 = ζ(2), P(X) ~ X/log X | **VERIFIED as heuristic**; counts reproduced exactly |
| 4 | 2-adic lemma | **VERIFIED** (proof correct; 0 failures in 81,053 cases) |
| 5 | c₃ = Π(1 − 3/ℓ² + 2/ℓ³) | **GAP**: the algebra is right, but the step-2 uniformity is an unproved assumption, and at ℓ = 3 the data do not yet move toward it |

## 1. Theorem U — VERIFIED
- **Step 1.** If ℓ | n with n squarefree, then n′ ≡ n/ℓ ≢ 0 (mod ℓ), so the case ℓ | n carries no condition. If ℓ ∤ n, every
  p | n is a unit mod ℓ², so n′ = nΣp̄ (mod ℓ²) and n is a unit. The equivalence is correct.
- **Step 3.** The decomposition n = dk, d = gcd(n, R), is correct. The forbidden value per coordinate is −a_ℓ(d), and only ℓ ∤ d
  gets a coordinate.
- **Step 4.**
  - f_t(k) = Π_{p|k} e(Σ_ℓ t_ℓ p̄/ℓ²) on squarefree k coprime to R is multiplicative, because the exponent is additive over primes.
  - The mean of f_t(p) over reduced classes mod Q factors over ℓ as c_{ℓ²}(t_ℓ)/φ(ℓ²) ∈ {1, −1/(ℓ−1), 0}. For ℓ = 2 the middle
    value is −1. So |λ(t)| = 1 only for t = (2, 0, …), where f_t = μ·1[(k,R)=1] and the PNT applies. Every other t ≠ 0 has |λ| ≤ 1/2.
  - Nonprincipal χ mod Q (Q fixed) satisfy |Σ_p χ(p)p^{−1−iτ}| ≪ log log(|τ|+3), since L(1+iτ, χ) has no zero on σ = 1. So the
    pretentious distance to n^{iτ} is ≥ (1−|λ|)log log x − o(log log x) for |τ| ≤ log x. Halász (Montgomery–Tenenbaum form) then
    gives o(y). The character expansion over the finite group G_d gives equidistribution.
- **Steps 5–6.** Algebra checked: (ℓ/(ℓ+1))(1/ℓ + 1 − 1/ℓ²) = 1 − 1/(ℓ(ℓ+1)), and (1 − 1/ℓ²)(1 − 1/(ℓ(ℓ+1))) = 1 − 2/ℓ² + 1/ℓ³.
  The factor Π_{ℓ>L}(1 − 1/ℓ²) → 1, so L → ∞ gives c. ✔
- **Numerics.** The fixed-L density at L = 2 is 0.50660 against the prediction 0.50661 (1e8). At L = 3 it is 0.46969 → 0.46925
  against 0.46439 (1e7 → 1e8). The excess shrinks by a ratio of 0.92, close to the (log X)^{−1/2} rate the note predicts (0.935).
  This is consistent, not confirming.
- **Note.** The note's S counts primes (n′ = 1 is squarefree). The review's S excluding primes is lower by exactly π(X). This is irrelevant
  to the density.

## 2a. P2 — VERIFIED
- For even squarefree m, m′ is odd. Elements of A_m are coprime to mm′. The residue −m·m̄′ is a unit mod d for d | P_m, so
  g(ℓ) = 1/(ℓ−1) < 1 for ℓ ≥ 3. Dimension κ = 1, with the Mertens condition holding uniformly (a subset of primes).
- BV level D = x^{1/2}(log x)^{−B} with the maximum over residues covers the m-dependent residue uniformly, since x ≥ X^{0.9}.
- The linear sieve gives f(2.01) = 2e^γ log(1.01)/2.01 > 0. V_m(z) ≥ Π_{3≤ℓ<z}(1 − 1/(ℓ−1)) ≫ 1/log z. The sum over m gives δX/log X.
- Exponents: log z ≥ (1−δ)log X/4.02 − O(log log X), and elements are ≤ X·O(log log X). So Ω ≤ 4.02/(1−δ) + o(1) = 4.47 at δ = 0.1.
  Any δ < 0.196 works.
- The squarefree-n′ removal bound x/z + X^{1/2+o(1)} per m is correct. n = mp has p > m, so the n are distinct.

## 2b. P3 — VERIFIED
(2p)′ = 2′p + 2p′ = p + 2 for p odd. Chen counts p ≤ X/2 with p + 2 = P₂, which is ≫ X/log² X.
- **Prior art.** This 2p ↔ twin-prime link is Ufnarovski–Åhlander's Theorem 10 (see Novelty), so P3 is a Chen-type partial
  result toward their Conjecture 9.

## 2c. P4 — VERIFIED (one trivial omission)
- Rankin: Ψ(X, y) ≪ Xe^{−u/2} = X/log X at u = 2 log log X. ✔
- **Omission.** The sieve on k requires p ≥ z = x^{1/10}, which is much larger than y. Primes p ∈ (y, z) are not covered by the
  sieve. They are harmless: p^{10} ≤ X/m forces n ≤ X/p⁹, and Σ_{p>y} X/p⁹ is negligible. Add this sentence.
- Selberg two-dimensional sieve: ν(ℓ) = 1 for ℓ < w or ℓ | mm′ (for ℓ | m the two conditions coincide), and ν(ℓ) = 2 otherwise.
  ν(2) = 1 < 2. The level z² keeps remainders negligible.
- Σ_{m≤X/y} 1/(m log²(X/m)) ≤ 1/log y = u/log X, and log w ≍ log log X. The total is X(log log X)²/log X. ✔
- Π_{ℓ|mm′, ℓ≥w}(1 + 2/ℓ) → 1, since #primes ≤ 4 log X/log log X and w = √(log X). ✔

## 3. P1 heuristic — VERIFIED as a heuristic
- **Euler product.** The local HL factor is ℓ/(ℓ−1) if ℓ | mm′ and ℓ(ℓ−2)/(ℓ−1)² otherwise, which reproduces 𝔖(m).
  P(ℓ | mm′) = 2/(ℓ+1): the term 1/(ℓ+1) from ℓ | m is exact, and the term from ℓ | m′ is a Theorem-B / U-type equidistribution.
  The ℓ = 2 case is (1/3) + (2/3)(1/2). Mean factors: 4/3 at ℓ = 2 and ℓ²/(ℓ²−1) at odd ℓ (rechecked, e.g. ℓ = 5 gives 25/24).
  The product is ζ(2), which cancels 6/π². ✔
- **What is not proved.** Taking the expectation inside the infinite product (tail uniform integrability) is not proved. That
  is fine for [HEUR].
- **Numerics of E𝔖 over squarefree m ≤ M (exact 𝔖).**

  | M | natural mean | 1/m-weighted mean |
  |---|---|---|
  | 1e4 | 1.7454 | 1.5469 |
  | 1e5 | 1.7391 | 1.5855 |
  | 1e6 | 1.7326 | 1.6099 |
  | 3e6 | 1.7290 | 1.6185 |

  The two means bracket ζ(2) = 1.6449 from opposite sides and converge toward each other at a log-power rate. They must share a
  limit if one exists. Consistent, not tight. P(ℓ | mm′) at 3e6: 0.667 / 0.492 / 0.318 / 0.238 for ℓ = 2/3/5/7, against
  0.667 / 0.5 / 0.333 / 0.25.
- **Counts.** The independent code reproduces the note's counts exactly: P(10⁵, 10⁶, 10⁷, 10⁸) = 8,534 / 72,754 / 635,016 / 5,613,798, and T matches at all four
  points. The 2·10⁹ count was not rerun; `pcount.c` agrees with the independent code at 1e6–1e8.

## 4. 2-adic lemma — VERIFIED
- **Proof.** With εᵢ = ±1, n/pᵢ ≡ (Πε)εᵢ (mod 4), so n′ ≡ (−1)^b(k − 2b). If b is even this is ≡ k. If b is odd it is 2 − k, which
  is ≡ k for odd k and ≡ k + 2 for even k. Also n ≡ (−1)^b (mod 4). ✔
- **Exhaustive check.** All odd squarefree n < 2·10⁵ (81,053 values): 0 failures.
- **Corollary.** 4 | n″ ⇔ ω(n′) is even and n′ ≡ (−1)^{ω(n′)/2} (mod 4). ✔

## 5. Triple constant — GAP
- **Algebra: correct.** The chain masses are (ℓ−1)²(ℓ+2)/ℓ³ = 1 − 3/ℓ² + 2/ℓ³ (factor 1/2 at ℓ = 2), and the conditional
  prediction is 1/(ℓ² + ℓ − 1).
- **The gap.** The derivation rests on the Markov assumption that, given ℓ ∤ n′, Σ_{q|n′} q̄ is uniform mod ℓ² and independent
  of history and across ℓ. For step 1 this is Theorem U, because p is a free prime. For step 2 it is unproved, and note §3.4
  concedes that U's method does not reach it.
- **ℓ = 3 data.** Statistic: P(9 | ·) conditional on ℓ ∤ base, model 1/9 = 0.1111.

  | X | step 1 (n′) | step 2 (n″) |
  |---|---|---|
  | 1e6 | 0.1294 | 0.1300 |
  | 1e7 | 0.1264 | 0.1336 |
  | 1e8 | 0.1243 | 0.1334 |

  Step 1 visibly converges toward 1/9. Step 2 does not move from 1e7 to 1e8.
- **Decomposition.** The stall comes from two slow, opposite trends. There is a mod-3 analogue of F3′: 3 | n″ depends on ω(n′) and
  #{q | n′ : q ≡ 2 (3)}, so it depends strongly on n′ mod 3.
  - P(3 | n″): 0.11 → 0.14 when n′ ≡ 1, and 0.52 → 0.50 when n′ ≡ 2.
  - The n′ ≡ 2 class carries about twice the mass of n′ ≡ 1.

  Each piece moves toward the model, so this is not evidence against c₃. But it is not support either.
- **Fit.** a + b/log X gives 0.295, against c₃ = 0.2867.
- **Status.** [HEUR] is the right label. Don't present c₃ as confirmed. Say "heuristic; the ℓ = 3 local factor has not converged by 1e8".

## Novelty
- **OEIS A157037** (fetched today, /internal): no REFERENCE section. Comments are Hasler (the twin-prime subsequence 2·A001359)
  and Karttunen (all terms squarefree). Formulas are index identities only. **No density, asymptotic or count.**
- **Ufnarovski–Åhlander** (JIS 6 (2003), full PDF read today):
  - Conjecture 9 asks whether n″ = 1, i.e. n′ prime, has infinitely many solutions.
  - Theorem 10 states that 2p is a solution when p and p + 2 are both prime.
  - Conjecture 11 is the prime-triple alternative, and Theorem 12 characterizes the solutions.
  - **No density or count of n′ prime, and nothing on the density of squarefree n′.**
  - The note should cite Conjecture 9 and Theorem 10. P3 (Chen) and P2 are partial results toward Conjecture 9. The twin-prime link
    itself is U–Å's, not new.
- **Bonfioli .tex** (grepped for prime/twin/density/Bateman/squarefree/upper density):
  - Bateman–Horn appears only as inapplicable to #307.
  - His densities concern abundance (0.0420) and Pythagorean layers.
  - No count of n′ prime and no upper density of squarefree n′.
- **Not reached:** MathSciNet/zbMATH, HMT/Kovič full texts, and the Balzarotti–Lava book.
- **Assessment.** Theorem U, P2 and the constant-1 conjecture are likely new as stated, hedged as the note already does.
