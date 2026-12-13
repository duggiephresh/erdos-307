# Near-misses for Erdős #307: the rung (87 − √801)/188 under RH, and a lock for the trees of NOTE-2

Status: proposed claims C96 (Theorem 6) and C97 (Theorem 7). **Theorem 6 is conditional on the Riemann Hypothesis.**
Theorem 7 is a statement about the exponent bookkeeping of the method of `NOTE-2.md`; it assumes nothing. The analytic
lemmas (Lemma 4.2, Lemma C, Corollary C1, Proposition C2 with the resonance count (4.2), the clustered step) and the
arguments of §6 and §7 are proved by hand, and each has had two independent referee passes; the assembled note has had a
further whole-note pass. The repairs are applied in the text below. Reviews: `reviews/gap-ladder-0312/`. The elementary
core is checked in Lean 4 with Mathlib (`lean/Nearmiss/`; no `sorry`, standard axioms only): Lemma C's algebra
(`lemmaC_det_identity`, `partnerMap_dd2`, `lemmaC_i`, `lemmaC_ii`); τ*'s quadratic and bounds (`tauStar_quadratic`,
`tauStar_smaller_root`, `tau_limit_point`, `five_sixteenths_sub_tauStar`); the rational instance of the cycle
(`ri_stepA`, `ri_stepB`, `ri_tau`); the pairing of Theorem 7 (`lock_sum_corrected`, `lock_pair_eq_corrected`,
`capT_admissible`); and a conditional wrapper in which the analytic inputs are hypotheses (`cycle_exists_below`,
`GapLadderInputs.tower`, `gap_above_tauStar`). Checks: `rungs3.py` (the limit point of the cycle in exact arithmetic in
ℚ(√801), every constraint and its slack, a rational cycle just above τ* in exact rationals, the seed, the cap and the
pairing inequality of Theorem 7, and the numbers of the remarks in §8; output `rungs3.out`; Python 3, standard library,
under one second). This note continues `NOTE-2.md` (claims C94, C95) and uses its notation, its §1, its Lemma A (Lemma
3.1), its Lemma 4.1, its §5 and its (6.1).

## 0. Setting and statements

As in `NOTE.md` §0 and `NOTE-2.md` §0: P and Q are finite disjoint sets of primes, M = ∏_{p∈P} p, A/M = Σ_{p∈P} 1/p,
N = ∏_{q∈Q} q, B/N = Σ_{q∈Q} 1/q, S = MN, D = MN − AB, and

    G(τ):  for every ε > 0 there are infinitely many such (P, Q) with 0 < D ≤ S^{τ+ε}.

**Theorem 6 (C96).** Assume the Riemann Hypothesis. Then G(τ*) holds, where

    τ* = (87 − √801)/188 = 0.3122237053…,   the smaller root of 94τ² − 87τ + 18 = 0.

τ* lies below the exponent 5/16 of `NOTE-2.md` Theorem 4 by 2.76295·10⁻⁴.

**Theorem 7 (C97, the lock).** Let n ≥ 1 and let (h_j, r_j), 0 ≤ j < n, be real numbers with 0 < h_j < 1, r_0 = 0,
and, for every j,

    (L1)  if h_j ≤ 1/2, then r_j ≥ 1 − 2h_j;
    (L2)  if j + 1 < n, then r_{j+1} ≤ c(h_j)/(2 − h_j),   c(h) := min(2h, (1 + h)/2).

Put W_0 = 1 and W_{j+1} = (2 − h_j)W_j. Then

    Σ_{j<n} W_j (h_j − 5/16) ≥ 0,                                                                       (0.1)

with equality only if n is even and (h_j, h_{j+1}) = (1/3, 3/10) for every even j. Every tree of the method of
`NOTE-2.md` grown from one clean seed satisfies (L1) and (L2) at every generation (§7.1), and then every node of
generation n has log D_n/log S_n ≥ min(τ_0, 5/16) − O(1/log V_0), uniformly in n and in the schedule, where τ_0 is the
ratio of the seed (§7.3).

So no schedule of the trees of `NOTE-2.md`, periodic or not and with any thresholds β, gets below 5/16. Theorem 6
gets below it with two ingredients outside that class: the collision bound of Proposition C2 for β < 1, which rests on
a three-collision curvature lemma (Lemma C), and a clustering of the parents into an interval of length V^{1−e}
before the step (§5). Its cycle violates (L2) at the clustered step (§6.4).

**What these statements are not.** As in `NOTE.md` §0, they concern small non-zero gaps only. A state with gap D closes
in one more step only if D | MB or D | AN, so a smaller D is not a step toward D = 0, and nothing here bears on whether
#307 has a solution. Theorem 7 is a limit of one method, not a lower bound for G.

## 1. What is used from NOTE-2, and what is added

From `NOTE-2.md`: the step and its bookkeeping (§1, (1.1), (1.2)); the inputs (R1)–(R3), (U4), (U7), (U8) (§2);
Lemma 3.1 (Lemma A under RH); Lemma 4.1; the setting of §5, Lemma 5.1, the majorant and Mellin parts of Lemma 5.2,
and Corollary 5.3; the collision exponent (6.1); the seed of §7. Throughout, u ∈ [U, 2U] is the target of a clean state
(a rational number), a child of u is c(u, X) = u + u²/m with X an integer (a prime) and m = X − u ∈ (G/2, G], and
δ = u′ − u for two parents u ≠ u′.

Added here: Lemma 4.2 (Lemma 4.1 with the parent distance in the tolerance), Lemma C and Corollary C1 (§3),
Proposition C2 (§4), the clustered step (§5), the cycle (§6) and the lock (§7).

At β < 1, `NOTE-2.md` Lemma 4.1 has the term (U + Δ)G/U², and in Corollary 5.3 it produces the spacing term G³K/Δ_par
whatever β is. Used as in Corollary 5.3 that term caps a step at r′ ≤ (1 − h)/(2 − h), the same cap that packing gives
at β ≥ 1; inside the min(K², ·) of `NOTE-2.md` (5.1) the cap becomes (1 + h)/(2(2 − h)) for h ≥ 1/3 (§7.1). Its source
is the parent offset u − u′ in u²/m − u′²/m′: two parents at distance |δ| > Δ have an exact partner map with curvature ≍
|δ|/U², which is not negligible on a window of length G at tolerance ΔG²/U². Lemma C uses that curvature instead of
fighting it: three collisions of one far pair are either collinear, and then close together, or widely spaced.

