# Near-misses for Erdős #307: the rung 5/16 under RH, and an unconditional rung 0.42212

Status: claims C94 and C95, both REFEREED (two independent passes each; the referees' repairs are applied in the text
below). **C94 is conditional on the Riemann Hypothesis. C95 is unconditional.** Reviews: `reviews/gap-ladder-516/`,
`reviews/gap-ladder-0421/`. Checks: `rungs2.py` (the period-2 cycle and its margins, the quadratics, the bound for μ,
and the full exponent bookkeeping with every margin; output `rungs2.out`; Python 3, standard library, about 40
seconds). See `CLAIMS.md` for the exact wording of the claims. This note continues `NOTE.md` (claims C91–C93) and
uses its notation, its §1 and its Lemma A.

## 0. Setting and statements

As in `NOTE.md` §0: P and Q are finite disjoint sets of primes, M = ∏_{p∈P} p, A/M = Σ_{p∈P} 1/p, N = ∏_{q∈Q} q,
B/N = Σ_{q∈Q} 1/q, S = MN, D = MN − AB, and

    G(τ):  for every ε > 0 there are infinitely many such (P, Q) with 0 < D ≤ S^{τ+ε}.

**Theorem 4 (C94).** Assume the Riemann Hypothesis. Then G(5/16) holds; 5/16 = 0.3125.

**Theorem 5 (C95).** Unconditionally, G(h*) holds, where

    h* = (3225 − √4313265)/2720 = 0.4221175926…,   the smaller root of 1360h² − 3225h + 1119 = 0.

The inputs of Theorem 5 are listed in §2.2. If the Trudgian–Yang moment bound (U6c) is not used, the same proof gives
G((95 − √3745)/80) = G(0.4225449…) from Heath-Brown's twelfth moment alone; if no moment of ζ is used, it gives
G((405 − √68145)/340) = G(0.4233941…) from Bourgain's exponent pair (13/84, 55/84).

Theorem 4 improves on Theorem 3 of `NOTE.md` ((7 − √33)/4 = 0.313859…, C93). Both theorems use the tree of `NOTE.md`
§6, with two changes: the collision threshold Δ is a free power V^β of the parent scale, which may exceed V (§4),
and in Theorem 4 the window exponent alternates between two values. Theorem 5 replaces every use of RH by
unconditional inputs: a zero-density bound for the exceptional set of the prime number theorem in short intervals
(Lemma A) and exponent-pair or moment bounds for ζ (the collision count).

**What these statements are not.** As in `NOTE.md` §0, they concern small non-zero gaps only. A state with gap D closes
in one more step only if D | MB or D | AN, so a smaller D is not a step toward D = 0, and nothing here bears on whether
#307 has a solution.

## 1. The tree with a free collision threshold

**One step** (`NOTE.md` §1). For a state (P, Q) with D > 0 put u = MB/D. Adding a prime x ∉ P ∪ Q to P gives
D′ = D(x − u), S′ = Sx and target u′ = c(u, x) := u + u²/(x − u). A state is *clean* if D > 0 and u > max(P ∪ Q); from a
clean state, a prime x with 0 < x − u < u is not in P ∪ Q and gives a clean state. Clean states with u as large as wanted
exist (`NOTE.md` §1).

**Generations.** A generation is a set 𝒰 ⊂ [V, 2V] of targets of clean states, with |𝒰| = K = ⌈V^r⌉ points, pairwise
at distance ≥ V^s. We call (r, s) the *state exponents*. A step with parameters (h, β), 0 < h < 1/2, β < 2 − 2h, puts
G = V^h, Δ = V^β and does the following.

1. *Certification.* Discard the parents that are not good for G (Lemma A, §3). At least K/2 remain.
2. *Children.* Each remaining parent u has a set 𝒳(u) of primes in (u + G/2, u + G], with |𝒳(u)| ≥ G/(8 log 2V). Its
   children are the targets c(u, x), x ∈ 𝒳(u); they lie in [V²/G, 9V²/G]. Put N = Σ_u |𝒳(u)| ≥ KG/(16 log 2V).
3. *Extraction.* Let 𝒞 be the number of ordered pairs of children (diagonal included) at distance ≤ Δ. Joining two
   children when they are within Δ gives a graph with N vertices and (𝒞 − N)/2 edges; by Caro–Wei (`NOTE.md` (R5))
   it has an independent set of ≥ N²/𝒞 children, pairwise more than Δ apart.
4. *Next generation.* Four dyadic blocks cover [V²/G, 9V²/G]; one of them, [V′, 2V′], holds ≥ N²/(4𝒞) of the extracted
   children. Keep exactly ⌈V′^{r′}⌉ of them. Here V′ ∈ [V^{2−h}, 8V^{2−h}], so the kept points are pairwise ≥ V^β =
   V′^{β/(2−h)+O(1/log V)} apart: the output spacing exponent is s′ = β/(2 − h).

Each child c(u, x) is the target of the clean state obtained by adding x to P (x > u > max(P ∪ Q) and x − u ≤ G < u).
Different parents may use the same prime; they are different states. Discarding points never decreases the spacing,
so a generation with more than ⌈V′^{r′}⌉ points, or larger spacing, can be trimmed to the stated exponents.

**Bookkeeping.** Each node of generation n is the target of a state obtained from the start by adding one prime per
generation, the k-th within G_k = V_k^{h_k} of the current target and above V_k. So, for every node,

    0 < D_n ≤ D_0 ∏_{k<n} G_k,   S_n ≥ S_0 ∏_{k<n} V_k,   log V_{k+1} = (2 − h_k) log V_k + O(1).        (1.1)

**Step condition.** Write log_V for logarithms to base V and suppose 𝒞 ≤ V^{C+o(1)}. Then N²/(4𝒞) ≥ V^{2r+2h−C−o(1)} =
V′^{(2r+2h−C)/(2−h)−o(1)}, so the step produces state exponents (r′, s′) at the next generation provided

    (a) Lemma A applies: r > 1 − 2h (under RH, Lemma 3.1) or r > (3 − 5h)/2 (unconditionally, Lemma 3.3);
    (b) the windows of distinct parents are disjoint and Lemma A's separation holds: s > h;
    (c) β < 2 − 2h (needed in §§4–5);
    (d) r′ < (2r + 2h − C)/(2 − h),   s′ = β/(2 − h).                                                 (1.2)

All four are strict inequalities between fixed exponents; the factors V^{o(1)} (logarithms, the factor 4, and the
V^{ε₀} of §5) are absorbed once V is large. The packing bound r′ + s′ ≤ 1 + o(1) (Δ-separated points in an interval of
length 9V′) is a consequence of (d), not an extra condition; at both exact fixed points below it holds with equality,
which is one reason the parameters are perturbed.

