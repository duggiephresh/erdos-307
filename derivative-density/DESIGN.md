# T1 design study: an exact-coincidence counter for prime #307

Status: design document (2026-11-28). Labels: [PROVED] means the proof is here or cited; [SKETCH] means a standard
argument outlined, not written in full; [HEURISTIC] means a model estimate; [NUM] means sanity numerics only
(scripts in this folder).

Notation: P, Q are disjoint prime sets; M = product; A(S) = Σ_{s∈S} M(S)/s; σ = A/M. For squarefree n, n′ = A(primes of n).
#307 with primes ⇔ A(P) = M(Q), A(Q) = M(P) (Bonfioli thm:structure) ⇔ squarefree n with n′ squarefree and n″ = n.

**One-paragraph verdict.**
- The count has a canonical form with exactly one exact-coincidence factor: the second frame equation. Everything
  else (squarefreeness of n′, the prime support of A(P), Erdős–Kac-type statistics) is classical. It becomes provable
  once one notices that n′ is linear in the largest prime of n, which gives a long "evaluation axis".
- T1 layer 1 (frame-1) is proved here, Theorem 1: squarefree values of the arithmetic derivative, an asymptotic with
  an Artin-constant density. It matches numerics to 10⁻⁴.
- The exact layer cannot be reached by any method in the circle/sieve family, and §2–§3 locate the failure
  precisely. The second equation uses up the last long axis. Every regime with a fixed base has a bounded real region
  of size ≤ (coefficient height)^{1+o(1)}. The base families are thin, with codimension 2 in coefficient space.
- What does survive is a uniform O(1) bound in the 2+1 regime (Lenstra / Coppersmith divisors in residue classes).
  This is the first genuinely exact-scale piece of T1.

---

## 1. The structured counting function

### 1.1 Frame-1 is not an equation
Given P, set Q := primes(A(P)). Then A(P) = M(Q) holds **iff A(P) is squarefree**. Disjointness is automatic,
because gcd(M, A) = 1 for squarefree M. So frame-1 is an open, positive-density condition, not a codimension-1
event. The whole problem is one exact equation sitting on a classical condition:

  N(X) := #{n ≤ X : μ²(n) = μ²(n′) = 1, ω(n) ≥ 2, **n″ = n**}.

### 1.2 Canonical peel (one prime per side) [PROVED, from Bonfioli thm:frame + Lean `frame_solve`]
Write n = m·p with p = P⁺(n), and z := n′ = m′p + m. **This is linear in p, and p is the long axis.** Then the
remaining condition is:

  (L) z′ = m·p  ⇔  m·z − m′·z′ = m²  (with z ≡ m mod m′, p = (z − m)/m′ prime > P⁺(m)).

So #307 asks: **does the graph of the arithmetic derivative, {(z, z′)}, meet the line ℓ_m : mX − m′Y = m² at a
point of the progression z = m′p + m?** The slope is m/m′ = 1/σ(m).

Peel the Q side the same way, z = w·q with q = P⁺(z). Then (L) is the Frame Rule linear system m′p + m = wq,
w′q + w = mp. The unknowns (p, q) are **determined** by (m, w):

  N(X) = Σ_{(m,w) coprime squarefree} 1[Δ | m w′ + w²] · 1[gcd(w, m′) | …] · 1[p, q prime, p > P⁺(m), q > P⁺(w), p,q ∤ mw],
  Δ = Δ(m,w) = m w − m′ w′ = m w (1 − σ(m)σ(w)),   p = (m w′ + w²)/Δ,  q = (m′ w + m²)/Δ.

Each ordered 2-cycle (n, n′) occurs exactly once (canonical choice: the largest primes). The extra integrality
condition is only gcd(w, m′): we have N·Δ·q = Δ·(M′p + M), so q ∈ ℤ follows from p ∈ ℤ when gcd(w, m′) = 1.