## 2. Linearisation with the parent distance

**Lemma 4.2.** Under the hypotheses of `NOTE-2.md` Lemma 4.1, assume also |u′ − u| ≤ L′. Then the conclusion of
Lemma 4.1 holds with ε(d) replaced by

    ε(d; L′) := ΔG²/(dU²) + (L′ + Δ)G/U².

In particular:
- (near pairs) if |u′ − u| ≤ Δ, then ε(d; Δ) ≤ 3ΔG²/(dU²), since d ≤ G;
- (far pairs) if L < |u′ − u| ≤ 2L with L ≥ Δ, then ε(d; 2L) ≤ ΔG²/(dU²) + 3LG/U².

*Proof.* In the proof of Lemma 4.1 the bound |u − u′| ≤ U enters only through |u²/m − u′²/m′| ≤ |u − u′| + Δ ≤ U + Δ,
which defines e₂ = (U + Δ)G/U². With |u − u′| ≤ L′ the same lines give e₂ = (L′ + Δ)G/U²; nothing else changes. For
far pairs, L′ + Δ ≤ 2L + L = 3L. ∎

So near pairs behave as in the case β ≥ 1 (no separate G/U term), and the floor of a far pair is 3LG/U², not UG/U².

## 3. Three collisions of one pair

Fix 0 < h < 1/2 and β > 0 with β + 3h < 2, and put G = U^h, Δ = U^β. Assume U is so large that

    G ≤ U/30   and   5ΔG³/U² ≤ 1/2.                                                                    (3.1)

Both hold for U ≥ U₀(h, β), with an explicit U₀: the second reads U^{2−β−3h} ≥ 10. Put η₀ = 5ΔG²/U²; by (3.1),
η₀G ≤ 1/2, so η₀ < 1/2.

For parents u ≠ u′ in [U, 2U] with δ = u′ − u, let Φ(m) = u′²m/(u² − δm) on [G/2, G]. A *collision* of (u, u′) is a
pair of integers (X, X′) with m = X − u, m′ = X′ − u′ both in (G/2, G] and |c(u, X) − c(u′, X′)| ≤ Δ.

**Lemma C.** Let (X_i, X′_i), i = 1, 2, 3, be collisions of (u, u′) with X₁ < X₂ < X₃. Write m_i = X_i − u,
m′_i = X′_i − u′, d_i = m_{i+1} − m_i and a_i = m′_{i+1} − m′_i (i = 1, 2); these are integers, since X_i, X′_i are. Then:

- (i) if d₁a₂ = d₂a₁, then d₁d₂ ≤ 180ΔG²/|δ|;
- (ii) if d₁a₂ ≠ d₂a₁, then d₁d₂(d₁ + d₂) ≥ U²/(9|δ|).

Moreover each X has at most one partner X′, and |m′ − Φ(m)| ≤ η₀ for every collision.

*Proof.* *Partner map.* Since c(u, X) = u + u²/m, a collision with ϵ := c(u, X) − c(u′, X′), |ϵ| ≤ Δ, gives
u′²/m′ = y₀ − ϵ with y₀ := u²/m − δ. Hence m′ − Φ(m) = u′²/(y₀ − ϵ) − u′²/y₀ = ϵm′/y₀. As |δ| ≤ U and m ≤ G,
y₀ ≥ U²/G − U ≥ (29/30)U²/G by (3.1), and m′ ≤ G; so |m′ − Φ(m)| ≤ (30/29)ΔG²/U² ≤ η₀. (The constant 5 in η₀ is
generous; any constant ≥ 30/29 would do, and 5 only changes the constants 180, 9 and 18 below.) Two partners of one X
are integers differing by at most 2η₀ < 1, hence equal.

*Curvature.* Φ″(m) = 2δu²u′²/(u² − δm)³. Since |δm| ≤ UG ≤ u²G/U, u² − δm = u²(1 + θG/U) with |θ| ≤ 1, and
u′²/u⁴ ∈ [1/(16U²), 4/U²]. With G/U ≤ 1/30, (1 − 1/30)⁻³ < 9/8 and (1 + 1/30)³ < 9/8, so

    |δ|/(9U²) ≤ |Φ″| ≤ 9|δ|/U²   on [G/2, G],

and Φ″ has constant sign there.

*The determinant identity.* Write m′_i = Φ(m_i) + ρ_i, |ρ_i| ≤ η₀, and Φ[·, ·], Φ[·, ·, ·] for divided differences.
Then a_i = d_iΦ[m_i, m_{i+1}] + ρ_{i+1} − ρ_i, and since Φ[m₂, m₃] − Φ[m₁, m₂] = (d₁ + d₂)Φ[m₁, m₂, m₃],

    d₁a₂ − d₂a₁ = d₁d₂(d₁ + d₂)Φ[m₁, m₂, m₃] + E,   E := d₁ρ₃ − (d₁ + d₂)ρ₂ + d₂ρ₁,                (3.2)

exactly. Here Φ[m₁, m₂, m₃] = Φ″(ξ)/2 for some ξ ∈ (m₁, m₃), and |E| ≤ 2η₀(d₁ + d₂) < η₀G, since
d₁ + d₂ = m₃ − m₁ < G/2.

(i) If d₁a₂ = d₂a₁, (3.2) gives d₁d₂(d₁ + d₂)|Φ″(ξ)|/2 = |E| ≤ 2η₀(d₁ + d₂), so d₁d₂ ≤ 4η₀/|Φ″(ξ)| ≤
4·5ΔG²/U²·9U²/|δ| = 180ΔG²/|δ|.

(ii) Otherwise d₁a₂ − d₂a₁ is a non-zero integer, so (3.2) gives d₁d₂(d₁ + d₂)|Φ″(ξ)|/2 ≥ 1 − η₀G ≥ 1/2, and
d₁d₂(d₁ + d₂) ≥ 1/|Φ″(ξ)| ≥ U²/(9|δ|). ∎

