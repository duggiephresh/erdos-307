# Review of claim C52: two-cycles of the arithmetic derivative have density zero (`two-cycles/NOTES.md`)

Date 2026-11-28. Independent review. Read: `two-cycles/NOTES.md` and the primary text of Ufnarovski–Åhlander 2003 (J. Integer Seq. 6,
03.3.4). Independent numerics: `referee_check.py`, with output `referee_check.out`
(run with `python3 -I referee_check.py`; needs numpy and sympy).

## Verdicts
| Part | Verdict |
|---|---|
| Definition of σ | σ(n) = Σ_{ℓ|n} 1/ℓ, the reciprocal prime sum (Bonfioli's "mass" s). Stated in the Notation. |
| Reduction (Lemma 1, Anatomy, (1.1)) | **VERIFIED** |
| Key Lemma (Lemma 2) | **VERIFIED** (minor presentational nits only) |
| Assembly (§4) | **VERIFIED** |
| Theorem #{n≤x : n″=n, n′≠n} ≪ x·log₄x/√log₂x | **VERIFIED** (modulo routine sieve citations, which I checked for form but not line by line in HR) |
| Novelty | New as far as checked. It is modest: an upper bound for a set conjectured to be empty. |

## 1. Reduction
- The identities check out: (mp)′ = m′p + m·1, and for squarefree n, n′ = nσ(n).
- UÅ, verified in the primary text:
  - Thm 4: n = p^p·m with m > 1 gives n′ = p^p(m+m′) and n^(k) → ∞.
  - Thm 5: if p^k ‖ n with 0 < k < p, then p^{k−1} ‖ n′.
  - Cor 2: n is squarefree iff gcd(n, n′) = 1.
  - On p. 5, UÅ state that both members of a period-2 point are products of distinct primes with disjoint supports.
- Lemma 1's own proof is complete. I re-derived both cases:
  - k ≥ p: the iterates p^p·M_j have M_j strictly increasing.
  - 2 ≤ k < p: v_p goes k → k−1 → k−2 ≠ k.
- Squarefree n has gcd(n, n′) = 1, so σ(n)σ(n′) = 1, σ(n) ≠ 1, and the smaller member has σ > 1. All correct.
- The equivalence with #307 prime solutions is exact. A_P·A_Q = M_P·M_Q together with gcd(A_P, M_P) = 1 forces A_P = M_Q and A_Q = M_P. Disjointness follows automatically.
- Coverage: both members are covered (factor 2, since a ≤ x implies b < a ≤ x). The fixed points p^p are excluded by n′ ≠ n. 0, 1 and primes are not on 2-cycles.
- Anatomy: b is not prime (σ(prime) < 1), so p = P⁺(b) ≥ 3, m ≥ 2 and σ(m) > 2/3. Since P⁺(m) < p, σ(b) lies in (σ(m), σ(m) + 1/P⁺(m)).
- Window: J_m = [1/(σ(m)+1/P⁺(m)), 1/σ(m)], with |J_m| ≤ 1/(σ(m)²P⁺(m)) < 9/(4P⁺(m)). It is a necessary condition only, which is all an upper bound needs. Correct.

## 2. Key Lemma (checked step by step)
- **Setup.** V = exp(√log y), z = y^{1/10}, and |I| ≤ 1/(3V) because y ≤ x. N_p ≤ x³.
- **(a) Tail.**
  - Primes ℓ | mm′ never divide N_p.
  - For ℓ ∈ (V, √y], Brun–Titchmarsh with log(y/ℓ) ≥ ½ log y gives ≤ 4y/((ℓ−1) log y), and Σ_{ℓ>V} ℓ⁻² ≍ 1/(V log V).
  - Primes > √y: at most 6 log x / log y of them, each contributing < y^{−1/2}.
  - Markov at threshold 1/(3V) leaves an exceptional set of ≤ π(y)(log x)^{−1/5}. Correct.
- **(b) Large smooth part.**
  - The greedy divisor d satisfies y^{1/4} < d ≤ V·y^{1/4} ≤ y^{1/3}.
  - BT gives ≤ 3π(y)/φ(d).
  - Rankin with α = 1/log V gives y^{−α/4} = e^{−√log y/4}, and the product is ≪ (log V)^e.
  - The result is ≤ π(y)/log x because log y ≥ √log x. Correct.
- **(c) Pattern sieve.**
  - The case 2 ∈ S∖E has μ = 0 = A(E), since q₂ = 1.
  - Otherwise, sieve A = {n ≤ y : n ≡ c_E (mod d_E)} over the primes ℓ < z with ℓ ∤ d_E:
    - ω(ℓ) = 2 (the classes 0 and c_ℓ, which are distinct) for ℓ ∈ S∖E, all of which are ≥ 3;
    - ω(ℓ) = 1 otherwise, including ℓ = 2 when 2 | mm′.
  - Sieve conditions: Ω1 holds with A1 = 3, Ω2(κ = 2) holds with an absolute A2, and |R_δ| ≤ ω(δ). This is exactly the hypothesis set of HR Thm 2.2, the bound S ≪ X·W(z) for z ≤ X. Here z = y^{1/10} ≤ X = y/d_E ≥ y^{3/4}.
  - Algebra: (1−2/ℓ) = (1−1/ℓ)(1−1/(ℓ−1)). Mertens gives the factor d_E/φ(d_E), and 1/φ(d_E) = Π_E q_ℓ (with q₂ = 1). So A(E) ≤ C·π(y)·μ(E).
  - The constant is absolute, so the bound is uniform in m and E. Correct.
- **(d) Assembly.**
  - For a non-exceptional p, σ^≤(N_p) lies in I − [0, 1/(3V)], an interval of length ≤ 2/(3V).
  - Each p has exactly one pattern E_p ⊆ S (this uses p ∤ m).
  - Summing the Claim gives ≤ C·π(y)·Pr_μ[Z ∈ I*]. Correct.
- **(e) Kolmogorov–Rogozin.**
  - Form used (Petrov Ch. III): Q(ΣX_k; L) ≤ A·L·(Σ λ_k²(1 − Q(X_k; λ_k)))^{−1/2} for 0 < λ_k ≤ L. This is the correct statement.
  - With λ_k = λ < 1/V ≤ 1/ℓ, each two-point law has Q = 1 − q_ℓ (and Q = 1 for ℓ = 2). So the bound is A·W_m(V)^{−1/2}, with no dependence on λ.
  - Independence holds by construction of μ. The transfer from primes to the model is only one-sided, pattern by pattern, which is all that is needed. Correct.
- **(f) Lower bound for W_m(V).**
  - Σ_{3≤ℓ≤V} 1/(ℓ−1) ≥ log log V − 1.
  - The primes ℓ | mm′ remove ≤ Σ_{ℓ|n} 1/ℓ + 0.78 ≤ log₃x + O(1), by the primorial extremal bound with n = mm′ ≤ x³.
  - log log V = ½ log log y ≥ ¼ log₂x. So W ≥ (1/5) log₂x. Correct, and uniform in m.
- **Primes p ≤ z.** π(y^{1/10}) ≤ π(y)/log x. Correct.
- **Conclusion.** The bound π(y)/√log₂x holds uniformly over every interval with |I| ≤ ⅓·e^{−√log x}, every squarefree m ≤ x and every y ∈ [e^{√log x}, x]. No Siegel–Walfisz or Bombieri–Vinogradov input is used; the claim is accurate.
- **Nits.**
  - In (1.1), the width is exactly 1/(σ(m)(σ(m)+1/P⁺(m))P⁺(m)); the stated bound is not optimal. Harmless (the note now says so).
  - keylemma_test.py called the result "Lemma 4"; it is Lemma 2 (the test file and the note now agree).
  - In (b), the Rankin product is in fact ≪ log V. Harmless.
  - Cite HR Thm 2.2 explicitly with hypotheses Ω1, Ω2(κ) and R (done in the note).

## 3. Assembly (§4)
- With u = log₃x, the three cases E1 / E2 / Main partition B(x).
- **E1.** Ψ(x, x^{1/u}) ≪ x·e^{−u/2} = x(log₂x)^{−1/2}, by Tenenbaum III.5 Thm 1 (uniform). Correct.
- **E2.** Σ_{P⁺(m)≤Z₀} π(x/m) ≤ (2ux/log x)·Π(1−1/ℓ)^{−1} ≪ u·x/√log x. Correct.
  - This case is where very smooth m, whose windows are wide, get absorbed by a trivial count.
- **Main.**
  - y = x/m ≥ p > x^{1/u} ≥ e^{√log x}.
  - |J_m| < 9/(4Z₀) = (9/28)·e^{−√log x} < ⅓·e^{−√log x}.
  - Lemma 2 gives (C/√log₂x)·Σ_{m ≤ x^{1−1/u}} π(x/m) ≤ (2C·x/√log₂x)(1/log x + log u), using that 1/(t log(x/t)) is decreasing for t < x/e. Correct.
- **Total.** ≪ x·log₄x/√log₂x. The exceptional sets are of size x/√log₂x, x·log₃x/√log x, and at most π(y)(log x)^{−1/5} per m inside Lemma 2. All are within the stated rate.

## 4. Numerics (`referee_check.py`; 10 values of m, primes ≤ 3·10⁶, V = 60)
- **Pattern vs model.** The maximum of A(E)/(π·μ(E)) over patterns with expected count ≥ 50 is 1.12–1.26 for every m. This is consistent with the Claim, with a constant near e^γ-type corrections.
- **Concentration of σ^≤ over primes.** At width 1/V, it equals the model's concentration to 3 decimal places in every case.
- **Full σ(m′p+m).** At width 10⁻³ (20k-prime subsamples, sympy factorisation), it is ≤ the model's value, which in turn is ≤ W^{−1/2}.
- **Scale caveat.** W here is only 0.2–1.1. This is consistency at small scale, not asymptotic evidence. The note's own test (`keylemma_test.py`: 0 window hits, Q ≤ 0.59 / 0.41 / 0.30) agrees.

## 5. Novelty
- **Erdős 1955** (amicable numbers, o(x)) and its later improvements (Erdős–Rieger, Pomerance) use the divisor-sum structure. As Bonfioli's rem:closedroutes correctly notes, that has no analogue here.
- **The route of the note is different.** It uses one-sided sieve comparison plus Kolmogorov–Rogozin anticoncentration of the additive function Σ1/ℓ along the shifted primes m′p + m.
- **UÅ 2003 (primary text read):** only fixed points, the period ≥ k+1 restriction, and the period-2 structure. No density results.
- **Bonfioli:** has the abundance density (Erdős–Wintner, prop:density), layer densities, and a heuristic Kubilius-model "rate" that is explicitly not a theorem. He does not have density zero for cycle members.
- **Web searches (2):** found no density result for arithmetic-derivative cycles. Cohen–Iannucci, Hare and Pollack–Pomerance concern other maps or aliquot sums.
- **Not read by me:** Barbeau 1961, Westrick, Kovič 2012, Haukkanen–Merikoski–Tossavainen (full texts), Pasten 2021.
- **Verdict:** new as far as checked. "Analogue of Erdős 1955" is a fair description. The rate is weak, x/√log₂x (Remark 2 explains why), and the theorem is modest given that the set is conjecturally empty.
