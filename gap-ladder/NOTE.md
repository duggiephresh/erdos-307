# Near-misses for Erdős #307 under the Riemann Hypothesis: a gap ladder

Status: claims C91, C92, C93, all REFEREED (two independent passes each; the referees' repairs are applied in the text
below) and all **conditional on the Riemann Hypothesis**. Reviews: `reviews/gap-ladder-0382/`, `reviews/gap-ladder-lemma-b/`, `reviews/gap-ladder-dyadic/`.
Checks: `rungs.py` (exponent recursions, fixed points, losses; output `rungs.out`) and `chain_rh.py` (the chain of §4
on real primes; output `chain_rh.out`). Both use Python 3 and the standard library only; `chain_rh.py` takes about
20 seconds. See `CLAIMS.md` for the exact wording of the claims.

## 0. Setting and statements

P and Q are finite disjoint sets of primes. Put

    M = ∏_{p∈P} p,   A/M = Σ_{p∈P} 1/p,   N = ∏_{q∈Q} q,   B/N = Σ_{q∈Q} 1/q,   S = MN,   D = MN − AB.

So D = S(1 − σ_Pσ_Q) with σ_P = A/M, σ_Q = B/N, and Erdős #307 asks for D = 0. For τ ∈ (0, 1) write

    G(τ):  for every ε > 0 there are infinitely many such (P, Q) with 0 < D ≤ S^{τ+ε}.

**Theorem 1 (C91).** Assume the Riemann Hypothesis. Then G(2 − φ) holds, where 2 − φ = (3 − √5)/2 = 0.381966…
(φ the golden ratio). The same holds with −S^{2−φ+ε} ≤ D < 0 in place of 0 < D ≤ S^{2−φ+ε}.

**Theorem 2 (C92).** Assume the Riemann Hypothesis. Then G((5 − √13)/4) holds; (5 − √13)/4 = 0.348612…, the smaller
root of 4h² − 10h + 3 = 0.

**Theorem 3 (C93).** Assume the Riemann Hypothesis. Then G((7 − √33)/4) holds; (7 − √33)/4 = 0.313859…, the smaller
root of 2h² − 7h + 2 = 0.

Theorem 3 implies Theorem 2, which implies Theorem 1 for D > 0. The three proofs share §§1–3; Theorem 1 is a single
chain (§4), Theorems 2 and 3 are pruned trees (§§5–7) that differ only in the collision bound used to prune.

All three theorems assume RH, and Theorem 3 uses it also through the Lindelöf Hypothesis, which RH implies. A Lean
formalisation of RH and of GRH for Dirichlet L-functions has been announced (https://math.mit.edu/~drew/grh/); the
theorems here are stated, and claimed, as conditional on RH.

**What these statements are not.** They are about small gaps only, not about solutions. A state with gap D closes
in one more step only if the added prime is x = u = MB/D (added to P, by (1.1) below) or y = AN/D (added to Q, by the
symmetric identity), which needs D | MB or D | AN: an event of size about 1/D in any random model. A smaller D is therefore not a step toward D = 0, and nothing here bears on
whether #307 has a solution.

## 1. One-step identities

Let (P, Q) be a state with D ≠ 0 and put u = MB/D. Adding a prime x ∉ P ∪ Q to P gives M′ = Mx, A′ = Ax + M, and

    D′ = MxN − (Ax + M)B = xD − MB = D(x − u),                                   (1.1)
    S′ = Sx,   u′ = M′B/D′ = ux/(x − u) = u + u²/g   (g = x − u),   equivalently 1/u′ = 1/u − 1/x.   (1.2)

Since MB = Sσ_Q, u = σ_Q·S/D; Q stays fixed in all constructions below, so u ≍ S/D with a fixed constant.

Call a state *clean* if D > 0 and u > max(P ∪ Q). From a clean state:

- a prime x > u is not in P ∪ Q, and D′ = D(x − u) > 0;
- if moreover g = x − u < u, then u′ = u + u²/g > u + g = x, so the resulting state is clean again;
- a prime x ∈ [u − h, u) with x > max(P ∪ Q) gives −Dh ≤ D′ < 0 (a terminal step for the negative sign).

Along any sequence of added primes x_1, …, x_n from a state (D_0, S_0, u_0), with u_{k} the target after k steps,

    D_n = D_0 ∏_{k≤n} (x_k − u_{k−1}),   S_n = S_0 ∏_{k≤n} x_k.                              (1.3)

*Clean states with u as large as wanted exist.* Start from P = {3}, Q = {2, 5, 7} (D = 210 − 59 = 151 > 0) and add
x = the least prime > max(u, max(P ∪ Q)) each time. While u ≤ max(P ∪ Q) the added primes are consecutive, so σ_P
would diverge, while D > 0 (kept by (1.1)) forces σ_Pσ_Q < 1; hence some state is clean. From then on x is the least
prime above u, so g < u by Bertrand's postulate and u′ > 2u. (A small state such as P = {2}, Q = {3} has u = 2/5 and
is not clean; this is why a starting chain is needed.)

The identities (1.1)–(1.2) were checked exactly at every step of `chain_rh.py`.

## 2. Inputs

All logarithms are natural; ψ is Chebyshev's function and θ(y) = Σ_{p≤y} log p.

**(R1) von Koch.** Under RH, ψ(x) = x + O(√x log²x) (H. von Koch, Math. Ann. 55 (1901)). Hence there is C₁ such
that for all large u and every H ≥ C₁√u log²u, the interval (u + H/2, u + H] contains at least H/(4 log u) primes.

**(R2) Mean square in short intervals.** Under RH,

    ∫_1^X (ψ(x + h) − ψ(x) − h)² dx ≪ h X log²(2X/h),   uniformly for 0 < h ≤ X.

