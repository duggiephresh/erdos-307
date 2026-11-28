# T1 frame-1 extension: squarefree values of n′ beyond θ = 1/2, and the full count

Date 2026-11-28. Labels: [PROVED] = argument written here, every step checked by hand; [PROVED mod X] = a proof that
relies on result X from the literature, used exactly as stated there; [SKETCH] = standard argument outlined, not
written out in full; [CONJ] = conjecture; [NUM] = numerics (scripts in this folder).
Notation as in ../DESIGN.md and ../../reviews/derivative-density/REVIEW.md: n = m·p, p = P⁺(n), z = n′ = m′p + m, gcd(m, m′) = 1,
x = X/m, q = m′, Y = m′x + m (so z ≤ Y), 𝔄 = Artin's constant, h(r) = Π_{ℓ|r} ℓ(ℓ−1)/(ℓ²−ℓ−1).
S(X) = #{n ≤ X : μ²(n) = μ²(n′) = 1}.

## 0. Results in one screen
| # | statement | status |
|---|---|---|
| A | Theorem 1 asymptotic extends to every θ > 1/3 (with p > max(X^θ, P⁺(m))) | [SKETCH], standard Prachar–Hooley tail |
| A′ | same for θ > 11/36 on the sub-family m ≤ X^{2/3} or μ²(m′) = 1 | [PROVED mod Nunes 2017, proof of Thm 1.1] |
| B | mean of μ²(m)h(mm′) is computable: Theorem 1's main term is (c·(1−ρ(1/θ)) + o(1))X, c = Π_ℓ(1 − 2/ℓ² + 1/ℓ³) = 0.428250 | [PROVED mod Halász] for θ>1/2; [SKETCH] for θ<1/2 |
| C | unconditional lower density: S(X) ≥ (Π(1−2/ℓ²)·log 2 − o(1))X = 0.2236X (was 0.1576) | [PROVED] |
| C′ | 0.2968 (θ>1/2 with B); 0.4074 ≤ liminf, limsup ≤ 0.4370 (θ>1/3 with A+B) | [PROVED mod Halász] / [SKETCH] |
| D | S(X) = cX + (c₁ + o(1))X/log X, c = 0.428250, c₁ ≈ 0.17 | [CONJ], matched to 10⁹ |
| E | full asymptotic (θ → 0): **not within reach**; the wall is Nunes/Hooley's exponent 2/3 for squarefree numbers in APs with one modulus | analysis |

---

## 1. Going below θ = 1/2

### 1.1 Where θ = 1/2 comes from
Theorem 1 splits Σ_{d²|z} μ(d) into d ≤ (log X)^{A′} (Siegel–Walfisz), d ≤ x^{1/2−ε} (Brun–Titchmarsh), and the tail
d > x^{1/2−ε}. In the tail we drop primality of p and only need an **unsigned upper bound** for

  T(m) := #{z ≤ Y : z ≡ m (mod q), ∃ d > x^{1/2−ε} with d² | z}.