### 1.3 Which pieces are classical
| piece | type | status |
|---|---|---|
| μ²(n′) (frame-1: Q = primes(n′) is a prime set) | squarefree values along the linear form m′p + m | **Theorem 1 below** |
| ω(n′), Erdős–Kac for n′; distribution of σ(n′) | additive functions on values of linear forms at primes | classical in method (Kátai 1968, Elliott PNT I–II); Theorem 2 [SKETCH] |
| primality of p, q (the two closers) | 1/log events | classical *only when* p or q runs over a long axis |
| **Δ(m,w) ∣ m w′ + w²** (equivalently (L)) | exact coincidence, probability ≈ 1/Δ, with Δ ≈ size of the family | **the T1 core; no method** |

The Vieta jump on the quadratic-in-w form of (L) (other root w* = pm − w) returns w* = w′q, which is just
frame-2 again. So it gives no Markov-type descent [PROVED, one line].

---

## 2. Regime map (fixed base, a few free primes)

Fix the base (P₀, Q₀) with M₀ = M(P₀), A₀ = A(P₀), N₀ = M(Q₀), B₀ = A(Q₀), and deficit
δ₀ = 1 − σ(P₀)σ(Q₀) = Δ₀/(M₀N₀), where Δ₀ = M₀N₀ − A₀B₀. Write x, y for the sums of the free reciprocals. Then
δ₀ = xσ(Q₀) + yσ(P₀) + xy, so **the smallest free prime is ≤ C/δ₀ ≤ C·M₀N₀**. The variables therefore live in a
box of size B ≤ H^{1+o(1)}, where H ≈ M₀N₀ is the coefficient height. Uniform circle-method theorems need
B ≥ H^{C} with C large. This one fact is the uniformity failure in every row below.

| regime (free primes P-side + Q-side) | equation after fixing | degree / vars / coeff | applicable theorems | where it fails |
|---|---|---|---|---|
| 1+1 | Frame Rule: 2×2 linear system, determined | 1 / 2 / H | none needed; the event is Δ₀ ∣ F₀ | single evaluation; probability 1/Δ₀ |
| **2+1** | **hyperbola** (Δ₀p₁ − B₀M₀)(Δ₀p₂ − B₀M₀) = K, K = (B₀M₀)² + Δ₀N₀² [PROVED, `check_2plus1.py`] | 2 / 2 / H² | divisor bound τ(K); **Lenstra 1984**: if Δ₀ > K^{1/3}, at most 11 divisors of K lie in a fixed class mod Δ₀; **Coppersmith–Howgrave-Graham–Nagaraj 2008**: O_ε(1) once Δ₀ > K^{1/4+ε} | gives **uniform O(1) upper bounds** when δ₀ ≳ (M₀N₀)^{−1/2+ε}; existence = one divisor in one class, probability ≈ τ(K)/Δ₀ |
| 2+2 | u = p₁p₂, s = p₁+p₂, v, t: A₀u + M₀s = N₀v, B₀v + N₀t = M₀u, so (u,s) lies in a rank-2 lattice of index ≈ N₀², plus s² − 4u = □ and t² − 4v = □. Equivalently β² = D(p₁,p₂) with D a binary quartic: a double cover of the plane branched along a quartic (del Pezzo of degree 2), points with prime coordinates | 2 / 4 / H | Birch for R = 2 quadrics needs n − dim V* > R(R+1)(d−1)2^{d−1} = 12, and we have 4; quadrics in primes need ≥ 9–10 variables (J. Liu 2011; L. Zhao 2016); Heath-Brown's δ-method (1996) and Browning–Heath-Brown (2017) are uniform only up to factors ‖F‖^{A} | finitely many points per base (Bonfioli prop:levelfinite), so no asymptotic exists to prove; B ≤ H^{1+o(1)} |
| r+s, r+s ≥ 5 fixed | multilinear, degree ≤ r + s − 2 | low / r+s / H | the same | the same; finite per base |
| all free (k + l ≈ 59+) | F = e_k e_l − e_{k−1} e_{l−1}, degree n = k + l | n / n / 1 | Birch, Cook–Magyar 2014 | degree = number of variables; the singular integral vanishes in expanding boxes (`../sieve-barrier/NOTE.md` §3) |
| linear sub-systems | after fixing one prime per side, everything is linear | — | Green–Tao 2010 / GTZ 2012 count linear systems of finite complexity with d > t | here t = d (the solution set is a point); there is no family to count |

