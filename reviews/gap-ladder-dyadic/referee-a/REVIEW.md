# Referee A on Lemma B″ and the rung (7 − √33)/4 under RH (2026-12-05)

Independent referee report (Referee A) on an earlier version of the proof of C93 (Lemma B″ and the tree). The repairs it asks for are applied in `../../../gap-ladder/NOTE.md` (§7, with Lemmas A and B and the tree in §§3, 5, 6, where they are given in full, so the dependency of point 7 below is removed). The report is kept as written, apart from paths and a few phrases. Editor's notes: "FLAG 1" and "FLAG 2" are the editor's flags appended to the version reviewed (FLAG 1: the Euler–Maclaurin step in (R3) must be replaced by a Kusmin–Landau/Perron split; FLAG 2: check that enlarging the tolerance and the majorant keep an upper bound). "B′" and "the 1/3 proof" refer to an intermediate exponent 1/3 (Lemma B′, with a bound KQ^{3/2}) that is superseded by C93 and is not part of this repository. On point 4 below (w ≥ 1 on [1/5, 5]), the note follows Referee B: a/d always lies in [1/4, 4], so w ≥ 1 on [1/4, 4] suffices.

Claim reviewed: the version under review, with Lemma A, Lemma B and the tree setup of the intermediate write-up it refers to.
Assumed: RH, and therefore LH. Remit: look for errors. Scratch scripts (not kept).

**Verdict: ACCEPT WITH FIXES.** I found no fatal error. I re-derived (R3), S_D, the Plancherel step, both integrals, the
m-sum, the recursion and the fixed point independently, and got the stated bounds. The fixes are one wrong
justification, which the editor's FLAG 1 already identifies and repairs correctly, plus bookkeeping the text only asserts: the
transient, the loss argument and the hypotheses. All of it is checked below.

## 1. The uniform (R3): TRUE, but the version's proof of it is wrong in one range
Claim: |Σ_{M≤n<N} n^{iu}| ≪ N/(1+|u|) + N^{1/2}(1+|u|)^{ε₀}, uniformly in u and in 1 ≤ M < N.

Proof. It is enough to bound Σ_{n<X} for X ≤ N and subtract.
- **|u| ≤ 1:** the trivial bound N ≤ 2N/(1+|u|) suffices.
- **Perron piece, X ≤ |u|/π.** Write Σ_{n≤X} n^{iu} = (1/2πi)∫_{c−iT}^{c+iT} ζ(s−iu)X^s s^{−1} ds + O(log X), with c = 1 + 1/log X
  and T = X. Shift to Re s = 1/2.
  - The vertical line gives ≪ X^{1/2}(|u|+T)^{ε₀} log T ≪ X^{1/2}|u|^{2ε₀}.
  - The horizontal segments give ≪ X(|u|+T)^{ε₀}/T ≪ |u|^{ε₀}, using LH plus convexity.
  - The pole at s = 1+iu is crossed only if |u| < T = X, which does not happen here. Even if it were crossed, its residue
    would be X/|1+iu| = O(1).
  - So the piece is ≪ X^{1/2}|u|^{2ε₀}.
- **Kusmin–Landau piece, |u|/π < n < N.** f(n) = (u/2π) log n has monotone f′ with 0 < |f′| = |u|/(2πn) ≤ 1/2, so
  ‖f′‖ ≥ |u|/(2πN) throughout. Kusmin–Landau gives ≪ N/|u|.
- **Adding the pieces:** ≪ N/|u| + min(N, |u|)^{1/2}|u|^{2ε₀} ≤ N/|u| + N^{1/2}|u|^{2ε₀}. That is the claim with 2ε₀ in place
  of ε₀ (relabel).

The regimes checked:
- **N^{1/2} < |u| < N** is where the version's "Euler–Maclaurin for |u| ≤ N" fails. First-order Euler–Maclaurin leaves an error of
  ∫|f′| ≍ |u| log(N/M), which exceeds N/|u| + N^{1/2} once |u| > N^{1/2}.
- Perron alone, with height T = N, cannot rescue this range. It gives the main term N/|u| plus an error of N^{1/2+ε₀}, which is
  too big when |u| > N^{1/2−ε₀}.
- The editor's FLAG 1 split (Kusmin–Landau above n ≍ |u|, Perron and LH below it) is exactly the fix above, and it is correct.