This is due to B. Saffari and R. C. Vaughan, *On the fractional parts of x/n and related sequences. II*, Ann. Inst.
Fourier 27 (1977), no. 2, 1–30, extending Selberg (1943). *Source note:* the statement and range above are as quoted,
with this attribution, by D. A. Goldston and C. Y. Yıldırım (arXiv:math/0206292); the 1977 paper was not consulted for
the exact form. Only the shape "≪ hY·(log Y)^{O(1)}" matters below: any fixed power of log changes no exponent. On a
dyadic range it gives

    ∫_Y^{2Y} |ψ(y + h) − ψ(y) − h|² dy ≪ hY log²Y   (1 ≤ h ≤ Y).                                (2.1)

**(R3) Lindelöf.** RH implies |ζ(1/2 + it)| ≪_{ε₀} (1 + |t|)^{ε₀} for every ε₀ > 0. Used only in Lemma L (§7).

**(R4) Large sieve for well-spaced frequencies.** If t_1, …, t_K are real with |t_j − t_k| ≥ δ₀ for j ≠ k, then for
every R > 0, ∫_{−R}^{R} |Σ_j e^{i t t_j}|² dt ≪ (R + δ₀^{−1})K (H. L. Montgomery and R. C. Vaughan, *Hilbert's
inequality*, J. London Math. Soc. (2) 8 (1974), 73–82; P. X. Gallagher, Invent. Math. 11 (1970), 329–339). Used only
in §7.

**(R5) Caro–Wei.** A graph on N vertices with E edges has an independent set of size ≥ N²/(N + 2E) (Caro 1979,
Wei 1981). Used in §§5–7.