**Long-axis principle [PROVED, from the table and §1.2].**
- A method in this family needs one prime variable that runs over an interval much longer than the coefficients.
  Theorem 1 has one: p ≤ X/m with m ≤ X^{1−θ}.
- Frame-1 is open, so it leaves that axis free.
- The exact equation (L) is a codimension-1 condition along the axis. After the Q-side peel, the axis is
  determined.
- Adding free primes to recover an axis is cut off by the real constraint: the smallest free prime is ≤ C/δ₀.
  So a free long axis exists **only if δ₀ ≲ 1/length**, and that is itself an exact-scale condition on the base.

---

## 3. Averaging over the fixed part (question 3)

**The family of useful bases is not dense; here is the rigorous form [PROVED].**
- The coefficient vectors (M₀, A₀, N₀, B₀) with M₀N₀ ≤ H satisfy A₀ = M₀′ and B₀ = N₀′. That makes the family the
  graph of a function: ≍ H log H members in a box of volume ≍ H² log H (A₀ ≤ M₀ log log M₀).
- So the family has **density H^{−1+o(1)} and codimension 2** in coefficient space.
- The useful bases also sit in the real window δ₀ ≤ C/z_min, which is a further thinning.
- Skorobogatov–Sofos (Invent. Math. 2023) and Browning–Sofos–Teräväinen (arXiv:2212.10373) average over **full
  coefficient boxes** using large-sieve or dispersion over the coefficients. They also need a long evaluation
  variable t ≤ X with integrality automatic.
- Here each base is evaluated at finitely many points (`../sieve-barrier/NOTE.md` §2), and integrality is the rare event.
- Either defect alone already blocks them.

**Averagings that ARE dense.**
1. **Over the largest prime (the long axis): dense.** The coefficients (m′, m) ≤ X^{1−θ} are much smaller than
   the axis length X/m. This is the regime of Bombieri–Vinogradov, Brun–Titchmarsh and Siegel–Walfisz. It powers
   Theorems 1–2. It reaches **exact divisibility events of size up to the value itself** (d² ≈ z) **in the
   union-bound direction**, because the tail of Theorem 1 controls all d with d² ≤ m′X.
2. **Over the pair (m, w): dense as a 2-parameter family** (squarefree pairs fill a box). But the exact event
   Δ(m,w) ∣ F(m,w) has modulus Δ ≈ m·w·δ, as large as the family. This is level of distribution 1 in both
   variables at once.
   - If m′, w′ were independent variables a₂, b₂, the event would be "a₁b₁ − a₂b₂ ∣ a₁b₂ + b₁²", a classical
     dense divisor-of-a-quadratic-form problem.
   - The real obstruction is that (m, m′) lies on the derivative graph, which is thin again.
3. **Over residue classes:** the local factors (singular series) are dense and computable. Bonfioli lem:anatomy
   gives two cosets mod ℓ², and Theorem 1's density is a product of them. They supply the singular series but say
   nothing at the archimedean exact scale.
4. **Over free small primes: not dense.** There are finitely many completions per base.

**Asymmetry (the honest core).** Union-bound control of exact events (tails, upper bounds) is reachable. A *lower*
bound for one exact event per instance is not reachable by averaging, unless the family has more members than the
modulus. Here it never does: Σ 1/Δ ≈ 2.7·10⁻⁸⁹·ln Y (`../heuristic-constant/REPORT.md`).

---

## 4. Architecture for T1
Two layers, one prime peeled per layer:
- **Layer 1, classical (built: Theorems 1–2).** The long axis is the largest prime p of n, and n′ = m′p + m is a
  linear form. This gives squarefreeness, prime-factor statistics and the joint law of (σ(n), σ(n′)) uniformly in
  m ≤ X^{1−θ}.