## 2. Inputs

All logarithms are natural; ψ is Chebyshev's function.

### 2.1 Conditional inputs (used only for Theorem 4)

- **(R1) von Koch.** Under RH, ψ(x) = x + O(√x log²x) (H. von Koch, Math. Ann. 55 (1901)); `NOTE.md` (R1).
- **(R2) Mean square.** Under RH, ∫_Y^{2Y} |ψ(y + h) − ψ(y) − h|² dy ≪ hY log²Y for 1 ≤ h ≤ Y (Saffari–Vaughan, Ann.
  Inst. Fourier 27 (1977), no. 2, 1–30, extending A. Selberg, Arch. Math. Naturvid. 47 (1943), 87–105; statement and
  range as quoted by Goldston–Yıldırım, arXiv:math/0206292). Used only through Lemma A of `NOTE.md` §3.
- **(R3) Lindelöf.** RH implies |ζ(1/2 + it)| ≪_{ε₀} (1 + |t|)^{ε₀}.

### 2.2 Unconditional inputs (used for Theorem 5; (U4), (U7), (U8) are also used for Theorem 4)

- **(U1) Gafni–Tao.** A. Gafni and T. Tao, *On the number of exceptional intervals to the prime number theorem in short
  intervals*, arXiv:2505.24017, Theorem 1.2 with (1.9). For δ > 0, 0 < θ < 1, let
  E_δ(X, θ) = {x ∈ [X, 2X] : |ψ(x + x^θ) − ψ(x) − x^θ| ≥ δx^θ} and let μ(θ) be the least exponent with
  |E_δ(X, θ)| ≪_{δ,θ,ε} X^{μ(θ)+ε} for every δ > 0 (Lebesgue measure). If N(σ, T) ≪_ε T^{A(σ)(1−σ)+ε} for every σ, then

      μ(θ) ≤ max(1 − θ, inf_{δ>0} sup{(1 − θ)(1 − σ)A(σ) + 2σ − 1 : 1/2 < σ < 1, A(σ) ≥ 1/(1 − θ) − δ}).

- **(U2) Zero density.** A(σ) ≤ 3/(2 − σ) for all σ (A. E. Ingham, Quart. J. Math. Oxford 11 (1940), 291–292);
  A(σ) ≤ 15/(3 + 5σ) for σ ≥ 7/10 (L. Guth and J. Maynard, *New large value estimates for Dirichlet polynomials*,
  arXiv:2405.20552); A(σ) ≤ 3/(2σ) for 4/5 ≤ σ < 7/8 (A. Ivić, *The Riemann Zeta-Function*, Wiley 1985, Ch. 11; as
  listed in Table 1 of Gafni–Tao, which is where the ranges were taken from); and A(σ) ≤ 12/7 for 7/8 ≤ σ < 1 (every
  entry of Gafni–Tao's Table 1 on that range is at most its value 12/7 at σ = 7/8; Heath-Brown's 3/(10σ − 7) is the
  entry at 7/8). **The Guth–Maynard bound is needed** (Lemma 3.2(ii)): with Ingham's bound alone on [7/10, 4/5) the
  supremum in (U1) would be about 0.889 at σ = 4/5, above the value used.
- **(U3) Primes in all short intervals.** ψ(x + x^θ) − ψ(x) ∼ x^θ for every fixed θ > 7/12 (M. N. Huxley, Invent.
  Math. 15 (1972), 164–170; θ > 17/30 also follows from Guth–Maynard, Gafni–Tao Theorem 1.1(i)). Used only at the seed.
- **(U4) Brun–Titchmarsh.** π(x + H) − π(x) ≤ 2H/log H for H ≥ 2 (H. L. Montgomery and R. C. Vaughan, *The large sieve*,
  Mathematika 20 (1973), 119–134). Used only at the seed.
- **(U5) Exponent pairs.** For a pair (k, k + 1/2) and |t| ≥ J ≥ 1, Σ_{J≤d<J′} d^{it} ≪_ε (|t|/J)^k J^{k+1/2}|t|^ε =
  J^{1/2}|t|^{k+ε} uniformly in J < J′ ≤ 2J. Used with (k, k + 1/2) = (1/6, 2/3) (van der Corput; S. W. Graham and
  G. Kolesnik, *Van der Corput's Method of Exponential Sums*, Cambridge 1991) and (13/84 + ε, 55/84 + ε) (J. Bourgain,
  *Decoupling, exponential sums and the Riemann zeta function*, J. Amer. Math. Soc. 30 (2017), 205–224,
  arXiv:1408.5794, Theorem 6 and §5; valid for every |t| ≥ J, in particular for |t| ≥ J², which is the range where it
  is used at the binding point).
- **(U6) Moments.** ∫_0^T |ζ(1/2 + it)|^A dt ≪_ε T^{m_A+ε} with
  (a) m_12 = 2 (D. R. Heath-Brown, *The twelfth power moment of the Riemann zeta-function*, Quart. J. Math. Oxford (2)
  29 (1978), 443–462);
  (b) m_A ≤ (16A + 35)/114 for 866/65 ≤ A < 14, and m_A ≤ (176677A + 358428)/1246476 for A ≥ 14 in the next range
  (T. S. Trudgian and A. Yang, *Toward optimal exponent pairs*, Math. Comp. 94 (2025), arXiv:2306.05599, Theorem 2.2).
  The second branch at A = 14 gives m_14 ≤ 259/114 directly; the branch on [866/65, 14) at A = 178/13 gives
  m_{178/13} ≤ 3303/1482 < 29/13 (the value 29/13 is the endpoint of the branch 2 + 3(A − 12)/22, 12 ≤ A < 178/13,
  listed in Trudgian–Yang §2.1 after Ivić).
  We write (U6c) for the use of (b) at A = 14.
- **(U7) Large sieve for well-spaced frequencies.** If t_1, …, t_K are real with |t_j − t_k| ≥ δ₀ for j ≠ k, then
  ∫_{−R}^{R} |Σ_j a_j e^{itt_j}|² dt ≪ (R + δ₀^{−1})Σ_j |a_j|² (Montgomery–Vaughan, J. London Math. Soc. (2) 8 (1974),
  73–82); `NOTE.md` (R4).
- **(U8) Caro–Wei**, `NOTE.md` (R5).

No pair-correlation, primes in progressions or zero-spacing input is used.

## 3. Lemma A in two forms