The integrality of d_i and a_i is where it is used that the added numbers X, X′ are integers; the parents themselves are
rationals and play no arithmetic role. The parent spacing and the primality of X, X′ are not used. The condition
5ΔG³/U² ≤ 1/2 is needed up to a constant: (ii) can fail once η₀G exceeds 1, where 1 − η₀G changes sign.

**Corollary C1 (one pair).** Let ν = ν(u, u′) be the number of X ∈ 𝒳(u) that have a partner in 𝒳(u′), list them in
increasing order, and call the ν − 1 differences of consecutive m's the *gaps* of the pair. Put

    S(δ) = (180ΔG²/|δ|)^{1/2},   g*(δ) = (U²/(18|δ|))^{1/3},

and let σ(u, u′) be the number of gaps ≤ S(δ). Then

    ν(u, u′) ≤ 2 + 2σ(u, u′) + G/g*(δ).

*Proof.* Call a gap small if it is ≤ S(δ), huge if it is ≥ g*(δ), and medium otherwise. If two consecutive gaps d₁, d₂
are both > S(δ), then d₁d₂ > 180ΔG²/|δ|, so by Lemma C(i) the triple is not collinear, and by (ii)
2max(d₁, d₂)³ ≥ d₁d₂(d₁ + d₂) ≥ U²/(9|δ|), i.e. max(d₁, d₂) ≥ g*(δ). Hence the right neighbour of a medium gap is small
or huge, or the medium gap is the last one. This map is injective, so #medium ≤ #small + #huge + 1. The gaps sum to
less than G/2, so #huge ≤ G/(2g*(δ)). Therefore ν − 1 ≤ 2#small + 2#huge + 1 ≤ 2σ + G/g*(δ) + 1. ∎

If |δ| ≤ Δ then S(δ) > G, every gap is small, and C1 says only ν ≤ 1 + σ, which needs neither (i) nor (ii).

## 4. The collision count for β < 1 and clustered parents

**Proposition C2.** Assume RH. Take the setting of `NOTE-2.md` §5: 𝒰 ⊂ [U, 2U], |𝒰| = K, pairwise spacing ≥ Δ_par with
Δ_par ≤ U; G = U^h, Δ = U^β with 0 < h < 1/2; 𝒳(u) a set of integers in (u + G/2, u + G]; N = Σ|𝒳(u)| and 𝒞 the number
of ordered pairs of children within Δ (diagonal included). Assume moreover β + 3h < 2, and let L_max with
Δ ≤ L_max ≤ U satisfy |u − u′| ≤ L_max for all u, u′ ∈ 𝒰. Then for every ε₀ > 0 and U ≥ U₀(h, β, ε₀),

    𝒞 ≪_{ε₀} U^{ε₀} ( KG + K²(1 + G(L_max/U²)^{1/3}) + ΔG³K/(UΔ_par) + G³(ΔL_max)^{1/2}K/(UΔ_par) ).

The four terms are called the diagonal term, the single-collision terms (K² and the Lemma C term K²G(L_max/U²)^{1/3}),
T3 and T4. No condition relating β to 1 − 2h is needed. The hypothesis Δ ≤ L_max ≤ U forces β ≤ 1; at β = 1 there
are no far pairs and the bound is `NOTE-2.md` Corollary 5.3; for L_max = U it is the unclustered form.

*Proof.* *Step 1 (reduction to gaps).* β + 3h < 2 gives β < 2 − 2h, so `NOTE-2.md` Lemma 5.1 applies:
𝒞 = N + Σ_{u≠u′} ν(u, u′), and N ≤ K(G/2 + 1). Call a pair *near* if |δ| ≤ Δ and *far* otherwise; split the far pairs
into the classes L < |δ| ≤ 2L, L = 2^kΔ, k ≥ 0, L < L_max (O(log U) classes). For a near pair, ν ≤ 1 + σ with σ the
number of all its gaps (all are ≤ G/2). For a far pair of class L, Corollary C1 applies ((3.1) holds for U ≥ U₀) and
gives ν ≤ 2 + 2σ + G/g*(δ), where σ counts the gaps ≤ S(δ) ≤ S_L := (180ΔG²/L)^{1/2}, and
G/g*(δ) ≤ G(18L_max/U²)^{1/3}. Hence

    𝒞 ≤ N + 2K² + 18^{1/3}K²G(L_max/U²)^{1/3} + 2Σ_near σ + 2Σ_L Σ_{class L} σ.                   (4.1)

*Step 2 (each gap gives a resonance).* Let (X, X′), (X + d, X′ + a) be consecutive collisions of a pair, with gap d. By
Lemma 4.2, a ≥ 1, a/d ∈ [1/5, 5] and |log(u′/u) − ½log(a/d)| ≤ 3ε, where ε = 3ΔG²/(DU²) for a near pair and
ε = ε_L(D) := ΔG²/(DU²) + 3LG/U² for a far pair of class L, whenever d ≥ D. For dyadic D, let E(D; ε) be the number of
(u, u′, d, a) with u ≠ u′ ∈ 𝒰, D ≤ d < 2D, D/5 ≤ a < 10D and |log(u′/u) − ½log(a/d)| ≤ 3ε. For fixed (u, u′), the gaps
of length in [D, 2D) are disjoint subintervals of an interval of length G/2, so there are at most G/(2D) of them; so the
gaps of length in [D, 2D) of all near pairs number at most (G/(2D))E(D; 3ΔG²/(DU²)), and those of the far pairs of
class L with D ≤ min(S_L, G) at most (G/(2D))E(D; ε_L(D)).

*Step 3 (the resonance count).* `NOTE-2.md` Lemma 5.2 and the proof of its Corollary 5.3 use the tolerance ε_J only
through U⁻³ ≤ ε_J ≤ 1 (the Fejér majorant is built at width 6ε_J, and T_J = 1/ε_J); they give, under RH, for every such
ε and every ε₀ > 0,

    E(D; ε) ≪_{ε₀} U^{ε₀} ( DK + εD²K·U/Δ_par ).                                                      (4.2)

Both tolerances of Step 2 lie in [U⁻³, 1] for large U (β + 2h < 2 and h < 1).