Trivially T(m) ≤ Σ_{d ≤ √Y} (x/d² + 1) restricted to d > x^{1/2−ε}, which is ≪ x^{1/2+ε} + √(qx). The term √(qx) is the
"one class per d" term, and Σ_m √(qx) = o(X) iff θ > 1/2. **T(m) is exactly the large-d error in the classical problem
of squarefree numbers in an arithmetic progression a mod q with a = m, of length Y ≈ qx.** Primality is no longer
present, so the shifted-primes literature (Mirsky, Heath-Brown's square sieve, Reuss, Dietmann–Marmon) contributes
nothing beyond Theorem 1. Those results gain over Mirsky's range by using an average over the shift or over moduli,
or they concern fixed polynomials. We have one shift a = m and one modulus q = m′ for each m, and q is about as large
as the length, which is the large-modulus regime. The right input is the **exponent of distribution of μ² in a single
progression**:
- Prachar 1958 / Hooley 1975: Σ_{n≤Y, n≡a(q)} μ²(n) = (1/φ(q))Σ_{n≤Y,(n,q)=1} μ²(n) + O(Y^{1/2}q^{−1/2} + q^{1/2+ε}),
  uniformly in (a,q) = 1, for **general q**. This gives exponent 2/3. (Quoted as eq. (1) in Nunes, arXiv:1605.03347.)
- Nunes, Mathematika 2017 (arXiv:1605.03347), Thm 1.1: exponent 25/36, for **squarefree q** only, uniformly in
  (a,q) = 1, with error Y^{1−δ}/q.
- Nunes, arXiv:1602.00311: 2/3 + 1/57 for prime q, superseded by the above. Mangerel (arXiv:2008.11163): 196/261
  for smooth squarefree q, which we can't use because m′ is not smooth.

### 1.2 Theorem A (θ > 1/3) [SKETCH, standard]
Fix θ ∈ (1/3, 1) and A > 0. Then

  #{n ≤ X : μ²(n) = μ²(n′) = 1, P⁺(n) > X^θ, ω(n) ≥ 2}
   = 𝔄 · Σ_{1<m≤X^{1−θ}} μ²(m) h(mm′) (π(X/m) − π(max(X^θ, P⁺(m)))) + O_{θ,A}(X (log X)^{−A}),

with an ineffective O-constant.

*Changes from Theorem 1.*
1. For θ < 1/2, p = P⁺(n) is no longer automatic, so the p-range starts at max(X^θ, P⁺(m)). This is an interval of
   primes, so Siegel–Walfisz and Brun–Titchmarsh apply unchanged. p > P⁺(m) gives p ∤ m, and the local factors are
   unchanged.
2. **Tail.** Write z = d²e. If (d, q) > 1 there is nothing, because (z, q) = (m, q) = 1.
   - For x^{1/2−ε} < d ≤ √x, count each d trivially: ≪ x^{1/2+ε}.
   - For d > √x we have e ≤ Y/d² ≤ Y/x = q + m/x ≤ 2q, and the condition is e ≡ m·d̄² (mod q). This is Prachar/Hooley's
     count of lattice points (d, e) under the hyperbola d²e ≤ Y, on the curve e ≡ a d̄² (mod q). Completing in both
     variables leads to the complete sums Σ_{d mod q} e((r d + s d̄²)/q) ≪ q^{1/2+ε}(s, q)^{1/2}. That is Weil for
     prime q; for prime powers it is the stationary-phase bound of Cochrane–Zheng, and the exceptional ℓ = 2, 3 cost
     O(1) factors.
   - Result: **T(m) ≪ (x^{1/2} + q^{1/2}) X^{ε}** whenever q ≥ x^{1−ε}. If q < x^{1−ε}, use the trivial √(qx) ≤ x^{1−ε/2}.
   - Nunes' reduction (12) in arXiv:1605.03347 shows that the error term of (1) is controlled by exactly this
     unsigned sum, so (1)'s proof bounds T(m). Unsigned bounds are all we need.
3. **Sum over m.** Σ_{m≤X^{1−θ}} (x^{1/2} + q^{1/2}) X^ε ≪ X^{1−θ/2+ε} + X^{3(1−θ)/2+ε}, using q = m·σ(m) and
   Σ_{m≤M} σ(m)^{1/2} ≪ M. This is a power saving **iff θ > 1/3**. ∎(sketch)

*What is not written out:* the hyperbola-boundary bookkeeping (Vaaler expansion in e with the smooth phase hY/(qd²)
removed by partial summation), and the prime-power complete sums. Both are in the cited proofs; I did not re-derive
the prime-power case line by line. Hand-checked: the exponent arithmetic, the coprimality, the reduction to the
unsigned count, and the trivial ranges.

### 1.3 Theorem A′ (θ > 11/36, restricted family) [PROVED mod Nunes]
For θ ∈ (11/36, 1/3], the same asymptotic holds for the sub-count with m ≤ X^{2/3} **or** μ²(m′) = 1.

*Proof.* For m ≤ X^{2/3}, use Theorem A. For X^{2/3} < m ≤ X^{1−θ} with q = m′ squarefree, we have q ≥ Y^{1/2}, the
range Nunes treats. His §2–§5 bound the unsigned sum Σ_{n>N₀} #{k ≤ Y/n² : k ≡ a n̄² (mod q)} by
Y^ε(Y^{11/36} + Y q^{−3/2}), with N₀ = 2Y^{1/2}q^{−3/8} (his (12), (21), (22)). Our cut x^{1/2−ε} = (Y/q)^{1/2−ε} is
below N₀, and the d in between cost ≪ x^{1/2+ε} + N₀ trivially. So
  T(m) ≪ Y^ε(Y^{11/36} + Y q^{−3/2} + Y^{1/2}q^{−3/8} + x^{1/2}).
With Y ≍ Xσ(m) and q ≍ mσ(m), sum over X^{2/3} < m ≤ X^{1−θ}:
- X^{11/36+1−θ+ε} (o(X) iff θ > 11/36);
- X·X^{−1/3} (from Σ m^{−3/2});
- X^{1/2+(5/8)(1−θ)+ε} (o(X) iff θ > 1/5);
- X^{1−θ/2+ε}. ∎
- The squarefreeness of m′ is needed only because Pierce's congruence bound (Nunes' Lemma 1.3) is stated for
  squarefree moduli.