Numerics: the worst case over M of |Σ_{M≤n<N}| divided by N/(1+|u|) + √N, for N = 10⁴ to 10⁶ in every regime (u ≤ 1,
1 < u < √N, √N < u < N, u ≈ N, u > N) and in 300 random (N, u) pairs, was at most 2.8. The largest values come at u > N,
where they track |ζ(1/2+iu)|. In √N < u < N the ratios were 0.09–0.67.

## 2. S_D(t)
- **Mellin separation.** w̃(s) = ∫w(x)x^{s−1}dx, and w(x) = (1/2π)∫w̃(iτ)x^{−iτ}dτ. Since w is smooth with support in
  [1/8, 8], w̃(iτ) is the Fourier transform of the Schwartz function y ↦ w(e^y), so it is O_A((1+|τ|)^{−A}).
  - The a-range 1..16D covers every a with w(a/d) ≠ 0 for d < 2D.
  - The displayed identity is correct. The exchange of sum and integral is fine because the sums are finite.
- **The shift t → t+τ.** With v = t+τ:
  - (R3) gives |A(v)|, |B(v)| ≪ D/(1+|v|) + D^{1/2}(1+|v|)^{ε₀}.
  - In the product, the cross term D^{3/2}(1+|v|)^{ε₀−1} is absorbed by AM–GM.
  - Peetre's inequality (1+|t+τ|)^{−1} ≤ (1+|τ|)/(1+|t|), together with ∫|w̃(iτ)|(1+|τ|)²dτ < ∞, gives
    |S_D(t)| ≪_w D²/(1+|t|)² + D(1+|t|)^{2ε₀}, uniformly in t and D. Correct.
- **Small |t+τ|: there is no pole problem.** (R3) is a bound on a finite sum. At |v| ≲ 1 it reduces to the trivial bound D
  (respectively 16D), which is what the D²/(1+|v|)² term encodes. No contour passes near a pole at this stage. The phase
  cancellation d^{it}·d^{−it} that B′ relied on is not used: the two factors are bounded separately, which only loses.
  Note that the true size is D²|w̃(1−it)|, which decays faster.
- **Numerics** (w ≥ 1 on [1/4, 4], support [1/8, 8], D = 50, 200, 600, t up to 10⁵ plus random t ≤ 50D):
  - |S_D|/(D²/(1+t)² + D) was at most 35, 52 and 58.
  - The maximum sits at t ≈ 5 and converges in D. It is the w-dependent constant ∫|w̃|(1+|τ|)².
  - At large t the ratios are 0.5–7, of the size of |ζ|².
  - No growth in D or t.

## 3. Plancherel
- **Majorant.** Every pair counted in block D has some d ∈ [D, 2D) and a with |t_{u′} − t_u − log(a/d)| ≤ 16G²/(dU) ≤
  ε_D = 16G²/(DU). So ε_D is the *largest* tolerance in the block, and enlarging to it keeps the count an upper bound
  (FLAG 2 confirmed).
  - ψ(x) = e^{1−x²} ≥ 1_{[−1,1]}, and w(a/d) ≥ 1 for a/d ∈ [1/4, 4].
  - Diagonal terms, multiplicity over (d, a) and non-reduced fractions only add non-negative terms.
- **Fourier side.** f(x) = Σ w(a/d)ψ((x − log(a/d))/ε_D) has f̂(t/2π) = ε_D ψ̂(ε_D t/2π)·S_D(t). ψ̂ factors out *because* ε_D is
  constant on the block. That is the key point, and it is right.
  - ψ̂(y) = e√π e^{−π²y²} > 0.
  - Then Σ_{u,u′} f(t_{u′} − t_u) = (1/2π)∫f̂(t/2π)|Σ_u e^{it t_u}|²dt ≤ (1/2π)∫ε_D ψ̂ |S_D| |Σ|²dt. Correct.
- **Cosmetic slip,** carried over from B′: the exponential sum must be e^{it·t_u} = e^{2it log u}, not e^{it log u}. Otherwise
  use δ₀ = Δ_par/(2U). Only constants change.
- **Cosmetic, the edge of the a-range.** Lemma B gives only d/4 − 0.04 ≤ a ≤ 4d + 0.04, so a/d may sit just outside
  [1/4, 4]. Take w ≥ 1 on [1/5, 5]; log is then 5-Lipschitz, so ε_D = 20G²/(DU). Constants only.