*Step 4 (summing).* For near pairs, (G/(2D))·(4.2) ≪ U^{ε₀}(GK + ΔG³K/(UΔ_par)) for each of the O(log U) values of
D ≤ G. For a far class L,

    (G/(2D))E(D; ε_L(D)) ≪ U^{ε₀}( GK + ΔG³K/(UΔ_par) + LG²DK/(UΔ_par) ),

and D ≤ min(S_L, G) gives LG²DK/(UΔ_par) ≤ LG²S_LK/(UΔ_par) = 180^{1/2}G³(ΔL)^{1/2}K/(UΔ_par), which increases with L
and is at most 180^{1/2}G³(ΔL_max)^{1/2}K/(UΔ_par). (If S_L ≥ G, the cap D ≤ G gives at most LG³K/(UΔ_par) ≤
180ΔG³K/(UΔ_par), a multiple of T3; if S_L < 1 there are no gaps to count.) Summing over the O(log²U) pairs (L, D) and
inserting into (4.1) gives the claim, after renaming ε₀. ∎

## 5. The clustered step in exponents

A *clustered step* with parameters (h, β, e), 0 < h < 1/2, 0 < e < 1 − β, β + 3h < 2, acts on a generation 𝒰 ⊂ [V, 2V]
with |𝒰| = K = ⌈V^r⌉ points pairwise ≥ V^s apart (`NOTE-2.md` §1) as follows.

1. *Certification.* Discard the parents that are not good for G = V^h (Lemma 3.1, applied to all of 𝒰). At least K/2
   remain when r > 1 − 2h.
2. *Clustering.* Cover [V, 2V] by ⌈V^e⌉ intervals of length ≤ V^{1−e}. One of them contains ≥ K/(2⌈V^e⌉) ≥ V^{r−e}/4
   good parents; keep exactly K_c = ⌈V^{r−e}/4⌉ of them. They lie in an interval of length L_max = V^{1−e} ≥ Δ, are
   pairwise ≥ V^s apart, and each has ≥ G/(4 log 2V) primes in (u + G/2, u + G].
3. *Children, extraction, next generation:* as in `NOTE-2.md` §1, steps 2–4, with K_c parents and with
   Proposition C2 (L_max = V^{1−e}) in place of Corollary 5.3.

Lemma 3.1 is applied before the clustering, so its condition is r > 1 − 2h, not r − e > 1 − 2h; the exceptional set of
Lemma 3.1 depends only on (Y, G), so the choice of the cluster after looking at the primes is allowed. The parents of
the cluster are all u_c(1 + O(V^{−e})), and their children lie in [u_c²/G, 2u_c²/G](1 + O(V^{−e})), a range of length
≍ V^{2−h} ≍ V′; so the next generation is not clustered.

Write r_c = r − e and l = 1 − e. With K_c = V^{r_c + o(1)}, Proposition C2 gives 𝒞 ≤ V^{C_cl + o(1)} with

    C_cl = max( r_c + h,  2r_c,  2r_c + h − (1 + e)/3,
                r_c + (1 − s) + β + 3h − 2,                                    [T3]
                r_c + (1 − s) + 3h + β/2 + l/2 − 2 ),                          [T4]                     (5.1)

and the step produces state exponents (r′, s′) at the next generation provided

    (a) r > 1 − 2h;   (b) s > h;   (c) β + 3h < 2 and 0 < e < 1 − β;
    (d) r′ < (2r_c + 2h − C_cl)/(2 − h),   s′ = β/(2 − h).                                             (5.2)

These replace (1.2) of `NOTE-2.md` for this step; the reasoning is the same (Caro–Wei gives ≥ N²/(4𝒞) children in one
dyadic block, N ≥ K_cG/(16 log 2V), and all losses are V^{o(1)}). C_cl has slope ≤ 2 in r_c and is nonincreasing in s,
so the output of (d) is nondecreasing in (r, s), as in `NOTE-2.md` §7. Packing is again a consequence of (d).

An *ordinary step* (h, β) with β ≥ 1 is the step of `NOTE-2.md` §1 with collision exponent (6.1):
C = max(r + h, 2r, r + (1 − s) + β + 3h − 2), and conditions (1.2).

## 6. Theorem 6: a clustered period-2 cycle (RH)

Alternate a clustered step A with parameters (x, β_A, e) and an ordinary step B with parameters (y, β_B), β_B = 1. The
state exponents are (r_A, s_A) before A and (r_B, s_B) before B. Along the generations before A, as in `NOTE-2.md` §7,

    log D/log S → τ(x, y) = (x + (2 − x)y)/(3 − x).                                                   (6.1)

### 6.1 The limit point

Make five constraints active: at A, the diagonal, the K² and the Lemma C terms of (5.1) coincide (r_c = x and
e = 3x − 1), so C_cl = 2r_c and the output of A is 2x/(2 − x) = r_B; at B, Lemma A holds with equality,
y = (1 − r_B)/2; and the K² term is the maximum at B, so its output is 2y/(2 − y) = r_A = r_c + e = 4x − 1. Then
y = (2 − 3x)/(2(2 − x)), and the closure 4x − 1 = 2y/(2 − y) = 2(2 − 3x)/(6 − x) is

    4x² − 31x + 10 = 0,   x* = (31 − √801)/8 = 0.3372570755…,   y* = 0.2971682390…,

and by (6.1), τ(x*, y*) = (2 − x*)/(2(3 − x*)) = (87 − √801)/188 = τ*. The other values at the limit point are
e* = 3x* − 1 = 0.0117712…, r_A = 4x* − 1 = 0.3490283…, r_c = x*, r_B = 2x*/(2 − x*) = 0.4056635…, and
s_A = 1/(2 − y*) = x* + 1/4 = 0.5872571…. All these identities hold exactly in ℚ(√801) (`rungs3.out`, Part 1).

*The threshold β_A.* With s_B = β_A/(2 − x*), the β_A-dependent constraints are: T3 at B ≤ 2r_B, i.e.
β_A ≥ (2 − x*)(3y* − r_B) = (6 − 13x*)/2 = 0.8078290…; T4 at A ≤ 2r_c, i.e. β_A ≤ 1/2 + x* = 0.8372571… (with
L_max = V^{1−e}; with L_max = V it would be β_A ≤ 3/2 − 2x* = 0.8254858…); and weaker ones (T3 at A, β_A + 3x* < 2,
packing, s_B > y*). We take β_A = 41/50, inside both intervals.

