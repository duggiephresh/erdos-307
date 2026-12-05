# Referee A: Lemma B and the tree rung (5 − √13)/4 under RH (2026-12-05)

Independent referee report (Referee A) on an earlier version of the proof of C92 (Lemma B, the Caro–Wei extraction and the tree). The repairs it asks for are applied in `../../../gap-ladder/NOTE.md` (§§5–6). The report is kept as written, apart from paths and a few phrases. "Bottleneck" refers to a closing remark of the version reviewed; its corrected form (the K² cap at (7 − √33)/4) is §8 of the note, as a remark.

Claim reviewed: the version under review. Lemma B (deterministic collision bound) + Caro–Wei + Lemma A give a tree scheme with
gap-ladder exponent h = (5 − √13)/4 ≈ 0.348612 under RH.
Read: the version under review, the proof of C91 (Lemma A, chain, loss argument) and Referee A's report on it.
Checks: by hand, plus scratch scripts (not kept): brute-force collision counts, eigenvalues of the linearised
tree map, the recursion iterated with polylog losses kept in, and a quick arXiv search.

**Verdict: ACCEPT WITH FIXES.** I found no fatal error. Lemma B is correct as stated (all six steps). The extraction step and
the recursion are right, and the end-state exponent is h. The fixes are bookkeeping that the version leaves out: the first
generation, the size of u₀, the written loss argument, and the sign of D. One side remark in "Bottleneck" is wrong (issue 6).
It does not affect the claim.

## 1. Lemma B, step by step

1. **Same parent: correct.** g − g′ = x − x′ is a nonzero integer, so |c − c′| = u²|g − g′|/(gg′) ≥ U²/G² ≥ 100U > Δ.
   Only the N diagonal pairs remain.
2. **Linearisation: correct.** (c − c′)·gg′/u² = (u − u′)gg′/u² + g′ − (u′/u)²g, which is exact (no dropped terms).
   |u − u′| ≤ U (same dyadic block) and gg′ ≤ G², so the cross term is ≤ G²/U. The tolerance is Δgg′/u² ≤ G²/U. Total
   2G²/U ≤ 0.02. The admissible g′ lie in the lattice −u′ + ℤ, so there is at most one partner per (x, u′). The partner
   map is also injective: distinct g differ by ≥ 1, so their targets differ by ≥ 1/4 > 0.04.
3. **Pigeonhole: correct, with room.** x₁ < … < x_r lie in a half-open interval of length G/2, so the smallest of the r − 1
   gaps is < G/(2(r − 1)) ≤ G/r for r ≥ 2. a = x′_{j+1} − x′_j is a difference of integers. In the g′-form the −u′ terms
   cancel, so a is an integer whether or not u′ is. Also (u′/u)²d − 0.04 > 0, so a ≥ 1. Subtracting the two step-2
   instances gives |(u′/u)²d − a| ≤ 4G²/U.
4. **Interval: correct.** u′ + √(a/d)u ≥ U and u² ≤ 4U², so |u′ − √(a/d)u| ≤ 16G²/d, an interval of length 32G²/d.
   (u′/u)² ∈ [1/4, 4] gives d/4 − 0.04 ≤ a ≤ 4d + 0.04, so a ≤ 4d; the version's 5d is safe. A Δ_par-spaced set meets the
   interval in ≤ 1 + 32G²/(dΔ_par) points.
5. **Fixed u and m ≥ 2: correct.** Σ_{d≤G/m} 5d ≤ 6G²/m² when G/m ≥ 1 (the sum is empty otherwise), and
   Σ_{d≤G/m} 5d·32G²/(dΔ_par) ≤ 160G³/(mΔ_par).
6. **Total: correct.** By step 2, the colliding ordered pairs for (u, u′) number exactly r(u, u′). So
   𝒞 − N = Σ_u Σ_{u′≠u} r = Σ_u Σ_{m≥1} #{u′ : r ≥ m}.
   - m = 1 gives ≤ K, hence K².
   - The split min(K, a + b) ≤ min(K, a) + b is fine.
   - Σ_{m≥2} min(K, 6G²/m²) ≪ G√K: split at m ≍ G/√K. If G < √K the sum is ≪ G² < G√K.
   - r ≤ G/2 + 1, so m ≤ G and the harmonic sum gives log G.
   - u′ = u (a = d) is excluded or only over-counted. Same-parent pairs are handled by step 1.

**Numerics (Lemma B).** X(u) = every integer in the window (no primality), Δ = U, exact sweep over sorted children.
- U = 10⁸, G = 1000 (G² = U/100): random, grid, integer-u and "u′ = u₀√(a/d)" sets with K = 50…2000. 𝒞 − N was
  0.005–0.014 of the bound. Same-parent collisions: 0 in every run.