## 4. The integrals
- **(R4).** Here δ₀ ≥ Δ_par/U, and ∫_{−R}^{R}|Σ|² ≪ (R + U/Δ_par)K for every R.
- **First term, D²/(1+|t|)².**
  - |t| ≤ 1: ε_D D² K² = 16K²DG²/U.
  - Dyadic R ≥ 1: ε_D D² R^{−2}(R + U/Δ_par)K, which sums to ≪ ε_D D²K(log U + U/Δ_par) = KDG² log U/U + KDG²/Δ_par.
  - All of this is as stated.
- **Second term, D(1+|t|)^{2ε₀}, over |t| ≤ T_D log U:**
  ε_D D (T_D log U)^{2ε₀}(T_D log U + U/Δ_par)K = KD·(log U)^{1+2ε₀}T_D^{2ε₀} + 16·K G²/Δ_par·T_D^{2ε₀}.
  - **The U/Δ_par part is D-independent:** ε_D·D = 16G²/U. The proof's "KG²/Δ_par" per block is therefore correct, with no
    hidden D.
  - Over O(log Q) blocks it gives KG² log Q/Δ_par. That is dominated by the first term's KQG²/Δ_par, which is the one in the
    statement.
  - T_D = DU/(16G²) ≤ U, so the losses are ≤ U^{3ε₀}.
- **Tail, |t| > T_D log U:** ψ̂ ≤ e√π e^{−log²U/4}. Against the trivial |S_D| ≤ 32D² and |Σ|² ≤ K², it is negligible.
- **Sum over blocks:**
  E(Q) ≪ (K²QG²/U + KQ + KQG²/Δ_par)U^{3ε₀}, absorbing KQG² log U/U ≤ K²QG² log U/U and KG² log Q/Δ_par. Confirmed.
  - Sanity check: the diagonal u = u′ alone contributes ≈ K·D per block (the terms a = d). So KQ is the diagonal size, and it
    cannot be improved within this method.
- **From E to collisions.**
  - For m ≥ 2, r(u, u′) ≥ m gives d ≤ G/(2(r−1)) ≤ ⌊G/m⌋, since m ≤ 2(r−1) when r ≥ m ≥ 2. The tolerance 4G²/(dU) is
    identical to the one in E.
  - E counts ordered pairs, and #{(u, u′) : r ≥ m} is a pair count, so pairs are exactly what is needed.
  - 𝒞 − N = Σ_{u≠u′} r(u, u′) = Σ_{m≥1} #{r ≥ m}, and the m = 1 term is ≤ K².
  - Σ_{m=2}^{G} E(⌊G/m⌋) ≪ (K²G³/U + KG + KG³/Δ_par)U^{3ε₀} log G.
  - The resulting bound 𝒞 ≪ (KG + K² + K²G³/U + KG³/Δ_par)U^{4ε₀} is correct.

## 5. Tree recursion
- **Branches.** M_n ≫ N²/𝒞, with N ≍ K_{n−1}G_n, U = V_{n−1} (Lemma B's U is the parents' scale), Δ = V_{n−1} (equality
  allowed) and Δ_par = V_{n−2} (sibling spacing at n = 2). This gives min(KG, G², V_{n−1}/G_n, K V_{n−2}/G_n), and the four
  κ-branches are as stated.
- **Fixed point.** λ = 2 − h and 2h = 1 − r. With 2γ binding, r = 2h/(2−h), so 2h² − 7h + 2 = 0 and h = 0.3138593,
  r = 0.3722813, λ = 1.6861407.
- **Other branches** (per L_n): κ+γ gives 0.40693, L−γ gives 0.40693, and the spacing branch gives 0.38638. All match the
  text. The smallest margin is **0.0141**, on the spacing branch, which is narrow.
- **Hypotheses:**
  - γ_n/L_{n−1} = h < 1/2. This covers Lemma B's G ≤ √U/10 and Lemma A's window, γ_{n+1}/L_n = h.
  - γ_{n+1}/L_{n−1} = hλ = 0.5292 < 1, so the V_{n−1}-separation exceeds G_{n+1}/16.
  - Packing: r < 1 − 1/λ = 0.407.
  - Q ≤ G and Δ ≤ U hold.
