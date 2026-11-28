# Collision bounds for the derivative-density asymptotic

Date 2026-11-28. Notation as in `../extend/EXTEND.md`: n = m·p with p = P⁺(n) > P⁺(m), q = m′, z = n′ = qp + m, gcd(m, q) = 1 for
squarefree m. S(X) = #{n ≤ X : μ²(n) = μ²(n′) = 1}, c = Π_ℓ(1 − 2/ℓ² + 1/ℓ³) = 0.4282495. For a dyadic M let L = X/M, D_M = #{(m,p)},
R_M(z) = #{(m,p) : m′p + m = z}, E_M = Σ_z R_M(z)² (the collision count). The "tail" is #{(m,p) : s² | z for some s > x^{1/2−ε}}, x = X/m;
the Siegel–Walfisz and Brun–Titchmarsh ranges of Theorem 1 handle d ≤ x^{1/2−ε} for every p-range with p > X^θ, so every statement below
concerns the tail only. Theorem A denotes the asymptotic of `../extend/EXTEND.md` §1.2 for θ > 1/3 (11/36 when μ²(m′) = 1); θ₀ is the
smallest θ for which the asymptotic is established. Evidence files in this folder: `collision_check.py`,
`rough_check.py`, `run_F.txt`, `run_G.txt`, `run_R.txt` (run with `/usr/bin/python3`). The review is
`../../reviews/derivative-density-collision/REVIEW.md`.

## Summary
| statement | status |
|---|---|
| (E) E_M ≪ X^{1+ε} uniformly in M ≤ X^{1−θ} is **false** (Proposition F) | PROVED, REFEREED |
| (E′_η) ⇒ θ₀ = 2η; (E′_η) for every η > 0 plus the smooth-number Halász step of EXTEND §2.1 ⇒ S(X) ~ cX (Theorem E′) | CONDITIONAL (the Halász step is an unrefereed sketch) |
| Theorem R: Theorem A's asymptotic on the family m′ ≤ p^{2−δ}, μ²(m′) = 1, for every θ > 0 | REFEREED |
| Theorem C: θ₀ = 1/5 under a short-sum cancellation hypothesis (SK²) for all moduli | CONDITIONAL sketch; withdrawn as a theorem |

The headline unconditional range is unchanged: θ₀ = 1/3 (11/36 for squarefree m′).

## 1. The naive collision hypothesis (E) is false [PROVED]
A natural reduction would be: if E_M ≪ X^{1+ε}, then the tail is ≪ |𝒵_S|^{1/2}E_M^{1/2} with |𝒵_S| ≤ X/S, and S(X) ~ cX follows.
The hypothesis fails.

**Proposition F.** For every fixed θ ∈ (0, 1/2) there are at most k = ⌈(1−θ)/θ⌉ dyadic M ≤ X^{1−θ} whose total energy is
≫_θ X^{1+(1−θ)/k}(log X)^{−2k−2} ≥ X^{1+θ(1−θ)−o(1)}. Even the weaker bound E_M ≪ X^{1−ε}L^{1/2} needed by the tail argument fails.

*Proof.* Let y = c_k X^{(1−θ)/k} with c_k small, 𝓕 = {m = ℓ₁⋯ℓ_k : y ≤ ℓ₁ < ⋯ < ℓ_k < 2y primes}, L₀ = X/(2y)^k, and pairs (m, p) with p
prime in (L₀/2, L₀]. Since k ≥ (1−θ)/θ, y^{k+1} ≤ cX, so L₀/2 > 2y > P⁺(m) and mp ≤ X; m lies in at most k dyadic blocks below X^{1−θ}.
By the prime number theorem D ≍_k (y/log y)^k L₀/log L₀ ≍_k X/(log X)^{k+1}. Every z = mpσ(m) + m, σ(m) = Σ_{ℓ|m} 1/ℓ ≍ k/y, satisfies
z ≪_k X/y. Pigeonhole: Σ_z R(z)² ≥ D²/max z ≫_k Xy(log X)^{−2k−2}. By Cauchy–Schwarz over the ≤ k blocks one block has E_M ≥ k^{−2} times
this. ∎