**Lemma 3.1 (RH; `NOTE.md` §3, Lemma A).** Assume RH. For large Y, (log Y)³ ≤ G ≤ √Y, and any 𝒞 ⊂ [Y, 16Y] with
|c − c′| ≥ G/16 for c ≠ c′, at most K_A·Y log²Y/G² points of 𝒞 fail to have ≥ G/(4 log c) primes in (c + G/2, c + G].

That proof uses a fixed length 7G/16 and the shifted points y ∈ [c + G/2, c + 9G/16), so that a bad c forces a deficit
≥ 5G/16 − o(G) on (y, y + 7G/16] ⊂ (c + G/2, c + G]; prime powers p^k (k ≥ 2) in such an interval number O(log Y) and
contribute O(log²Y) = o(G). The exceptional set depends only on (Y, G), so the parents may be chosen after looking at
the primes. With G = V^h, s > h and K = V^r, the bad parents number ≤ V^{1−2h+o(1)} ≤ K/2 when r > 1 − 2h.

**Lemma 3.2 (the exponent μ).** For 5/12 < θ ≤ 11/25, the inputs (U1) and (U2) give μ(θ) ≤ (3/2)(1 − θ).

*Proof.* Let A be the minimum of the bounds of (U2) and α = 1/(1 − θ) ∈ (12/7, 25/14]. Put
f(σ) = (1 − θ)(1 − σ)A(σ) + 2σ − 1 and σ* = (3/2)(1 − θ) ∈ [21/25, 7/8). We bound f on the σ allowed in (U1).

- (i) 1/2 < σ < 7/10, A = 3/(2 − σ): f′(σ) = 2 − 3(1 − θ)/(2 − σ)² > 0, so f < f(7/10) = (9/13)(1 − θ) + 2/5, which is
  < σ* because (1 − θ)(3/2 − 9/13) > 2/5 for 1 − θ ≥ 14/25.
- (ii) 7/10 ≤ σ < 4/5, A = 15/(3 + 5σ): f′(σ) = 2 − 120(1 − θ)/(3 + 5σ)² ≥ 2 − 120(7/12)/(13/2)² > 0, so
  f < (3/7)(1 − θ) + 3/5 ≤ σ*, since (1 − θ)(3/2 − 3/7) ≥ 3/5 ⟺ 1 − θ ≥ 14/25.
- (iii) 4/5 ≤ σ < 7/8, A = 3/(2σ): the constraint A(σ) ≥ α − δ means σ ≤ 3/(2(α − δ)), which tends to σ* as δ → 0;
  f′(σ) = 2 − 3(1 − θ)/(2σ²) > 0; and f(σ*) = (1 − θ)(1 − σ*)α + 2σ* − 1 = σ*. By continuity the infimum over δ of the
  supremum on this range is σ*.
- (iv) 7/8 ≤ σ < 1: A ≤ 12/7 < α − δ for small δ, since θ > 5/12; these σ are excluded.

Finally 1 − θ < σ*. ∎

(The bound may not be sharp; only the inequality is used. `rungs2.py` checks the four pieces in exact arithmetic at
h* and h* ± 10⁻³.)

**Lemma 3.3 (unconditional Lemma A).** Fix 5/12 < h < 11/25, 0 < η₁ < h − 5/12 and ε > 0, and put θ′ = h − η₁. For
large Y, G = Y^h, and any 𝒞 ⊂ [Y, 2Y] with |c − c′| ≥ G for c ≠ c′, at most Y^{(3−5h)/2 + 5η₁/2 + ε} points of 𝒞 fail to
have ≥ G/(8 log Y) primes in W_c = (c + G/2, c + G].

*Proof.* Let c be bad. The primes in W_c contribute at most (G/(8 log Y))·log(3Y) = G/8 + o(G) to Σ_{n∈W_c} Λ(n), and
prime powers p^k (k ≥ 2) contribute O(log²Y), since W_c has length < √Y. Put z₀(t) = c + G/2 + t for t ∈ [0, ℓ₀),
ℓ₀ = (c + G/2)^{θ′}, and z_{j+1}(t) = z_j(t) + z_j(t)^{θ′}. For fixed t the intervals (z_j, z_j + z_j^{θ′}] tile W_c
from its left end; those contained in W_c (the complete tiles) have total length ≥ G/2 − O(Y^{θ′}) = (1/2 − o(1))G, and
total Λ-mass ≤ G/8 + o(G). So one complete tile has Λ-mass ≤ (1/4 + o(1)) times its length, and its left end z_j(t)
lies in E_{1/2}(·, θ′) (deficit ≥ (3/4 − o(1))z_j^{θ′}). Each map t ↦ z_j(t) is increasing with derivative ≥ 1, and
z_j(ℓ₀) = z_{j+1}(0); so the images z_j([0, ℓ₀)) are disjoint, and |E_{1/2}(·, θ′) ∩ W_c| ≥ ℓ₀ ≫ Y^{θ′}. The windows
W_c are disjoint because the spacing is ≥ G and lie in [Y, 3Y]. Covering [Y, 3Y] by two dyadic blocks and applying (U1)
with Lemma 3.2 at θ′ ∈ (5/12, 11/25),

    #bad ≪ Y^{μ(θ′)+ε/2}/Y^{θ′} ≤ Y^{(3/2)(1−θ′) − θ′ + ε/2} = Y^{(3−5h)/2 + 5η₁/2 + ε/2}. ∎

Gafni–Tao's intervals have length exactly x^{θ′}; the tiling is what converts their statement into a bound for the
fixed window W_c. The exceptional sets depend only on (Y, θ′), so adaptive choice of the parents is allowed, and only
one value θ′ is used, so the implied constants are uniform. With K = V^r parents and η₁ small, the bad parents are
≤ K/2 when r > (3 − 5h)/2.

## 4. Linearisation for a free threshold

**Lemma 4.1.** Let 0 < h < 1/2, β < 2 − 2h, U large, G = U^h, Δ = U^β, and u, u′ ∈ [U, 2U]. Let x_1 < x_2 and x′_1,
x′_2 be integers with m = x_1 − u, m + d = x_2 − u, m′ = x′_1 − u′, m′ + a = x′_2 − u′ all in (G/2, G] (so d ≥ 1 and a
are integers). If |c(u, x_i) − c(u′, x′_i)| ≤ Δ for i = 1, 2, then a ≥ 1, a/d ∈ [1/5, 5], and

    |log(u′/u) − (1/2)log(a/d)| ≤ 3·ε(d),   ε(d) := ΔG²/(dU²) + (U + Δ)G/U².