- Passing to the squarefree kernel q₁ = rad(m′) keeps the upper bound valid. The set only grows, and (a, q₁) = 1.
  This would remove the restriction **if** #{m ≤ M : rad(m′) < m^{1−η}} ≪ M^{1−η′} for some η, η′ > 0. That is a
  plausible but unproved statement that derivative values are rarely close to powerful. [OPEN]

### 1.4 Explicit θ₀
**θ₀ = 1/3 for the whole family (Theorem A); 11/36 ≈ 0.3056 on the μ²(m′) = 1 family (Theorem A′).** Any exponent of
distribution κ for μ² in single progressions, uniform in a and valid for general moduli, gives θ₀ = 1 − κ.
GRH-type square-root cancellation (κ = 1) would give θ₀ → 0 for this step alone (see §3).

---

## 2. The constant: the mean of h(mm′)

### 2.1 Theorem B [PROVED mod Halász for θ > 1/2; SKETCH for θ ≤ 1/2]
  Σ_{m≤M} μ²(m) h(mm′) = (C* + o(1)) M,  with 𝔄·C* = c := Π_ℓ (1 − 2/ℓ² + 1/ℓ³) = 0.4282502…

Hence the main term of Theorem 1 / A equals (c·(1 − ρ(1/θ)) + o(1))X, where ρ is Dickman's function and
1 − ρ(1/θ) = log(1/θ) for θ ≥ 1/2.

*Proof.*
- Write h(r) = Σ_{s | rad r} g(s) with g multiplicative and g(ℓ) = h(ℓ) − 1 = 1/(ℓ²−ℓ−1). Since gcd(m, m′) = 1,
  Σ_m μ²(m)h(mm′) = Σ_s μ²(s) g(s)·#{m ≤ M sqfree : s | m·m′}.
- **Tail s > R:** g(s) ≤ Π 2/ℓ² ≪_η s^{−2+η}, so the tail is ≤ M·Σ_{s>R} g(s) ≪ M/R. This is trivial and needs no
  information about m′ mod s.
- **Fixed s:** split s = s₁s₂ with s₁ | m and s₂ | m′, s₂ coprime to m. For squarefree m with ℓ ∤ m we have
  ℓ | m′ ⇔ Σ_{q|m} q̄ ≡ 0 (mod ℓ). Detect this with additive characters. Each term is a mean of the multiplicative
  function F(m) = μ²(m)·1[(m,s₂)=1]·Π_{q|m} e(t_q q̄ /ℓ)…, whose prime values are periodic and average to
  −1/(ℓ−1) ≠ 1 over primes for nonzero frequencies. F pretends to be no n^{iτ}, so by Halász its mean is o(1).
