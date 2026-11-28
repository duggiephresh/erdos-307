# Review of claim C12 (Theorem M and corollaries)

2026-11-28. This is an independent, skeptical pass over `analytic/theorem-m/PROOF.md` and `REPORT.md`.
Every step was re-derived by hand. The numeric checks are in chk1.py, chk2.py and chk3.py in this folder.

## Verdicts

| Item | Verdict |
|---|---|
| Lemma 1 (weighted moment lemma) | VERIFIED |
| Theorem M (κ = 1/24 and general κ) | VERIFIED |
| Choice of m, η, "η → 1/2" | VERIFIED (needs L/log Y → ∞, which is stated) |
| "η ≥ ε/2 − o(1)" | MINOR GAP: it also needs L/log Y → ∞. For bounded L/log Y the floor in m gives η ≈ m/(2m+3)…m/(2m+1), for example ≈ 1/5 at m = 1. Fixable by adding the hypothesis. |
| Real-ν transfer | VERIFIED (Y ≥ 300, threshold N/25) |
| |φ| ≤ e^{−0.197N} off a small set | VERIFIED with a cosmetic gap. The proved measure is 1 + 4.4(T+1)T^{−η}, not 4.4·T^{1−η} as REPORT states, and it needs Y ≥ 300, not 30. Fix: use 4.5·T^{1−η}. |
| §4 Halász second proof (constant 32) | VERIFIED |
| Corollary C | VERIFIED up to slips. "Q(X;ε) ≤ P(|X−X′| ≤ ε)^{1/2}" should read 2ε on the right. This only changes constants. |
| Corollary W | VERIFIED. Slip: the written line "e^{π/4}(1.01)·2 = 4.43" exceeds 4.4, but W ≤ T(1+3e^{−πT²}) gives 4.387. Also vacuous for t ≲ log Y/Y, since then m ≤ 4N/(3J) < 1. |
| §5(b) optimality ("k-wise info cannot beat (k/N)^{k/2}") | GAP (not load-bearing). The "rigorous elementary" construction gives atom mass ≈ (k/eN)^k ≈ T^{−1}, not (k/N)^{k/2}. Only the Christoffel/Markov–Krein bound, cited from memory, gives the T^{−1/2} barrier. That bound does apply after symmetrization, because for exchangeable bits k-wise independence is the same as matching the first k moments of the sum. Rewrite the remark accordingly. |
| Novelty | MODEST / FOLKLORE. See below. |

No step was found FALSE.

## 1. Re-derivation

- **(F1), (F2).**
  - Var X_p = (p²−1)(p²−4)/(180p⁴) < 1/180. Checked exactly for all primes 11 ≤ p < 3000.
  - The Fourier series ‖x‖² = 1/12 + Σ_{n≠0}(−1)ⁿe(nx)/(2π²n²) is correct (checked at x = 0 and x = ½).
  - The k ≡ 0 DFT coefficient of X_p vanishes. The ℓ¹ norm is ≤ 1/6; numerically the maximum is 0.16656.
- **Poisson step (W1).**
  - Σ_h w(h/T)e(hθ) = T Σ_n ŵ(T(n−θ)) with |ŵ(ξ)| = e^{−πξ²}. Correct.
  - All dual frequencies n are controlled. The nearest one gives e^{−πT²‖θ‖²}. The others satisfy |n−θ| ≥ j ± ‖θ‖ with (1−‖θ‖)² ≥ ‖θ‖², and summing them stays inside the factor 3.
  - With T/W ≤ 2 (W ≥ 0.87T), this gives ≤ 6e^{−π(T/D)²}.
  - D close to T is impossible: D ≤ (2Y)^{2m} ≤ T/(2Y), so T/D ≥ 2Y and each error is ≤ 6e^{−4πY²}.
  - Every non-integer θ = (integer)/D has ‖θ‖ ≥ 1/D. Integer θ ⟺ q | K_q for every q, by CRT.
- **Main term.**
  - The integer-θ terms equal the independent-model moment *exactly*. This is an identity, not an approximation.
  - Partitions with a singleton vanish, because the mean-zero coefficient a_q(0) = 0.
  - Block count ≤ C(2m,2j)(2j−1)!! j^{2m−2j}: the map "two smallest elements per block → pairing, then the rest" is onto.
  - Σ_j C(2m,2j)x^{2j}y^{2m−2j} ≤ (x+y)^{2m}.
  - m/6 ≤ √(mN/90) ⟺ m ≤ 0.4N. All correct.
- **Error term.** The total is ≤ 6(NA)^{2m}e^{−4πY²}. It is ≤ (2mN/45)^m because N log N ≤ Y log Y ≪ 4πY². Correct.
- **Markov.**
  - On [1, T], w ≥ e^{−π/4}, and μ − κN ≥ Nβ.
  - C_κ = 2/(45β²): 25.71 at Y = 30, 26.66 at Y = 10, and → 25.6 as Y → ∞.
  - 2e^{π/4}(1 + 3e^{−πT²}) = 4.387 ≤ 4.4.
- **§4.**
  - cos 2πx ≥ 1 − 2π²‖x‖², so the threshold is 1 − π²/12 = 0.17753.
  - θ = 0 ⟺ all m_q = 0 (needs k < Y), which gives ≤ k!N^k tuples.
  - k! ≤ k^k gives (31.7k/N)^k with room for the error term.