For β ≥ 1 the second term is ≤ 2ΔG/U² ≤ 2ΔG²/(dU²) (as d ≤ G), so ε(d) ≤ 3ΔG²/(dU²): there is no separate G/U term.

*Proof.* Put X = u²d/(m(m + d)) and Y′ = u′²a/(m′(m′ + a)). Since c(u, x) = u + u²/(x − u),
c(u, x_1) − c(u, x_2) = X exactly, and likewise for u′; the terms u, u′ cancel. Subtracting the two collisions gives
|X − Y′| ≤ 2Δ. As X ≥ U²d/G² and 2Δ = o(U²/G²) (β < 2 − 2h), |Y′/X − 1| ≤ e₁ := 2ΔG²/(dU²) = o(1); so Y′ > 0, hence a > 0,
and a ≥ 1 as it is an integer. From either collision, |u²/m − u′²/m′| ≤ |u − u′| + Δ ≤ U + Δ, and u′²/m′ ≥ U²/G; so
m′u²/(mu′²) = 1 + θ₁e₂ with |θ₁| ≤ 1, e₂ := (U + Δ)G/U², and in the same way (m′ + a)u²/((m + d)u′²) = 1 + θ₂e₂. Then,
exactly,

    a/d = (u′/u)²·(Y′/X)·(1 + θ₁e₂)(1 + θ₂e₂),

so |log(a/d) − 2 log(u′/u)| ≤ 2.1e₁ + 2.1e₂ for large U, which is the claim with room to spare. Since (u′/u)² ∈ [1/4, 4]
and e₁, e₂ = o(1), a/d ∈ [1/5, 5]. ∎

(At β < 1 the term (U + Δ)G/U² ≍ G/U is real: exact double collisions with |u′ − u| > 0.3U attain a deviation ≥ 0.05·G/U.
In the exponent bookkeeping it acts as if β were replaced by 1 in the spacing term.)

## 5. The collision count

**Setting.** 𝒰 ⊂ [U, 2U], |𝒰| = K, pairwise spacing ≥ Δ_par with Δ_par ≤ U; G = U^h, Δ = U^β with 0 < h < 1/2 and
β < 2 − 2h; for u ∈ 𝒰, 𝒳(u) is a set of integers in (u + G/2, u + G]; N = Σ|𝒳(u)|; 𝒞 is the number of ordered pairs
((u, x), (u′, x′)) with |c(u, x) − c(u′, x′)| ≤ Δ (diagonal included); for u ≠ u′, ν(u, u′) is the number of colliding
pairs (x, x′) ∈ 𝒳(u) × 𝒳(u′).

**Lemma 5.1 (structure).** For large U:
1. children of one parent never collide off the diagonal;
2. for u ≠ u′, each x ∈ 𝒳(u) has at most one partner x′ ∈ 𝒳(u′), and distinct x have distinct partners;
3. 𝒞 = N + Σ_{u≠u′} ν(u, u′), and ν(u, u′) ≤ G/2 + 1;
4. if ν(u, u′) ≥ L ≥ 2, there are integers 1 ≤ d ≤ G/L and a with a/d ∈ [1/5, 5] and |log(u′/u) − ½log(a/d)| ≤ 3ε(d).

*Proof.* Two children of one parent u′ with x′ ≠ x″ satisfy |c(u′, x′) − c(u′, x″)| = u′²|x′ − x″|/((x′ − u′)(x″ − u′)) ≥
U²/G² > 2Δ, because β < 2 − 2h. This gives 1, and gives 2: two partners of one x would be within 2Δ of each other, and if
x ≠ y had the same partner, x and y would be within 2Δ. Part 3 follows from 1 and 2. For 4, the colliding x are
distinct (by 2) and lie in an interval of length G/2, so two consecutive ones differ by d ≤ (G/2)/(ν − 1) ≤ G/L; apply
Lemma 4.1 to them and their partners. ∎

For a dyadic J ∈ [1, G] put ε_J = ΔG²/(JU²) + (U + Δ)G/U² (so ε(d) ≤ ε_J for d ≥ J), and let E(J) be the number of
(u, u′, d, a) with u ≠ u′ ∈ 𝒰, J ≤ d < 2J, J/5 ≤ a < 10J and |log(u′/u) − ½log(a/d)| ≤ 3ε_J. By Lemma 5.1, grouping the
pairs with ν(u, u′) ∈ [L, 2L) for dyadic L,

    𝒞 ≤ N + K² + Σ_{2≤L≤G dyadic} 2L·min(K², Σ_{J≤G/L dyadic} E(J)).                                 (5.1)

**Lemma 5.2 (the resonance count).** Put T_J = 1/ε_J, U(t) = Σ_{u∈𝒰} u^{2it}, and for a smooth w ≥ 0 supported in
[1/2, 4] with w ≥ 1 on [1, 2], S_J(t) = Σ_d w(d/J)d^{it}. Then, with 𝓘(I) := ε_J ∫_I |S_J(t)|²|U(t)|² dt,

    E(J) ≪ ε_J ∫_{−cT_J}^{cT_J} (|S_J(t)|² + |S_{J′}(t)|²)|U(t)|² dt,

summed over O(1) values J′ ≍ J (covering the range of a), with an absolute c. Moreover:

- ∫_{−R}^{R} |U(t)|² dt ≪ (R + U/Δ_par)K and |U(t)| ≤ K;
- |S_J(t)| ≪ J always;
- under RH, |S_J(t)| ≪_{B,ε₀} J(1 + |t|)^{−B} + J^{1/2}(1 + |t|)^{ε₀} for all t;
- for an exponent pair (k, k + 1/2) (U5), |S_J(t)| ≪_ε J^{1/2}|t|^{k+ε} for |t| ≥ J;
- for a moment bound (U6) with exponent m_A, ‖S_J‖_{L^A([R, 2R])} ≪_ε J^{1/2}R^{m_A/A+ε} for R ≥ J.

*Proof.* *Majorant.* Let φ(ξ) = (π²/4)(sin(Tξ/2)/(Tξ/2))² with T = π/(6ε_J). Then φ ≥ 0, φ ≥ 1 for |ξ| ≤ 6ε_J,
∫φ ≍ ε_J, and φ̂(t) = ∫φ(ξ)e^{−iξt}dξ is supported in [−T, T] with |φ̂| ≤ ∫φ ≪ ε_J. Write ξ = 2log u′ − 2log u − log a + log d.
A tuple counted by E(J) has |ξ| ≤ 6ε_J, w(d/J) ≥ 1 and w(a/J′) ≥ 1 for one of O(1) dyadic J′ ≍ J. All other terms
(u = u′, other d and a) are ≥ 0, so

    E(J) ≤ Σ_{J′} Σ_{u,u′} Σ_{d,a} w(d/J)w(a/J′)φ(ξ) = Σ_{J′} (2π)^{−1}∫ φ̂(t)|U(t)|² S_J(t) \overline{S_{J′}(t)} dt,