The cause is that small σ(m) packs the values z into a short range; the earlier reduction assumed m′ ≍ m, whereas typically m′ ≈ 0.37m and
in this family m′ ≍ kM/y. Numerics (`run_F.txt`, θ = 0.4, k = 2): E/D = 2.80 at X = 10¹⁰ and 5.26 at 10¹². Counts of E/D near 1.01–1.03 at
X = 10⁸ for the full family do not contradict this: these m are too rare there. The independent review reproduced E/D = 2.7957 at 10¹⁰; the numerics
alone do not witness the polynomial excess (D/max z < 1 at these sizes), the proof does.

## 2. The dyadic repair, Theorem E′ [CONDITIONAL]
**Hypothesis (E′_η).** For dyadic M ≤ X^{1−θ} and dyadic Z, with D_{M,Z} = #{(m,p) : z ~ Z} and E_{M,Z} = Σ_{z~Z} R_M(z)²,
E_{M,Z} ≪ X^η (D_{M,Z} + D_{M,Z}²/Z).

**Theorem E′.** Under (E′_η), Theorem A's formula holds for every θ > 2η, i.e. θ₀ = 2η. If (E′_η) holds for every η > 0, then, with the
smooth-number Halász step of `../extend/EXTEND.md` §2.1, S(X) = (c + o(1))X.

*Proof.* #{z ~ Z : s² | z for some s ~ S} ≪ Z/S. Cauchy–Schwarz on z ~ Z gives tail_{S,Z} ≤ (Z/S)^{1/2}E_{M,Z}^{1/2} ≪
X^{η/2}((ZD/S)^{1/2} + DS^{−1/2}). With Z ≪ X log log X, D ≤ X and S ≥ L^{1/2−ε} = X^{θ/2−ε′}, summing over O(log³X) triples (M, S, Z) gives
tail ≪ X^{1+η/2−θ/4+o(1)} = o(X) for θ > 2η. Letting θ → 0 and applying the bracket of EXTEND §2.2 gives S(X) ~ cX. ∎

(E′) is consistent with Proposition F (that family has Z ≍ X/y, D²/Z ≍ Xy/polylog). It is a hypothesis, not evidence: a family filling only a
thin subset of [Z, 2Z] would break it, and none is known. The statement is conditional also on the Halász step, which is a sketch.

## 3. Theorem R: the per-modulus range [REFEREED for μ²(m′) = 1]
**Theorem R.** Fix θ ∈ (0, 1), δ > 0, A > 0. Then
#{n = mp ≤ X : μ²(n) = μ²(n′) = 1, p = P⁺(n) > X^θ, m′ ≤ p^{2−δ}} = 𝔄 Σ_m μ²(m)h(mm′)·#{p prime : max(X^θ, P⁺(m), m′^{1/(2−δ)}) < p ≤ X/m} +
O(X(log X)^{−A}), with 𝔄 and h as in `../extend/EXTEND.md` §1.2–1.3; for squarefree m′ the proof is unconditional given Weil's bound.
For general m′ the prime-power complete-sum bound of Cochrane–Zheng is used, cited and not checked.