- **FIXABLE, dynamics and losses (the text asserts this; it differs from B′).**
  - The binding linear map on (L_{n−1}, γ_n) is [[2, −1], [1, −3/2]]. Its eigenvalues are **1.6861 and −1.1861**, not
    5/3, 0, 0 as in B′. The subdominant mode *grows* and oscillates. The ratio still converges, since
    (1.186/1.686)^n = 0.703^n → 0, and errors injected at size O((k + log log u₀)/log u₀) are amplified by at most 1.186^n,
    which is o(1.686^n). So the losses move the coefficient, not the ratio.
  - The loss argument of the proof of C91 must be redone with this spectrum. It goes through, as above.
  - The transient also makes the spacing branch bind early:
    - Clean model (γ₁ = 1/2, κ₀ = 0, generation 1 without Lemma B): binding sequence tie, 2γ, **spacing**, then 2γ for good.
    - With polylog losses (constant 10, u₀ = 10^1000 to 10^(10⁶)): spacing binds at steps 2–4, then 2γ.
  - Step ratio γ_{n+1}/L_n: 0.300, 0.3235, 0.3158, 0.3125, 0.3148, …, then 0.3138593 by step 60. Σγ/ΣL is 0.31475 at step 9
    and 0.3138593 by step 60.
  - With the polylog losses the limit is exactly 0.3138593.
  - A fixed loss of ε₀L_{n−1} per step gives limits 0.31403, 0.31560 and 0.31735 at ε₀ = 0.001, 0.01 and 0.02
    (slope ≈ 0.17). At ε₀ = 0.02 the spacing branch binds intermittently but the ratio still converges.
  - Hence G((7−√33)/4 + ε) for every ε, taking ε₀ ≲ ε/5 (comfortably ε/20).
- **Hypotheses at every step:** zero failures in all runs, including generation 2 under polylog losses.
- **Generation 1 and start size:** as in the B′ referee. One parent, so no Lemma B″. Siblings are spaced ≥ 2u₀²/G₁².
  Start from a clean u₀ ≥ u*(ε₀, Lindelöf constant). The greedy chain gives one.
- **End state:** D_n ≤ D₀ΠG_k and S_n ≥ S₀ΠV_{k−1} on every path, so log D/log S → h(ε₀). The text claims only D > 0,
  which is consistent.
- **"Is anything else needed now that m ≥ 2 is solved?"** No, for this rung. The m ≥ 2 contribution (KG, K²G³/U, KG³/Δ_par)
  is slack, and the 2γ (K²) branch alone binds in the limit. Note two things:
  - (a) In the tree, K²G³/U ≍ KG up to polylogs, so the random-model branch coincides with the KG branch (slack 0.034).
  - (b) Going below 0.3139 needs a bound on m = 1 pairs that beats K². In my numerics (below), m = 1 pairs were 0–8% of K²
    in every family. The random-model prediction is ≈ K²G³/U, which is < K² in the tree since G³/U = V^{3h−1}. No proof of
    this is offered, and none is claimed. §6 of the proof is accurate.

## 6. Numerics (Python 3, numpy)
- **(R3) uniform:** see §1. Max ratio 2.8.
- **S_D(t):** see §2. A bounded constant, no growth.
- **E(Q) against the bound** (G = 10³, U = 10¹², so the KQ term dominates):
  - **√-integer Farey set** (u = c√n, n ∈ [333, 1332], K = 1000): E/(KQ) = 0.77, 0.82, 0.84, 0.82, 0.80 for Q = 10…1000. The
    **KQ term is attained**, which makes it sharp.
  - **Farey-square sets** u = U√(a/d), d ≤ F:
    - F = 24 (K = 541): E/(KQ) peaks at 1.63 at Q = 30, then falls to 0.48 at Q = 1000.
    - F = 32 (K = 973): E/(KQ) peaks at 1.65 at Q = 30, then falls to 0.66 at Q = 1000.
  - **7-smooth √-set:** E/(KQ) falls from 2.5 at Q = 10 to 0.23 at Q = 1000. That is ≈ K·polylog, within U^{ε₀}.
  - Random set: 0.005.
  - **Real gen-1 children** of u₀ = 10⁸ + 0.371 (K = 530, U = 5·10¹¹):
    - At G = 3·10³: E/bound = 0.04, flat. This is about half the random K²QG²/U.
    - At G = 3·10⁴: 0.03–0.24, saturating at K².
  - No family grows relative to KQ.