and |S_J S̄_{J′}| ≤ (|S_J|² + |S_{J′}|²)/2.

*Large sieve.* For u < u′ ≤ 2U, 2log u′ − 2log u ≥ (u′ − u)/U ≥ Δ_par/U; apply (U7) with δ₀ = Δ_par/U.

*Mellin.* S_J(t) = (2πi)^{−1}∫_{(2)} ζ(s − it)J^s w̃(s) ds with w̃(s) = ∫_0^∞ w(x)x^{s−1}dx, |w̃(σ + iv)| ≪_B (1 + |v|)^{−B}.
Moving to Re s = 1/2 crosses the pole at s = 1 + it, with residue J^{1+it}w̃(1 + it) ≪_B J(1 + |t|)^{−B}. Under RH the line
Re s = 1/2 contributes ≪ J^{1/2}∫(1 + |v − t|)^{ε₀}(1 + |v|)^{−B}dv ≪ J^{1/2}(1 + |t|)^{ε₀} by Lindelöf. This holds for
every t, including |t| ≍ J. (The bound |S_J(t)| ≪ J/|t| for 1 ≤ |t| < J is not true near |t| ≍ J, where a stationary
point enters; it is not used.)

*Exponent pairs.* Partial summation against w(d/J), with (U5) on the three dyadic pieces of [J/2, 4J].

*Moments.* For R ≥ J and R ≤ t < 2R the residue is ≪ JR^{−B} ≤ 1. By Minkowski's inequality in L^A([R, 2R]),
‖S_J‖_{L^A([R,2R])} ≤ (2π)^{−1}∫ J^{1/2}|w̃(1/2 + iv)|·‖ζ(1/2 + i(v − ·))‖_{L^A([R,2R])} dv + O(1). For |v| ≤ R/2 the
points v − t lie in [−(5/2)R, −R/2], so the inner norm is ≤ (∫_0^{3R}|ζ(1/2 + iτ)|^A dτ)^{1/A} ≪ R^{m_A/A+ε} by (U6);
for |v| > R/2 the convexity bound and the decay of w̃ give O(R^{−50}). ∎

**Corollary 5.3 (RH).** Assume RH. In the setting above, for every ε₀ > 0,

    𝒞 ≪_{ε₀} U^{ε₀}(KG + K² + max(U, Δ)·G³K/(UΔ_par)).

*Proof.* Split the integral of Lemma 5.2 at |t| = 1 and into dyadic R ≤ |t| < 2R up to cT_J. For |t| ≤ 1 the trivial bound
gives ≪ ε_J J²(1 + U/Δ_par)K ≪ ε_J J²(U/Δ_par)K. For |t| ≥ 1 the RH bound gives
≪ ε_J Σ_R (J²R^{−2B} + JR^{2ε₀})(R + U/Δ_par)K ≪ ε_J J²(U/Δ_par)K + U^{ε₀}(JK + ε_J J(U/Δ_par)K), using ε_J T_J = 1. So
E(J) ≪ U^{ε₀}(JK + ε_J J²K·U/Δ_par). In (5.1), L ≤ G/J: the term JK gives 2L·JK ≤ 2GK, and the other term gives

    2L·ε_J J²K·U/Δ_par ≤ 2(ΔG³/(UΔ_par) + (U + Δ)G²J/(UΔ_par))K ≤ 6 max(U, Δ)G³K/(UΔ_par).

There are O(log²U) pairs (L, J), and N ≤ K(G/2 + 1). ∎

For Δ ≤ U this is the bound of `NOTE.md` Lemma B″ without its term K²G³/U (which never binds); for Δ > U the spacing
term grows like Δ. No hypothesis relating T_J to U/Δ_par is needed.

## 6. One step in exponents

Take logarithms to base U = V. Parents: K = V^r, Δ_par = V^s. Step: G = V^h, Δ = V^β. Put C_max(r′) = 2(r + h) − (2 − h)r′,
so that (1.2)(d) reads C < C_max(r′).

**Under RH** (Corollary 5.3):

    C = max(r + h,  2r,  r + (1 − s) + max(1, β) + 3h − 2).                                          (6.1)

**Unconditionally.** For the block exponent λ = log_V J ∈ [0, h] put e(λ) = log_V ε_J = max(β + 2h − 2 − λ, max(1, β) + h − 2)
and T = −e(λ) = log_V T_J. Assume h < 1 − s (so that J ≤ G ≤ U/Δ_par). Lemma 5.2 gives E(J) ≤ V^{E(λ)+o(1)} with

    E_spac(λ) = e + 2λ + (1 − s) + r                       (|t| ≤ 1, and 1 ≤ |t| < J by the trivial bound),
    E_triv(λ) = e + 2λ + max(T, 1 − s) + r                  (trivial bound up to |t| ≍ T_J),
    E_pair(λ) = e + λ + 2kT + max(T, 1 − s) + r              (exponent pair (k, k + 1/2), |t| ≥ J),
    E_mom(λ)  = e + λ + (2m_A/A)T + (1 + 2/A)r + (1 − 2/A)max(T, 1 − s)   (moment (U6), |t| ≥ J),
    E(λ) = max(E_spac(λ), min(E_triv(λ), E_pair(λ) or E_mom(λ))).                                   (6.2)

For the moment bound, Hölder with exponents A/2 and A/(A − 2) and |U|^{2A/(A−2)} ≤ K^{4/(A−2)}|U|² give, on R ≤ |t| < 2R,
𝓘 ≪ ε_J J R^{2m_A/A}K^{1+2/A}(R + U/Δ_par)^{1−2/A}V^{o(1)}. Each bound is nondecreasing in R, so the dyadic R near T_J
dominates; T ≥ λ always (T = 2 − β − 2h + λ before the kink λ = β + h − 1, and, when β < 1, T = 1 − h > λ after it; for β ≥ 1 there is no
kink). Then, from (5.1),

    C = max(r + h,  2r,  sup_{0≤λ≤h} (h − λ) + min(2r, Ē(λ))),   Ē(λ) = max_{λ′≤λ} E(λ′).              (6.3)