- So #{m : s | mm′} ~ (6/π²) M Π_{ℓ|s} (1/(ℓ+1) + (ℓ/(ℓ+1))·(1/ℓ)) = (6/π²) M Π_{ℓ|s} 2/(ℓ+1).
- Therefore C* = (6/π²) Π_ℓ (1 + 2/((ℓ+1)(ℓ²−ℓ−1))). Multiplying by 𝔄 gives the factor per ℓ
  [(ℓ²−ℓ−1)/(ℓ(ℓ−1))]·[((ℓ+1)(ℓ²−ℓ−1)+2)/((ℓ+1)(ℓ²−ℓ−1))] = (ℓ³−2ℓ+1)/(ℓ(ℓ²−1)) = (ℓ²+ℓ−1)/(ℓ(ℓ+1)),
  and (6/π²)Π(ℓ²+ℓ−1)/(ℓ(ℓ+1)) = Π(1−1/ℓ²)(ℓ²+ℓ−1)/(ℓ(ℓ+1)) = Π(1 − 2/ℓ² + 1/ℓ³). Checked by hand.
- The weights π(X/m)·1[m ≤ X^{1−θ}] follow by partial summation (θ ≥ 1/2).
- For θ < 1/2 one needs the same mean value restricted to P⁺(m) < p. This is Halász on smooth numbers at bounded u,
  which is standard but not written here. ∎

*Rate.* The Halász decay is only (log M)^{−1−1/(ℓ−1)} for the mod-ℓ characters, since the prime mean of
e(t q̄/ℓ) is −1/(ℓ−1). That is why finite-X densities approach c slowly (§4).

### 2.2 Lower densities (Corollary C)
- **[PROVED, classical input only].** h(mm′) ≥ h(m), and h is multiplicative. Then
  Σ_{m≤M} μ²(m)h(m) ~ M·Π(1−1/ℓ)(1 + h(ℓ)/ℓ), and 𝔄 times this equals
  Π_ℓ [(ℓ²−ℓ−1)/ℓ²]·[(ℓ²−2)/(ℓ²−ℓ−1)] = **Π(1 − 2/ℓ²) = 0.3226340…** (the Feller–Tornier / twin-squarefree
  constant). With θ ↓ 1/2: **S(X) ≥ (0.3226·log 2 − o(1))X = 0.2236X.** This replaces 0.1576 and uses only
  Theorem 1 plus a Wirsing-type mean value.
- [PROVED mod Halász] Theorem B at θ ↓ 1/2: S(X) ≥ (c log 2 − o(1))X = **0.2968X**.
- [SKETCH, A+B] At θ ↓ 1/3: liminf S(X)/X ≥ c(1 − ρ(3)) = 0.42825 × 0.951392 = **0.4074**. Also
  limsup ≤ 0.4074 + (6/π²)ρ(3) = 0.4074 + 0.0295 = **0.4370**. This uses #{n ≤ X sqfree, P⁺(n) ≤ X^θ} ~
  (6/π²)ρ(1/θ)X for fixed θ.
- With only θ > 1/2 the bracket is [0.2968, 0.4834].

---

## 3. The full count (θ → 0): verdict
**Not within reach with current inputs. Here is why, precisely.**
- (a) **Two-prime peel** n = k·r·p, n′ = k′rp + k(r+p), bilinear. Squarefree values: (k′r + k)(k′p + k) = k′d²e + k².
  - For d ≤ D₂, the modular-hyperbola count in an R×P box gives RP/d² + O(d^{1+ε}) per d (Weil).
  - For d > D₂, the divisor bound gives ≪ X^ε·#{(d,e) : d²e ≤ V} ≪ X^ε V/D₂.
  - Balancing D₂ = V^{1/3} gives a tail ≪ (Xσ(k))^{2/3+ε} per k, which beats the main term X/k only for k ≤ X^{1/3}.
  - That forces P⁺(n)·P₂⁺(n) ≥ X^{2/3}, hence P⁺(n) ≥ X^{1/3}: no gain over Theorem A.
  - Type I/II sums don't help, because the bottleneck is again the unsigned large-d count, and primality has
    already been discarded there.
