# Review of claims C32–C36: the frame-1 extension (`derivative-density/extend/EXTEND.md`)

Date 2026-11-28. Independent, skeptical read of ../EXTEND.md claims (a)–(e).
Scripts in this folder: `ref_count.py` (independent S(X) counter, different method from `full_count.py`),
`ref_consts.py` (constants, mean of h, local divisibility), `ref_trend.py` (precision of c, convergence of joint
divisibility). Output: `ref_run_1e9.txt`.

## Verdicts
| claim | verdict |
|---|---|
| (a) S(X) ≥ (Π(1−2/ℓ²)·log 2 − o(1))X = 0.2236X | **VERIFIED** |
| (b) ≥ 0.2968X via Halász | **VERIFIED** (mod Halász as cited). Two cosmetic errors, listed below |
| (c) θ > 1/3 via Prachar–Hooley; bracket [0.4074, 0.4370]; Nunes 11/36 | **GAP**. The sketch is honest and No error was found in the exponents, but it is not a proof. There is also one real slip in A′ |
| (d) full asymptotic ⇐ single-progression equidistribution up to X^{1−ε} | **VERIFIED as a conditional implication**, once the hypothesis is made quantitative. The signed⇒unsigned bridge is missing from EXTEND; a sketch is given below |
| (e) c = Π(1−2/ℓ²+1/ℓ³) = 0.428250; numerics | **VERIFIED**. All counts reproduced exactly to 10⁹. The 7-digit value "0.4282502" is wrong: it should be 0.4282495 |

## (a) Re-derivation
- **h(mm′) ≥ h(m).** h(r) = Π_{ℓ|r} ℓ(ℓ−1)/(ℓ²−ℓ−1). Every factor is > 1, and rad(m) | rad(mm′), so the inequality
  holds pointwise. Numerically, min h(mm′)/h(m) = 1 over squarefree m ≤ 10⁷.
  - gcd(m, m′) = 1 for squarefree m. Checked to 10⁷.
- **The mean.** μ²h is multiplicative with h(ℓ) = 1 + g(ℓ), where g(ℓ) = 1/(ℓ²−ℓ−1). So μ²h = 1 * f with
  Σ|f(n)|/n < ∞, and the mean is elementary (no Wirsing needed):
  Σ_{m≤M} μ²(m)h(m) ~ M·Π(1−1/ℓ)(1+h(ℓ)/ℓ).
  - Per prime, 𝔄 times this is [(ℓ²−ℓ−1)/(ℓ(ℓ−1))]·[(ℓ−1)/ℓ]·[(ℓ²−2)/(ℓ²−ℓ−1)] = 1 − 2/ℓ². Hand-checked.
  - Numerically, 𝔄·mean = 0.3226341, and the empirical mean of h(m) at 10⁷ (1.41918) equals the limit.
- **The m-sum.** The weight is π(X/m) − π(X^θ), with m ≤ X^{1−θ}. Partial summation with u = log m/log X gives
  C·X∫₀^{1−θ} du/(1−u) = C·X·log(1/θ).
  - The π(X^θ) part is ≪ X^{1−θ}·X^θ/log X = o(X).
  - The m = 1 / prime terms only add.
- **θ ↓ 1/2.** Theorem 1 holds for every fixed θ > 1/2, so liminf S/X ≥ 0.3226341·log 2 = **0.22363**. Correct, and
  it uses only Theorem 1 (refereed earlier) plus an elementary mean value.

## (b) The Halász step
- **Is m ↦ h(mm′) multiplicative? No.**
  - For squarefree m, h(mm′) = h(m)·h(m′), because the radicals are coprime.
  - But m ↦ h(m′) is not multiplicative. For example a = 2, b = 3: 2′ = 3′ = 1, yet 6′ = 5, so
    h(6′) = 10/9 ≠ 1 = h(2′)h(3′).