Each piece of E has slope ≤ 2 in λ, so the function under the supremum has slope ≤ 1; `rungs2.py` evaluates (6.3) on a
grid of 20,001 points and adds the resulting error bound. Under RH, (6.3) with E_RH(λ) = e + λ + max(T, 1 − s) + r in
place of the deep bounds reproduces (6.1); `rungs2.py` checks this at both steps of §7.

Two identities explain the thresholds below. Before the kink, (h − λ) + E_spac(λ) = r + (1 − s) + β + 3h − 2 does not
depend on λ. For a stationary step (r′ = r, s = β/(2 − h)), this equals C_max(r) exactly when β = (2 − h)(1 − r), i.e.
at tight packing; in general

    C_max(r) − [(h − λ) + E_spac(λ)] = ((1 − h)/(2 − h))·((2 − h)(1 − r) − β),                          (6.4)

so the spacing term is slack exactly when packing is strict.

## 7. Theorem 4: the period-2 cycle (RH)

Alternate two steps: (h₁, β₁) at even generations and (h₂, β₂) at odd ones.

**The exact cycle.** Take (h₁, β₁) = (1/3, 1), (h₂, β₂) = (3/10, 11/10) and state exponents (r₀, s₀) = (6/17, 11/17) at
even generations.

- Step 1: β₁ + 2h₁ = 5/3 < 2. The terms of (6.1) are r₀ + h₁ = 35/51, 2r₀ = 36/51 and r₀ + (1 − s₀) + 1 + 1 − 2 = 36/51,
  so C = 12/17; then (2r₀ + 2h₁ − C)/(2 − h₁) = 2/5 = r₁, s₁ = β₁/(2 − h₁) = 3/5. Lemma A: r₀ − (1 − 2h₁) = 1/51 > 0.
  Separation: s₀ − h₁ = 16/51 > 0.
- Step 2: β₂ + 2h₂ = 17/10 < 2. The terms are 7/10, 4/5, 4/5, so C = 4/5; then (2r₁ + 2h₂ − C)/(2 − h₂) = 6/17 = r₀ and
  s = β₂/(2 − h₂) = 11/17 = s₀. Separation: s₁ − h₂ = 3/10 > 0.

Along the even generations, (1.1) gives log V_{2j+2} = Λ log V_{2j} + O(1), Λ = (2 − h₁)(2 − h₂), and per cycle the
increments log_V of S and D are at least 1 + (2 − h₁) = 3 − h₁ and at most h₁ + (2 − h₁)h₂. So

    log D_{2j}/log S_{2j} → τ = (h₁ + (2 − h₁)h₂)/(3 − h₁) = (1/3 + (5/3)(3/10))/(8/3) = 5/16.

**Borderline equalities at the exact cycle.** Several conditions hold only with equality there, and the cycle is not
used as it stands: Lemma A at step 2 (r₁ = 1 − 2h₂ = 2/5); tight packing at both steps (r₀ + s₀ = r₁ + s₁ = 1); the
boundary β₁ = 1 of the range where Lemma 4.1 has no G/U term (allowed, since that case is β ≥ 1); at step 1 the
Caro–Wei output equals the packing bound; and at both steps β + 3h − 2 = 0, so the spacing term equals K².

**Strict margins.** For small η > 0 take

    h₁ = 1/3 + η,  β₁ = 1,  h₂ = 3/10 + 2η,  β₂ = 11/10 − 2η,  r₀ = 6/17 − 2η,  s₀ = 11/17 − 2η.

β₁ = 1 is kept: Lemma 4.1 without the G/U term needs β ≥ 1, and β₁ = 1 − η would leave it. Then (6.1) gives
C = 12/17 + 3η at step 1, r₁ = (2/3 − 5η)/(5/3 − η), s₁ = 1/(5/3 − η), and at step 2 outputs (r₀′, s₀′). At η = 10⁻⁴
(`rungs2.out`, exact rationals):

| condition | margin |
|---|---|
| Lemma A, step 1: r₀ − (1 − 2h₁) | +1.961·10⁻² |
| Lemma A, step 2: r₁ − (1 − 2h₂) | +1.240·10⁻⁴ |
| closure: r₀′ − r₀ | +1.003·10⁻⁴ |
| closure: s₀′ − s₀ | +1.585·10⁻⁴ |
| separation: s₀ − h₁, s₁ − h₂ | +0.3134, +0.2998 |
| packing: 1 − s₀ − r₀, 1 − s₁ − r₁ | +4.0·10⁻⁴, +2.4·10⁻⁴ |
| β + 2h < 2, steps 1 and 2 | +0.333, +0.300 |
| β₂ − 1 (β₁ = 1 exactly) | +0.0998 |

The binding margins (Lemma A at step 2 and the two closures) are linear in η: 1.240η, 1.0035η and 1.585η (unchanged
at η = 10⁻⁶ and 10⁻⁸), and τ(η) = (h₁ + (2 − h₁)h₂)/(3 − h₁) = 5/16 + 1.63η + O(η²) (0.312663 at η = 10⁻⁴).

**Invariance.** C in (6.1) has slope ≤ 2 in r and is nonincreasing in s, so the output r′ = (2r + 2h − C)/(2 − h) is
nondecreasing in (r, s); Lemma A and the separation condition are monotone too. Each generation is trimmed to exactly
⌈V^{r}⌉ points with spacing ≥ V^{s} (§1), so every cycle starts from the same exponents and nothing accumulates. The
losses (log factors, Caro–Wei and dyadic constants, the V^{ε₀} of Corollary 5.3 with ε₀ small in terms of η, Lemma 3.1's
constant) are V^{o(1)} per step, below the fixed margin c·η once V₀ is large in terms of η.

**Seed.** Start from a clean state with u₀ large (`NOTE.md` §1) and take one step with window G₀ = u₀^{3/5}; by (R1) the
interval (u₀ + G₀/2, u₀ + G₀] contains ≥ G₀/(4 log u₀) primes. Their children lie in [u₀ + V₁, u₀ + 2V₁], V₁ = u₀²/G₀ = u₀^{7/5},
and c = u₀ + u₀²/g has |dc/dg| ≥ u₀²/G₀². Cut the range into cells of length V₁^{s₀}; one cell corresponds to g in an
interval of length H ≤ V₁^{s₀}u₀^{−4/5} = u₀^{(7/5)s₀ − 4/5}, where (7/5)s₀ − 4/5 = 0.1056 − 2.8η > 0. By (U4) a cell
holds ≤ 2H/log H + 1 ≪ H children, so at least ≫ G₀/H = V₁^{1−s₀−o(1)} cells are occupied. Taking one child in every other
occupied cell, in the dyadic block holding most of them, gives ≫ V₁^{1−s₀−o(1)} points pairwise ≥ V₁^{s₀} apart; as
1 − s₀ = 6/17 + 2η > r₀ = 6/17 − 2η, this is generation 0 of the cycle with exponents (r₀, s₀). The seed parent is a single
point, so Lemma A is not needed for it; generation 0 → 1 uses Lemma 3.1 with margin r₀ − (1 − 2h₁) = 1/51.