## 2. Exponent arithmetic

- η = m·log(N/26m)/L follows from (26m/N)^m = T^{−η}.
- m = ⌊(L/log 2Y − 1)/2⌋ satisfies (2m+1)log 2Y ≤ L, and m ≥ (L/log 2Y − 3)/2.
- η < 1/2 always, since m log N < m log 2Y < L/2.
- Nontrivial ⟺ m < N/26 ⟺ L ≲ N log(2Y)/13. Correct.
- The caveat on "η ≥ ε/2" is in the table.

## 3. Corollaries

- **Real ν.**
  - |‖x‖² − ‖y‖²| ≤ ‖x−y‖, so a shift of ≤ ½ moves S by ≤ N/(2Y).
  - The covering by unit intervals around h ∈ {0, …, ⌈T⌉} is correct, with h = 0 contributing 1.
  - 1/24 − 1/(2Y) ≥ 1/25 ⟺ Y ≥ 300.
- **φ.** |cos πy| ≤ e^{−(π²/2)‖y‖²} and π²/50 = 0.19739. Correct.
- **Corollary C.**
  - Prop. 1 (analytic/bohr) gives P(|X−X′| ≤ 1/(2T)) ≤ (π²/2)T^{−1}∫_0^T|φ|².
  - The bound ∫_0^{Y/2}|φ|² ≤ Y/√(πN) is the Gaussian integral with S(ν) ≥ ν²N/(4Y²). Correct.
  - The good set contributes e^{−0.395N} and the bad set contributes its measure. Correct.
  - Comparison with Theorem A: (η/2)log(1/ε) > 0.0844N^{1/3} ⟺ log(1/ε) > 0.169N^{1/3}/η. Correct.
- **Corollary W.**
  - Window ⇒ ‖h/p‖ < t ≤ 1/(2(J+1)).
  - Fejér lower bound 4(J+1)/π².
  - A = J, B = J, v = J(2J+1)/(3(J+1)) ≤ 2J/3. Distinct frequencies because 2J < p.
  - Z ≥ N(2(J+1)/π² − 1) ≥ 0.1(J+1)N for J+1 ≥ 10.
  - 1600/3 = 533.3 → 534, and 534/0.405 = 1318.5 ≤ 1320.
  - All correct. The remark that the route through S fails is also correct: the other N/2 primes can contribute up to N/8.

## 4. Numerics (Task 5)

- **chk2.py: Lemma 1's identity**, E_w Z^{2m} = E_ind Z^{2m} + O(e^{−4πY²}), at T = (2Y)^{2m+1}.
  - Cases: (Y, m) = (10,1), (10,2), (16,1), (16,2), (30,1), (50,1), (100,1).
  - Relative difference ≤ 2.5e−16 in every case, i.e. machine precision.
  - The sharp-cutoff average deviates at about 1e−4 relative.
  - At 0.01·T the Gaussian average is visibly off, which is consistent.
- **chk3.py: direct enumeration of all h ≤ (2Y)³** (here m = 1 is the only admissible value).

  | Y | bad count | bound |
  |---|---|---|
  | 30 | 13,657 | 3.5e6 |
  | 50 | 31,338 | 1.1e7 |
  | 100 | 23,467 | 4.3e7 |
  | 200 | 19,960 | 2.2e8 |

  - Every one of these bounds is ≥ T, so they are vacuous.
  - Y = 200 with κ = 0.001 is barely nontrivial (bound 0.90T) and has 9 bad h.
  - No violation. The theorem first becomes nontrivial at κ = 1/24 when N > 114 (Y ≈ 900, T ≈ 5e9), which was not enumerated.

## 5. Novelty

- **Halász 1977 (Period. Math. Hungar. 8).** The level-set lemma, as in Tao–Vu §7, is exactly the §4 proof of PROOF.md, as PROOF.md itself says.
  - Making it uniform in k with a Gaussian weight, so that off-diagonal characters cost e^{−π(T/D)²}, is a standard smoothing device. Smooth weights plus Poisson are used for exactly this purpose in large-sieve and moment computations.
  - "Moments of an additive function of h mod Π𝒫 over h ≤ T match the CRT-independent model when T ≥ (modulus)^{1+}" is the standard k-wise independence of CRT residues.
- **Large sieve / Bohr sets.** Montgomery–Vaughan gives m = 1 only. Higher moments of short Bohr-set counts via CRT are routine.
- **KMS (arXiv:2605.04694).** The abstract was checked: it is about small signed harmonic sums and multiplicative functions, at the scale exp(−cN^{1/3}). It mentions no moments, Halász or level sets, so the description in PROOF.md is consistent. The full text was not read.
- **GTZ (arXiv:1911.11969).** Not re-read. The comparison relies on the summary in PROOF.md, which was extracted secondhand.
- **Benatar–Nishry.** The paper could not be located (web search found nothing), so this comparison is not done.
- **Net:**
  - No new idea.
  - The new items are bookkeeping: explicit constants (4.4, 26), the observation that a sharp cutoff loses (η → 1/3), Corollary C as an explicit power-type anticoncentration for the 1/p subset sum beyond e^{−N^{1/3}}, and Corollary W.
  - Corollary C is a direct instance of Halász's method and should be presented as "explicit, probably folklore".
  - Theorem M does not move the pointwise LLT exponent 1/3. PROOF.md states this correctly.
