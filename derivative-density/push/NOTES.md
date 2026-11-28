# Upper density, n′ prime, and two steps of the derivative frame

Date 2026-11-28. Labels as in ../extend/EXTEND.md: [PROVED] means every step was checked by hand here;
[PROVED mod X] means it uses a literature theorem X exactly as stated there; [SKETCH]; [HEUR]; [NUM].
Notation: n = m·p with p = P⁺(n), z = n′ = m′p + m, gcd(m, m′) = 1 for squarefree m.
S(X) = #{n ≤ X : μ²(n) = μ²(n′) = 1}. c = Π_ℓ(1 − 2/ℓ² + 1/ℓ³) = 0.4282495.
Scripts: `triple.c` (smallest-prime-factor table; X ≤ 1e8), `pcount.c` (segmented; X ≤ 2e9). Output: `run_triple_1e8.txt`,
`run_pcount_2e9.txt`. The review is `../../reviews/derivative-density-push/REVIEW.md`.

## 0. Results in one screen
| # | statement | status |
|---|---|---|
| U | **limsup S(X)/X ≤ c.** The proved bracket is now **[c·log 2, c] = [0.2968, 0.4282]**, so S(X) ~ cX ⇔ liminf S/X ≥ c | [PROVED mod Halász] |
| P1 | P(X) := #{n ≤ X : n′ prime} ~ **X/log X** (constant exactly 1, the same as π(X)), and pointwise the peeled HL formula P ≈ H | [HEUR]; P/H = 1.0004 at 1e8, 1.0003 at 1e9 |
| P2 | #{n ≤ X : μ²(n) = μ²(n′) = 1, **Ω(n′) ≤ 4**} ≫ X/log X | [PROVED mod Bombieri–Vinogradov + linear sieve] |
| P3 | #{n ≤ X : Ω(n′) ≤ 2} ≫ X/log² X (n = 2p, n′ = p + 2) | [PROVED mod Chen] |
| P3′ | Ω(n′) ≤ 3 ≫ X/log X (Richert weights); Ω(n′) ≤ 2 ≫ X/log X (Chen uniform in m ≤ X^δ) | [SKETCH] / [OPEN, plausible] |
| P4 | P(X) ≪ X (log log X)²/log X; also P(X) = o(X) by U's fixed-level sieve | [PROVED], elementary |
| F3 | #{n ≤ X : n, n′, n″ squarefree} ~ c₃X, **c₃ = Π_ℓ(1 − 3/ℓ² + 2/ℓ³) = 0.2867475**, secondary term ≈ −0.71·X/log X | [HEUR]; [NUM] to 1e8 |
| F3′ | 2-adic lemma: for odd squarefree n, n′ ≡ ω(n) + 2·1[ω(n) even, n ≡ 3 (4)] (mod 4). It explains the slow 2-adic convergence of n″ | [PROVED]; checked to 2·10⁵ |
| F3″ | any positive lower density for the triple: **not reached**; the upper bound is only T ≤ S ≤ (c+o(1))X | analysis |

---

## 1. Upper bound: Theorem U

**Theorem U.** limsup_{X→∞} S(X)/X ≤ c = Π_ℓ(1 − 2/ℓ² + 1/ℓ³) = 0.4282495.

Combined with the refereed lower bound c·log 2 (EXTEND C′), we get **0.2968 ≤ liminf S/X ≤ limsup S/X ≤ 0.4282**.
The earlier proved upper end was 0.4834 (θ > 1/2) and the sketch-level one 0.4370. The full asymptotic S ~ cX is
now *equivalent* to the lower bound liminf ≥ c, and so to controlling the large-d tail (the collision / single-AP
wall of EXTEND §3 and AVERAGE §4). The upper half needs no tail at all.

*Proof.*
1. **Local reduction.** Let n be squarefree and ℓ prime. If ℓ | n then ℓ ∤ n′, since gcd(n, n′) = 1. If ℓ ∤ n,
   then n is a unit mod ℓ² and n′ = n·Σ_{p|n} 1/p ≡ n·Σ_{p|n} p̄ (mod ℓ²). So ℓ² | n′ ⇔ Σ_{p|n} p̄ ≡ 0 (mod ℓ²).
