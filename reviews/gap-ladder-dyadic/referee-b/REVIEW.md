# Referee B on Lemma B″ and G((7 − √33)/4 + ε) under RH (second referee, 2026-12-05)

Independent referee report (Referee B) on the version of the proof of C93 that Referee A reviewed, with the fixes then appended. Written before reading Referee A's report; the comparison at the end was added afterwards. The repairs are applied in `../../../gap-ladder/NOTE.md` (§7). The report is kept as written, apart from paths and a few phrases. "FLAG 1" is the editor's flag on the (R3) step (see the note to Referee A's report).

Scope: the version under review (including the editor's fixes and Referee A's appended fixes), with Lemmas A and B and the tree from
the intermediate write-up it refers to. RH and Lindelöf were taken as given. I wrote this verdict before opening Referee A's report.
The comparison at the end was added afterwards.

## Verdict: ACCEPT WITH FIXES

Nothing is fatal. I rebuilt every estimate independently and got:
- the same E(Q) bound;
- the same collision bound;
- the same four-branch recursion;
- the same fixed point.

The fixes below are presentation-level: one paragraph of convergence argument, plus cosmetics.

## Independent checks

**(R3), uniform partial sums.** I checked the corrected justification (the editor's FLAG 1 and Referee A's fix 1).
- **|u| ≤ 1:** the bound is trivial.
- **1 < |u| ≤ N:**
  - For n > |u|/π: f(n) = (u/2π)log n has monotone f′ ∈ (0, 1/2), with min f′ = |u|/(2πN). Kusmin–Landau gives ≪ N/|u|.
  - For n ≤ |u|/π: Perron with Lindelöf (shift to Re s = 1/2, take T = |u|²; the pole at 1 + iu has residue ≪ x/|u| ≤ 1) gives ≪ x^{1/2}|u|^{2ε₀} ≤ N^{1/2}|u|^{2ε₀}.
- **|u| ≥ N:** Perron alone gives N^{1/2}|u|^{ε₀}.

Sound. The original "Euler–Maclaurin for |u| ≤ N" wording was wrong (an O(|u|) error); the patched text is correct.

Numerics (own script, N = 10³…10⁶, sums over M ≤ n < N with M ∈ {1, N/3, N/2}, ε₀ = 0):

| Regime | max ratio |
|---|---|
| \|u\| ≤ 1 | 1.41 |
| 1 < \|u\| < √N | 1.01 |
| √N < \|u\| < N (dense scan, 3000 points) | 1.63 |
| \|u\| ≈ N | 1.20 |
| N < \|u\| ≤ 30N | 4.8 |

The 4.8 is about 0.32·log(30N), the expected |ζ|-type log growth, which the |u|^{ε₀} absorbs.

**Mellin separation and S_D(t).** w(a/d) = (1/2π)∫ w̃(iτ)(a/d)^{−iτ}dτ, with w̃(iτ) = ∫w(e^y)e^{iτy}dy Schwartz.
- The product of the two (R3) bounds gives D²/(1+|v|)² + D^{3/2}(1+|v|)^{ε₀−1} + D(1+|v|)^{2ε₀}, with v = t + τ. The cross term is absorbed by AM–GM.
- Peetre's inequality moves (1+|t+τ|) to (1+|t|) at the cost of a polynomial in τ, which w̃ absorbs.
- Hence |S_D(t)| ≪ D²/(1+|t|)² + D(1+|t|)^{2ε₀}. ✓

Numerics (own smooth w: log-scale bump, = 1 on [1/4, 4], support [1/8, 8]), ratio |S_D| / (D²/(1+t)² + D):
- D = 16…4096 with t ≤ 10: saturates at about 50–56. This is the constant from ∫w; no growth in D.
- D < t < 10⁶: 4.3–10.6, which is the (1+t)^{2ε₀} log growth.

**Plancherel normalisation.**
- Σ_{u,u′}Φ(t_{u′} − t_u) = (1/2π)∫Φ̂(t/2π)|Σ_u e^{itt_u}|²dt.
- The Fourier transform of ψ((x − c)/ε) at ξ = t/2π is εψ̂(εt/2π)e^{−itc}, and ψ̂(y) = e√π e^{−π²y²}, so |ψ̂(ε_Dt/2π)| = e√π e^{−ε_D²t²/4}.
- ε_D is constant on the block, so no 1/d appears. ✓
- The exponential sum is Σ u^{2it}, not Σ u^{it}. This is cosmetic.

**Majorant and tolerance.**
- Lemma B gives |a − ρd| ≤ 4G²/U ≤ 0.04 with ρ ∈ [1/4, 4]. Because d/4 has fractional part in {0, 1/4, 1/2, 3/4}, ⌈d/4 − 0.04⌉ = ⌈d/4⌉, so a/d ∈ [1/4, 4] exactly. w ≥ 1 on [1/4, 4] therefore suffices.
- |log ρ − log(a/d)| ≤ 4|ρ − a/d| ≤ 16G²/(dU) ≤ 16G²/(DU) = ε_D on the block, so the tolerance is only enlarged.
- The u = u′ terms are nonnegative and included, so this is an upper bound. ✓ (FLAG 2 is fine.)

**Integral ranges and large sieve.**
- R4 is used in the Montgomery–Vaughan form, ∫_{−R}^{R} ≪ (R + δ₀^{−1})K, valid for all R. For t_u = 2 log u, the spacing is |t_u − t_{u′}| ≥ 2·Δ_par/(2U) = Δ_par/U, so δ₀^{−1} = U/Δ_par. ✓
- **First term.**
  - |t| ≤ 1 (trivial K²): ε_D D²K² = 16K²DG²/U.
  - Dyadic R ≥ 1: Σ_R ε_D D²R^{−2}(R + U/Δ_par)K ≪ KDG²log U/U + KDG²/Δ_par. ✓
- **Second term** over |t| ≤ T_D log U, with ε_D T_D = 1:
  - ε_D D·(T_D log U)^{2ε₀}·(T_D log U + U/Δ_par)K ≪ (KD + 16KG²/Δ_par)U^{3ε₀}.
  - The D cancels in the second piece, as the proof states.
  - T_D = DU/(16G²) ≤ U. ✓
- **Tail** |t| > T_D log U: the factor e^{−(log U)²/4} times D²K²·length is negligible. ✓
- KDG²log U/U ≤ KD, because G² ≤ U/100. ✓

**Blocks, m-sum, E → collisions.**
- E(Q) ≤ Σ_{blocks} E_D; the top block may overshoot Q, which only adds terms. This gives E(Q) ≪ (K²QG²/U + KQ + KQG²/Δ_par)U^{3ε₀}.
- Layer cake: Σ_{u≠u′} r = Σ_{m≥1} #{r ≥ m}.
  - m = 1 is bounded by K².
  - For m ≥ 2, r ≥ m gives d = x_{j+1} − x_j ≤ (G/2)/(r − 1) ≤ G/r ≤ G/m, so d ≤ ⌊G/m⌋. The tolerance 4G²/(dU) is attached to the actual d, which is exactly what E(Q) counts. ✓
  - r ≤ G/2 + 1, so m ≤ G suffices.
  - The harmonic sum gives C ≪ (KG + K² + K²G³/U + KG³/Δ_par)U^{4ε₀}. ✓
- Side remark (not an error): K ≤ U/Δ_par + 1 by packing, so K²G³/U ≲ KG³/Δ_par. The branch V_{n−1}/G_n can never bind before the branch K_{n−1}V_{n−2}/G_n. This is harmless redundancy.

**Caro–Wei.**
- C(Δ) counts ordered pairs with |c − c′| ≤ Δ, including the diagonal, so C = N + 2E. Coincident values from different parents are distinct, adjacent vertices.
- The independent set is strictly Δ = V_{n−1}-separated.
- The resulting min(KG, G², V/G, KΔ_par/G) matches §5. ✓

**Lemma A hypotheses at each step.**
- Children lie in [U_n, 8U_n + 2V_{n−1}] ⊂ [U_n, 9U_n] (Y = U_n). ✓
- Spacing V_{n−1} ≥ G_{n+1}/16: in the limit γ_{n+1}/L_{n−1} = h(2 − h) = 0.5292 < 1. In the simulation the margin holds at every step from the real start. ✓
- (log Y)³ ≤ G_{n+1} ≤ √Y: γ_{n+1}/L_n → h < 1/2. ✓
- The bad count K_A Y log²Y/G² = M_n/2. ✓
- Lemma B needs G_n ≤ √V_{n−1}/10, 2G²/U ≤ 0.02 and Δ = U. ✓
- **Generation 1:** sibling spacing 2u₀²/G₁² ≈ V₀/log⁴. Used as Δ_par at n = 2. ✓

**Recursion** (own simulation of the exact four-branch min map from the real gen-1 start: L₀ = 1, γ₁ = κ₁ = 1/2, Δ₁ ≈ L₀).
- **n = 2:** all four branches tie at 0.400·L₂.
- **n = 3:** 2γ binds (0.353).
- **n = 4:** the spacing branch binds (0.368 against 2γ at 0.386).
- **n ≥ 5:** 2γ binds, and the branches converge to (0.4069, 0.3723, 0.4069, 0.3864).
- h_n → 0.3138593383 = (7 − √33)/4 to 10 digits, and Σγ/ΣL agrees.
- The fixed point checks: κ = 2γ gives 2h(2 − h) = 2 − 3h, i.e. 2h² − 7h + 2 = 0.
- The normalised map x ↦ 1/2 − x/(2 − x) has derivative −2/(2 − h)² = −0.7035 at h, so it is attracting. This matches referee A's eigenvalue ratio −1.186/1.686.

**Losses.**
- With a loss of δ·L_{n−1} in κ each step, the limit shifts by 0.1741·δ (δ = 10⁻³ and 10⁻²). The 2γ branch still binds.
- The proof's U^{4ε₀} and V^{−5ε₀} make δ ≈ 5ε₀, a shift of about 0.87ε₀.
- At δ = 0.05 the spacing branch takes over, giving a bigger shift, but the map is continuous and the shift → 0 as δ → 0.
- Polylog losses alone (C·log(L log u₀)/log u₀ on every quantity, C = 1, 3, 5, u₀ = 10^100…10^10000): h_n → h exactly, because the losses are o(L).
- Small u₀ with large C breaks the window G ≤ √V at n = 2 (e.g. u₀ = 10³⁰, C = 5). This is covered by the carried-over start-size fix u₀ ≥ u*.
- So G(h + ε) holds for every ε > 0: take ε₀ ≲ ε. ✓

**End state.** D_n ≤ D₀∏G_k and S_n ≥ S₀∏V_{k−1} hold for every node at generation n, so the bound is uniform over paths. Stolz–Cesàro then gives lim γ_n/L_{n−1}. D stays > 0 (D′ = Dg), and disjointness holds because x > u > max. ✓

**Direct tests of Lemma B/B″ on real prime children** (U = 10¹⁰, G = 10⁴, K = 300).
- Random spaced parents and √-rational parents:
  - no same-parent collisions;
  - part 2 had zero violations;
  - part 3 (d ≤ ⌊G/m⌋ at tolerance 4G²/(dU), for every m ≤ r) had zero violations;
  - total collisions were 0.15–0.3% of the B″ bound.
- m = 1 pairs were about 1.7% of K². The K² cap is a valid but loose trivial bound.
- **Adversary (not used by Referee A): 7-smooth parents** u = U√(n/N₀), n 7-smooth in [N₀, 4N₀], U = 10¹⁴, K = 192…999.
  - E/bound = 2.2–2.6 at Q = 8 and 1.06–1.51 at Q = 64.
  - This grows only polylogarithmically (smooth ratios give (log Q)^{O(1)} per point), well within the absolute constant of the Fourier bound (e√π·16·c_w) and the U^{3ε₀}.
  - There is no power-type violation.

## Issues

1. **FIXABLE (minor). §5, the convergence argument.** "The binding term is 2γ_n" is true only for n ≥ 5. At n = 2 all four branches tie, and at n = 4 the spacing branch binds.
   - **Fix:** add a paragraph saying that the min map is piecewise linear and homogeneous of degree 1.
     - From the real start, the unperturbed orbit enters the 2γ-only region by n = 5, with slack ≥ 0.014·L.
     - There it contracts the normalised error by a factor of 0.70.
     - The finite transient is continuous in the perturbation.
     - Losses of δL + o(L) per step therefore move the limit by O(δ) (≈ 0.174δ), with δ ≈ 5ε₀.
   - The ingredients are Referee A's fix 2 plus the loss argument of the proof of C91; this only states them.
2. **FIXABLE (already patched). The (R3) justification.** The patched text is correct (checked above), but the original Euler–Maclaurin sentence in §1 item 3 should be struck so that only the Kusmin–Landau/Perron version remains.
3. **COSMETIC.**
   - The exponential sum is Σu^{2it} (t_u = 2 log u), and δ₀ = Δ_par/U.
   - w ≥ 1 on [1/4, 4] suffices; [1/5, 5] is harmless but unnecessary.
   - Define G_{n+1} from the lower bound M_n and subsample to exactly ⌈M_n⌉ children, so that Lemma A's bad count M_n/2 matches.
   - The term K²QG²/U is redundant against KQG²/Δ_par (packing). §5's branch V/G is likewise never binding before KV_{n−2}/G.
4. **Not an issue, for the record.** The m = 1 K² cap is the binding step and is merely trivial. It is the entire gap to 1 − 1/√2, as §6 says.

## Comparison with referee A (read after writing the above)

- **Same verdict.** Both reports say ACCEPT WITH FIXES with nothing fatal, and give the same two FIXABLE items: (R3) and the loss/transient write-up. Every derived number agrees:
  - the fixed point;
  - the branch values 0.40693, 0.40693, 0.38638 against r = 0.37228;
  - the smallest margin of 0.0141, on the spacing branch;
  - the binding-map ratio −0.7035;
  - the loss slope of about 0.17 per δ.
- **Different tests.** The numerics are independent of A's:
  - an (R3) dense scan;
  - a smooth-w S_D test;
  - a direct check of Lemma B parts 2 and 3 on prime children;
  - a 7-smooth adversary in place of A's √-integer Farey set.
- **One small disagreement, cosmetic only:** A's item 4 (w ≥ 1 on [1/5, 5], so that a/d just outside [1/4, 4] is covered). Because a is an integer and |a − ρd| ≤ 0.04, a ≤ 4d. Also ⌈d/4 − 0.04⌉ = ⌈d/4⌉, so a/d ∈ [1/4, 4] exactly. A's fix is harmless but unnecessary.
- **Points I add:**
  - At n = 2 all four branches tie.
  - The K²QG²/U term and the V/G branch are redundant by packing.
  - The polylog losses alone leave the limit exactly at h.
