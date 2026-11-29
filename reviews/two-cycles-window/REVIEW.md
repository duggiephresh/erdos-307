# Review of the window theorem, Corollary 1 and the effective bound (C62, C63)

Date 2026-11-28. Independent review of `two-cycles/WINDOW.md` (Theorem 2, Corollary 1, Theorem E, `effective.py`, `numcheck.py`). Every step was re-derived by hand and
the numerics were re-run or re-implemented. Files in this directory: `indep_effective.py` and `indep_200.out` (a brute-force re-implementation of Theorem E),
`effective_rerun.out` (the authors' script, re-run), `numcheck_rerun.out`. The review was written to hunt for an error.

## Overall verdict: VERIFIED. No error found.

Corollary 1 and Theorems 2 and E hold as stated. Two errors in the citations, neither load-bearing:
- RS (3.20) may be cited with the wrong form or range. It was used only in a closed-form remark for $X$ that the script
  does not rely on; the closed form has been withdrawn from the note.
- The statement of Pomerance's 2015 bound needed fixing; the correct form is in §8 below.

The argument is short, elementary and archimedean. It is strictly stronger than the refereed (log x)^{-3} result.
Its exponent has log₂x where Pomerance's amicable-number bound has log₃x.

## 1. Lemmas 1.2 and 1.3: VERIFIED
- **Lemma 1.2.** (ℓM)′ = M + ℓM′, so with a = ℓM we get b = a′ ≡ a/ℓ (mod ℓ). Hence a ≡ ℓb (mod ℓ²).
- **Lemma 1.3, re-derived.** With b = mp and a = b′ = m′p + m, every ℓ | a gives m′p + m ≡ ℓmp (mod ℓ²).
  - This uses the *second* relation a′ = b on top of the parametrisation a = b′, so it is a genuine condition on p.
  - Reduced mod ℓ, the condition says ℓ | a. So the congruence encodes both "ℓ | a" and the cycle relation.
- **The cases where d shares primes with m or m′.**
  - **ℓ | m′:** the condition forces ℓ | m. But gcd(m, m′) = 1 for squarefree m, since for ℓ | m, m′ ≡ m/ℓ ≢ 0 (mod ℓ). So there is no solution. In a cycle this case is ruled out anyway.
  - **ℓ | m (hence ℓ ∤ m′):** m′ − ℓm is a unit mod ℓ², and the class is ≡ 0 (mod ℓ). It contains no prime p ≠ ℓ. As a statement about integers it is still correct, and it gives an upper bound in the count. (In a cycle, ℓ | m together with ℓ | a would contradict gcd(a, b) = 1.)
  - **ℓ = 2:** a class mod 4, same algebra.
  - **ℓ = p:** impossible, since p ∤ a.
- CRT over the pairwise coprime ℓ² gives one class mod d². All cases are covered.
- The symmetric statement for d | b, with the roles of (k, r) swapped, is checked the same way: k′r + k ≡ ℓkr (mod ℓ²).

## 2. Lemma 2.1 (n = s·A): VERIFIED
Take the ordered prime prefix products. The first prefix product above D₁ is a divisor, so it is > D₂. Its last prime is therefore > D₂/D₁, and every later prime is at least as large. If n > D₁, then A > 1.

## 3. Proposition 3.1 (the crux): VERIFIED
- **The identity.** a = bσ(b) and b = aσ(a), so σ(a)σ(b) = 1. Then
  (σ(s_a) + σ(A))(σ(s_b) + σ(B)) − σ(s_a)σ(s_b) = σ(A)[σ(s_b) + σ(B)] + σ(s_a)σ(B) = σ(A)σ(b) + σ(s_a)σ(B). Correct.
- **Positivity.** A > 1, because a > D₁ ≥ s_a. So σ(A) > 0 and σ(b) > 0.
- **The denominator.** σ(s) = s′/s for squarefree s, including s = 1. So δ₀ = (s_a s_b − s_a′ s_b′)/(s_a s_b), with an integer numerator that is positive by the previous point. Hence δ₀ ≥ 1/(s_a s_b) ≥ 1/(D₁E₁).
- **The upper bound.**
  - A has between 1 and k_a primes, each > T_a (from Lemma 2.1 with D₂/D₁ = T_a), so σ(A) < k_a/T_a. Also σ(b) ≤ X.
  - σ(s_a) ≤ σ(a) < 1, and σ(B) ≤ k_b/T_b.
  - The strict inequality comes from the σ(A) term.
- **Edge cases.**
  - s_a = 1 or s_b = 1 gives δ₀ = 1, and the contradiction 1 < 1/(D₁E₁) ≤ 1 still follows.
  - B = 1 is fine.
  - If K < 1 is ever used, A > 1 is impossible and a ≤ D₁ gives a contradiction directly. The script also floors K at 1.
- **Hidden assumption about which member contains p?** None. Prop 3.1 never uses p or r. It uses only that b is the smaller member, through σ(a) < 1, which follows from b < a.
- **Theorem 2.** The number of primes of a above T_a is ≤ log a/log T_a ≤ K, because T_a ≥ 2Δ². The same holds for b. Condition (3.1) becomes 1/(2Δ²) + 1/(2Δ²) ≤ 1/Δ². Correct.
- **No falsification test possible.** As Bonfioli's remark shows, any squarefree pair with σ(a)σ(b) = 1 *is* a 2-cycle, and none is known. So the referee check is purely by hand.

## 4. The counting (§4 and §5): VERIFIED
- **Lemma 4.1.** The map cycle → (m, p) is injective, and there are fewer than x/P values of m.
  - For fixed m, each d contributes at most P/d² + 1 integers in an interval of length P.
  - Summing over d in (D₁, D₂] gives at most P/D₁ + (D₂ − D₁).
- **The "+1" terms.** They give exactly the x·D₂/P term, i.e. 2XKΔ³·2^{-i}. It is accounted for in B_ij and is what forces θ = 1/4. It does not swamp the bound.
- **Lemma 4.2.** Same argument, with k < Xx/R.
- **B_ij check.** Lemma 4.1 gives x/Δ + x·2XKΔ³/P, and Lemma 4.2 gives Xx/Δ + Xx·2KΔ³/R. The total is x[(1+X)/Δ + 2XKΔ³(1/P + 1/R)], which matches (5.1).
- **The dyadic union.** Each cycle with p, r > z lies in exactly one pair (i, j). Re-using the Lemma 4.1 count across all j over-counts, but that is legitimate for an upper bound, and it costs only a factor ≍ L.
- **Smooth members.** b is z-smooth when p ≤ z, and a ≤ Xx is z-smooth when r ≤ z. This gives Ψ*(x, z) + Ψ*(Xx, z).
- **Asymptotics.** Δ = ⌊(Q/L)^{1/4}⌋ gives B ≪ X·L^{1/4}·Q^{-1/4}. With ≪ L pairs per minimum, the pair sum is ≪ x·L^{5/4}·X·z^{-1/4}.
- **The constant.** log z = √(2 L log₂x) gives u log u = (1/(2√2) + o(1))·√(L log₂x), and z^{-1/4} has the same exponent. So c = 1/(2√2) ≈ 0.354. Checked.
- **The Ψ bound.** Only an upper bound Ψ(y, z) ≤ y·exp(−(1+o(1))u log u) is needed. It holds (Rankin/de Bruijn) far beyond this range, since z = exp(√(2L log₂x)) ≫ (log y)².
- **The optimality remark** (θ < (3 − √3)/6 for own-scale windows) is not load-bearing. I did not check it in detail.

## 5. Effective version (Theorem E): VERIFIED (with a citation caveat)
- **The authors' script.** I re-ran `effective.py` for x = 10^100 and 10^200 (2.7 min); output in `effective_rerun.out`. It gives 99.982 and 197.984, identical to effective.out.
  - The code matches §6.3: the h values per pair, the multiplicities, the GAP block bound, K = log(Xx)/log(2D²), the Rankin S(a, z) formula and the partial-summation correction term.
- **Independent re-implementation** (`indep_effective.py`).
  - It brute-forces all (i, j) pairs, enforces 1 ≤ Δ < 2^i, computes X exactly and uses its own Rankin grid.
  - Result at x = 10^200, t₀ = 99: Ψ*(x) 10^196.827, Ψ*(Xx) 10^197.133, x·Σ 10^197.446, **N ≤ 10^197.984**. This agrees with the authors' 197.984 to 3 decimals.
- **The partial-summation derivation in §6.2** is correct: ∫g dθ ≤ 1.01624[∫g + y₀g(y₀)] − g(y₀)θ(y₀).
- **Rosser–Schoenfeld constants** (primary PDF could not be fetched: Project Euclid blocks automated download).
  - *θ(t) < 1.01624t for t > 0 (RS 1962 Thm 9).* This is the standard citation. Independently, max θ(t)/t over t ≤ 10^7 is 0.99981, and θ(t) < t is known far beyond 10^7 (Büthe; Dusart's explicit bounds above that). So the constant is safe whatever the exact theorem number.
  - *(3.16): θ(t) > t(1 − 1/log t) for t ≥ 41.* This matches my recollection, but I could not confirm it from the source. It is used only in the closed form X < log₃x + 0.4, which the script does not use, since it computes X exactly.
  - *(3.20): Σ_{p≤t} 1/p < log₂t + B + 1/log²t.* A secondary source gives RS Thm 5 as ±1/(2log²t) for t ≥ 286. If the "1/log²t for t > 1" form is not in the paper, the closed-form remark needs a finite check for 41 ≤ p_k < 286. That check is trivial. B ≈ 0.2614972 is correct. Not load-bearing.
  - **GAP (minor, cosmetic):** the closed form for $X$ needs exact equation numbers from the paper or must be dropped. It has been dropped: $X$ is computed exactly.
- **Ψ\*.** Only Rankin's upper bound is used. It is fully explicit and needs no CEP constant.

## 6. Numerics: VERIFIED
I re-ran `numcheck.py` with P = 10^5 and 60 values of m (`numcheck_rerun.out`):
- (A) 3.72·10^8 prime-class checks, 0 mismatches.
- (B) 7872 composite d, 0 failures.
- (C) window counts are 4–38% of the bound.

These are identical in kind to the original run.

## 7. Consistency: VERIFIED
- **Z[i].** The argument is archimedean throughout: b < a ⇒ σ(b) > 1 > σ(a), positivity of σ(A), the size bounds k/T, and the real comparison 1/(s_a s_b) ≤ δ₀ < … . Lemma 1.1 also rests on UÅ, which is about ordering. So it cannot transfer to Z[i], and there is no conflict with cycles existing there. The purely local part (Lemma 1.3) is consistent with Bonfioli's prop:nolocal.
- **The refereed results.** The two-cycles NOTES bound (log₂x)^{-1/2} and the x(log x)^{-3+o(1)} bound (C59, C64) are both implied by Corollary 1. There is no contradiction: they are sieve results with weaker rates.

## 8. Novelty and literature
- **Pomerance 2015, "On amicable numbers" (Springer, Analytic Number Theory, DOI 10.1007/978-3-319-22240-0_19).** The reviewer read the preprint math.dartmouth.edu/~carlp/amicablesv3.pdf.
  - Theorem 1.1 states **#A(x) ≤ x/exp((1/2 + o(1))·√(log x · log log log x))**, i.e. log₃, **not** log₂.
  - The abstract states the weaker x/e^{√log x}.
  - The exponent has $\log_3$, not $\log_2$; a $\log_2$ in the exponent is a misquotation.
  - So the exponent √(log x·log₂x) of Corollary 1, with c = 0.354, has a stronger *shape* than Pomerance's amicable bound. This compares two different problems and is not an improvement of his theorem. It is plausible, because a 2-cycle carries the rigid rational identity σ(a)σ(b) = 1, which the note exploits.
  - Against the current amicable state of the art the comparison goes the other way: Pollack, arXiv 2610.05661 (2026), proves $A(x)\le x\exp\{-(\tfrac12+o(1))\log x\log_3x/\log_2x\}$, far stronger than $\exp(-c\sqrt{\log x\log_2x})$. His method does not transfer, because the logarithmic derivative n′/n is additive (Leibniz rule), not multiplicative like σ(n)/n.
- **Pomerance's method.** It uses the largest prime factor and a separate argument when the largest prime is very large (borrowed from his 1977 Lehmer-problem paper). The toolbox of the note is in that tradition, as the authors say.
- **The "denominator" device** (1 − σ(s_a)σ(s_b) ≥ 1/(s_a s_b)) is in the spirit of classical arguments for perfect, primitive-abundant and odd-perfect numbers (Erdős; Heath-Brown-type: a rational near 1 with a small denominator must be far from 1).
  - No prior use was found of it in a "divisor in a window" counting argument for cycle problems.
  - Novelty is plausible but not established (web search only, no MathSciNet).
- **Erdős 1955** (density zero for amicable numbers) was not reached. It is cited in Pomerance's introduction as the density-zero result.
- **Bonfioli rem:closedroutes item 1.** It says that for r | a, the reductions mod r and r² "return b ≡ a′, which holds for every a".
  - That is correct when a is free and b := a′, because the congruence is then an identity.
  - The note parametrises from b = mp, with a := b′ by definition, and imposes the other relation a′ = b. This gives ℓ² | (m′p + m − ℓmp), a genuine restriction on p.
  - The characterisation in the note is correct. The remark's further sentence ("a counting bound in Pomerance's style … has no divisibility to start from") is overtaken by the note and should be footnoted, not cited as an obstruction.

## Summary table
| Part | Verdict |
|---|---|
| 1. Lemmas 1.2/1.3 | VERIFIED (all cases: ℓ \| m, ℓ \| m′, ℓ = 2, ℓ = p) |
| 2. Lemma 2.1 | VERIFIED |
| 3. Prop 3.1 / Thm 2 | VERIFIED (identity, positivity, denominator, inequalities, s = 1, B = 1; no p/r assumption) |
| 4. Counting / Corollary 1, c = 1/(2√2) | VERIFIED |
| 5. Theorem E | VERIFIED numerically (independent re-implementation agrees). Minor GAP: RS (3.16)/(3.20) citations unconfirmed against the primary source, non-load-bearing, and withdrawn. θ < 1.01624t is safe. |
| 6. Numerics | VERIFIED |
| 7. Consistency | VERIFIED |
| 8. Literature | Pomerance 2015 = x/exp((½ + o(1))√(log x·log₃x)). Bonfioli remark correctly characterised. Novelty plausible, not established. |

**Overall: VERIFIED. Corollary 1 and Theorems 2 and E stand.** The recommended edits were: drop the closed form for X (done), state Pomerance's bound with log₃ (done), and seek a second check of Prop 3.1, which is short
enough for Lean and carries the whole result. That formal check has been made: see `lean/Erdos307/TwoCycleWindow/` (C62), where Theorem 2 is kernel-checked with
squarefreeness as a hypothesis.