2. **Truncation.** Fix L and put R = Π_{ℓ≤L} ℓ. Then S(X) ≤ N_L(X) := #{n ≤ X sqfree : ℓ² ∤ n′ for all ℓ ≤ L}.
3. **Decomposition.** Write n = d·k with d = gcd(n, R) and (k, R) = 1. For ℓ ∤ d the condition reads
   Σ_{p|k} p̄ ≢ −a_ℓ(d) (mod ℓ²), with a_ℓ(d) = Σ_{p|d} p̄. For ℓ | d there is no condition. So
   N_L(X) = Σ_{d|R} #{k ≤ X/d : μ²(k) = 1, (k,R) = 1, V_d(k) ∉ F_d}, where V_d(k) = (Σ_{p|k} p̄ mod ℓ²)_{ℓ≤L, ℓ∤d}
   lies in G_d = Π_{ℓ∤d} ℤ/ℓ², and F_d forbids one value per coordinate.
4. **Equidistribution of V_d(k) on G_d.** Expand 1[V_d(k) = v] in additive characters t ∈ G_d. Each term is
   Σ_{k≤y} f_t(k) with f_t(k) = μ²(k)1[(k,R)=1] Π_{p|k} e(Σ_ℓ t_ℓ p̄/ℓ²). This is multiplicative with |f_t| ≤ 1,
   and f_t(p) depends only on p mod Q = Π ℓ².
   - By CRT and Ramanujan sums, its mean over reduced classes is λ(t) = Π_{ℓ: t_ℓ≠0} c_{ℓ²}(t_ℓ)/φ(ℓ²).
   - c_{ℓ²}(t)/φ(ℓ²) equals 1 if ℓ² | t, −1/(ℓ−1) if ℓ ∥ t, and 0 if ℓ ∤ t. So for t ≠ 0, λ(t) ∈ {0} ∪
     {±Π 1/(ℓᵢ−1)}, and λ(t) = 1 never occurs.
   - The case |λ| = 1 is only t = (t₂ = 2, all other coordinates 0), which gives f_t = μ·1[(k,R)=1]. Its mean is
     o(1) by the PNT.
   - For every other t ≠ 0, write f_t(p) = Σ_χ b_χ χ(p) (mod Q) with b_{χ₀} = λ(t), |λ| ≤ 1/2. Then
     Σ_{p≤x}(1 − Re f_t(p)p^{−iτ})/p ≥ (1 − |λ|)·log log x − O_Q(1) for |τ| ≤ log x, because the nonprincipal χ
     contribute O_Q(log log(|τ|+3)). Halász then gives Σ_{k≤y} f_t(k) = o(y).
   - (EXTEND/REVIEW verified the same mechanism for mod-ℓ characters on m′.)
   - Hence #{k ≤ y : …, V_d(k) = v} = |G_d|^{−1}·#{k ≤ y sqfree, (k,R)=1} + o(y), with
     #{k ≤ y sqfree, (k,R)=1} ~ (6/π²)y Π_{ℓ|R} ℓ/(ℓ+1).
5. **Assembly.** The allowed share of G_d is Π_{ℓ∤d}(1 − 1/ℓ²). Summing over d | R with weight 1/d:
   N_L(X) ~ (6/π²)X Π_{ℓ≤L} (ℓ/(ℓ+1))·(1/ℓ + 1 − 1/ℓ²) = (6/π²)X Π_{ℓ≤L}(1 − 1/(ℓ(ℓ+1))).
6. **Limit.** (1 − 1/ℓ²)(1 − 1/(ℓ(ℓ+1))) = 1 − 2/ℓ² + 1/ℓ³. Algebra: 1/(ℓ(ℓ+1)) − 1/(ℓ³(ℓ+1)) = (ℓ−1)/ℓ³. So
   limsup S/X ≤ (6/π²)Π_{ℓ≤L}(…) for every L, and letting L → ∞ gives c. ∎

*Remarks.*
- The same computation is the rigorous version of EXTEND §4's heuristic, at every fixed level L. Explicitly:
  **for each fixed L, the density of {n sqfree : ℓ² ∤ n′ ∀ℓ ≤ L} exists and equals (6/π²)Π_{ℓ≤L}(1 − 1/(ℓ(ℓ+1))).**
- The rate is only a log power. For example λ = +1/2 at (t₂ = 2, t₃ = 3) gives (log X)^{−1/2}. That is consistent
  with S(10⁹)/10⁹ = 0.4365 > c: the inequality is asymptotic.
- A direct upper sieve on "ℓ² ∤ n′ for small ℓ" needs only fixed moduli. So unlike the lower bound it never meets
  the large-d tail. This is why the upper bound is c exactly and not c + (6/π²)ρ(1/θ).