- U = 10¹², G = 2000 (K^{3/2}G regime): random sets gave 6, 906 and 7984 cross pairs against bounds 2·10⁶ to 4·10⁹. An
  adversarial hub (u₀ integer, partners u₀√(a/d) for d ≤ D₀, shifted so that u′ + ag₀/d ∈ ℤ, which forces the collisions
  of step 3) gave 0.007–0.033 of the bound.
- The bound held in every case.

## 2. Caro–Wei

- **Separation: correct.** Edges join children with |c − c′| ≤ Δ, and 𝒞 counts ordered pairs including the diagonal, so
  N + 2E = 𝒞 exactly and α ≥ N²/𝒞. An independent set is strictly > Δ-separated. Lemma B needs ≥ Δ_par and Lemma A needs
  ≥ G/16, so the strict inequality is more than enough.
- **The selected set keeps what Lemma A needs.** Lemma A is deterministic: the exceptional set E is fixed by (R2) before
  any point is chosen, and the lemma holds for every G/16-separated set. Choosing the set by Turán first and then
  certifying it is therefore legitimate.
- **The dyadic property holds.** Children lie in [U_n, 9U_n] (c ≤ 2V + 8V²/G ≤ 9V²/G because G ≤ V/2). That range meets
  4 dyadic blocks. Half the selected children are good, so K_n ≥ M_n/8, and the block is again Δ-separated, which is what
  the next Lemma B needs.

## 3. The tree recursion (re-derived)

Units of log u₀: κ = log K, γ = log G, L = log of the block scale. Parents: K_{n−1} points in [V_{n−1}, 2V_{n−1}] with
spacing V_{n−2}.
- N = K_{n−1}G_n/polylog, and U_n = V²_{n−1}/G_n, so L_n = 2L_{n−1} − γ_n.
- log M_n = 2(κ + γ) − max(κ + γ, 2κ, 3κ/2 + γ, κ + 3γ − L_{n−2}). This gives the version's three-term min; the N term is
  dominated by the K^{3/2}G term.
- Lemma A on M_n points at scale U_n: 2γ_{n+1} = L_n − κ_n. Matches the version.
- **Fixed point.** Assume ρ = L_n/L_{n−1}, h = γ_n/L_{n−1}, r = κ_n/L_n, with the middle term binding. Then ρ = 2 − h,
  rρ = r/2 + h and 2h = 1 − r, which give 4h² − 10h + 3 = 0 and h = (5 − √13)/4 (sympy).
- **Slack in the other terms.** 2h/ρ = 0.4222 and r/ρ + 1/ρ² − h/ρ = 0.3389, both > r = 0.3028. The packing bound
  r ≤ 1 − 1/ρ = 0.394 also holds.
- **Clean model** (γ₁ = 1/2, κ₀ = 0). Reproduced exactly: Σγ/ΣL = 0.349236 at step 10 and 0.348612 by step 30.
  Small slip: the middle term binds from step **2** on (κ₂ = min(1, 3/4, 1) = 3/4), not step 3.
- **End state.** u_n = σ_Q S_n/D_n, and Σ_{k≤n}(L_{k−1} − γ_k) = L_n − L₀, so the bounds are tight and consistent.
  - The bookkeeping holds on every path: D_n = D_{n−1}(x − u) ≤ D_{n−1}G_n, and S_n = S_{n−1}x ≥ S_{n−1}V_{n−1}.
  - Disjointness and D > 0 hold as in the chain: x > u > max P∪Q, and u_n > x because g < u.
  - log D_n / log S_n → Σγ/ΣL → h. Neither bound depends on which path is chosen.
- **Hypotheses, asymptotically.**
  - G_n ≤ √V_{n−1}/10 needs h < 1/2.
  - Δ_n = V_{n−1} = U meets Δ ≤ U.
  - Lemma A needs (log)³ ≤ G_{n+1} ≤ √U_n; this holds because γ_{n+1}/L_n → h < 1/2.
  - Spacing V_{n−1} ≥ G_{n+1}/16 holds because hρ = 0.576 < 1.
  - At n = 2 the ratios are 1/3, 1/3 and 1/2 vs 3/2, all fine. n = 1 fails; see issue 2.
- **Losses.** In the binding regime the map on (L_{n−1}, γ_n, κ_{n−1}) is linear:
  T = [[2, −1, 0], [1, −1, −1/4], [0, 1, 1/2]], with eigenvalues (3 + √13)/4 = ρ, (3 − √13)/4 ≈ −0.151, and 0.
  The ρ-eigenvector has γ/L = h. The per-step losses are e_n = O(log L_n + log log u₀ + const)/log u₀. Σρ^{−k}e_k
  converges, and the non-binding terms have margins ≥ 0.036·L_n, which beats O(log n). Since the map is piecewise linear,
  homogeneous and Lipschitz, the finite transient costs only O(Σ|e|). So the 0.382 argument carries over and the ratio is
  exactly h.
  - **Simulation** with all losses kept (loss constant C = 1, 10, 30 per step on κ, γ and L): from u₀ = 10^1000 and
    10^10000, Σγ/ΣL = 0.348612 by step 40 in all six runs. From u₀ = 10^16 or 10^100 with C = 10, κ goes negative and
    the run is meaningless. Hence issue 3.