| constraint at the limit point (β_A = 41/50, β_B = 1) | slack |
|---|---|
| A: diagonal, K², Lemma C terms (all equal to C_cl = 2x*) | 0 (active) |
| A: 2r_c − T3 | +9.274·10⁻² |
| A: 2r_c − T4 (L_max = V^{1−e}; with L_max = V: +2.743·10⁻³) | +8.629·10⁻³ |
| A: Lemma A, r_A − (1 − 2x*) = 2e* | +2.354·10⁻² |
| A: separation, s_A − x* | 1/4 |
| A: Lemma C and Proposition C2, 2 − β_A − 3x* | +0.1682 |
| A: L_max ≥ Δ, 1 − e* − β_A | +0.1682 |
| A: the cluster holds K_c points, 1 − e* − r_c − s_A | +6.371·10⁻² |
| A: packing, (2 − x* − β_A)/(2 − x*) − r_B | +0.1012 |
| B: 2r_B − (r_B + y*) (diagonal) | +0.1085 |
| B: 2r_B − T3 | +7.320·10⁻³ |
| B: K² term (the maximum) | 0 (active) |
| B: Lemma A, r_B − (1 − 2y*) | 0 (active) |
| B: separation, s_B − y* | +0.1960 |
| B: β_B + 2y* < 2 | +0.4057 |
| B: packing, (1 − y*)/(2 − y*) − r_A | +6.371·10⁻² |

Lemma A at B holds with equality, so the limit point is not used as it stands; nor is β_B = 1 perturbed (`NOTE-2.md`
Lemma 4.1 without the G/U term allows β = 1).

### 6.2 The perturbation

Let F(x) = 2y₀(x)/(2 − y₀(x)) − (4x − 1) with y₀(x) = (2 − 3x)/(2(2 − x)). Then F(x*) = 0, y₀ is decreasing
(y₀′ = −2/(2 − x)²), and t ↦ 2t/(2 − t) is increasing, so F is decreasing and F(x* − η) > 0 for small η > 0. For such η
take

    x = x* − η,  e = 3x − 1,  r_B = 2x/(2 − x) − η₁,  y = (1 − r_B)/2 + η₂,  r_A = 2y/(2 − y) − η₃,
    s_A = 1/(2 − y) − η₄,  s_B = β_A/(2 − x) − η₄,  β_A = 41/50,  β_B = 1,

with 0 < η₁, η₂, η₃, η₄ small in terms of η, so that r_c = r_A − e > x (possible since F(x) > 0). Then the five active
constraints become strict or harmless: at A, C_cl = 2r_c (the Lemma C term equals 2r_c, the diagonal is below it), the
output of A exceeds r_B by η₁; Lemma A at B has margin η₂; the output of B exceeds r_A by η₃ (the K² term is the maximum
at B for small perturbations); and the spacings close with margin η₄. Every other constraint of the table changes by
O(η + η₁ + … + η₄) and keeps its sign. By continuity τ(x, y) → τ* as η → 0.

*A rational instance* (`rungs3.out`, Part 2, exact rationals): x = 843/2500 (= x* − 5.71·10⁻⁵), e = 29/2500,
β_A = 41/50, y = 148613/500000, β_B = 1, (r_A, s_A) = (0.349097, 0.587275), (r_B, s_B) = (0.40557, 0.493143).

| condition | margin |
|---|---|
| A: Lemma A (before clustering), r_A − (1 − 2x) | +2.350·10⁻² |
| A: separation, s_A − x | +0.2501 |
| A: diagonal below K², r_c − x | +2.97·10⁻⁴ |
| A: Lemma C and Proposition C2, 2 − 3x − β_A | +0.1684 |
| A: C_cl = 2r_c = Lemma C term; T4 below it by | 8.97·10⁻³ |
| A: closure, output − r_B | +1.095·10⁻⁵ |
| A: closure, β_A/(2 − x) − s_B | +1.09·10⁻⁶ |
| B: Lemma A, r_B − (1 − 2y) | +2.20·10⁻⁵ |
| B: separation, s_B − y | +0.1959 |
| B: β_B + 2y < 2 | +0.4055 |
| B: closure, output − r_A | +1.098·10⁻⁵ |
| B: closure, β_B/(2 − y) − s_A | +2.00·10⁻⁶ |
| packing at A and B (consequences) | +0.1013, +6.36·10⁻² |

and τ(x, y) = 1039284241/3328500000 = 0.3122380…, which is τ* + 1.43·10⁻⁵ and 5/16 − 2.62·10⁻⁴. The closure at A
holds also with T4 computed at L_max = V (margin unchanged, since T4 is not the maximum).