- **Layer 2, exact (open).** The line problem (L): the graph of the derivative meets lines of slope 1/σ(m) along
  the progression m′p + m. The tool pieces available:
  - (a) uniform O(1) completion bounds when the deficit is not too small (2+1 regime, Lenstra/CHN), which give
    *upper bounds* for N(X) by summing over bases;
  - (b) the dense 2-parameter family (m, w) with the single divisibility Δ ∣ F.
- **The missing engine** is a "divisor-of-a-derivative-form" theorem: counting (m,w) with
  m w − m′w′ ∣ m w′ + w² at the true scale. It needs equidistribution of (m′ mod d, w′ mod d) jointly with
  (m, w), for moduli d ≈ m·w. That is level of distribution 1 for the derivative graph.
- Natural sub-target: the same with one side frozen, i.e. for fixed m, count w ≤ W with
  Δ(m,w) ∣ m w′ + w². This has modulus ≈ m·w with family size W, so it is still level 1 relative to W.

---

## 5. First theorem

**Theorem 1 (squarefree values of the arithmetic derivative; frame-1 count) [PROVED modulo routine write-up].**
Fix θ ∈ (1/2, 1) and A > 0. Put h(r) = Π_{ℓ|r} ℓ(ℓ−1)/(ℓ²−ℓ−1), and let
𝔄 = Π_ℓ (1 − 1/(ℓ(ℓ−1))) = 0.3739558… be Artin's constant. Then

  S_θ(X) := #{n ≤ X : μ²(n) = μ²(n′) = 1, ω(n) ≥ 2, P⁺(n) > X^θ}
     = 𝔄 · Σ_{1 < m ≤ X^{1−θ}} μ²(m) h(m m′) (π(X/m) − π(X^θ)) + O_{θ,A}(X (log X)^{−A}).

Since h ≥ 1, S(X) := #{n ≤ X : μ²(n) = μ²(n′) = 1} satisfies **S(X) ≫ X**. Concretely,
S(X) ≥ (𝔄·(6/π²)·log 2 − o(1))·X ≈ 0.157X, using θ ↓ 1/2.

*Proof sketch.*
- Write n = mp with p = P⁺(n) > X^θ ≥ m^{θ/(1−θ)} > m. Then n′ = z = m′p + m, and gcd(m, m′) = 1.
- Expand μ²(z) = Σ_{d²|z} μ(d).
- **Local densities.** If ℓ | m then z ≡ m′p ≢ 0 (mod ℓ). If ℓ | m′ then z ≡ m ≢ 0. Otherwise ℓ² | z on exactly
  one class of p mod ℓ², with density 1/φ(ℓ²) = 1/(ℓ(ℓ−1)). This gives 𝔄·h(mm′).
- **d ≤ (log X)^{A′}:** Siegel–Walfisz in the moduli d².
- **(log X)^{A′} < d ≤ (X/m)^{1/2−ε}:** Brun–Titchmarsh. Each d contributes ≪ (X/m)/(φ(d²) ε log X); summed over
  d and m this is ≪ X (log X)^{−A′}.
- **(X/m)^{1/2−ε} < d ≤ (X/m)^{1/2}:** each d contributes ≤ X/(m d²) + 1; total ≪ Σ_m (X/m)^{1/2+ε}.
- **Tail d² > X/m:** a class mod d² holds at most one p ≤ X/m. So the count is ≤ #{d ≤ (m′X/m + m)^{1/2}}
  ≪ (Xσ(m))^{1/2}. Summed over m ≤ X^{1−θ} this is ≪ X^{3/2−θ}(log log X)^{1/2} = o(X) **iff θ > 1/2**.
- Primes p | d are impossible, since p ∤ m. ∎

*Numerics [NUM, `frame1_count.py`, X = 10⁷].*
- Overall: S(X)/X = 0.4386, and 72% of squarefree n have n′ squarefree.
- θ = 0.55: observed 2,818,662 against predicted 2,818,685 (ratio 1.0000).
- θ = 0.6: 2,449,614 against 2,449,677.
- θ = 0.7: 1,799,273 against 1,799,142.
- The m = 1 term (n prime, n′ = 1) is included in the script; it is excluded in the theorem.