- (b) **Direct route** on n′ = n Σ 1/p over smooth n. The small-d part is fine: Theorem B's Halász argument gives every
  local density, and §2's model is exactly this. The large-d part asks for squarefree values of a non-polynomial
  function on a set of density ρ(u). There is no long linear axis (DESIGN §2 long-axis principle), so no tool applies.
- **What would suffice:** exponent of distribution κ → 1 for μ² in a single progression (general modulus, uniform
  residue) gives θ₀ = 1 − κ → 0. Combined with Theorem B this would give S(X) ~ cX. κ = 1 − ε is a well-known
  conjecture (it follows from square-root cancellation heuristics), open since Prachar 1958.
- So the full asymptotic is **conditional on the squarefree-in-AP exponent conjecture plus a routine smooth-number
  Halász step**. Unconditionally it is bracketed in [0.4074, 0.4370] (sketch level) or [0.2968, 0.4834] (proof
  level mod Halász).

## 4. Conjecture D and numerics
**Conjecture D [CONJ].** S(X) = cX + (c₁ + o(1)) X/log X, with c = Π_ℓ(1 − 2/ℓ² + 1/ℓ³) = 0.4282502 and c₁ ≈ 0.17.

*Heuristic.* Model a random squarefree n. P(ℓ | n) = 1/(ℓ+1), and then ℓ ∤ n′ (gcd(n,n′) = 1). Otherwise
ℓ² | n′ ⇔ Σ_{p|n} p̄ ≡ 0 (mod ℓ²), a random walk on units mod ℓ² with ω(n) → ∞ steps, which tends to uniform.
For ℓ = 2 the parity of ω(n) also enters, and it is equidistributed; the result is again 1/4. So
P(ℓ² | n′) → 1/(ℓ(ℓ+1)), independently over ℓ, and c = (6/π²)Π_ℓ(1 − 1/(ℓ(ℓ+1))) = (6/π²)Π(ℓ²+ℓ−1)/(ℓ(ℓ+1)). This is the same constant Theorem B derives from the peeled formula, which is a
consistency check.

*Numerics [NUM, `full_count.py`; run_1e8.txt, run_1e9.txt].*

| X | S(X) | S/X | (S/X − c)·log X | composite obs vs peeled-formula pred (rel) |
|---|---|---|---|---|
| 10⁵ | 44,324 | 0.44324 | +0.1726 | 34,732 vs 34,662 (+2.0e−3) |
| 10⁶ | 440,434 | 0.44043 | +0.1683 | 361,936 vs 361,580 (+9.8e−4) |
| 10⁷ | 4,385,727 | 0.43857 | +0.1664 | 3,721,148 vs 3,720,730 (+1.1e−4) |
| 10⁸ | 43,739,509 | 0.43740 | +0.1685 | 37,978,054 vs 37,977,182 (+2.3e−5) |
| 3·10⁸ | 131,084,848 | 0.43695 | +0.1698 | 114,832,523 vs 114,829,496 (+2.6e−5) |
| 10⁹ | 436,505,274 | 0.43651 | +0.1711 | 385,657,740 vs 385,655,888 (+4.8e−6) |

P⁺-strata at X = 10⁹ (composite, obs vs pred): [0, ¼): 982,415 vs 981,934; [¼, 11/36): 6,489,289 vs 6,489,207;
[11/36, ⅓): 7,386,736 vs 7,385,662; [⅓, ½): 104,187,866 vs 104,184,715; [½, 1]: 266,611,434 vs 266,614,370.
Local densities at 10⁹: P(9|n′) = 0.08178 (limit 0.08333), P(25|n′) = 0.03138 (0.03333), P(49|n′) = 0.01677 (0.01786),
P(4|n′) = 0.16666 (1/6).