*Proof sketch.* Split p into dyadic blocks (P, 2P] with q ≤ (2P)^{2−δ}. For (a, q) = 1 and squarefree q, |Σ_{s mod q} e((a s̄² + bs)/q)| ≪
q^{1/2+ε}(b, q)^{1/2} by the Chinese remainder theorem and the Weil bound for the rational function ax^{−2} + bx. Poisson summation in t
(N_S(m) = #{(s,t) : s ~ S, (s,q) = 1, t ≤ 4Y/S², s²t ≡ m mod q}, Y = qx + m) gives N_S(m) ≪ x/S + (T/q)Σ_{0<|h|≤H}|𝒦_m(h)| with T = 4Y/S²,
H = qX^ε/T, 𝒦_m(h) = Σ_{s~S,(s,q)=1} e(hm s̄²/q). Completing the s-sum, |𝒦_m(h)| ≪ (S/q+1)q^{1/2+2ε}(h,q)^{1/2}, and
Σ_{|h|≤H}(h, q)^{1/2} ≪ Hτ(q). Since S ≤ (2qP)^{1/2} and q ≤ (2P)^{2−δ}, (S/q+1)q^{1/2} ≪ P^{1−δ/2}; summing over blocks and over m gives
the error X^{1−θδ/4}. ∎ (Here (s, q) = 1 is automatic for squarefree m.)

*Remarks.* (i) n′ ≍ qp, so the family is n′ ≤ P⁺(n)^{3−δ+o(1)}; since n′ = nσ(n) ≥ n/P⁺(n), every member has P⁺(n) ≥ n^{1/4−o(1)}, which is
the absolute floor of per-modulus Weil/Hooley input. (ii) For p = X^u with u < 1/3 the condition forces every prime factor of m to exceed
X^{1−3u}, so m is rough, a set of relative density ≍ 1/log X: Theorem R adds no positive density below θ = 1/3 and its gain is the asymptotic on
rough families. (iii) For m = ab with a < b < p the whole family lies in the range of Theorem R (P⁺(n) > n^{1/3}); going beyond X^{2/3} needs
ω(m) ≥ 3. (iv) One small slip in the intermediate bound: Y/q = x + 1/σ(m) < 2x, not ≤ x + 1; the conclusion is unaffected.

## 4. Theorem C: withdrawn as stated [CONDITIONAL sketch]
(SK²): for every ε > 0, every modulus q ≥ 1, (a, q) = 1 and every interval I with |I| ≤ q, |Σ_{s∈I,(s,q)=1} e(a s̄²/q)| ≪_ε |I|^{1/2}q^ε. This is
the s̄²-analogue of the folklore conjecture for incomplete Kloosterman sums.
The argument shows: under (SK²) **for all moduli q** that occur as m′, Theorem A's asymptotic holds for every θ > 1/5. With only squarefree q
the conclusion is proved on the subfamily μ²(m′) = 1, and the bracket [0.42810, 0.42832] for S/X is **not** established; do not quote it
without the hypothesis for all q. Replacing (SK²) by Weil returns θ > 1/3. Going below 1/5 needs cancellation in h as well, as in the
following input.

**The input that would finish the asymptotic.** For every θ > 0 some η > 0 such that, for M ∈ [X^{1/2}, X^{1−θ}], L = X/M, S ∈ [L^{2−η}, M^{1/2}X^η],
H = S²X^η/L: Σ_{m~M, μ²(m)=1} (L/S²)|Σ_{0<|h|≤H} c_h Σ_{s~S,(s,m′)=1} e(h·m·s̄²/m′)| ≪ X^{1−η}, which is square-root cancellation in the joint
(h, s) sum on average over derivative moduli, with the residue tied to the modulus. Weil, Deshouillers–Iwaniec (the moduli are not smooth and
the residues depend on them) and Bourgain–Garaev do not give it. Montgomery's conjecture on squarefree numbers in progressions would give θ₀ → 0.

## 5. Why averaging over moduli does not beat θ₀ = 1/3
Every averaged result known to us (Croft; Nunes; Le Boudec; Gorodetsky–Matomäki–Radziwiłł–Rodgers) is a variance over **all** residues
a mod q, and the best of them is of size X^{1/2}q^{1/2}, an asymptotic. The family supplies one residue per modulus (multiplicity of the
moduli is O(1) on average, at most 80 at 10⁶ ≤ m < 2·10⁶), so Cauchy–Schwarz against a full-residue variance loses a factor √q and gives
only θ > 2/5. The signed error is the wrong object: the tail needs an unsigned count over about √Y different residue classes m s̄², each
holding 0 or 1 points. A Weil-strength energy bound, with one flexible prime in m = rℓ, gives E_M ≪ X + M²L/Q + M²Q^{1/2+ε}/Λ and covers
exactly M ≤ X^{2/3}, again θ > 1/3. Beating 2/3 would need Kuznetsov-type cancellation over the moduli m′ = r′ℓ + r (with the residue moving
with the modulus) or Bourgain–Garaev bounds for incomplete Kloosterman sums with square moduli, neither of which is in the literature we found.
Croft, Orr, Vaughan, Blomer and Hooley were not read in the original; MathSciNet and zbMATH were not reached.