- **Full collisions,** 𝒞 against KG + K² + K²G³/U + KG³/Δ_par (Δ = U):
  - Real parents, prime children: 0.013 and 0.0009.
  - Real parents, all-integer children: 0.37 and 0.03.
  - √-integer Farey parents: 0.37 and 0.19.
  - Farey-square parents: 0.37 and 0.11.
  - Random parents: 0.03 and 0.0004.
  - Against K² + KG alone, (𝒞 − N) was ≤ 0.12 whenever G³/U ≲ 1. For random sets at G = 10⁵ (G³/U = 1) it was 1.08, which
    is exactly the K²G³/U term doing its job.
  - Same-parent collisions: 0 in every run.
  - Ordered m = 1 pairs: ≤ 0.08·K².

## Issues
1. **FIXABLE, (R3) justification.** "Euler–Maclaurin for |u| ≤ N" fails for N^{1/2} < |u| < N.
   *Fix:* use the editor's FLAG 1 split, written out in §1: Kusmin–Landau for n > |u|/π, and Perron (T = X) with LH for
   n ≤ |u|/π. The bound holds with 2ε₀.
2. **FIXABLE, loss and transient bookkeeping.** §5's "with losses" is asserted, not argued.
   *Fix:* state the binding spectrum (1.686, −1.186), the early spacing-branch binding, the 0.014 margin, and the
   ratio-convergence argument (§5 above). Do not cite B′'s eigenvalues 5/3, 0, 0.
3. **COSMETIC.** e^{it log u} should be e^{2it log u}.
4. **COSMETIC.** Take w ≥ 1 on [1/5, 5] to cover a/d just outside [1/4, 4]; the constant in ε_D changes from 16 to 20.
5. **COSMETIC.** Lower terms are omitted in the E(Q) display:
   - KQG² log U/U, which is dominated by the K² term;
   - KG² log Q/Δ_par, which is dominated by KQG²/Δ_par.
   The second-term display should read 16KG²/Δ_par·T_D^{2ε₀} per block. The proof's "K G²/Δ_par" is right, and it is D-free.
6. **COSMETIC.** The editor's note says the cross term is absorbed by AM–GM. That is correct. The Peetre step (the τ-shift inside
   the bound) should be written down; it needs ∫|w̃(iτ)|(1+|τ|)² < ∞, which holds.
7. **Dependency note, not an error.** §§2, 3 and 5 of the version lean on the intermediate write-up for Lemma A, Lemma B and
   the tree, including the Referee A fixes: generation 1, start size and mirrored windows for D < 0. Those fixes must travel
   with this proof.

## Does this supersede the 1/3 proof?
Yes, for the result. B″ gives E(Q) ≪ KQ·U^{3ε₀} where B′ gave KQ^{3/2}. Its proof is self-contained, using (R3)
uniform, (R4) and Plancherel, and does not use B′. The tree uses only the collision bound. **Lemma B′ is no longer needed,
and neither is §7 of the intermediate write-up.** However, that write-up must be kept, or its §§2–4 and 6 inlined, because
Lemma A, Lemma B and the tree setup are cited from it. Lemma B″ itself now has this one referee; it needs a second.

## Literature
arXiv queries:
- "Lindelof hypothesis" ∧ "large sieve";
- Lindelof ∧ sieve ∧ spaced;
- "Dirichlet polynomial" ∧ "multiplicative energy";
- Erdős ∧ reciprocals ∧ primes;
- "unit fractions" ∧ primes ∧ "Riemann hypothesis";
- Erdős ∧ "unit fractions" ∧ prime.

These returned 0 hits, apart from three unrelated Erdős–Straus papers. The search was confirmed live: all:Lindelof returns 149
entries.

The ingredients are standard and cited from memory: Gaussian-majorant Plancherel counting, Montgomery–Vaughan, Kusmin–Landau,
and LH ⇒ short sums ≪ N^{1/2}|t|^ε. A resonance bound of the form E(Q) ≪ KQ for well-spaced sets with u′²/u² near a/d,
d ≤ Q, and its use for #307, was **not found in the sources searched**.

Not checked: MathSciNet/zbMATH, Google Scholar, and the literature on rational points near curves (Huxley,
Heath-Brown).