*End of proof of Theorem 4.* Given ε > 0, take η with τ(η) ≤ 5/16 + ε/2 and V₀ ≥ V*(η). Every node of generation 2j is
the target of a clean state with 0 < D, and by (1.1) log D_{2j}/log S_{2j} ≤ τ(η) + o(1) uniformly over the nodes, the seed's
log D₀, log S₀ and its single step being negligible. S increases along the generations, so the states are distinct, and
G(5/16) holds. ∎

*Remark (not a claim).* A scan of period-2 cycles within this recursion ((6.1), β ≥ 1, β + 2h < 2, Lemma A strict,
packing), on a grid and by random search, found nothing below 5/16. No statement about other periods, other recursions
or optimality is made.

## 8. Theorem 5: the stationary tree (unconditional)

Use one step (h, β) at every generation with β < 1, stationary exponents (r, s), s = β/(2 − h), and the collision exponent
(6.3) with one of the deep bounds of Lemma 5.2. The conditions (1.2) become

    (a) r > (3 − 5h)/2,  (b) β > h(2 − h),  (c) β < 2 − 2h,  (d) C < C_max(r) = 2h + hr,

together with h < 1 − s, (6.2)'s range conditions (checked below) and, for Lemma 3.3, 5/12 < h < 11/25.

**The threshold.** Put a = 2(m_A − 1)/A and b = 2/A for a moment bound, and a = 2k, b = 0 for an exponent pair
(k, k + 1/2), and X = (2 − h)r − h. Consider the limit β → (2 − h)(1 − r) (tight packing), where 1 − s = r and, before the
kink, T = X + λ. If T ≥ 1 − s, then E_mom(λ) = λ + aT + (1 + b)r (the terms e and −T cancel), and the same holds for E_pair
with b = 0. This has slope 1 + a > 1 in λ, so (h − λ) + min(2r, E(λ)) is largest where E(λ) = 2r, and its value there,
h − λ + 2r, is ≤ C_max(r) = 2r + h − X iff that λ is ≥ X, i.e. iff E(X) ≤ 2r:

    (1 + 2a)((2 − h)r − h) ≤ (1 − b)r.                                                                (8.1)

The left side grows faster in r than the right, so the smallest admissible r is best; Lemma 3.3 needs r > (3 − 5h)/2, and
substituting r = (3 − 5h)/2 gives

    5(1 + 2a)h² − (15(1 + 2a) − 5(1 − b))h + 6(1 + 2a) − 3(1 − b) ≤ 0.                               (8.2)

| input | (a, b) | quadratic | smaller root |
|---|---|---|---|
| (U6c) Trudgian–Yang, m_14 ≤ 259/114 | (145/798, 1/7) | 1360h² − 3225h + 1119 | (3225 − √4313265)/2720 = 0.4221175927 |
| (U6b) at A = 178/13, m ≤ 29/13 | (16/89, 13/89) | 605h² − 1435h + 498 | (1435 − √854065)/1210 = 0.4221848165 |
| (U6a) Heath-Brown, m_12 = 2 | (1/6, 1/6) | 40h² − 95h + 33 | (95 − √3745)/80 = 0.4225449360 |
| (U5) Bourgain (13/84, 55/84) | (13/42, 0) | 170h² − 405h + 141 | (405 − √68145)/340 = 0.4233941972 |
| (U5) van der Corput (1/6, 2/3) | (1/3, 0) | 25h² − 60h + 21 | (6 − √15)/5 = 0.4254033308 |

All roots lie in (5/12, 11/25), where Lemma 3.2 applies, with σ* = (3/2)(1 − h) ∈ [4/5, 7/8) (σ* = 0.8668 at h*).

**Strictness.** At tight packing the spacing term has zero slack by (6.4), and no loss can be absorbed. So take, at
h = h* + η,

    r = (3 − 5h)/2 + η″,   β = (2 − h)(1 − r) − η′,

with 0 < η′, η″ small in terms of η. Then (a) and packing are strict, the spacing term has slack ((1 − h)/(2 − h))η′ by
(6.4), and (8.1) at h* + η is strict, which absorbs the change O(η′ + η″) in the other terms. At h = h* + 10⁻³ (rounded up
to 9 decimals) `rungs2.out` gives, for the Trudgian–Yang input, (r, β) = (0.443756, 0.873231), s = 0.553771, and

| condition | margin |
|---|---|
| (a) Lemma A: r − (3 − 5h)/2 | +1.55·10⁻³ |
| packing: (2 − h − β)/(2 − h) − r | +2.47·10⁻³ |
| (d) C_max − C (from (6.3), grid bound included) | +1.38·10⁻³ |
| (b) β − h(2 − h) | +0.206 |
| (c) 2 − 2h − β | +0.281 |
| h < 1 − s | +0.023 |
| kink − X (the binding λ lies before the kink) | +0.020 |
| T at λ = X, minus (1 − s) | +0.107 |

and margins of the same size for the other four inputs at their own root + 10⁻³ (Lemma A ≥ 1.45·10⁻³, packing
≥ 2.47·10⁻³, (d) ≥ 1.37·10⁻³). At root − 10⁻³ every (r, β) tried
fails, as it must. The diagonal and single-collision terms are slack: r + h < C_max and 2r < C_max. Past the kink,
E_spac = 2λ + r + h − s ≤ 2λ + r since s > h, so it does not bind there.

**Seed.** Start from a clean state with u₀ large and take one step with G₀ = u₀^{7/10}; by (U3) the window
(u₀ + G₀/2, u₀ + G₀] contains ≥ G₀/(4 log u₀) primes for large u₀. Their children lie in a range of length ≍ V₁ = u₀^{13/10}.
Cells of length V₁^{s} correspond to g-intervals of length H = u₀^{(13/10)s − 3/5 + o(1)}, and (13/10)s − 3/5 > 0 as
s > 6/13 (margin 0.092). By (U4), as in §7, ≫ V₁^{1−s−o(1)} cells are occupied; one child in every other occupied cell gives
generation 1 with exponents (r, s), since r < 1 − s (margin 2.5·10⁻³). The seed's single parent needs no Lemma A. From
generation 1 on the step is the same at every generation, so there is no transient.