- **The proof never applies Halász to h(mm′), so the step is valid.**
  - It expands h(mm′) = Σ_{s | rad(mm′)} g(s), which leaves the counts #{m : s | mm′}.
  - It detects ℓ | m′ (for ℓ ∤ m) by Σ_{q|m} q̄ ≡ 0 (mod ℓ), using additive characters. Each resulting function
    m ↦ μ²(m)1[(m,s₂)=1]·Π_{q|m} e(t_q q̄/ℓ) **is** multiplicative and unimodular, with prime values periodic mod s₂.
  - For a nonzero frequency vector, the prime mean is Π_{ℓ: t_ℓ≠0}(−1/(ℓ−1)), which is ≠ 1. Using
    log|ζ(1+1/log x+iτ)| ≤ log log(|τ|+2) and the boundedness of nonprincipal L-sums for fixed modulus, the Halász
    distance to every n^{iτ} with |τ| ≤ log x tends to ∞. So each mean is o(M).
  - The main term gives #{m : s | mm′} ~ (6/π²)M·Π_{ℓ|s} 2/(ℓ+1). Empirically P(ℓ | mm′) = 0.6667, 0.4929, 0.3193,
    0.2394 for ℓ = 2, 3, 5, 7 at M = 10⁷. The limits are 0.6667, 0.5, 0.3333, 0.25, approached slowly.
  - The tail over s is fine because Σ g(s) < ∞.
- **The Euler product algebra is re-derived and correct.**
  - (ℓ+1)(ℓ²−ℓ−1) + 2 = (ℓ−1)(ℓ²+ℓ−1).
  - 𝔄·C* = 0.4282495 = c.
  - c·log 2 = **0.29684**.
  - The θ > 1/2 bracket upper end c·log 2 + (6/π²)(1 − log 2) = 0.4834 is correct.
- **Cosmetic errors.**
  1. "g(s) ≤ Π 2/ℓ²" is false at ℓ = 2, since g(2) = 1. Only Σ g(s) < ∞ is needed.
  2. The "Rate" remark is wrong. The slowest decay comes from joint frequencies, not from single ℓ. For (ℓ = 2,
     ℓ = 3) the prime mean is (−1)(−1/2) = +1/2, so the decay is only (log M)^{−1/2}. Numerically, P(2|mm′ and 3|mm′)
     = 0.390, 0.383, 0.379, 0.376 at M = 10⁴…10⁷, against the limit 1/3. The excess shrinks at about the
     (log M)^{−1/2} rate. The mean of h(mm′) is still 1.8909 at 10⁷, against the limit 1.8838.
  - Neither error affects the limit.

## (c) θ > 1/3, the bracket, and Nunes — GAP
- **Literature input.** Nunes arXiv:1605.03347 v1 §§1–2 was read (the PDF text).
  - Eq. (1) is credited to "Prachar, subsequently improved by Hooley". Its error is O(X^{1/2}q^{−1/2} + q^{1/2+ε}),
    with no restriction on q stated and a coprime to q. EXTEND quotes this accurately.
  - Nunes Thm 1.1 is 25/36 for **squarefree q**, uniform in (a,q) = 1, with error X^{1−δ}/q. Correct, and
    1 − 25/36 = 11/36.
  - Nunes (12) is indeed an **unsigned** count: Σ_{N₀<n≤X^{1/2}} #{m ≤ X/n² : m ≡ a n̄² (mod q)}.
  - Nunes' Weil-type box bound (7) is stated only for squarefree q.
- **Uniformity.** Hooley's bound is uniform in q and in a coprime to q, which covers a = m, q = m′.
- **Dyadic check.** T(m) was re-derived:  T(m) ≪ (x^{1/2} + q^{1/2})X^ε for q ≥ x^{1−ε}. Completing in both variables on a
  box d ∼ D ≥ √x, e ≤ Y/D² gives Σ_D (Y/(Dq) + q^{1/2+ε}) ≪ x^{1/2} + q^{1/2+ε}. The exponent arithmetic
  Σ_{m≤M} q^{1/2} ≪ M^{3/2}, which is o(X) iff θ > 1/3, is correct.
- **What makes it a GAP and not a proof.**
  1. Hooley 1975 was not read. That its *proof* bounds the unsigned large-d count for **general (non-squarefree)
     q** is inferred, not checked.
  2. The prime-power complete sums Σ_{d mod ℓ^k} e((rd + s d̄²)/ℓ^k) ≪ q^{1/2+ε}(s,q)^{1/2}, including ℓ = 2, 3,
     are cited to Cochrane–Zheng but not derived.
  3. The bracket [0.4074, 0.4370] also needs Theorem B restricted to P⁺(m) < p, which is still a sketch.
  4. **Real slip in A′:** "for m ≤ X^{2/3} use Theorem A" fails. Theorem A's tail Σ_{m≤X^{2/3}} q^{1/2} is X^{1+ε},
     not o(X). The fix is to cut at X^{2/3−δ}. Then q ≥ X^{2/3−δ} ≥ Y^{1/2} is still in Nunes' range, and the
     Y·q^{−3/2} sum still saves. So the conclusion survives with the corrected family.