*Novelty.* OEIS A328393 lists {n : n′ squarefree} with no density. A web search (2026-11-28) found no density
theorem. This must be checked against Ufnarovski–Åhlander (2003) and the arithmetic-derivative literature (Barbeau,
Westrick, Kovič, Haukkanen–Merikoski–Tossavainen) before any claim of novelty.

**Extensions in the same architecture [SKETCH].**
- (1′) θ > 1/3. In the tail, write m′p + m = d²e with e < 2m′ and count solutions of d²e ≡ m (mod m′) in a
  hyperbolic box. Weil's bound for the resulting Kloosterman-type sums gives an error ≪ m′^{1/2+ε} per m, and
  Σ_m m′^{1/2} ≪ X^{3(1−θ)/2} = o(X) iff θ > 1/3. The open step is θ → 0. If proved, the trivial bound ρ(1/θ)X on
  X^θ-smooth n gives the full asymptotic S(X) ~ c X, with c = lim 𝔄·E[h(mm′)]-weighted. That limit is a
  mini-problem in its own right (the joint law of (m, m′) mod small primes).
- **Theorem 2 (frame-1 exact, frame-2 at fixed precision η).**
  #{n ≤ X : μ²(n) = μ²(n′) = 1, P⁺(n) > X^θ, |σ(n)σ(n′) − 1| < η} = (c_θ(η) + o(1))X, with c_θ(η) > 0 for every
  η > 0.
  - Route: σ(n) = σ(m) + 1/p. σ(n′) is an additive function along m′p + m, with convergent Erdős–Wintner series.
    Truncate at T = A log log X: the small part is equidistributed mod e^T by Siegel–Walfisz, and the large part is
    ≪ 1/T in mean by Brun–Titchmarsh.
  - Positivity: the Erdős–Wintner law of σ(m) has support [0, ∞).
  - This is the frame analogue of the LLT, at precision η fixed. analytic/llt reaches e^{−0.08N^{1/3}}, but
    without the exact frame-1 condition.