**Kusmin–Landau.** If f is real with f′ monotone and ‖f′(x)‖ ≥ λ > 0 on an interval I, then Σ_{n∈I} e(f(n)) ≪ 1/λ
(e.g. S. W. Graham and G. Kolesnik, *Van der Corput's Method of Exponential Sums*, Theorem 2.1). Used only in Lemma L.

Nothing about pair correlation, higher moments of primes in short intervals, primes in progressions or zero spacing
is used.

## 3. Lemma A: certifying many points at once

Call a point c *good for G* if (c + G/2, c + G] contains at least G/(4 log c) primes, and *good⁻ for G* if
(c − G, c − G/2] contains at least G/(4 log c) primes.

**Lemma A.** Assume RH. There is an absolute K_A such that the following holds for all large Y. Let
(log Y)³ ≤ G ≤ √Y, and let 𝒞 ⊂ [Y, 16Y] be a finite set with |c − c′| ≥ G/16 for c ≠ c′. Then at most
K_A·Y log²Y/G² points of 𝒞 are not good for G, and at most K_A·Y log²Y/G² are not good⁻ for G.

*Proof.* Put h = 7G/16. Let c ∈ 𝒞 be not good, and let y lie in the *shifted* interval I_c = [c + G/2, c + 9G/16).
Then (y, y + h] ⊂ (c + G/2, c + G]. (The point at which ψ deviates is the shifted point y, not c; this is what makes
the intervals I_c disjoint.) The primes in (y, y + h] contribute at most (G/(4 log c))·log(c + G) = G/4 + O(G/√Y) to
ψ(y + h) − ψ(y). Prime powers p^k with k ≥ 2 in an interval of length h ≤ √Y near Y: consecutive k-th powers there
are more than √Y apart, so there is at most one for each k ≤ log₂(32Y), contributing O(log²Y) = o(G) since
G ≥ (log Y)³. Hence

    h − (ψ(y + h) − ψ(y)) ≥ 7G/16 − 4G/16 − o(G) > h/9   for every y ∈ I_c.

The intervals I_c (c ∈ 𝒞) are pairwise disjoint, each of length G/16, inside [Y, 17Y]. By (2.1) on the dyadic
ranges [2^jY, 2^{j+1}Y] (−1 ≤ j ≤ 4) and Chebyshev's inequality, the set

    E = {y ∈ [Y/2, 32Y] : |ψ(y + h) − ψ(y) − h| > h/9}

has measure ≪ Y log²Y/h ≍ Y log²Y/G. Every bad c has I_c ⊂ E, so the number of bad c is ≤ |E|/(G/16). The case good⁻
is the same with I_c = [c − G, c − 15G/16), for which (y, y + h] ⊂ (c − G, c − G/2]; these I_c lie in [Y/2, 16Y]. ∎

The set E depends only on Y and G. So Lemma A applies to any G/16-separated set, however it was chosen — in
particular to a set chosen by the constructions below, after looking at the primes.

## 4. Theorem 1: the single chain

The idea: after step 1 no specific point is ever asked to have primes nearby. Each node is chosen from a
family of siblings, and the family is large enough that Lemma A guarantees a good member.

**Start.** Take a clean state with target u_0 ≥ u*, where u* depends only on K_A, C₁ and the constant K′ below (it is
fixed at the end of this section); such states exist by §1. Put G_1 = C₁√u_0 log²u_0. By (R1), u_0 is good for G_1.

**Step n ≥ 1.** Suppose the current node u_{n−1} is good for G_n. The family is the set of primes
x ∈ (u_{n−1} + G_n/2, u_{n−1} + G_n]; it has at least G_n/(4 log u_{n−1}) members. Put U_n = u_{n−1}²/G_n. The child of
x is c(x) = u_{n−1} + u_{n−1}²/g with g = x − u_{n−1} ∈ (G_n/2, G_n], so c(x) ∈ [U_n, 3U_n]. Two children satisfy
|c(x) − c(x′)| = u_{n−1}²|x − x′|/(gg′) ≥ 2u_{n−1}²/G_n² (odd primes differ by ≥ 2). Set

    G_{n+1} = K′ · u_{n−1} · (log U_n)^{3/2} / G_n.

By Lemma A (with Y = U_n), at most K_A U_n log²U_n/G_{n+1}² = K_A G_n/(K′² log U_n) children are not good for G_{n+1},
which is at most half the family once K′² ≥ 8K_A (as log u_{n−1} ≤ log U_n). So some child u_n is good for G_{n+1}.
Add its prime x_n to P. By §1 the resulting state is clean (g ≤ G_n < u_{n−1}), and by (1.3)

    D_n ≤ D_{n−1} G_n,   S_n ≥ S_{n−1} u_{n−1}.

Lemma A needs, at every step, (i) separation 2u_{n−1}²/G_n² ≥ G_{n+1}/16 and (ii) (log U_n)³ ≤ G_{n+1} ≤ √U_n.

**Exponents.** Write γ_n = log G_n/log u_0 and L_n = log u_n/log u_0 (so L_0 = 1, and U_n differs from u_n by a factor
≤ 3). Dropping constants and polylogarithms,

    γ_1 = 1/2,   γ_{n+1} = L_{n−1} − γ_n,   L_n = 2L_{n−1} − γ_n.                          (4.1)

The step exponent h_n = γ_n/L_{n−1} obeys h_{n+1} = (1 − h_n)/(2 − h_n): h = 1/2, 1/3, 2/5, 3/8, 5/13, … = F_n/F_{n+2}
(Fibonacci), with fixed point h² − 3h + 1 = 0, h* = (3 − √5)/2 = 2 − φ. In exponent form condition (i) has margin
L_{n−1} − γ_n = γ_{n+1} and condition (ii) has margins γ_{n+1} (lower) and L_n/2 − γ_{n+1} = γ_n/2 (upper); each is at
least a fixed positive multiple of L_n for every n, while constants and polylogarithms cost
O(log K′ + log L_n + log log u_0)/log u_0. As L_n grows geometrically, one u* makes (i) and (ii) hold at every step.
(With u_0 = 10^16 and K′ = 100 the upper condition already fails at step 2, so the size of u_0 matters.)

**Losses do not move the limit.** With every constant and polylogarithm kept, v_n = (γ_n, L_{n−1}) satisfies

    v_{n+1} = T v_n + e_n,   T = [[−1, 1], [−1, 2]],   |e_n| ≤ c₁(log L_n + log log u_0 + log K′)/log u_0.

T has trace 1 and determinant −1, so its eigenvalues are φ and −1/φ; the φ-eigenvector has L = φ²γ, i.e.
γ/L = 2 − φ. Write a_n for the φ-coordinate of v_n. Then a_n = φ^n(a_0 + Σ_{k<n} φ^{−1−k}e_k^{(φ)}). The series
converges because L_k grows like φ^k, so |e_k| = O((k + log log u_0 + log K′)/log u_0); its value is
a_0 + O((log log u_0 + log K′)/log u_0), which is positive for u_0 ≥ u* because a_0 > 0 for v_0 = (1/2, 1). The
(−1/φ)-coordinate grows at most like Σ_k |e_k| = O(n²/log u_0) = o(φ^n). Hence v_n = a_∞φ^n w_φ + o(φ^n) with
a_∞ > 0, and γ_n/L_{n−1} → 2 − φ exactly: the losses change the coefficient, not the ratio.

**End state.** By (1.3), log D_n ≤ log D_0 + log u_0·Σ_{k≤n} γ_k (γ_k already contains the polylogarithms of G_k) and
log S_n ≥ log S_0 + log u_0·Σ_{k≤n} L_{k−1}. Both sums grow geometrically with ratio φ, so by Stolz–Cesàro
log D_n/log S_n → 2 − φ. As S_n → ∞ and D_n > 0, for each ε > 0 all late states satisfy 0 < D_n ≤ S_n^{2−φ+ε}, and
they are distinct (S_n increases). This proves Theorem 1 for D > 0.

**Negative sign.** Demand at every step that the chosen child be good for G_{n+1} and also good⁻ for G_{n+1}; this
doubles the bad count (K′² ≥ 16K_A suffices). From a node u_n take a prime x ∈ (u_n − G_{n+1}, u_n − G_{n+1}/2]. Then
−D_nG_{n+1} ≤ D′ < 0 and S′ ≥ S_nu_n/2; x ∉ P ∪ Q because u_n − G_{n+1} ≥ U_n − G_{n+1} ≫ u_{n−1} + G_n ≥ x_n. This is
one more step with the same size bounds, so |D′| ≤ S′^{2−φ+ε} for late n. ∎

**Remarks.** (a) Restarting from a specific point every k steps (γ = 1/2 of its own scale at each restart) gives the
rational rungs τ_k = Σγ/ΣL = 1/2, 2/5, 2/5, 7/18, 12/31, 5/13, 33/86, 18/47 for k = 1, …, 8 (`rungs.out`); all exceed
2 − φ, and k = 1 is the pointwise bound from (R1) alone. (b) In the model (4.1), log D/log S falls from 0.9 to 0.38352
after 16 steps and to 0.38197 after 40 (`rungs.out`).

**Numerical illustration (`chain_rh.out`).** Five steps on real primes from u ≈ 10^{15.8} (reached by the greedy chain
of §1) to u ≈ 10^{89.9}, with S of 371 digits, in exact integer arithmetic. The identities (1.1)–(1.2) hold exactly at
every step; the children lie in [u + u²/G, u + 2u²/G]; sibling separation is 10^5 to 10^51 times the next window. The
measured step exponents 0.580, 0.383, 0.444, 0.403, 0.406 (model 1/2, 1/3, 2/5, 3/8, 5/13) exceed the model by a
polylogarithmic excess that shrinks with u, and log D/log S falls from 0.894 to 0.613. This run checks the identities
and the bookkeeping only. It is not evidence for the exponent: its goodness test asks for one prime in the upper
half-window instead of G/(4 log c), its constant is 1, and the child tried at the start of each step was always good, so the
selection step was never exercised. Among 300 children at u ≈ 10^143, the fraction with no prime within k·log c was
0.38, 0.16, 0.05 for k = 1, 2, 3 (e^{−k}: 0.37, 0.14, 0.05), i.e. much better behaved than RH guarantees.

## 5. Trees: Lemma B and the extraction step

Theorem 1 keeps one node per generation. A tree keeps many: K_{n−1} parents each spawn a family, and the next
parents are chosen among all their children. Lemma A needs the chosen children to be G_{n+1}/16-separated, and
children of different parents can be close. Lemma B controls such collisions; Caro–Wei then extracts a separated
subset.

**Lemma B (collisions; primality of x is not used).** Let U ≥ 10, G ≤ √U/10 and 1 ≤ Δ ≤ U. Let 𝒰 ⊂ [U, 2U] be a set
of K points, and for u ∈ 𝒰 let 𝒳(u) be a set of integers in (u + G/2, u + G]. Put c(u, x) = u + u²/(x − u), so
c(u, x) ∈ [U²/G, 9U²/G]. Let 𝒞(Δ) be the number of ordered pairs ((u, x), (u′, x′)) with |c(u, x) − c(u′, x′)| ≤ Δ
(diagonal included), N = Σ_u |𝒳(u)|, and for u ≠ u′ let r(u, u′) be the number of colliding pairs (x, x′) ∈ 𝒳(u) × 𝒳(u′).

1. There are no off-diagonal collisions with u = u′.
2. For u ≠ u′, each x ∈ 𝒳(u) collides with at most one x′ ∈ 𝒳(u′), and distinct x have distinct partners.
3. If r(u, u′) ≥ m ≥ 2, there are integers 1 ≤ d ≤ ⌊G/m⌋ and d/4 ≤ a ≤ 4d with |u′²/u² − a/d| ≤ 4G²/(dU).
4. If the points of 𝒰 are pairwise ≥ Δ_par apart, then 𝒞(Δ) ≤ N + K² + O(K^{3/2}G + KG³ log G/Δ_par).

*Proof.* Write g = x − u, g′ = x′ − u′ ∈ (G/2, G] and ρ = (u′/u)² ∈ [1/4, 4].

1. If u = u′ and x ≠ x′, then |c − c′| = u²|x − x′|/(gg′) ≥ U²/G² ≥ 100U > Δ.

2. Exactly, (c − c′)·gg′/u² = (u − u′)gg′/u² + g′ − ρg. Since |u − u′| ≤ U, gg′ ≤ G² and u ≥ U, the term (u − u′)gg′/u² is at
most G²/U in absolute value, and so is |c − c′|gg′/u² when |c − c′| ≤ Δ ≤ U. Hence a collision gives
|g′ − ρg| ≤ 2G²/U ≤ 0.02. The admissible g′ lie in −u′ + ℤ, so there is at most one partner. Distinct g differ by ≥ 1,
so their targets ρg differ by ≥ 1/4 > 0.04, and the partner map is injective.

3. Let the colliding pairs be (x_1, x′_1), …, (x_r, x′_r) with x_1 < … < x_r. They lie in a half-open interval of
length G/2, so some consecutive difference d = x_{j+1} − x_j satisfies 1 ≤ d ≤ G/(2(r − 1)) ≤ G/r ≤ G/m (as r ≥ 2).
Put a = x′_{j+1} − x′_j ∈ ℤ; the fractional parts of u, u′ cancel in g_{j+1} − g_j = d and g′_{j+1} − g′_j = a. Subtracting
the two instances of part 2 gives |a − ρd| ≤ 4G²/U ≤ 0.04, i.e. |ρ − a/d| ≤ 4G²/(dU). As ρ ∈ [1/4, 4], a is an
integer within 0.04 of [d/4, 4d]; since d/4 has fractional part in {0, 1/4, 1/2, 3/4}, in fact d/4 ≤ a ≤ 4d.

4. From part 3, |u′² − (a/d)u²| ≤ 4G²u²/(dU) ≤ 16G²U/d; dividing by u′ + √(a/d)·u ≥ U puts u′ in an interval of
length 32G²/d around √(a/d)·u, which contains at most 1 + 32G²/(dΔ_par) points of 𝒰. So for fixed u and m ≥ 2,

    #{u′ : r(u, u′) ≥ m} ≤ Σ_{d≤G/m} Σ_{a≤4d} (1 + 32G²/(dΔ_par)) ≤ 4G²/m² + 128G³/(mΔ_par),

and it is also ≤ K. By part 2 the colliding ordered pairs for (u, u′) number exactly r(u, u′), so

    𝒞(Δ) − N = Σ_u Σ_{u′≠u} r(u, u′) = Σ_u Σ_{m≥1} #{u′ : r(u, u′) ≥ m}.

The term m = 1 is ≤ K per u, hence K² in total. Since r ≤ G/2 + 1, only m ≤ G occur. The sum
Σ_{m≥2} min(K, 4G²/m²) is ≪ G√K (split at m ≍ G/√K; if G < √K it is ≪ G²), and Σ_{m≤G} 128G³/(mΔ_par) ≪
G³ log G/Δ_par. ∎

**Extraction.** Join two children (u, x) ≠ (u′, x′) by an edge when |c(u, x) − c(u′, x′)| ≤ Δ. Then
N + 2E = 𝒞(Δ) exactly, and Caro–Wei gives a set of at least N²/𝒞(Δ) children, any two more than Δ apart.

## 6. The tree and Theorem 2

**Generation 1 (one parent; Lemma B is not needed).** Start from a clean state with u_0 ≥ u* (§1; u* now depends also
on the constants of Lemma B and of the extraction). Put V_0 = u_0, G_1 = C₁√u_0 log²u_0. By (R1) there are at least
G_1/(4 log u_0) primes in (u_0 + G_1/2, u_0 + G_1]; their children lie in [U_1, 3U_1], U_1 = u_0²/G_1, with pairwise
spacing ≥ Δ_1 := 2u_0²/G_1² ≍ u_0/log⁴u_0. Let M_1 be their number. Choose G_2 so that Lemma A's bound on [U_1, 16U_1]
is M_1/2 (G_2 ≍ (U_1/M_1)^{1/2} log U_1 ≍ u_0^{1/2}·polylog; the spacing Δ_1 ≥ G_2/16 holds). At least M_1/2 children are
good for G_2, and one dyadic block [V_1, 2V_1] contains K_1 ≥ M_1/4 of them, pairwise ≥ Δ_1 apart.

**Generation n ≥ 2.** Suppose 𝒰_{n−1} ⊂ [V_{n−1}, 2V_{n−1}] has K_{n−1} points, each good for G_n, pairwise
≥ Δ_{n−1} apart (Δ_{n−1} = V_{n−2} for n ≥ 3), and G_n ≤ √V_{n−1}/10.

1. *Children.* Each parent has at least G_n/(4 log 2V_{n−1}) primes in its window, so there are
   N_n ≥ K_{n−1}G_n/(4 log 2V_{n−1}) children, all in [U_n, 9U_n] with U_n = V_{n−1}²/G_n (c ≤ 2V + 8V²/G ≤ 9V²/G).
2. *Extraction.* Apply the collision bound (Lemma B part 4 for Theorem 2, Lemma B″ for Theorem 3) with U = V_{n−1},
   Δ = V_{n−1}, Δ_par = Δ_{n−1}, and then Caro–Wei: there is a V_{n−1}-separated set of M_n ≥ N_n²/𝒞(V_{n−1}) children.
   Keep exactly ⌈M_n⌉ of them.
3. *Certification.* Choose G_{n+1} so that Lemma A's bound, applied on the blocks covering [U_n, 16U_n], is M_n/2:
   G_{n+1} ≍ (U_n/M_n)^{1/2} log U_n. The spacing V_{n−1} ≥ G_{n+1}/16 and the window (log U_n)³ ≤ G_{n+1} ≤ √U_n are
   checked below. At least M_n/2 kept children are good for G_{n+1}; one of the four dyadic blocks covering
   [U_n, 16U_n) contains K_n ≥ M_n/8 of them. They are the generation-n parents, V_{n−1}-separated, so Δ_n = V_{n−1}.

*Bookkeeping, uniform over paths.* Each node at generation n is the target u of a state obtained from the start by
adding n primes, one per generation, each above the current target; by §1 every such state is clean, and by (1.3)

    0 < D_n ≤ D_0 ∏_{k≤n} G_k,   S_n ≥ S_0 ∏_{k≤n} V_{k−1}.                                   (6.1)

Different parents may use the same prime; they are different states, so this is harmless.

**Exponents for Theorem 2.** Write L_n = log V_n/log u_0, γ_n = log G_n/log u_0, κ_n = log K_n/log u_0. Then, up to
losses, L_n = 2L_{n−1} − γ_n and 2γ_{n+1} = L_n − κ_n. With N_n ≍ K_{n−1}G_n and Lemma B part 4,

    log M_n = 2(κ + γ) − max(κ + γ, 2κ, 3κ/2 + γ, κ + 3γ − L_{n−2})   (κ = κ_{n−1}, γ = γ_n),

and since κ ≥ 0 the entry κ + γ never wins:

    κ_n = min(2γ_n,  κ_{n−1}/2 + γ_n,  κ_{n−1} + L_{n−2} − γ_n).                              (6.2)

From the start (L_0 = 1, γ_1 = κ_1 = 1/2, so L_1 = 3/2 and γ_2 = 1/2; the generation-1 spacing has exponent L_0) the
middle term binds from n = 2 on. At a fixed point with h = γ_n/L_{n−1}, ρ = L_n/L_{n−1} = 2 − h and r = κ_n/L_n, the
middle term gives rρ = r/2 + h, and 2h = 1 − r; hence 4h² − 10h + 3 = 0 and h = (5 − √13)/4. The other two terms of
(6.2), divided by L_n, are 2h/ρ = 0.4222 and (r − h + 1/ρ)/ρ = 0.3389, against r = 0.3028. The hypotheses hold in the
limit: G_n ≤ √V_{n−1}/10 and Lemma A's window need h < 1/2; the spacing V_{n−1} ≥ G_{n+1}/16 needs hρ = 0.576 < 1; and
r ≤ 1 − 1/ρ = 0.394 (packing). In the clean model, Σγ/ΣL = 0.349236 at n = 10 and 0.348612 by n = 30 (`rungs.out`).

*Losses.* In the binding region the map on (L_{n−1}, γ_n, κ_{n−1}) is linear,
(L, γ, κ) ↦ (2L − γ, L − γ − κ/4, κ/2 + γ), with eigenvalues (3 + √13)/4 = 2 − h, (3 − √13)/4 ≈ −0.151 and 0; the
dominant eigenvector has γ/L = h. The per-step losses are O(log L_n + log log u_0 + 1)/log u_0, so Σρ^{−k}e_k converges,
and the non-binding terms keep margins ≥ 0.036·L_n, which beats the O(log n) losses. The map is piecewise linear,
homogeneous and Lipschitz, so the finite transient costs O(Σ|e_k|). As in §4, the losses change the coefficient, not
the ratio, and γ_n/L_{n−1} → h exactly. For u_0 ≥ u*, κ_n stays positive and every window condition holds with all
constants included.

*End of proof of Theorem 2.* By (6.1), log D_n/log S_n ≤ (log D_0 + log u_0Σγ_k)/(log S_0 + log u_0ΣL_{k−1}) →
(5 − √13)/4, uniformly over the nodes of generation n. ∎

**Remark (negative sign).** Asking every kept node to be good⁻ as well, and finishing with a prime just below the
node as in §4, gives the same exponent for −S^{τ+ε} ≤ D < 0 in Theorems 2 and 3. This is not part of C92 or C93.

## 7. Lemma B″ and Theorem 3

Lemma B part 4 pays K^{3/2}G for pairs with r ≥ 2. Lemma B″ replaces that by KG (the size of the diagonal), using
part 3, a Fourier majorant, Lindelöf and the large sieve. Only the trivial bound K² for pairs with exactly one
collision remains.

**Lemma L (short sums, uniform).** Assume RH. For every ε₀ > 0, uniformly in 1 ≤ M < N and v ∈ ℝ,

    |Σ_{M≤n<N} n^{iv}| ≪_{ε₀} N/(1 + |v|) + N^{1/2}(1 + |v|)^{ε₀}.

*Proof.* It suffices to bound Σ_{n<X} for X ≤ N and subtract. For |v| ≤ 1 the trivial bound N ≤ 2N/(1 + |v|) holds.
Let |v| > 1. (a) For n > |v|/π: f(n) = (v/2π) log n has monotone f′ with 0 < |f′| = |v|/(2πn) ≤ 1/2, so
‖f′‖ ≥ |v|/(2πN) on the range, and Kusmin–Landau gives ≪ N/|v|. (b) For n ≤ X ≤ |v|/π: by Perron's formula,
Σ_{n≤X} n^{iv} = (2πi)^{−1}∫_{c−iT}^{c+iT} ζ(s − iv)X^s s^{−1} ds + O(log X) with c = 1 + 1/log X and T = X. Shifting
to Re s = 1/2, the vertical segment gives ≪ X^{1/2}(|v| + T)^{ε₀} log T and the horizontal segments
≪ X(|v| + T)^{ε₀}/T, by Lindelöf and convexity; the pole at s = 1 + iv lies outside the contour since |v| > T, and its
residue would be X/|1 + iv| = O(1) in any case. So this piece is ≪ X^{1/2}|v|^{2ε₀}. Adding (a) and (b) gives
≪ N/|v| + min(N, |v|)^{1/2}|v|^{2ε₀}, which is the claim after renaming 2ε₀. ∎

(A plain Euler–Maclaurin argument does not suffice here: for N^{1/2} < |v| < N its error ≍ |v| log(N/M) exceeds the
bound. The split above is needed.)

**Lemma B″.** Assume RH. In the setting of Lemma B, suppose the points of 𝒰 are pairwise ≥ Δ_par apart. For
1 ≤ Q ≤ G let E(Q) be the number of ordered pairs (u, u′), u ≠ u′, for which some integers 1 ≤ d ≤ Q, d/4 ≤ a ≤ 4d
satisfy |u′²/u² − a/d| ≤ 4G²/(dU). Then for every ε₀ > 0

    E(Q) ≪_{ε₀} (K²QG²/U + KQ + KQG²/Δ_par)·U^{3ε₀},

and consequently

    𝒞(Δ) ≪_{ε₀} (KG + K² + K²G³/U + KG³/Δ_par)·U^{4ε₀}.

*Proof.* Put t_u = 2 log u; since u ≤ 2U, |t_u − t_{u′}| ≥ Δ_par/U =: δ₀ for u ≠ u′. Split 1 ≤ d ≤ Q into O(log Q)
dyadic blocks D ≤ d < 2D (the top block may overshoot Q; that only adds terms). Since log is 4-Lipschitz on [1/4, ∞),
a pair counted with some d in the block satisfies

    |t_{u′} − t_u − log(a/d)| ≤ 4·4G²/(dU) ≤ ε_D := 16G²/(DU).

The tolerance is constant on the block; this is the point of the dyadic split.

*Majorant.* Let ψ(y) = e^{1−y²} ≥ 1_{[−1,1]}(y), whose Fourier transform ψ̃(s) = ∫ψ(y)e^{−isy}dy = e√π·e^{−s²/4} is
positive. Fix a smooth w ≥ 0 supported in [1/8, 8] with w ≥ 1 on [1/4, 4]; by part 3 of Lemma B, a/d always lies in
[1/4, 4], so this suffices. Put

    f_D(x) = Σ_{D≤d<2D} Σ_{1≤a≤16D} w(a/d)·ψ((x − log(a/d))/ε_D).

Every pair counted in the block has f_D(t_{u′} − t_u) ≥ 1, and all terms (including u = u′, multiplicities in (d, a),
and non-reduced fractions) are non-negative, so the number of pairs counted in the block is ≤ Σ_{u,u′} f_D(t_{u′} − t_u).
By Fourier inversion,

    Σ_{u,u′} f_D(t_{u′} − t_u) = (2π)^{−1}∫ F_D(t)·|Σ_u e^{i t t_u}|² dt,   F_D(t) = ε_D ψ̃(ε_D t)·S_D(t),

with S_D(t) = Σ_d Σ_a w(a/d) d^{it}a^{−it}. Note Σ_u e^{i t t_u} = Σ_u u^{2it}.

*The sum S_D.* Mellin inversion gives w(x) = (2π)^{−1}∫ w̃(iτ)x^{−iτ}dτ with w̃(iτ) = ∫ w(e^y)e^{iτy}dy, the Fourier
transform of a Schwartz function, so w̃(iτ) ≪_A (1 + |τ|)^{−A}. Hence

    S_D(t) = (2π)^{−1}∫ w̃(iτ)·(Σ_{D≤d<2D} d^{i(t+τ)})·(Σ_{1≤a≤16D} a^{−i(t+τ)}) dτ.

By Lemma L, each factor is ≪ D/(1 + |v|) + D^{1/2}(1 + |v|)^{ε₀} with v = t + τ; the cross term in the product,
D^{3/2}(1 + |v|)^{ε₀−1}, is at most the mean of the other two (AM–GM), so the product is
≪ D²/(1 + |v|)² + D(1 + |v|)^{2ε₀}. Peetre's inequality, (1 + |t + τ|)^{−1} ≤ (1 + |τ|)/(1 + |t|) and
(1 + |t + τ|)^{2ε₀} ≤ (1 + |t|)^{2ε₀}(1 + |τ|)^{2ε₀}, together with ∫|w̃(iτ)|(1 + |τ|)² dτ < ∞, gives

    |S_D(t)| ≪_w D²/(1 + |t|)² + D(1 + |t|)^{2ε₀},   uniformly in t and D.

(At small |v| Lemma L reduces to the trivial bound; no contour passes near a pole at this stage. The phases d^{it}
and a^{−it} are bounded separately, which only loses.)

*The integral.* Let T_D = 1/ε_D = DU/(16G²) ≤ U. For |t| > T_D log U, ψ̃(ε_D t) ≤ e√π·e^{−(log U)²/4}; against the
trivial |S_D| ≤ 32D² and |Σ_u u^{2it}|² ≤ K² this range is negligible. Below, use (R4) with δ₀^{−1} = U/Δ_par.

- The D² term of S_D. For |t| ≤ 1: ε_D D²K² = 16K²DG²/U. For dyadic R ≥ 1:
  Σ_R ε_D D²R^{−2}(R + U/Δ_par)K ≪ KDG² log U/U + KDG²/Δ_par.
- The D term of S_D, over |t| ≤ T_D log U:
  ε_D D (T_D log U)^{2ε₀}(T_D log U + U/Δ_par)K ≪ (KD + 16KG²/Δ_par)·U^{3ε₀}, since ε_D T_D = 1 and ε_D D = 16G²/U.
  The second piece does not depend on D.

Summing over the O(log Q) blocks, and absorbing KQG² log U/U (≤ the K² term) and KG² log Q/Δ_par (≤ the KQG²/Δ_par
term), gives the bound for E(Q). The diagonal a = d alone contributes about KD per block, so KQ is the floor of this
method.

*Collisions.* By Lemma B parts 1–3, 𝒞(Δ) = N + Σ_{m≥1} #{(u, u′) : u ≠ u′, r(u, u′) ≥ m}. The term m = 1 is ≤ K². For
2 ≤ m ≤ G (recall r ≤ G/2 + 1), r ≥ m gives d ≤ ⌊G/m⌋ at the tolerance 4G²/(dU) of the actual d, which is exactly what
E(⌊G/m⌋) counts. So 𝒞(Δ) ≤ N + K² + Σ_{m=2}^{G} E(⌊G/m⌋), and Σ_m G/m ≤ G log G with N ≤ K(G/2 + 1) gives the stated
bound. ∎

**Exponents for Theorem 3.** Run the tree of §6 with Lemma B″ in step 2. With N_n ≍ K_{n−1}G_n,

    M_n ≫ V_{n−1}^{−5ε₀}·min(K_{n−1}G_n,  G_n²,  V_{n−1}/G_n,  K_{n−1}Δ_{n−1}/G_n),

so, with κ = κ_{n−1}, γ = γ_n,

    κ_n = min(κ + γ,  2γ,  L_{n−1} − γ,  κ + L_{n−2} − γ) − 5ε₀L_{n−1} + (polylogarithmic losses).   (7.1)

The four terms come from the diagonal KG, the single collisions K², the term K²G³/U and the spacing term
KG³/Δ_par. (By packing, K ≤ U/Δ_par + 1, so the third term never binds before the fourth; it is kept for clarity.)

*Fixed point.* With 2γ binding, rρ = 2h with ρ = 2 − h, and 2h = 1 − r; so r = 2h/(2 − h) and 2h² − 7h + 2 = 0,
h = (7 − √33)/4 = 0.3138593…, r = 0.3722813, ρ = 1.6861407. The other three terms of (7.1), divided by L_n, are
0.40693, 0.40693 and 0.38638 against r = 0.37228; the smallest margin, 0.0141, is on the spacing term. Hypotheses:
h < 1/2 (G_n ≤ √V_{n−1}/10 and Lemma A's window γ_{n+1}/L_n = h); hρ = 0.5292 < 1 (V_{n−1} ≥ G_{n+1}/16);
r < 1 − 1/ρ = 0.4069 (packing); Q ≤ G and Δ ≤ U by construction.

*Transient and losses.* The map (7.1) is piecewise linear and homogeneous of degree 1 in (L, γ, κ). From the start of
§6 (L_0 = 1, γ_1 = κ_1 = 1/2, generation-1 spacing exponent L_0), the unperturbed orbit has all four terms tied at
n = 2, the 2γ term binding at n = 3, the spacing term at n = 4, and the 2γ term alone for every n ≥ 5, with margin
≥ 0.014·L_n (`rungs.out`). In the 2γ region the map on (L_{n−1}, γ_n) is [[2, −1], [1, −3/2]], with eigenvalues 2 − h =
1.6861 and −1.1861. The subdominant mode grows and alternates in sign, but its ratio to the dominant one is
(1.1861/1.6861)^n = 0.7035^n → 0; equivalently, the normalised map x ↦ 1/2 − x/(2 − x) has derivative
−2/(2 − h)² = −0.7035 at h. Errors injected at size O((k + log log u_0)/log u_0) are amplified at most like 1.1861^k,
which is o(1.6861^k); so the polylogarithmic losses leave the limit exactly at h. The finitely many early steps depend
continuously on the losses. A loss of δ·L_{n−1} per step in κ moves the limit by about 0.174δ (`rungs.out`: 0.1741 at
δ = 10⁻³ and 10⁻²); here δ ≈ 5ε₀, a shift of about 0.87ε₀. Given ε > 0, take ε₀ ≤ ε/5 and u_0 ≥ u*(ε₀).

*End of proof of Theorem 3.* By (6.1), log D_n/log S_n → h(ε₀) ≤ (7 − √33)/4 + ε/2 + o(1) uniformly over the nodes of
generation n, so 0 < D ≤ S^{(7−√33)/4+ε} holds for all nodes of all late generations. ∎

## 8. Remark: the single-collision term (not a claim)

Below (7 − √33)/4 the only binding term in (7.1) is the trivial count of single collisions,

    P₁ := #{(u, u′) : u ≠ u′, r(u, u′) ≥ 1} ≤ K².

All other terms are slack in the limit (margins 0.034, 0.034, 0.014 per L_n). Two facts about P₁:

1. *K² is attained under the hypotheses of Lemmas B and B″.* Fix c₀ and put u_x = c₀x/(c₀ + x). Then x − u_x =
   x²/(c₀ + x) and c(u_x, x) = u_x + u_x²/(x − u_x) = c₀ exactly. With c₀ ≈ 4U²/(3G) and integers (or primes)
   x ∈ [U, 1.15U] spaced ≥ Δ_par apart, one gets x − u_x ∈ (G/2, G], parents about Δ_par apart, and every parent has
   the child c₀; so P₁ = K(K − 1). A bound P₁ ≪ K^{2−δ} must therefore use how the parents were produced, or the
   extraction must count something other than pairs. (In this example the children still occupy almost all of their
   Δ-cells: the loss is in the pair count, not in the geometry.)
2. *What a saving would give.* If P₁ ≪ K^{2−δ} in the tree, the term 2γ_n of (7.1) becomes 2γ_n + δκ_{n−1}, and the
   fixed point solves 2h² − (7 − 2δ)h + 2 − δ = 0:

       h(δ) = (7 − 2δ − √(33 − 20δ + 4δ²))/4,

   e.g. 0.310565, 0.307161, 0.300000 for δ = 0.05, 0.1, 0.2 (`rungs.out`, which also iterates the full four-term map).
   As δ grows, other terms take over; if every off-diagonal term had its random size the limit of this scheme would be
   1 − 1/√2 = 0.292893.

The step "two common terms force a rational relation between the differences; one common term is bounded trivially"
has the same structure as the argument of S. Gilboa and R. Pinchasi, *On the union of arithmetic progressions*
(arXiv:1310.4348), for unions of progressions with distinct differences. The comparison is structural only and no
result is transferred.

## 9. Limits, sources and prior art

- **Conditional.** All three theorems assume RH; Theorem 3 uses it also through Lindelöf. No other hypothesis is used.
- **Not about solutions.** See §0. These are statements about how small a non-zero D can be made, nothing more.
- **Read at second hand.** The exact form and range of the Saffari–Vaughan bound (R2) are taken from
  Goldston–Yıldırım (arXiv:math/0206292); von Koch, Montgomery–Vaughan, Gallagher, Caro–Wei and Kusmin–Landau are
  quoted in their standard forms, not re-read. Only the shape of each input matters for the exponents.
- **Related work.** A. Gafni and T. Tao, *On the number of exceptional intervals to the prime number theorem in short
  intervals* (arXiv:2505.24017), give unconditional bounds for the exceptional set of the prime number theorem in short
  intervals in terms of zero-density estimates. Bounds of that kind are the unconditional counterpart of the input
  (R2) used in Lemma A; that paper does not concern #307, and no unconditional exponent is claimed here.
- **Near-miss instances and the infimum.** V. Bonfioli's development (Zenodo record 10.5281/zenodo.24726698, v1.77.3, 1 December 2026; companion paper on obstructions, Propositions prop:infzero and prop:effapprox) proves that the infimum of |σ(P)σ(Q) − 1| over disjoint finite prime sets is 0, and makes Bado's existence theorem (for every Y and ε > 0 there are disjoint P, Q above Y with 0 ≤ σ(P)σ(Q) − 1 < ε; ineffective) effective by a greedy "Newton ladder": Q = {2, 3, 5}, then repeatedly add the least prime ≥ 1/d, d the current deficit. His certified witness (69 primes) has |σ(P)σ(Q) − 1| ≈ 4.99·10⁻⁴⁰¹⁶. That ladder is the chain of §4 with the window replaced by the next prime above u; one such chain reaches very small values of log D/log S in practice, because the prime gaps met are small. His scaling (largest prime ≈ ε^{−1/2}) is stated as a heuristic, not proved. What C91–C93 add is a proof that infinitely many pairs reach the stated exponent, which a finite chain cannot give and which needs control of the primes in every window used. Bonfioli also stresses that the size of the defect does not measure progress towards a solution. In his computational companion (commit 046d3cf) a single prime chosen by Baker–Harman–Pintz bounds a frame gap in the derivative formulation, conditional on a stated hypothesis; that is one step for a different quantity, not a ladder or a rate for infinitely many pairs.
- **Prior art.** An exponent for near-misses of #307 of the form 0 < D ≤ S^{τ+ε}, conditional or not, was not found in
  the sources searched (arXiv searches on reciprocals of primes, Egyptian fractions with prime denominators,
  Erdős #307, exceptional sets in short intervals under RH, and resonance counts with the large sieve; public
  repositories on #307, which record single near-miss instances). The collision count of Lemma B, the bound of
  Lemma B″ and the Caro–Wei extraction feeding Lemma A were not found in the sources searched. MathSciNet, zbMATH and
  Google Scholar were not queried. The ingredients are standard: Selberg-type mean squares, von Koch, the Gaussian
  majorant with Plancherel, the large sieve, Kusmin–Landau, Lindelöf, Caro–Wei.
- **Not proved here.** Any exponent below (7 − √33)/4; any optimality statement for these schemes.

## 10. Checks

    python3 rungs.py    > rungs.out       # under a second
    python3 chain_rh.py > chain_rh.out    # about 20 seconds

`rungs.py` iterates (4.1), (6.2) and (7.1) in exact or floating arithmetic from the starts above, prints the binding
term at each generation, the fixed points and the branch margins, the eigenvalues of the binding maps, the shift of the
limit under a loss δL per step, and h(δ) of §8 (formula and full recursion). `chain_rh.py` is described at the end of
§4.