- **Numbers.** ρ(3) = 0.048608, c(1−ρ(3)) = 0.40743, and +(6/π²)ρ(3) gives 0.43698. Both correct.
- **Assessment.** No error was found in the θ > 1/3 exponent. Status is "credible sketch", as EXTEND itself labels it.

## (d) The reduction — VERIFIED (conditional)
- **The implication holds** if the hypothesis is: for (a,q) = 1, q ≤ Y^{1−ε},
  Σ_{n≤Y, n≡a(q)} μ²(n) = main term + O((Y/q)(log Y)^{−1−δ}), uniformly in a and in the length Y.
  - Plain o(Y/q) is **not** enough, because the primes p carry a 1/log thinning.
- **What EXTEND leaves out.** EXTEND gets θ₀ = 1 − κ from the unsigned tail inside Hooley's proof. A signed
  equidistribution hypothesis needs a bridge to that unsigned tail, which EXTEND does not give. The bridge works:
  - Take D₀ = (log Y)², L = x^{1/2−ε}, x = Y/q.
  - The fundamental lemma (sieve dimension → 0, moduli ℓ²) gives #{z≡a : ℓ²∤z ∀ℓ≤L} = x·Π_{ℓ≤D₀}(·) + O(x/D₀ + L + x^{δ'}).
  - Subtracting the hypothesis bounds #{z≡a : no ℓ² with ℓ≤L, but non-squarefree} by O(x/(log x)^{1+δ}).
  - z with an L-smooth square part k², k ≤ K₀, are handled the same way in the progression a·k̄⁻² mod q, of
    length Y/k².
  - For k > K₀, k has a divisor d₁ ∈ (K₀, max(K₀², L)]. That piece goes to Brun–Titchmarsh on the primes,
    ≪ x/(K₀ log x).
  - The sum over m is then o(X).
- **The smooth-number Halász step is routine.** f·1[P⁺ ≤ y] is still multiplicative and unimodular. Halász gives
  o(M), which is o(Ψ(M,y)) at bounded u. Then θ → 0 squeezes the bracket to c.

## (e) Numerics and constant — VERIFIED
- **Independent count** (trial division by primes ≤ √X, chunked, cofactor = one large prime) reproduces EXTEND's
  values exactly:
  - S(10⁵, 10⁶, 10⁷, 10⁸, 3·10⁸, 10⁹) = 44,324 / 440,434 / 4,385,727 / 43,739,509 / 131,084,848 / 436,505,274.
  - S(10⁹)/10⁹ = 0.436505.
  - (S/X − c)·log X = +0.1726, +0.1683, +0.1664, +0.1685, +0.1698, +0.1711, all within [0.166, 0.173].
  - P(ℓ²|n′) at 10⁹ = 0.16666 / 0.08178 / 0.03138 / 0.01677 for ℓ = 2, 3, 5, 7, all matching EXTEND.
- **Euler product.** Computed in mpmath over ℓ < 10⁶ plus a tail estimate, and in float over ℓ < 10⁷.
  - Both give c = 0.4282495, which agrees with (6/π²)Π(1 − 1/(ℓ(ℓ+1))) and with 𝔄·C*.
  - EXTEND's "0.428250" is right to 6 places. "0.4282502" in §2.1/§4 is wrong in the 7th digit.
- **Local factors.** Among squarefree n:
  - P(ℓ | n) = 1/(ℓ+1), and ℓ | n implies ℓ ∤ n′.
  - Otherwise ℓ² | n′ ⇔ Σ_{p|n} p̄ ≡ 0 (mod ℓ²). Equidistribution gives 1/ℓ², using ω-parity for ℓ = 2.
  - So P(ℓ² | n′) = 1/(ℓ(ℓ+1)), and (1 − 1/ℓ²)(1 − 1/(ℓ(ℓ+1))) = 1 − 2/ℓ² + 1/ℓ³ exactly. Algebra checked:
    the difference reduces to −(ℓ−1)/ℓ³ on both sides.
  - So the local factor is P(ℓ²∤n)·P(ℓ²∤n′ | n squarefree), as claimed.
- **Independent fit.** A free 2-parameter fit S/X = c + c₁/log X to the 10⁵ and 10⁹ points gives c ≈ 0.4281,
  c₁ ≈ 0.174. That is consistent with the conjectured c.
  - The slight upward drift of (S/X − c)·log X after 10⁷ suggests a 1/log² term.
  - This remains a conjecture (labelled [CONJ]) and is not proved.