- (S/Y − c)·log Y is flat at +0.17 from 10⁵ to 10⁹. So the 1/log X secondary term is real, and **c is the limit,
  not the finite-range ratio of 0.437**. The primes (n′ = 1) contribute exactly +1·X/log X to c₁, so composites
  contribute ≈ −0.83.
- The local densities P(ℓ²|n′) creep up to 1/(ℓ(ℓ+1)) at the predicted log-power rate. For ℓ = 3 they are
  0.0803 → 0.0815 → 0.0818 (10⁶, 10⁸, 10⁹) against a limit of 0.0833. For ℓ = 2 the value is already 1/6.
- **The peeled formula holds pointwise in every P⁺-stratum, including P⁺ < X^{1/4}, far outside any theorem.** The
  formula is M(X) = π(X) + Σ_{n sqfree composite} 𝔄·h(m m′), m = n/P⁺(n). Relative errors are ≤ 10⁻³ with
  differences ≈ √count. Strong evidence that Theorem A's formula is the truth for all θ > 0.

## 5. What is novel (hedged; see REVIEW.md §4 for the search record)
- The explicit constant c = Π(1 − 2/ℓ² + 1/ℓ³) for the density of {n : n, n′ squarefree} (conjectured), and the
  proved mean-value identity 𝔄·E[h(mm′)] = c (Theorem B). Neither appears in OEIS A328393/A328234, Ufnarovski–Åhlander,
  Bonfioli (grep: no density statements), or a web search (2026-11-28).
- The reduction: frame-1 below θ = 1/2 **is** the squarefree-in-a-single-AP exponent problem, with q = m′ and a = m.
  This gives θ₀ = 1/3 (Prachar–Hooley) and 11/36 on μ²(m′) = 1 (Nunes), and an exact conditional route to the full
  asymptotic.
- Lower density 0.2236 (fully proved) / 0.2968 (mod Halász), up from 0.1576.
- Method novelty: none. Everything is Mirsky / Prachar–Hooley / Nunes / Halász bookkeeping. Present it as "we could
  not find this in the literature".

## 6. Not reached / caveats
- MathSciNet and zbMATH are not reachable. The papers by Reuss and by Dietmann–Marmon on squarefree values at primes
  were not located in one web search. By the argument of §1.1 they can't beat the single-AP exponent here, but this
  was not checked against their texts.
- Hooley 1975 and Prachar 1958 were not read in the original. Their bound is quoted from Nunes' eq. (1). The
  prime-power complete-sum step of Theorem A is cited, not re-derived.
- Nunes' Theorem 1.1 was read in full: statement, §2 reduction (12), and §5 choices (22). The bound (21) itself and
  Pierce's Lemma 1.3 were taken as stated.

## References (new here)
- K. Prachar, Monatsh. Math. 62 (1958), 173–176. C. Hooley, Bull. LMS 7 (1975), 133–138.
- R. M. Nunes, "On the least squarefree number in an arithmetic progression", Mathematika (2017), arXiv:1605.03347;
  "Squarefree numbers in large arithmetic progressions", arXiv:1602.00311.
- L. B. Pierce, J. LMS 71 (2005), 579–598 (Thm 4: congruence counts in boxes).
- A. P. Mangerel, arXiv:2008.11163 (196/261, smooth moduli).
- T. Cochrane, Z. Zheng, "Pure and mixed exponential sums", Acta Arith. 91 (1999) (prime-power complete sums).
- G. Halász, Acta Math. Acad. Sci. Hungar. 19 (1968) (mean values of multiplicative functions).
- D. R. Heath-Brown, "The square sieve and consecutive square-free numbers", Math. Ann. 266 (1984) (not needed in
  the end).