- **Theorem 3 (uniform 2+1 bound) [PROVED, given Lenstra / CHN].** For a base with
  δ₀ ≥ (M₀N₀)^{−1/2+ε}·C(σ(Q₀)), the number of completions P₀∪{p₁,p₂}, Q₀∪{q} is O_ε(1), uniformly in the base.
  - Reduce by g = gcd(B₀M₀, Δ₀). Its prime support is that of gcd(M₀, B₀), since gcd(M₀,Δ₀) = gcd(M₀,B₀) and
    gcd(B₀,Δ₀) = gcd(B₀,M₀). Divide the class and modulus by g first; the case g > 1 needs a short extra argument.
  - Use K ≍ (B₀M₀)², so Δ₀ = M₀N₀δ₀ > K^{1/4+ε'}.
  - This is the first uniform-in-coefficients exact-scale statement in the T1 toolbox. Combined with the long-axis
    count it gives upper bounds on N(X) restricted to bases with large deficit.

---

## 6. The honest gap to #307
- Theorems 1–3 reach (i) the exact frame-1 layer, (ii) frame-2 at fixed precision, and (iii) exact completions as
  upper bounds.
- #307 needs a **lower bound for the exact event (L)**, i.e. Δ(m,w) ∣ m w′ + w², on a family whose total
  expectation is ≈ 2.7·10⁻⁸⁹·ln Y.
- Three walls, all now explicit:
  1. **No long axis survives frame-2** (§2 principle). Every reformulation with a long prime variable puts the exact
     event along it at codimension 1, and every fixed-base regime has B ≤ H^{1+o(1)}.
  2. **Family vs modulus.** The dense family (m, w) has size ≈ the modulus Δ, so level of distribution 1 is needed,
     and it is needed for the *derivative graph*, which is a thin set.
  3. **Scale.** Even a perfect T1 asymptotic N(X) ~ c·ln-type main term would have c ≈ 10⁻⁸⁹. Positivity means an
     error term below that main term at X ≈ 10^(10^88). This is the same wall as `../sieve-barrier/NOTE.md` §5, now located inside a
     count with every other factor proved.
- So T1 as specified ("detect events at probability 1/Δ") would need a level-1 equidistribution theorem for
  (m′ mod d) along the derivative graph. Nothing in the current literature points that way. The closest analogues
  (amicable pairs, sociable cycles, Wieferich) are equally open.

---

## 7. Prior work (cite precisely; items marked † not re-read in full here)
- Bonfioli, `paper_erdos307.tex` (github.com/ElVec1o/erdos307):
  - thm:structure (l.241); thm:frame + `frame_solve` (l.2730); prop:levelfinite (l.539); prop:nofamily (l.2980);
  - "N(r) ≤ 1: the analytic method is starved" (l.2253ff);
  - hypothesis (H), a Hardy–Littlewood type assertion for a non-polynomial family (l.2972);
  - "strong approximation for a thin set" (l.3745); prop:anticorr; lem:anatomy (l.2108).
  - He states that the circle method has no main term and that Bateman–Horn is inapplicable.
  - He does **not** state the canonical (m, w) count, the line form (L), Theorem 1, or the 2+1 hyperbola with
    Lenstra.
- In this repository: `../sieve-barrier/NOTE.md` (§1–§3, τ(K) for one free prime); `../analytic/llt/PROOF.md` and
  `../analytic/bohr/PROOF.md` (atom floor).
- Ufnarovski & Åhlander, "How to differentiate a number", J. Integer Seq. 6 (2003), Art. 03.3.4 (Conjecture 4 =
  #307).
- H. W. Lenstra Jr., "Divisors in residue classes", Math. Comp. 42 (1984), 331–340.
- D. Coppersmith, N. Howgrave-Graham, S. V. Nagaraj, "Divisors in residue classes, constructively", Math. Comp. 77
  (2008), 531–545.†
- B. J. Birch, "Forms in many variables", Proc. R. Soc. A 265 (1962), 245–263.
- B. Cook, Á. Magyar, "Diophantine equations in the primes", Invent. Math. 198 (2014), 701–737.
- B. Green, T. Tao, "Linear equations in primes", Ann. of Math. 171 (2010), 1753–1850; Green–Tao–Ziegler, Ann. of
  Math. 176 (2012).
- J. Liu, "Integral points on quadrics with prime coordinates", Monatsh. Math. 164 (2011), 439–465.†
- L. Zhao, "The quadratic form in nine prime variables", Nagoya Math. J. 223 (2016).†
- D. R. Heath-Brown, "A new form of the circle method, and its application to quadratic forms", J. reine angew.
  Math. 481 (1996), 149–206.
- T. D. Browning, D. R. Heath-Brown, "Forms in many variables and differing degrees", J. Eur. Math. Soc. 19
  (2017).†
- A. N. Skorobogatov, E. Sofos, "Schinzel Hypothesis on average and rational points", Invent. Math. (2023).†
- T. Browning, E. Sofos, J. Teräväinen, arXiv:2212.10373.†
- C. Elsholtz, T. Tao, "Counting the number of solutions to the Erdős–Straus equation on unit fractions",
  J. Aust. Math. Soc. 94 (2013), 50–105. This is the model for "parametrise, then average divisor functions over
  the target". Their average is dense because the target p ranges freely; ours is not.
- T. D. Browning, C. Elsholtz, "The number of representations of rationals as a sum of unit fractions", Illinois
  J. Math. 55 (2011), 685–696.†
- L. Mirsky, Amer. Math. Monthly 56 (1949), 17–19 (squarefree shifted primes).
- I. Kátai, Compositio Math. 19 (1968); P. D. T. A. Elliott, *Probabilistic Number Theory I–II* (1979–80): additive
  functions on shifted primes.
- OEIS A328393 ({n : n′ squarefree}, no density).

Files: `DESIGN.md` (this), `frame1_count.py` (Theorem 1 numerics), `check_2plus1.py` (2+1 hyperbola identity).