## 4. Hidden dependencies

- **Scale consistency across parents: fine.** Every parent uses the same G_n. Children of every parent lie in
  [U_n, 9U_n] with U_n defined from the block end V_{n−1}.
- **Lemma A on [Y, 4Y] vs children in [U_n, 9U_n]:** apply it twice (Y = U_n and Y = 4U_n). Cosmetic.
- **Primality is not used in Lemma B.** It enters only through N ≥ KG/(4 log 2V) via goodness.
- **g not an integer:** harmless. Step 1 uses g − g′ ∈ ℤ, and step 3 uses x′ ∈ ℤ.
- **Different parents may share a prime x:** harmless (different states). In any case their windows are disjoint,
  because V_{n−2} ≫ G_n (γ_n = 0.576·L_{n−2}).

## Issues

1. **FIXABLE: the loss argument is asserted ("polylog"), not written.**
   *Fix:* add the paragraph from §3 above. T has eigenvalues (3 ± √13)/4 and 0, and the non-binding margins are a fixed
   fraction of L_n, so the losses move the coefficient and not the ratio. Checked numerically.
2. **FIXABLE: generation 1 violates the stated hypotheses.**
   - G₁ = C√u₀ log²u₀ > √u₀/10, so Lemma B's G ≤ √U/10 fails.
   - Siblings are only 2u₀²/G₁² ≍ u₀/log⁴u₀ apart, below Δ₁ = V₀ = u₀, so step 1 ("siblings > Δ") is false at n = 1.
   *Fix:* K₀ = 1, so Lemma B is not needed at n = 1. Take Δ₁ = 2u₀²/G₁² (the sibling spacing) and M₁ = N. The n = 2
   Δ_par term then loses only a polylog, and Lemma A's spacing ≥ G₂/16 ≍ u₀^{1/2}·polylog still holds.
3. **FIXABLE: u₀ ≥ u* is not stated.** The early steps need κ_n > 0 and every window condition with constants included.
   *Fix:* the same as the start-size repair in the proof of C91. Start from a clean state with u₀ ≥ u*(constants); such states exist.
4. **FIXABLE: only D > 0 (G⁺) is argued.** The 0.382 rung is claimed for both signs.
   *Fix:* make every kept node good also for the mirrored window (c − G, c − G/2]. This doubles Lemma A's bad count. Then
   finish with a prime just below u_n. |D′| ≤ D_nG_{n+1} and S′ ≥ S_nu_n/2, so the exponent is unchanged, and x ∉ P∪Q
   because u_n − G_{n+1} ≫ x_n.
5. **COSMETIC.**
   - The middle term binds from step 2, not step 3.
   - a ≤ 4d, not 5d.
   - Lemma A needs two dyadic applications on [U_n, 9U_n].
   - "Δ ≤ U" is used with equality.
6. **COSMETIC for the claim, but WRONG as written ("Bottleneck").**
   - "β = 0 gives 1 − 1/√2" ignores the K² term, i.e. #{u′ : r ≥ 1} ≤ K. With all three terms the floor is
     **(7 − √33)/4 ≈ 0.3139** (the 2γ term binds when 2h² − 7h + 2 > 0). The iteration gives h = 0.3398, 0.3299, 0.3190
     for β = 0.4, 0.3, 0.2, and 0.3139 for β ≤ ~0.13.
   - So getting below 0.314 also needs a better count for m = 1, not only for m ≥ 2.
   - "K^{3/2}G can be attained for arbitrary 𝒰" is unsubstantiated. My best hub construction gives ≍ G√K per hub, and
     random sets at the tree's parameters sit about U^{0.15} below the middle term.
   *Fix:* restate the remark with the K² cap, and mark attainability as unproved.

## Literature

arXiv was searched (exact-phrase queries on "Erdos problem 307"; reciprocals of primes; Caro–Wei with primes;
exceptional set + short intervals + RH; unit fractions + RH; prime-denominator Egyptian fractions; close pairs of Möbius
values; ratios of squares). Nothing relevant came up. Caro–Wei itself is standard (Caro 1979, Wei 1981; cited from memory).
The gap-pigeonhole to rational a/d counting is a familiar technique. But this collision count, and a Turán extraction
feeding an exceptional-set certification in this setting, were **not found in the sources searched**. Not checked:
MathSciNet/zbMATH, Google Scholar.
