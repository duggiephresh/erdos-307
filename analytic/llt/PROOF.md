# A local limit theorem for subset sums of 1/p over a dyadic prime range, and what it says about Erdős #307

2026-11-28. Every inequality below was checked by hand. `sanity.py` (same folder) checks
the numeric constants and Lemma 2 on random and adversarial inputs. Those checks are not part of the proof.

**Result: proved; the method is known.** Theorem A (a two-sided local limit theorem with a Gaussian main term
and explicit constants) is proved completely below. The key step, Lemma 2, is the "divisors in a short
interval" trick that is already in the literature (Bettin–Molteni–Sanna, Gambini–Tonon–Zaccagnini with
Benatar–Nishry, Klurman–Munsch–Sun; see §6). Those papers reach the same scale, exp(−c·(#primes)^{1/3}),
for random signs. What is new here is modest: the 0/1 subset version, a Gaussian main term with an explicit
relative error 14/N, all constants explicit, and the application to #307 (Corollary B and §5), which
measures exactly how far below the theorem's reach an exact solution sits.

## 0. Setting and notation

- Y is a real number and 𝒫 = 𝒫_Y = {p prime : Y < p ≤ 2Y}, with N = #𝒫.
- (ε_p)_{p∈𝒫} are i.i.d. Bernoulli(1/2). Equivalently S = {p : ε_p = 1} is a uniformly random subset of 𝒫.
- X = X_S = Σ_{p∈S} 1/p, with μ = E X = ½Σ_{p∈𝒫} 1/p and σ² = Var X = ¼Σ_{p∈𝒫} p^{−2}.
- g(x) = (2πσ²)^{−1/2} exp(−(x−μ)²/(2σ²)), the Gaussian density with the same mean and variance.
- e(x) = e^{2πix}, ‖x‖ is the distance from x to the nearest integer, and Φ_X(ν) = E e(νX).
- Since E e(ν(ε_p − ½)/p) = cos(πν/p), we have |Φ_X(ν)| = |φ(ν)| with φ(ν) := ∏_{p∈𝒫} cos(πν/p). Also
  E e(ν(G−μ)) = ψ(ν) := exp(−2π²σ²ν²) for G ~ N(μ, σ²).

**Elementary bounds used throughout.** Since Y < p ≤ 2Y:
- (E1) N/(16Y²) ≤ σ² ≤ N/(4Y²);
- (E2) Σ_p p^{−4} ≤ N/Y⁴;
- (E3) N ≥ Y/(2 log Y) whenever log Y ≥ 5 (that is, Y ≥ 149).

Proof of (E3): Rosser–Schoenfeld (Illinois J. Math. 6 (1962), Cor. 1 and (3.2)) give π(x) > x/log x for
x ≥ 17 and π(x) < 1.25506·x/log x for x > 1. So N > 2Y/(ℓ+log 2) − 1.25506·Y/ℓ with ℓ = log Y. This is at
least Y/(2ℓ) if and only if 2ℓ ≥ 1.75506(ℓ + 0.6932), that is, ℓ ≥ 4.97. (`sanity.py` confirms the bound at
Y = 2·10², …, 10⁷.) ∎

## 1. Statement

Put L* = L*(Y) := (Y/(1662·log Y))^{1/3}.

**Theorem A.** Suppose Y satisfies
(H1) log Y ≥ 5 and N ≥ 10⁶; and
(H2) log(2Y) ≤ L*(Y).
(H2) holds for every Y ≥ 3·10⁸, by a direct check that is monotone beyond that point; `sanity.py` gives
2.73·10⁸ on a 5% grid. (H1) is then automatic. Let

  δ₀ = δ₀(Y) := 2N·exp(−L*) = 2N·exp(−(Y/(1662 log Y))^{1/3}).

Then for every interval I ⊂ ℝ of length δ with δ₀ ≤ δ ≤ 1:

  | P(X ∈ I) − ∫_I g |  ≤  (14/N) · δ/(σ√(2π))  =  (14/N) · δ · max g.

In particular P(X ∈ [t, t+δ]) = δ·g(t)·(1 + O(1/N) + O(δ|t−μ|/σ²) + O(δ²/σ²)) whenever
|t − μ| ≤ σ·√(log N)/2 (so that g(t) ≥ max g·N^{−1/8}). This holds uniformly for δ₀ ≤ δ ≤ σ/N.

Scale. δ₀ = exp(−(0.0844 + o(1))·(Y/log Y)^{1/3}) = exp(−(0.0844 + o(1))·N^{1/3}), using N ~ Y/log Y.
By comparison σ ≍ (Y log Y)^{−1/2}, the spacing of the 2^N atoms is ≈ 2^{−N}, and the lattice is (1/∏𝒫)ℤ
with ∏𝒫 = e^{(1+o(1))Y}.

## 2. Three lemmas

**Lemma 1 (cosine bound).** |cos πy| ≤ exp(−(π²/2)‖y‖²) for all real y. Consequently
|φ(ν)| ≤ exp(−(π²/2)·Σ_{p∈𝒫} ‖ν/p‖²).

Proof. |cos πy| depends only on z = ‖y‖ ∈ [0, ½] and equals cos πz. For 0 ≤ x < π/2,
d/dx(log cos x + x²/2) = x − tan x ≤ 0, so log cos x ≤ −x²/2. At z = ½ both sides are ≥ 0 = cos(π/2). ∎

**Lemma 2 (bad primes; the divisor-in-short-interval trick).** Let Y ≥ 8, V ≥ Y, Y/2 ≤ |ν| ≤ V and
0 < η ≤ 1/8. Then

  #{p ∈ 𝒫 : ‖ν/p‖ < η}  ≤  (4ηY + 3) · log(2V)/log Y.

Proof. Since ‖−x‖ = ‖x‖, we may take ν > 0. Let h be the integer nearest to ν, so |ν − h| ≤ ½ and
|ν/p − h/p| < 1/(2Y). Put η' = η + 1/(2Y). If ‖ν/p‖ < η then ‖h/p‖ < η', so there is an integer m with
|h − mp| < η'p ≤ 2η'Y. Put r = h − mp. Then:
- r is an integer with |r| < 2η'Y. There are at most 4η'Y + 1 = 4ηY + 3 such integers.
- n := h − r = mp is positive. Indeed h ≥ Y/2 − ½ and |r| < 2(1/8 + 1/(2Y))Y = Y/4 + 1, so
  n > Y/4 − 3/2 > 0 for Y ≥ 8.
- n ≤ h + |r| ≤ V + ½ + Y/4 + 1 ≤ 2V.
- p divides n.
So every bad prime divides one of at most 4ηY + 3 positive integers n ≤ 2V. An integer n ≤ 2V has at most
log(2V)/log Y distinct prime factors exceeding Y, because a product of k such primes exceeds Y^k. ∎

(`sanity.py`: with Y = 3000 and V = Y^K, K = 2…16, the worst ratio observed/bound over random integers h is
0.16. For an adversarial h = a product of K−1 primes of 𝒫, the count is K−1 against bounds of 53–95.)

**Lemma 3 (Beurling–Selberg).** For an interval I of length δ and any Ω > 0 there are integrable functions
m ≤ 1_I ≤ M whose Fourier transforms f̂(ν) = ∫ f(x)e(−νx)dx are supported in [−Ω, Ω], with
∫M = δ + 1/Ω and ∫m = δ − 1/Ω.
(Selberg; see Vaaler, Bull. AMS 12 (1985), Thm. 8, or Montgomery, *Ten Lectures*, Ch. 1, §2.)
Consequently |M̂(ν)| ≤ ∫M = δ + 1/Ω, because M ≥ 0. Also |m̂(ν)| ≤ |1̂_I(ν)| + |(1_I − m)^(ν)| ≤
δ + ∫(1_I − m) = δ + 1/Ω, because 1_I − m ≥ 0. Both M and m are continuous with compactly supported bounded
transforms, so Fourier inversion holds pointwise and, for any random variable Z, E M(Z) = ∫_{−Ω}^{Ω} M̂(ν)·E e(νZ) dν.
The same holds for m.

## 3. Proof of Theorem A

Let Λ = N, Ω = Λ/δ and V = max(Ω, Y). Since δ ≥ δ₀ we have 2Ω ≤ 2N/δ₀ = e^{L*}. Combined with (H2) this gives
**log(2V) ≤ L***.

**Step 1 (smoothing).** By Lemma 3, with G ~ N(μ, σ²):

  P(X∈I) ≤ E M(X) ≤ E M(G) + (δ + 1/Ω)·J ≤ ∫_I g + (max g)/Ω + (δ + 1/Ω)·J,

where J := ∫_{−Ω}^{Ω} |Φ_X(ν) − Φ_G(ν)| dν = ∫_{−Ω}^{Ω} |φ(ν) − ψ(ν)| dν. The last step uses
∫(M − 1_I)g ≤ (max g)·∫(M − 1_I) = (max g)/Ω. Also Φ_X(ν) = e(νμ)φ(ν) and Φ_G(ν) = e(νμ)ψ(ν), so their
difference has modulus |φ − ψ|. The lower bound with m is symmetric. Dividing by δ·max g = δ/(σ√(2π)):

  |P(X∈I) − ∫_I g| / (δ max g)  ≤  1/Λ + √(2π)·(1 + 1/Λ)·σJ.        (★)

Split J = J₁ + J₂ + J₃ + J₄ according to the ranges of |ν|.

**Step 2 (J₁: |ν| ≤ Y/π, Taylor).** Here x_p := π|ν|/p ≤ 1, so cos x_p > 0. The function
(−log cos x − x²/2)/x⁴ = 1/12 + x²/45 + … has positive Taylor coefficients, so it increases in |x|. At x = 1
it equals 0.1156 ≤ 1/8. Hence D := log φ − log ψ = Σ_p (log cos x_p + x_p²/2) satisfies
−Σ x_p⁴/8 ≤ D ≤ 0, and

  |φ − ψ| = ψ·(1 − e^{D}) ≤ ψ·|D| ≤ ψ(ν)·π⁴ν⁴N/(8Y⁴),

using (E2). With a = 2π²σ² ≥ π²N/(8Y²) by (E1), and ∫ν⁴e^{−aν²}dν = (3√π/4)a^{−5/2}:

  J₁ ≤ (π⁴N/(8Y⁴))·(3√π/4)·(8Y²/(π²N))^{5/2} = (3·8^{5/2}/(32√π))·Y·N^{−3/2} ≤ 9.575·Y·N^{−3/2}.

By (E1), σ ≤ √N/(2Y), so **σJ₁ ≤ 4.79/N**.

**Step 3 (J₂: Y/π ≤ |ν| ≤ Y/2).** Here |ν|/p ≤ ½, so ‖ν/p‖ = |ν|/p ≥ |ν|/(2Y). Lemma 1 gives
|φ| ≤ exp(−π²Nν²/(8Y²)) ≤ e^{−N/8}. By (E1), ψ ≤ exp(−π²Nν²/(8Y²)) ≤ e^{−N/8} as well. The range has total
length Y(1 − 2/π) < 0.37Y, so J₂ ≤ 0.73·Y·e^{−N/8} and **σJ₂ ≤ 0.37·√N·e^{−N/8}**.

**Step 4 (J₄: the Gaussian beyond Y/2).** Use ∫_A^∞ e^{−bν²}dν ≤ e^{−bA²}/(2bA) with b = π²N/(8Y²) and
A = Y/2. This gives ∫_{|ν|≥Y/2} ψ ≤ 16Y·e^{−π²N/32}/(π²N), and **σJ₄ ≤ 0.82·e^{−0.308N}/√N**.

**Step 5 (J₃: the main range Y/2 ≤ |ν| ≤ Ω, φ only).** Write L = log(2V) ≤ L*. Apply Lemma 2 with
η = 1/(32L) (≤ 1/8). Then 4ηY·L = Y/8. Also 3L ≤ 3L* ≤ Y/8, so (4ηY + 3)L ≤ Y/4. Using (E3), the number of
bad primes is at most Y/(4 log Y) ≤ N/2. So at least N/2 ≥ Y/(4 log Y) primes have ‖ν/p‖ ≥ η, and

  Σ_p ‖ν/p‖² ≥ (Y/(4 log Y))·1/(1024 L²) = Y/(4096·L²·log Y).

By Lemma 1, |φ(ν)| ≤ exp(−π²Y/(8192 L² log Y)) ≤ exp(−Y/(831·L²·log Y)). Now L³ ≤ L*³ = Y/(1662 log Y)
gives Y/(831 L² log Y) ≥ 2L, so sup_{Y/2≤|ν|≤Ω} |φ(ν)| ≤ e^{−2L} = (2V)^{−2}. Hence the φ-part of J₃ is at most
2Ω·(2V)^{−2} ≤ 1/(2V) ≤ 1/(2Y), and **σJ₃ ≤ √N/(4Y²)**. The ψ-part of J₃ is already counted in J₄.

**Step 6 (assembly).** N ≥ 10⁶ and N ≤ Y. Then σJ₂ and σJ₄ are below 10^{−20}/N, and σJ₃ ≤ √N/(4Y²) ≤
N^{−1}·Y^{−1/2}/4 ≤ 10^{−4}/N. So by (★) the left side is at most
1/N + √(2π)·(1 + 10^{−6})·(4.79 + 10^{−4})/N ≤ 1/N + 12.01/N ≤ 14/N. ∎

The "in particular" clause follows from ∫_t^{t+δ} g = δg(t)(1 + O(δ|t−μ|/σ²) + O(δ²/σ²)) and the fact that
g(t) ≥ N^{−1/8}·max g when |t−μ| ≤ σ√(log N)/2.

**Where the constants come from.** Steps 2–4 cost nothing: there the Gaussian approximation is exact to
O(1/N). The scale δ₀ is set by Step 5 alone. Lemma 2 forces η ≍ 1/L, so the saving Σ‖ν/p‖² is only of order
N/L² rather than of order N, and the requirement N/L² ≳ L gives L ≍ N^{1/3}.

## 4. Corollary for #307: a fixed base plus a random dyadic tail

Frame (see Bonfioli thm:structure; `../../explore307/REPORT.md`): P and Q are disjoint finite prime sets,
σ(·) = Σ 1/p, and a solution is σ(P)σ(Q) = 1. Because σ(P) = A(P)/M(P) is in lowest terms, σ(P)σ(Q) ≠ 1
implies |σ(P)σ(Q) − 1| ≥ 1/(M(P)M(Q)). So *exactness is the event |σσ' − 1| < 1/(M(P)M(Q))*.

**Corollary B.** Let Y satisfy (H1) and (H2). Let P₀ be a fixed set of primes with s₀ = σ(P₀), disjoint from
𝒫_Y. Let S ⊆ 𝒫_Y be uniform, and let Q be a random finite prime set, disjoint from P₀ ∪ 𝒫_Y, independent of S,
with an arbitrary distribution (for example Q = Q₀ ∪ T with T a uniform subset of another dyadic range).
Put P = P₀ ∪ S and s' = σ(Q). For every δ > 0 with 2δ/s' ∈ [δ₀(Y), 1] almost surely,

  P(|σ(P)σ(Q) − 1| < δ) = E_Q[ ∫_{I(s')} g ] + θ·(14/N)·E_Q[2δ/s']/(σ√(2π)),   |θ| ≤ 1,

where I(s') = ((1−δ)/s' − s₀, (1+δ)/s' − s₀) and g is the Gaussian of X_S. In words, the number of near-misses
at precision δ is (number of configurations) × (the Gaussian-model probability), with relative error O(1/N),
for every δ ≥ ½·δ₀(Y)·max s'. The model is the one tested by the KS statistic in `../../explore307/REPORT.md` (the Poisson model of `../../heuristic-constant/REPORT.md`).

Proof. Condition on Q. By independence the event is X_S ∈ I(s'), an interval of length 2δ/s' ∈ [δ₀, 1].
Apply Theorem A and take expectations. ∎

Two remarks:
- Q need not satisfy any LLT. Only one side needs to be random.
- When the base is tuned, that is, when (1/s' − s₀) lies within O(σ) of μ, as frames are (heuristic-constant, the Frame
  Rule), the main term is ≍ δ/(s'σ) and the error is relatively O(1/N). In the Gaussian tails the bound stays
  additive.

**A rigorous counting complement (trivial, but exact).** Distinct subsets of distinct primes have distinct
reciprocal sums, because the denominators differ. Hence for each Q at most one S ⊆ 𝒫_Y gives an exact
solution, so P(solution | Q) ≤ 2^{−N}.

## 5. The gap: how far below the theorem an exact solution sits

Take the tail S ⊆ 𝒫_Y. By Hoeffding, |S| ≥ N/4 except with probability ≤ e^{−N/8}. Then
M(P)M(Q) ≥ M(S) > Y^{N/4}, so the exact scale is

  δ_exact ≤ 1/M(S) < Y^{−N/4} = exp(−(N/4)·log Y) = exp(−(1/4 + o(1))·Y).

| scale | size | log₁₀ at Y = 10¹² |
|---|---|---|
| reach of Theorem A, δ₀ | exp(−0.0844·(Y/log Y)^{1/3}) | −110 |
| standard deviation σ | (Y log Y)^{−1/2} | −7.3 |
| atom spacing 2^{−N} (floor for any distributional statement) | exp(−0.693·Y/log Y) | −1.1·10¹⁰ |
| exact solution, 1/M(P)M(Q) | ≤ exp(−Y/4); typically ≈ exp(−Y/2) | ≤ −1.1·10¹¹ (typically −2.2·10¹¹) |

- **Proved versus needed (in log-depth):** log(1/δ_exact)/log(1/δ₀) ≥ (Y/4)/(0.0844·(Y/log Y)^{1/3})
  ≈ 2.96·Y^{2/3}·(log Y)^{1/3}. That is about 9·10⁸ at Y = 10¹². The theorem reaches roughly a
  Y^{−2/3}(log Y)^{−1/3} fraction of the needed depth.
- **Even a perfect LLT would not reach it.** The finest scale that any statement about the distribution of X
  can resolve is the atom spacing, about 2^{−N} = e^{−0.693Y/log Y}. The exact scale lies below that by a further
  factor of at least e^{Y/4 − 0.693Y/log Y}. The ratio of exponents, (0.693/log Y)/(1/4) → 0, shows that there are
  far too few configurations (2^N) to fill the scale 1/M ≈ e^{−Y/2}. This is the single-modulus version of a
  counting-surplus failure: there are too few configurations to fill the scale. If the Gaussian density is extrapolated (beyond what
  is proved) down to δ_exact, the expected number of exact solutions with a dyadic tail is
  ≤ 2^N·δ_exact·O(1/σ) = exp(−(1/4 − o(1))Y) → 0. This agrees with the 10^{−88}-type picture of `../../heuristic-constant/REPORT.md` and with
  `../../sieve-barrier/NOTE.md`: an exact solution is an integrality event at modulus ≈ M, not a density event.

## 6. Prior work: what is known, what is proved, what is assumed

**In Bonfioli's paper.** `paper_erdos307.tex` was searched for "local limit", "equidistribut", "Fourier", "characteristic
function", "Erdős–Kac", "near-miss" and "density".
- Bonfioli **proves** prop:density (l.2213): an Erdős–Wintner *limiting distribution* for f(n) = Σ_{p|n} 1/p,
  with a certified enclosure 0.04202 ≤ δ ≤ 0.04223 for the abundance density. That is a global (cdf) statement
  with Bernoulli(1/p) weights and no local scale.
- He also proves prop:infzero (l.5700ff): inf |σσ' − 1| = 0, also in Lean.
- His prop:f1 (l.5634) and the yield formula at l.2856 **assume** equidistribution ("the last step being an
  equidistribution heuristic"). There is no local limit theorem anywhere in the paper.
- The heuristic constant (`../../heuristic-constant/REPORT.md`) lists "equidistribution at scales ε ≪ 1/L" as a model input it does *not* claim. Theorem A makes that input
  rigorous for a random dyadic tail at scales down to δ₀ (≪ 1/L for L ≤ Y), but not at the scale 1/Δ that the
  heuristic actually needs.
- The same cosine-product characteristic function is used for the #306 method, where the same surplus failure
  appears. `../../explore307/REPORT.md` tested the model by KS at small sizes (m ≤ 20), far below Y₀; Theorem A says
  nothing about those sizes.

**Literature** (primary sources read: the GTZ PDF; the KMS arXiv HTML through a fetch tool):
- **Bettin, Molteni, Sanna**, "Small values of signed harmonic sums", C. R. Math. 356 (2018) 1062–1074. They
  prove min over signs of |Σ_{n≤N} s_n/n − τ| < exp(−C log²N). Their Lemma 3.3 (as cited by KMS) is the
  short-interval divisor count behind Lemma 2. Their text was not read directly.
- **Gambini, Tonon, Zaccagnini** (with an addendum by Benatar and Nishry), Rend. Sem. Mat. Univ. Pol. Torino 78
  (2020) 125–141, arXiv:1911.11969 (read).
  - Their Theorem 3.1 with k = 1 is a **local limit theorem for random-sign sums Σ_{n≤N} s_n/p_n over the first N
    primes**: P[X_N ∈ I] = ∫_I g + o(|I|) for |I| > exp(−f(N)), f(N) = o((N/log²N)^{1/3}), with a non-Gaussian
    limit density g.
  - Their Proposition 3.1 bounds the characteristic function on [U, exp(f(N))] by counting divisors in
    (x − y, x + y) via ω(n) ≪ log n/log log n, which is the same mechanism as Lemma 2.
  - Corollary 1.1 (Benatar–Nishry): signs exist with |Σ s_n/n − τ| ≪ exp(−N^{1/3−ε}).
- **Klurman, Munsch, Sun**, arXiv:2605.04694 (May 2026). Their Lemma 2.1 bounds |ρ_A(t)| via S_{B,δ}(t) ≤
  2kδN(log t/log log t)^k with δ ≍ |B|/N·(…). Their Corollary 3.2 gives a **lower bound**
  P(|X_A − x₀| ≤ η) ≫ η·N/√|A| for primes in [N/2, N], for η ≥ exp(−(1/1000)(N/log N)^{1/3}). That is the same
  scale as Theorem A, as a one-sided existence statement with random signs.
- Not read: Giuliano–Weber, arXiv:1502.05939 (LLT for weighted Bernoulli sums; the title and
  snippet only); Croot and Bloom (unit fractions in dense sets). From memory, labelled as such: those use Fourier
  analysis over smooth denominators to *construct* exact Egyptian fractions. They do not concern prime
  denominators, and they are not LLTs for 1/p.

**What is novel here (small):**
1. A two-sided asymptotic with a **Gaussian** main term for **0/1 subsets of a dyadic prime range**, with an
   explicit uniform relative error 14/N and fully explicit δ₀, Y₀. GTZ is asymptotic with o(·) and a
   non-Gaussian g over all primes. KMS is a lower bound.
2. The dyadic restriction improves the bad-prime count from log t/log log t to log t/log Y. That is why the
   scale is (Y/log Y)^{1/3} = N^{1/3} rather than (N/log²N)^{1/3} as in GTZ (k = 1).
3. The one-sided-randomness Corollary B for #307 frames, and the quantified gap of §5.

## 7. What this does NOT prove, and the exact obstacle

- Nothing about existence or non-existence of #307 solutions. The theorem stops at δ₀ ≈ e^{−0.084N^{1/3}}, and an
  exact solution needs δ < e^{−Y/4}.
- Nothing at sizes reachable by computation: Y₀ ≈ 3·10⁸. The toy run in `sanity.py` (Y = 60, N = 13) has a
  vacuous bound.
- Nothing about the bulk of #307 mass. Solutions need the ~59 smallest primes. Corollary B treats those as a
  fixed base and randomizes only a dyadic tail. The heavy, non-Gaussian small-prime part (the tilted
  measure of the heuristic constant) is not covered.
- **Obstacle to a better δ₀ (exact):** Step 5 needs, for frequencies h ≤ T, that a positive proportion of
  p ∈ (Y, 2Y] have ‖h/p‖ ≥ η₀ with η₀ an absolute constant. Lemma 2 only bounds the number of primes
  dividing some integer in [h − 2ηY, h + 2ηY] by (#integers)·(log h/log Y). That forces η ≍ 1/log T and caps
  log T at ≍ N^{1/3}. Pushing to log T ≍ N, the true ceiling of any sup-norm Fourier method, would need an
  upper bound for the Bohr set {h ≤ T : ‖h/p‖ < η ∀p ∈ G}, |G| ≥ N/2, of the form T·(Cη)^{|G|}, valid for
  short ranges T ≪ ∏G. The frequencies 1/p are dissociated, so Rudin-type moment bounds give this when
  averaging over all of ℤ/∏G, but not over h ≤ e^{cN}. By Dirichlet, such h do exist once T ≥ η^{−|G|}, so
  log T ≈ N log(1/η) is a hard limit. L² (mean-square) bounds cannot replace the sup bound: they lose a factor
  ≈ √(Tσ) (checked in the derivation, not written up).
- Even with that improvement, §5 shows that the distributional route ends at 2^{−N}, which is far above
  1/M ≈ e^{−Y/2}. The #307 barrier is the integrality event (`../../sieve-barrier/NOTE.md`), not a failure of equidistribution.

## Files
- `PROOF.md` (this file); `sanity.py` (numeric checks: constants 9.5746 and 830.02, the cosine bound on a grid,
  (E3) for Y ≤ 10⁷, the Y₀ threshold, δ₀ values, Lemma 2 on random and adversarial h, and a toy distribution).
  Run with `python3 sanity.py` (Python 3 with numpy).