## 2. n′ prime

Facts.
- n′ prime ⇒ n squarefree composite. If p² | n then p | n′, and n prime gives n′ = 1.
- With n = mp: n′ = m′p + m. If 2 ∤ mm′, then n′ is even.
- n = 2p gives n′ = p + 2. So twin primes ⊂ {n′ prime}, and **even infinitude is open**: it contains the twin
  prime problem, and no free variable that removes the parity obstruction is known to us.
- OEIS: A157037 ("numbers with prime arithmetic derivative"; Hasler's comment notes the twin-prime subsequence;
  Karttunen's comment notes that all terms are squarefree). It has **no density or asymptotic** (fetched 2026-11-28).

### 2.1 Heuristic P1 [HEUR]
- **Peeled Hardy–Littlewood.** For fixed m, p and m′p + m are a pair of linear forms in the prime p. Its local
  factor at ℓ is ν(ℓ) = 1 if ℓ | mm′, and 2 otherwise. So
  #{p ∈ (P⁺(m), X/m] : m′p + m prime} ≈ 𝔖(m) Σ_p 1/log(m′p+m), with
  **𝔖(m) = 2C₂·1[2 | mm′]·Π_{ℓ|mm′, ℓ>2}(ℓ−1)/(ℓ−2)**, C₂ = 0.6601618. Define H(X) = Σ_{n=mp sqfree composite} 𝔖(m)/log n′.
- **Constant.** By Theorem B's mechanism, P(ℓ | mm′) = 2/(ℓ+1) over squarefree m. The mean local factor is then
  (2/(ℓ+1))·ℓ/(ℓ−1) + ((ℓ−1)/(ℓ+1))·ℓ(ℓ−2)/(ℓ−1)² = ℓ²/(ℓ²−1), and for ℓ = 2 it is (2/3)·2 = 4/3. So E𝔖 = ζ(2),
  which exactly cancels the squarefree density 6/π². Hence **P(X) ~ Σ_{n≤X} 1/log n′ ~ X/log X**.
- The same constant comes from the global model: P(ℓ ∤ n′ | n sqfree) = ℓ/(ℓ+1), and its ratio to 1 − 1/ℓ is
  1/(1 − 1/ℓ²). The two routes agree.

### 2.2 Numerics [NUM]
| X | P(X) | P/(X/log X) | P/H (exact 𝔖) | P/H (𝔖 truncated at ℓ ≤ 97, ×1.0007) | even n share |
|---|---|---|---|---|---|
| 10⁵ | 8,534 | 0.9825 | 1.0107 | – | 0.571 |
| 10⁶ | 72,754 | 1.0051 | 1.00090 | 1.00076 | 0.546 |
| 10⁷ | 635,016 | 1.0235 | 1.00085 | 1.00090 | 0.530 |
| 10⁸ | 5,613,798 | 1.0341 | **1.00039** | 1.00060 | 0.520 |
| 3·10⁸ | 15,946,066 | 1.0375 | – | 1.00043 | 0.516 |
| 10⁹ | 50,219,422 | 1.0407 | – | 1.00050 (≈1.0003 exact) | 0.512 |
| 2·10⁹ | 97,323,382 | 1.0422 | – | 1.00047 | 0.510 |

- The peeled HL formula matches to 3–4·10⁻⁴ at 10⁸–10⁹. It is the analogue of EXTEND's pointwise-verified peeled
  frame-1 formula.
- P/(X/log X) drifts up, as for π(X)/(X/log X). Between the two, P(10⁹) lies between X/log X and Σ1/log n
  (= li-type, 5.08·10⁷).
- The finite-range corrections come from log n′ = log n + log σ(n), with σ typically about 0.37, and from local
  factors that converge at log-power rate. Conjecture: P(X) = (X/log X)(1 + c′/log X + …) with c′ not yet stable
  (0.38 → 0.63 → 0.75 for 10⁷ → 10⁸ → 10⁹).

### 2.3 Theorem P2: Ω(n′) ≤ 4 [PROVED mod BV + linear sieve]
**Claim.** For a small fixed δ (δ = 0.1 works): #{n ≤ X : μ²(n) = μ²(n′) = 1, Ω(n′) ≤ 4, n = mp with m ≤ X^δ even}
≫ X/log X.

*Proof.*
1. **Setup.** Take m ≤ X^δ even squarefree and x = X/m. Let A_m = {m′p + m : x/2 < p ≤ x}.
   - Elements are odd, since m′ is odd.
   - They are coprime to mm′: if ℓ | m then the element ≡ m′p ≢ 0, and if ℓ | m′ then it ≡ m ≢ 0.
   - Sieve by 𝒫_m = {3 ≤ ℓ < z : ℓ ∤ mm′}. For squarefree d | P(z), |A_{m,d}| = #{p ∈ (x/2, x] : p ≡ −m·m̄′ (d)}
     = |A_m|/φ(d) + r_d. So g(ℓ) = 1/(ℓ−1), which is dimension 1 and satisfies the usual Mertens-type condition
     uniformly in m.
2. **Remainders.** With D = x^{1/2}(log x)^{−B}, Bombieri–Vinogradov (maximal over residues) gives
   Σ_{d<D} |r_d| ≪ x(log x)^{−A}, uniformly in m since x ≥ X^{1−δ}. The sum over m ≤ X^δ is ≪ X(log X)^{1−A}.
3. **Lower bound.** By the Jurkat–Richert/Iwaniec linear sieve, S(A_m, 𝒫_m, z) ≥ |A_m|V_m(z)(f(s) − o(1)) − Σ|r_d|,
   with s = log D/log z = 2.01, f(2.01) > 0, and V_m(z) ≥ Π_{3≤ℓ<z}(1 − 1/(ℓ−1)) ≫ 1/log z. So each m contributes
   ≫ x/log² X uniformly. Summing over even squarefree m ≤ X^δ (Σ 1/m ≫ δ log X) gives ≫ δX/log X.
4. **Ω bound.** Survivors have all prime factors ≥ z = D^{1/2.01} ≥ X^{(1−δ)/4.02 − ε}, and size ≤ (1+σ(m))X ≤
   X^{1+o(1)}. So Ω ≤ 4.02/(1−δ) + o(1) < 5 for δ ≤ 0.1.
5. **Distinct, squarefree n.** n = mp ≤ X is squarefree (p > x/2 > m), and the pairs (m,p) give distinct n.
6. **Squarefree n′.** Survivors with q² | n′ for some q ≥ z number ≤ Σ_{z≤q≤√(2X log log X)} (x/q² + 1) ≪ x/z + X^{1/2+o(1)}
   per m. That is ≪ X^{1/2+δ+o(1)} = o(X/log X) in total. ∎
- What was not re-derived: the linear-sieve theorem and BV themselves, used as stated (Opera de Cribro Thm 11.13 /
  HR Ch. 8; BV maximal form).

### 2.4 P3, P3′, P4
- **P3 [PROVED mod Chen 1973].** n = 2p gives n′ = p + 2. Chen gives #{p ≤ X/2 : p + 2 = P₂} ≫ X/log² X.
- **P3′ [SKETCH].**
  - Richert's weighted sieve (HR Ch. 9) with relative level 1/2 − O(δ) should upgrade P2 to Ω ≤ 3, exactly as for
    p + 2 = P₃. The strict margin at level 1/2 makes small δ harmless, but the weighted-sieve inequality was not
    rechecked.
  - Ω(n′) ≤ 2 with ≫ X/log X needs Chen's theorem for m′p + m **uniformly in m ≤ X^δ**, including the switching
    step. That is plausible but not checked.
- **P4 [PROVED, elementary].** P(X) ≪ X(log log X)²/log X.
  - Choose y = X^{1/u} with u = 2 log log X. Then Ψ(X, y) ≪ Xe^{−u/2} = X/log X by Rankin.
  - Primes p ∈ (y, z) with z = x^{1/10} below are not covered by the sieve; they are harmless, since p¹⁰ ≤ X/m forces n ≤ X/p⁹ and Σ_{p>y} X/p⁹ is negligible.
  - For n = mp with p > y, put x = X/m and z = x^{1/10}. Run a Selberg upper sieve on k ≤ x, sifting k by all
    ℓ < z and m′k + m by w ≤ ℓ < z, where w = (log X)^{1/2}. The remainders are trivial (≤ 3^{ω(d)}), and the level
    is z² < x^{1/4}. This gives ≪ x·log w/(log x)²·Π_{ℓ|mm′, ℓ≥w}(1+2/ℓ).
  - mm′ ≤ X² has ≤ 4 log X/log log X prime factors ≥ w, so that product is ≤ 4 + o(1) uniformly.
  - Σ_{m≤X/y} 1/(m log²(X/m)) ≤ 1/log y = u/log X.
  - Total: ≪ X·u·log log X/log X.
  - The extra (log log X)² comes from (i) dropping small sieve primes, because the mean of m′/φ(m′) is not known
    uniformly, and (ii) the smooth tail. Removing it needs the equidistribution of m′ mod d uniformly for
    d ≤ X^{o(1)}, which the peel gives only when P⁺(m) is large. **P(X) ≪ X/log X itself is not proved here.**
  - Theorem U's fixed-level argument gives the cleaner P(X) ≤ (6/π²)Π_{ℓ≤L} ℓ/(ℓ+1)·X(1+o(1)) for every L, so
    P(X) = o(X).

## 3. Two steps: n, n′, n″ squarefree

### 3.1 Heuristic constant [HEUR]
- **Model.** For each ℓ, run a two-state chain on "ℓ ∥ x" (A) versus "ℓ ∤ x" (B), restricted to ℓ² ∤ x.
  - From A, the next value has ℓ ∤ x′ (coprimality).
  - From B, x′ ≡ x·Σ_{q|x} q̄ is uniform mod ℓ²: P(ℓ²|x′) = 1/ℓ², P(ℓ∥x′) = 1/ℓ − 1/ℓ², P(ℓ∤x′) = 1 − 1/ℓ.
  - Start: (A, B) = ((ℓ−1)/ℓ², (ℓ−1)/ℓ). The transition is A′ = B(ℓ−1)/ℓ², B′ = A + B(ℓ−1)/ℓ.
- **Masses.** Step 1: (ℓ−1)²/ℓ³ + (ℓ−1)/ℓ = 1 − 2/ℓ² + 1/ℓ³, which recovers c. Step 2:
  (ℓ−1)²/ℓ³ + (ℓ−1)²(ℓ+1)/ℓ³ = (ℓ−1)²(ℓ+2)/ℓ³ = **1 − 3/ℓ² + 2/ℓ³**.
- **Conjecture F3.** T(X) := #{n ≤ X : μ²(n) = μ²(n′) = μ²(n″) = 1} ~ c₃X, with **c₃ = Π_ℓ(1 − 3/ℓ² + 2/ℓ³) =
  0.2867474**. The ℓ = 2 factor is 1/2. Primes are excluded, since n″ = 0.
- **Conditional local prediction.** P(ℓ² | n″ | n, n′ squarefree) = 1/(ℓ² + ℓ − 1).

### 3.2 Numerics [NUM, `run_triple_1e8.txt`]
**Convention caveat.** For prime n one has n′ = 1 and n″ = 0, which is not squarefree; for n′ prime one has n″ = 1. The convention for these
cases is not yet fixed, and counts under different conventions differ by about π(X) and are not comparable. The table below uses the
convention that n must be composite with n″ ≥ 1 squarefree; no numeric density is claimed from it.

| X | T(X) | T/X | (T/X − c₃)·log X |
|---|---|---|---|
| 10⁵ | 22,972 | 0.22972 | −0.657 |
| 10⁶ | 234,867 | 0.23487 | −0.717 |
| 10⁷ | 2,413,903 | 0.24139 | −0.731 |
| 10⁸ | 24,808,081 | 0.24808 | −0.712 |

- The secondary term is flat at about −0.71·X/log X, just as frame-1 was flat at +0.17. That supports c₃ as the
  limit, with T/X climbing slowly.
- A free fit a + b/log X on 10⁷ and 10⁸ gives a = 0.295, which is consistent with c₃ = 0.2867 within the
  log-power drift seen for c in EXTEND/AVERAGE (fits there gave 0.4295–0.4316 for c = 0.4282).
- **Local factors at 10⁸.**
  - P(25 | n″) = 0.0351 against the model 1/29 = 0.0345.
  - P(49 | n″) = 0.0165 against 1/55 = 0.0182 (approached from below, as in frame-1).
  - P(9 | n″) = 0.109 against 1/11 = 0.091.
  - P(4 | n″ | n′ odd) = 0.333 → 0.324 → 0.311 (10⁶ → 10⁸) against 1/4.
- At ℓ = 3 the conditional frequency of 9 | n″ does not move between 10⁷ and 10⁸ (0.1336, 0.1334, against the model 1/9), so the ℓ = 3 local factor has not converged.
- The 3-adic and 2-adic excesses come from few-step random walks: ω(n′) ≈ 3. For example, with ω = 2,
  P(Σq̄ ≡ 0 mod 9) = 1/6, not 1/9.

### 3.3 The 2-adic lemma F3′ [PROVED]
**Lemma.** Let n be odd squarefree with ω(n) = k, and let b = #{p | n : p ≡ 3 (4)}. Then
n′ ≡ (−1)^b(k − 2b) (mod 4). That is, n′ ≡ k if k is odd, and n′ ≡ k + 2·1[n ≡ 3 (4)] if k is even.

*Proof.* Mod 4 each prime factor is ±1 and is its own inverse, so n′ = nΣ1/p ≡ (Π εᵢ)(Σ εᵢ) = (−1)^b(k − 2b).
- If b is even, 2b ≡ 0 (mod 4), so n′ ≡ k.
- If b is odd, n′ ≡ 2b − k ≡ 2 − k. This is ≡ k when k is odd, and k + 2 when k is even. ∎
- Checked for all odd squarefree n < 2·10⁵.

**Consequence.**
- Applied to n′ (odd and squarefree): 4 | n″ ⇔ ω(n′) is even and n′ ≡ (−1)^{ω(n′)/2} (mod 4). So the 2-adic factor
  of frame-2 is governed by **ω(n) mod 4 and ω(n′) mod 4**, which equidistribute only at rate (log X)^{−1}
  (Σ i^{ω(n)} ≍ x(log x)^{i−1}).
- Frame-1 needs only (n mod 4, ω(n) mod 2), which equidistribute fast. That is why P(4 | n′) = 1/6 already holds
  at 10⁹ (EXTEND) while P(4 | n″ | n′ odd) is still 0.31 at 10⁸.
- If c₃ is right, its 2-adic factor is reached very slowly.

### 3.4 Provability [analysis]
- **Upper.** T ≤ S ≤ (c+o(1))X by Theorem U. Theorem U's method does *not* extend: the conditions at n″ depend on
  Σ_{q|n′} q̄, which is a function of the factorization of n′, not a multiplicative function of n.
- **Lower: not reached.** n″ = (m′p + m)′ is not linear in p.
  - The trick iterates only if n′ = s·r with s small and r prime, which is twin-prime-type.
  - Sieve-rough n′ (P2) does not control n″ = e_{k−1}(primes of n′).
  - n′ prime gives n″ = 1, so T(X) ≥ P(X), but no lower bound for P(X) is known.
- **Pigeonhole observation (conditional, not pursued).** Put A = {k : μ²(k) = μ²(k′) = 1}.
  Then T(X) ≥ |F′ ∩ A| for any F ⊂ A ∩ [1,X]. If F′ ⊂ [1, X/2] and |F′| > (6/π² − c·log 2)X/2 = 0.156X, the
  intersection is forced to have positive density. |F′| ≥ |F|²/E(F) needs a collision-energy bound E(F) ≪ |F|,
  which is the collision-energy question of `../collision/NOTES.md`, and m prime (Goldbach collisions) must be excluded. So "T ≫ X" ⇐ a collision bound plus a
  σ-restricted Theorem 1. Whether the σ ≤ 1/2 share is large enough was not computed.

## 4. Novelty (hedged)
- **Checked:**
  - OEIS A157037 (n′ prime) and A328393 (n′ squarefree) have no density statements.
  - The review (`../../reviews/derivative-density/REVIEW.md` §4) records the arithmetic-derivative literature (Ufnarovski–Åhlander, Barbeau, Kovič, HMT, Pasten):
    no density of squarefree n′ and no count of prime n′.
  - Bonfioli's .tex was grepped for prime/twin/density/Bateman. He mentions Bateman–Horn only as inapplicable to
    #307 and has no count of n′ prime and no upper density.
  - One web search (2026-11-28) found nothing on prime values of n′ or a Chen-type result for it.
- **Not reached:** MathSciNet/zbMATH, the full texts of Haukkanen–Merikoski–Tossavainen and Kovič, and the
  Balzarotti–Lava book.
- **Likely new as stated:**
  - Theorem U and the resulting sharp bracket [c·log 2, c];
  - the constant-1 conjecture P(X) ~ X/log X, with the peeled HL formula verified to 3·10⁻⁴;
  - P2 (Ω(n′) ≤ 4 ≫ X/log X);
  - c₃ = Π(1 − 3/ℓ² + 2/ℓ³) and the 2-adic lemma.
- The methods are classical: Halász at fixed modulus, BV plus the linear sieve, Selberg's upper sieve, Chen.
  Present this as "not found in the literature".

Sources: https://oeis.org/A157037 (fetched 2026-11-28).