**Invariance and losses.** As in `NOTE-2.md` §7: C in (6.1) of `NOTE-2.md` and C_cl in (5.1) have slope ≤ 2 in r (or
r_c) and are nonincreasing in s, so every output is nondecreasing in the input exponents; Lemma A and the separation
conditions are monotone; and each generation is trimmed to exactly ⌈V^{r}⌉ points with spacing ≥ V^{s}, so every
cycle starts from the same exponents. The losses (logarithms, Caro–Wei and dyadic constants, the factor 4 of the
pigeonhole, the U^{ε₀} of Proposition C2 and Corollary 5.3, Lemma 3.1's constant, the V^{O(1/log V)} in s′) are
V^{o(1)} per step, below the fixed margins once V₀ is large.

### 6.3 Lemma C at the cycle

At step A, (3.1) reads U^{2−β_A−3x} ≥ 10 and U^{1−x} ≥ 30; at the rational instance the first is U ≥ 10^{5.94}, which
holds from some generation on, since the scales grow doubly exponentially (and from the start if V₀ is large).

At every point of §6.2, x = (1 + e)/3. Then Lemma C(ii) is vacuous at step A: a curved triple of a pair with
|δ| ≤ L_max would need 1/2 ≤ d₁d₂(d₁ + d₂)|Φ″|/2, while d₁d₂(d₁ + d₂) < G³/32 and |Φ″| ≤ 9L_max/U² give at most
(9/64)U^{3x + (1−e) − 2} = 9/64. So the proof uses only Lemma C(i) and the counting of Corollary C1, in which
G/g* ≤ 18^{1/3}G(L_max/U²)^{1/3} = 18^{1/3} is bounded: the Lemma C term of (5.1) is K_c² up to a constant.

### 6.4 The cycle and Theorem 7

Step A outputs r_B = 0.40557, above the cap c(x)/(2 − x) = (1 + x)/(2(2 − x)) = 3343/8314 = 0.402093 of (L2) at
x = 843/2500 by 3.48·10⁻³; step B respects (L2) (r_A = 0.349097 against 2y/(2 − y) = 0.349108). So the cycle is not a
tree of the class of Theorem 7, as it must not be. The excess comes from the K² cap 2x/(2 − x), which at x > 1/3
exceeds (1 + x)/(2(2 − x)), the most that the floor of `NOTE-2.md` (5.1) allows inside its min(K², ·) (§7.1);
Proposition C2 with clustering at e = 3x − 1 lets the K² term bind there.

### 6.5 Seed

Start from a clean state with u₀ large (`NOTE.md` §1) and take one step with window G₀ = u₀^{3/5}; by (R1) the interval
(u₀ + G₀/2, u₀ + G₀] contains ≥ G₀/(4 log u₀) primes. As in `NOTE-2.md` §7, their children lie in [u₀ + V₁, u₀ + 2V₁],
V₁ = u₀^{7/5}, cells of length V₁^{s_A} correspond to g-intervals of length H ≤ u₀^{(7/5)s_A − 4/5}, where
(7/5)s_A − 4/5 = 0.0222 > 0 at the rational instance, and Brun–Titchmarsh (U4) gives ≫ V₁^{1−s_A−o(1)} occupied cells.
One child in every other occupied cell, in the dyadic block holding most of them, gives ≫ V₁^{1−s_A−o(1)} points
pairwise ≥ V₁^{s_A} apart; as 1 − s_A − r_A = 0.0636 > 0, this is a generation with exponents (r_A, s_A), the input of
step A. The seed parent is a single point, so Lemma A is not needed for it; the first step A uses Lemma 3.1 with margin
r_A − (1 − 2x) = 0.0235. (The seed step itself has h₀ = 3/5 > 1/2 and is certified by von Koch, as Theorem 7 requires
of a first step.)

*End of proof of Theorem 6.* Given ε > 0, take η with τ(x, y) ≤ τ* + ε/2 in §6.2, then η₁, …, η₄ and V₀ large. Every
node of a generation before step A is the target of a clean state with D > 0 (`NOTE-2.md` §1), and by (1.1) of
`NOTE-2.md`, log D/log S ≤ τ(x, y) + o(1) uniformly over these nodes, the seed's log D₀, log S₀ and its single step
being negligible. S increases along the generations, so the states are distinct, and G(τ*) holds. ∎

*Remark (not a claim).* A linear-programming search over period-2 cycles built from the two step types (ordinary,
clustered, and clustered with L_max ≤ Δ), with the windows on a refined grid, found nothing below τ*; at fixed windows
every condition is linear in (r_A, r_B, e, β_A, β_B). The search did not include the ordinary step with the min(K², ·)
of `NOTE-2.md` (5.1); this does not matter at a window x > 1/3, where (1 + x)/2 < 2x and the clustered step certifies
more, nor at a window below 1/3, where both caps are 2x. Periods ≥ 3 were searched less: one search at period 3 found
nothing below 0.3138. No optimality statement is made.

## 7. Theorem 7: the lock

### 7.1 The class, and why (L1) and (L2) hold for it

A *tree of the method of `NOTE-2.md`* is grown from one clean seed state; generation 0 is its target (K₀ = 1, r₀ = 0).
At generation j the nodes are K_j = V_j^{r_j} targets in [V_j, 2V_j], pairwise ≥ V_j^{s_j} apart; each node takes one
prime x = u + m with m ∈ (G_j/2, G_j], G_j = V_j^{h_j}, 0 < h_j < 1, added to P (adding it to Q has the same
dynamics). The primes are certified by von Koch (R1) when h_j > 1/2 (any K_j), or by Lemma 3.1 when h_j ≤ 1/2, which
needs r_j > 1 − 2h_j. The next generation is extracted by Caro–Wei (or greedy deletion) from one of the collision bounds
of `NOTE-2.md`, and trimmed; it obeys packing. The collision bounds of `NOTE-2.md` are: the count (5.1) with its
min(K², ·), in exponents (6.3), with E_RH under RH or any of the bounds (6.2) unconditionally; its consequence
Corollary 5.3 (any β < 2 − 2h; for β < 1 it carries the term G³K/Δ_par); and the trivial bound 𝒞 ≤ N + K²(G/2 + 1)
of Lemma 5.1(3). Lemma C, Proposition C2 and the clustering are not part of the method.

(L1) is Lemma 3.1's condition (at h_j = 1/2 Lemma 3.1 needs r_j > 0; von Koch needs h_j > 1/2); the unconditional
Lemma 3.3 needs r_j > (3 − 5h_j)/2, which implies it. In particular a single parent cannot be certified at h < 1/2
(Lemma 3.1's exceptional count Y log²Y/G² exceeds 1/2), so a first step has h₀ ≥ 1/2. For (L2): Caro–Wei certifies at
most N²/B children, where B is the bound used, N ≤ K(G/2 + 1), and B ≥ N.
- Corollary 5.3: B ≥ K², so K′ ≤ (G/2 + 1)² and r′ ≤ 2h/(2 − h) + o(1). If β ≥ 1, packing gives K′ ≤ 9V′/Δ + 1, so
  r′ ≤ (2 − h − β)/(2 − h) ≤ (1 − h)/(2 − h). If β < 1, B ≥ G³K/Δ_par, so for K ≥ 2 (where (K − 1)Δ_par ≤ U)
  K′ ≤ (KG)²Δ_par/(G³K) ≤ 2U/G and r′ ≤ (1 − h)/(2 − h) + o(1); for K = 1, K′ ≤ N ≤ G and r′ ≤ h/(2 − h).
- The trivial bound: K′ ≤ N²/(N + K²G/2) ≤ 2G, so r′ ≤ h/(2 − h) + o(1).
- (5.1) with the min, i.e. (6.3). Caro–Wei gives r′ ≤ (2r + 2h − C)/(2 − h) + o(1), with C from (6.3). Every bound E of
  `NOTE-2.md` (6.2), and E_RH, is at least E_spac(λ) = e(λ) + 2λ + (1 − s) + r, and e(λ) ≥ max(1, β) + h − 2 ≥ h − 1.
  Since Ē ≥ E, for every λ ∈ [0, h]
      C ≥ (h − λ) + min(2r, h + 2λ + r − s).
  Put λ_c = (r + s − h)/2; λ_c > 0 by Lemma A's separation s > h. If λ_c ≤ h, then λ = λ_c gives C ≥ 2r + h − λ_c, so
      2r + 2h − C ≤ (h + r + s)/2 ≤ (1 + h)/2,
  by packing of the input generation (r + s ≤ 1 + o(1)). If λ_c > h, then r + s > 3h, so h < 1/3, and C ≥ 2r gives
  2r + 2h − C ≤ 2h < (1 + h)/2. In all cases C ≥ 2r also gives 2r + 2h − C ≤ 2h. Hence r′ ≤ min(2h, (1 + h)/2)/(2 − h)
  + o(1).

The caps of the first two items, min(2h, 1 − h) and h, are at most c(h) = min(2h, (1 + h)/2): for h ≥ 1/3,
1 − h ≤ (1 + h)/2, and h < min(2h, (1 + h)/2) for 0 < h < 1. So every step obeys r′ ≤ c(h)/(2 − h) + o(1), which is
(L2). Since min(2h, (1 + h)/2) ≥ h for 0 < h < 1, also c(h) = max(h, min(2h, (1 + h)/2)); c(h) = 2h for h ≤ 1/3 and
c(h) = (1 + h)/2 for h ≥ 1/3.

The cap c is the least one of this form that holds for (6.3) at every h ∈ [1/3, 1): at r + s = 1 with s just above h
and β small, (6.3) gives 2r + 2h − C = (1 + h)/2 exactly (COMPUTED in exact rationals at h = 1/3, 2/5, 9/20, 1/2, 3/5,
3/4, 9/10; `rungs3.out`, Part 3). For 1/3 < h < 1/2 this exceeds what Corollary 5.3 gives: at (r, s, h, β) =
(2/5, 3/5, 2/5, 3/10), (6.3) certifies r′ = 7/16, against (1 − h)/(2 − h) = 3/8. At h ≥ 1/2, `NOTE-2.md` uses only
the trivial bound and packing (its §§1, 4 and 5 assume h < 1/2), which give r′ ≤ h/(2 − h), as at the seed step of
`NOTE-2.md` §7 (h₀ = 3/5, r₁ = 6/17 > (1 − h₀)/(2 − h₀) = 2/7); c(h) = (1 + h)/2 > h covers this, and covers (6.3) as
well should it be carried over to h ≥ 1/2. In the exponent bookkeeping of `NOTE-2.md`, where the conditions are strict
inequalities between fixed exponents and the V^{o(1)} losses only lower r′, (L1) and (L2) hold exactly.

The class does not cover: a collision bound with a smaller single-collision term than K²; a collision bound for β < 1
without the term G³K/Δ_par (§8.2); Lemma C or Proposition C2, with or without clustering (§6); moments of primes in
short intervals beyond the mean square (R2); several primes per step; families of seeds supplied from outside the
method; and certification using the arithmetic of the actual parent set rather than its exponents (r, s).

### 7.2 Proof of (0.1)

Put T = 5/16. Pair the steps from the end: (n − 2, n − 1), (n − 4, n − 3), …; if n is odd, step 0 is left over. For a
pair (j, j + 1), write x = h_j, y = h_{j+1}. As W_{j+1} = (2 − x)W_j,

    W_j(x − T) + W_{j+1}(y − T) = W_j·[x + (2 − x)y − T(3 − x)].

- If y > 1/2: the bracket is ≥ x + (2 − x)/2 − T(3 − x) = (1 + 13x)/16 > 0.
- If y ≤ 1/2: (L1) at j + 1 and (L2) at j give y ≥ (1 − r_{j+1})/2 ≥ (1 − c(x)/(2 − x))/2, so
  x + (2 − x)y ≥ (2 + x − c(x))/2, and the bracket is at least
  (1 + 13x − 8c(x))/16, that is
  - (1 − 3x)/16 for x ≤ 1/3 (where c(x) = 2x),
  - (9x − 3)/16 for x ≥ 1/3 (where c(x) = (1 + x)/2),
  both ≥ 0, with equality only at x = 1/3, which forces r_{j+1} = 2/5 and y = 3/10. Equivalently, the bracket is ≥ 0
  for any cap with c(x) ≤ (13x + 1)/8, with equality only where c(x) = (13x + 1)/8; c satisfies this, with equality
  only at x = 1/3 (2x ≤ (13x + 1)/8 exactly when x ≤ 1/3, and (1 + x)/2 ≤ (13x + 1)/8 exactly when x ≥ 1/3).

If n is odd, step 0 has r₀ = 0, so (L1) forces h₀ ≥ 1/2 > T, and W₀(h₀ − T) > 0. Summing over the pairs gives (0.1),
and the equality case. ∎

The bound is sharp: the period-2 cycle of `NOTE-2.md` §7 has (h_j, h_{j+1}) = (1/3, 3/10) in every pair, with equality.
It uses no dynamic programming and holds for every horizon n, every schedule and every choice of the thresholds β.
`rungs3.py` checks the two pieces, the bound c(x) ≤ (13x + 1)/8, a scan of the bracket over x ∈ (0, 1) in steps of
1/2400 in exact rationals (minimum 0, attained only at x = 1/3) and the equality case.

### 7.3 From (0.1) to the trees

Let L_j = log V_j. Along any root-to-node path, log D grows at step j by log m ≥ h_jL_j − log 2 and log S by
log x ≤ L_j + log 3 (m > G_j/2, x ≤ 3V_j), and L_{j+1} = (2 − h_j)L_j + θ_j with |θ_j| ≤ log 8 (the children lie in
[V_j²/G_j, 9V_j²/G_j]). Run the pairing of §7.2 on the L_j instead of the W_jL₀: for a pair,
(h_j − T)L_j + (h_{j+1} − T)L_{j+1} = L_j·[bracket] + (h_{j+1} − T)θ_j ≥ −log 8. Hence, for a constant C,

    log D_n − T log S_n ≥ (log D₀ − T log S₀) − Cn.

If τ₀ := log D₀/log S₀ ≥ T this gives log D_n/log S_n ≥ T − Cn/log S_n; in general
log D_n ≥ min(τ₀, T) log S_n − Cn, since log S_n ≥ log S₀. As log S_n ≥ log S₀ + n(L₀ − C), the ratio is
≥ min(τ₀, T) − C/(L₀ − C), uniformly in n. The hypothesis of one seed is needed: a family of seeds with ratio about T
and positive density at one scale, supplied from outside the method, is not covered (with density above 3/8 it would
pass below T in one step).

## 8. Remarks (not claims)

**8.1 The unconditional rung with the moment exponent optimised.** In `NOTE-2.md` §8 the threshold (8.1) depends on the
moment input only through ρ = (1 − b)/(1 + 2a) = (A − 2)/(A + 4m_A − 4), to be maximised. Taking the branch of
Trudgian–Yang's Theorem 2.2 (arXiv:2306.05599) at its breakpoint A* = 13789/709 = 19.4485…, where m_{A*} ≤ 4335/1418,
gives a = 2917/13789, b = 1418/13789, and (8.2) of `NOTE-2.md` becomes

    19623h² − 46498h + 16125 = 0,   h = (23249 − √224095126)/19623 = 0.4219126970…,

below the h* of `NOTE-2.md` Theorem 5 by 2.05·10⁻⁴; the root lies in (5/12, 11/25), with σ* = (3/2)(1 − h) = 0.86713 in
Ivić's range [4/5, 7/8). This is what `NOTE-2.md` §8 Remark (b) anticipates. It is not claimed here: the bound at A*
rests on the exponent pair of Trudgian–Yang's Lemma 1.1 (the vertex (1418/5119, 2917/5119)), whose proof was not
re-read; Hölder's inequality in `NOTE-2.md` §6 needs only real A > 2, so a non-integer A is admissible; the computation
has had one independent check. `rungs3.py` checks the quadratic and the root.

**8.2 The floor-free limit of the method, and beyond.** Suppose `NOTE-2.md` Corollary 5.3 held for β < 1 with max(U, Δ)
replaced by Δ (no G/U floor), with all other conditions of the method unchanged. In that hypothetical model the period-2
schedule with windows (h₁, h₂) = (2(√2 − 1)², 1 − 1/√2), in the convention τ = (h₁ + (2 − h₁)h₂)/(3 − h₁) of `NOTE-2.md`
§7, gives (10 − 2√2)/23 = 0.3118075… (the other phase, (1 − 1/√2, 2(√2 − 1)²), gives 0.3245826…), the period-4 schedule
(1/3, 3/10, 6/17, 2/7) gives 19/61 = 0.3114754… along the phase starting at 1/3 (the other phases give 33/103, 54/173
and 24/73; Lemma A is at equality at three steps, so a perturbation is needed), a period-6 cycle gives 0.311457…, and
grid computations over all schedules place the infimum of the model in about [0.31115, 0.31146] (grid values, not
rigorous bounds). Below that, the binding constraint is Lemma A's r > 1 − 2h, which comes from the mean square (R2);
going further within such trees would need control of higher moments of primes in short intervals (for instance the
Gaussian moments conjectured by Montgomery and Soundararajan), which are not known to follow from RH. Nothing in this
remark is claimed.

## 9. Limits, sources and prior art

- **Conditional.** Theorem 6 assumes RH, through von Koch (R1) at the seed, the Saffari–Vaughan mean square (R2) in
  Lemma 3.1, and Lindelöf (R3) in (4.2) and Corollary 5.3. Theorem 7 assumes nothing; it is a statement about a
  bookkeeping.
- **Not about solutions.** See §0.
- **Inputs.** As for `NOTE-2.md` Theorem 4: von Koch; Saffari–Vaughan, extending Selberg; Lindelöf; Montgomery–Vaughan's
  large sieve (U7); Caro–Wei (U8); Brun–Titchmarsh (U4) at the seed. Lemma C, Corollary C1 and the clustering use only
  elementary arguments (divided differences, integrality, pigeonhole). Trudgian–Yang (§8.1) is used only in a remark.
- **Prior art.** As in `NOTE-2.md` §9, which records the sources searched (to 6 December 2026); that search was not
  repeated for this note. The two-step device of §3 (two common terms force a rational relation; three force either
  collinearity or a lower bound by an integer determinant) is in the spirit of Gilboa–Pinchasi (arXiv:1310.4348),
  cited in C93 for a structural comparison; the curvature form of Lemma C and the clustering of parents before a step
  were not found in the sources searched for `NOTE-2.md`.
- **Not proved here.** Any exponent below τ* under RH; any optimality statement for these schemes; the remarks at
  the end of §6.5 and in §8.

## 10. Checks

    python3 -I rungs3.py > rungs3.out    # under one second

`rungs3.py` (standard library) checks: in exact arithmetic in ℚ(√801), the quadratic 4x² − 31x + 10, the closure, the
identity s_A = x* + 1/4, τ* = (87 − √801)/188 and 94τ*² − 87τ* + 18 = 0, the five active constraints, the closed forms
of the β_A-interval and the slack of every other constraint (§6.1); in exact rationals, every condition of (5.2) and of
(1.2) of `NOTE-2.md` at the rational instance of §6.2, the closures, τ and its distance to τ* and 5/16, the size
condition (3.1), the vacuity of Lemma C(ii) (§6.3) and the seed (§6.5); the cap c of (L2): c(x) ≤ (13x + 1)/8, the
exact value of `NOTE-2.md` (6.3) where it attains c and where it exceeds the cap of Corollary 5.3, and a scan of (6.3)
on a rational grid against c (§7.1); the two pieces of the pairing bracket, the scan of §7.2 and the caps of the
cycle against (L2) (§6.4); the quadratic and root of §8.1 and the τ values of §8.2.