*End of proof of Theorem 5.* Given ε > 0 take η ≤ ε/2, then η′, η″ and η₁ (Lemma 3.3) small, and u₀ large. Each
generation satisfies (1.2) with fixed positive margins, the losses being V^{o(1)}. By (1.1), with h_k = h,
log D_n/log S_n ≤ h + o(1) uniformly over the nodes of generation n, and S increases. So G(h* + η) holds for every
η > 0, which is G(h*). With (U6a) in place of (U6c), or (U5) with Bourgain's pair, the same proof gives the other roots of
the table. ∎

**Dependencies of Theorem 5.** Lemma A uses (U1) with (U2): Ingham on σ < 7/10, Guth–Maynard on [7/10, 4/5), Ivić on
[4/5, 7/8), and the table bound 12/7 on [7/8, 1). The collision count uses (U5) or (U6), (U7) and (U8). The seed uses (U3)
and (U4). RH, GRH and Lindelöf are not used.

*Remarks (not claims).* (a) With the fixed collision threshold Δ = V (the tree of `NOTE.md` §6 with Lemma B), the packing
bound caps r at (1 − h)/(2 − h), and Lemma 3.3 then gives (11 − √41)/10 = 0.4596876…; with Gafni–Tao's Theorem 1.3 and
Tao–Trudgian–Yang (arXiv:2501.16779) Theorem 64(i) in place of Theorem 1.2 one gets 0.4536933… that way. Both are weaker
than Theorem 5 and are not used. (b) Optimising A over the later branches of Trudgian–Yang's Theorem 2.2 may lower h*
slightly; this is not claimed here.

## 9. Limits, sources and prior art

- **Conditional and unconditional.** Theorem 4 assumes RH (through von Koch, the Saffari–Vaughan mean square and
  Lindelöf). Theorem 5 assumes nothing; its inputs are §2.2.
- **Not about solutions.** See §0.
- **The base case.** A single chain in which each added prime is the least prime above the current target u (the chain
  of `NOTE.md` §4 with the next prime in place of a certified window) gives G(θ) for any θ such that every interval
  (u, u + u^θ] contains a prime for large u: with gaps g_k ≤ u_k^θ, (1.1) gives log u_{k+1} ≈ (2 − θ)log u_k and
  log D_n/log S_n ≤ θ + o(1). So G(0.525) holds unconditionally, by R. C. Baker, G. Harman and J. Pintz, *The difference
  between consecutive primes, II*, Proc. London Math. Soc. (3) 83 (2001), 532–562, and G(1/2) under RH. A smaller τ from
  one chain would need smaller gaps than are known (τ → 0 needs gaps u^{o(1)}, the size predicted by Cramér). The trees
  of `NOTE.md` and of this note improve on this by choosing among many siblings, certified by an exceptional-set bound
  (Lemma A), and Theorem 5 is below 0.525 without RH.
- **Near-miss instances.** V. Bonfioli (Zenodo 10.5281/zenodo.24726698, v1.77.3, 1 December 2026; Proposition
  prop:effapprox) builds exactly this greedy ladder ("Newton ladder": each added prime the least prime above u), for which
  the defect δ = D/S satisfies δ′ ≈ (g/σ_Q)δ² per rung, and gives a heuristic scaling (largest prime ≈ ε^{−1/2}); it states
  no exponent τ and proves no rate. I. O. Bado, *Structural constraints for an Erdős unit-fraction problem over primes*
  (Aix-Marseille, 2026; doi:10.13140/RG.2.2.32245.54245), Theorem 11.2, proves the qualitative approximation (disjoint P, Q
  above any bound with |σ(P)σ(Q) − 1| < ε, ineffective; in the notation here |D| < εS, i.e. τ = 1 with no rate) and
  introduces the deviation parameter. `NOTE.md` §9 has the details of Bonfioli's certified witness.
- **Read at second hand.** Ivić's zero-density bound and its range, and the bound 12/7 on [7/8, 1), are taken from Gafni–Tao's
  Table 1; Heath-Brown's twelfth moment from Trudgian–Yang §2.1; Guth–Maynard's 17/30 from Gafni–Tao Theorem 1.1(i);
  van der Corput's pair, Montgomery–Vaughan, Brun–Titchmarsh, Caro–Wei and Huxley in their standard forms. Read in the
  source: Gafni–Tao §1 (Theorem 1.2, (1.9), Table 1, the definitions of E_δ and μ); Trudgian–Yang §2.1 and Theorem 2.2;
  Bourgain §5 and Theorem 6. The proofs of Trudgian–Yang's exponent pairs were not re-read.
- **Prior art.** Apart from C91–C93, an exponent for near-misses of #307 below 1/2, conditional or not, was not found in
  the sources searched
  (arXiv math.NT; Zenodo; GitHub; the erdosproblems.com page and forum for #307, as of 6 December 2026). Apart from the
  base case above (any proved prime-gap exponent) and Bado's τ = 1, no gap exponents for #307 were found there. Lemma 4.1
  with a threshold above the parent scale, the period-2 alternation and the use of Gafni–Tao's exceptional-set bound
  for this problem were not found in the sources searched. MathSciNet, zbMATH and Google Scholar were not queried. The
  ingredients are standard: Selberg-type mean squares, von Koch, Gafni–Tao, Ingham, Guth–Maynard, Ivić, Heath-Brown,
  Trudgian–Yang, Bourgain, van der Corput, the large sieve, Brun–Titchmarsh, Caro–Wei.
- **Not proved here.** Any exponent below 5/16 under RH or below h* unconditionally; any optimality statement for these
  schemes; the remarks at the ends of §§7–8.

## 10. Checks

    /usr/bin/python3 -I rungs2.py > rungs2.out    # about 40 seconds

`rungs2.py` (standard library; it writes d for the spacing exponent s) checks, in exact rationals unless stated: the
exact period-2 cycle, its borderline equalities and τ = 5/16; the margins at η = 10⁻⁴ with β₁ = 1, their linearity at
η = 10⁻⁶ and 10⁻⁸, and τ(η); (6.1) against the general bookkeeping (6.3); the seed conditions of §7; the quadratics (8.2),
their discriminants and roots to 30 digits against the closed forms; the four pieces of Lemma 3.2 at h* and h* ± 10⁻³; and,
for each input, a search for (r, β) at root + 10⁻³ (floating point), re-checked in exact rationals with every margin of
§8, and the failure at root − 10⁻³.
