# Referee A: the unconditional gap ladder, rungs 0.436059 down to 0.422118 (2026-12-05)

Independent referee report (Referee A) on an earlier version of the proof of C95. The repairs it asks for are applied in `../../../gap-ladder/NOTE-2.md` (§§2–8). The report is kept as written, apart from paths, script names (the scripts are not kept) and a few phrases; a side remark on optimising A is shortened. Section and lemma numbers are those of the version reviewed: its §3 (Lemma A) is the note's Lemmas 3.2–3.3, its Lemma 5.1 is the note's Lemma 4.1, its §6 and Lemma 6.1 are the note's §5 (Lemmas 5.1–5.2) and §6, and its §7 is the note's §8; d is the spacing exponent in places, written s in the note. "The file" is the version reviewed; its elementary rung 0.436059 is not used in the note. F1, F2, F3 are repairs from the review of an earlier unconditional rung (0.4536933, with the fixed threshold Δ = V; not part of this repository): F1 is the window-length bridge (tiling by Gafni–Tao intervals of exact length x^{θ′}, θ′ = θ − η), used in the note's Lemma 3.3; F2 (a finite θ-grid) and F3 (convergence of a non-stationary recursion) do not arise here. Margins of the same size at h* + 10⁻³, with a different (r, β), are reproduced by `../../../gap-ladder/rungs2.py`.

## Verdict: ACCEPT WITH FIXES. Lowest certified rung: h* = (3225 − √4313265)/2720 = 0.4221176 (Trudgian–Yang)

What I certify: G(h) holds for every h > (3225 − √4313265)/2720, after the fixes below. This relies on Trudgian–Yang Thm 2.2, which I read as a statement, not as a proof.

- If the TY input is set aside, the next rung down is Heath-Brown's, (95 − √3745)/80 = 0.4225449. It needs only M(12) ≤ 2, and I took that from TY §2.1's summary, not from Heath-Brown's paper.
- The Bourgain rung, (405 − √68145)/340 = 0.4233942, uses an exponent pair whose range I checked in Bourgain's own TeX.

None of the fixes changes an exponent. Four of them are needed for a correct proof:

1. **Lemma A's proof has a false step.** The version reviewed says that if the window (c + G/2, c + G] has fewer than G/(8 log Y) primes, then every subinterval (y, y + y^h/16] with y ∈ I_c has a deficit. That does not follow. The subinterval's expected count is about G/(16 log Y), and the whole window may hold up to twice that, all of it inside the subinterval. The interval length y^h/16 is also not Gafni–Tao's length y^θ. This is the window-length problem F1, handled wrongly. The lemma's statement is still true by the F1 tiling argument (fix N1).
2. **The seeding numbers break the packing bound.** The file claims K₁ ≥ V₁^{0.4449} points with spacing V₁^{0.556}. Since 0.4449 + 0.556 > 1, that many points do not fit. At tight packing the seed has to be exactly tight-packed, and plain greedy thinning does not guarantee that. It is fixable (fix N2).
3. **Zero slack at tight packing.** I confirm the identity m + E_spac(D) ≡ C_max. My algebra shows the spacing condition is in fact equivalent to strict packing. So at the file's chosen β = (2 − h)(1 − r), condition 4 holds with equality, not strictly. The file's quoted margins "CS: +3.8·10⁻⁵ … at tight packing" cannot be reproduced; I get exactly 0. The fix is to take β strictly below tight. Then all four margins are positive at h = h* + η (fix N3). Numerically, at h* + 10⁻³ the minimum slack is 1.46·10⁻³ for every moment or exponent-pair rung.
4. **Partner injectivity is used but not stated** (fix N4, one line).

Everything else in §5–§7 holds once these are made:
- Lemma 5.1, checked exactly, numerically, with C₀ < 0.75.
- The P_M reduction.
- The Fourier, Montgomery–Vaughan, Mellin and Hölder bounds of Lemma 6.1.
- All six master quadratics: the closed forms are exact, and my independent bookkeeping reproduces each threshold to grid accuracy.

The Bourgain range question is harmless:
- Bourgain's bound holds for every R ≥ D, including R much larger than D².
- At the binding point R = T_{D*} = D*² exactly, and for D < D*, R > D². That region is covered directly by Bourgain's (5.1).
- Restricting the pair to R ≥ D² leaves the threshold unchanged.

F2 (θ-grid) and F3 (convergence) are moot here: θ = h is fixed and the induction is stationary from generation 1. F1 is not handled correctly (point 1).

## Check-by-check

| # | Item | Status | Reason |
|---|---|---|---|
| 1a | §1 one-step identities | HOLDS | D′ = D(x − u), 1/u′ = 1/u − 1/x, c(u, u+m) = u + u²/m ∈ [U²/G, 9U²/G]. Same as `gap-ladder/NOTE.md` §1. The limit log D_n/log S_n → h holds because the tree is stationary (V_{n+1} = V_n^{2−h}·O(1)). |
| 1b | Lemma 5.1, step 1 (subtract the collisions) | HOLDS | c(u,u+m) − c(u,u+m+d) = u²d/(m(m+d)) exactly. The (u − u′) terms cancel, which is the source of the sharper tolerance Δ G²/(dU²). |
| 1c | Step 2: a ≥ 1 | HOLDS, with a remark | u²d/(m(m+d)) ≥ U²d/G², while 2Δ = 2U^β = o(U²/G²) because β + 2h < 2 (margin 0.28). So a > 0. a is an integer only because a = x′₂ − x′₁ with the x′ integers (primes). The lemma says "m′ + a ∈ (G/2, G]" without saying the x′ are integers; it should. |
| 1d | Steps 3–5: G/U term; a/d ∈ [1/5, 5] | HOLDS | \|u²/m − u′²/m′\| ≤ \|u − u′\| + Δ ≤ 2U, divided by ≍ U²/G, gives relative error G/U. The product gives a/d = (u′/u)²(1 + O(ΔG²/(dU²) + G/U)). Since (u′/u)² ∈ [1/4, 4] and ε_D = o(1), a/d ∈ [1/5, 5]. The G/U term is real, not an artefact: exact double collisions with \|u′ − u\| > 0.3U attain LHS ≥ 0.055·G/U. |
| 1e | Lemma 5.1, numerics | HOLDS | 150-digit tuples at U = 10⁴⁰, 10⁶⁰, 10⁸⁰ (about 1,700 per run, at the TY/Bourgain/Elementary h). Max of LHS/(ΔG²/(dU²) + G/U) is 0.19 at Δ = 0, and 0.75 with random perturbations of size Δ = U^β on both collisions. a > 0 in every case. Integer-x tuples with a measured e₂ give a ratio ≤ 0.48. |
| 2a | C_off ≤ K² + Σ_M 2M·P_M | HOLDS given N4 | Pairs with exactly one collision contribute ≤ K². Pairs with k ∈ [M, 2M) contribute < 2M each. Same-parent children never collide: their gap is ≥ U²/G² = U^{2−2h} ≫ U^β. This needs one more line (N4). |
| 2b | Minimum-gap pigeonhole; d ≤ G/M | HOLDS given N4 | k distinct positions in an interval of length G/2 give a minimum gap ≤ G/(2(k − 1)) ≤ G/k ≤ G/M for k ≥ 2. The positions are distinct because each m has at most one partner m′ for a fixed (u, u′): two partners would differ in c by ≥ U²/G² > 2Δ. The file does not state this (N4). |
| 2c | One tuple per pair; P_M ≤ min(K², Σ_{D≤G/M} E(D)) | HOLDS | One tuple per pair suffices: each pair with ≥ M collisions lies in some E(D) with D ≤ G/M (the dyadic top block may overshoot, which only adds terms). ε_d ≤ ε_D for d ≥ D. The dyadic sum has O(log U) terms and E is increasing, so it is ≤ U^{o(1)}·E(G/M). K² is a valid cap (number of pairs). |
| 2d | Fourier majorant and Cauchy–Schwarz giving E(D) ≪ ε_D ∫\|S_D\|²\|U\|² | HOLDS | Selberg majorant g ≥ 1_{\|ξ\|≤C₀ε}, g ≥ 0, supp ĝ ⊂ [−T_D, T_D], \|ĝ\| ≤ ∫g ≪ ε + 1/T_D ≪ ε. The weights w(d/D), w(a/A′) are ≥ 0 and the diagonal u = u′ terms are ≥ 0, so the majorant inequality is legitimate. The frequency normalisation (u^{2πit}, d^{πit}, a^{−πit}) is consistent. \|S_D S_A\| ≤ (\|S_D\|² + \|S_A\|²)/2. |
| 2e | Montgomery–Vaughan with spacing of log u | HOLDS | The log u are δ = Δ_par/(2U) apart, so ∫_{−R}^{R}\|U\|² ≪ (R + U/Δ_par)K. Standard form, not re-read. |
| 2f | Range \|t\| ≤ 1 | HOLDS | Trivial bound. |
| 2g | Range 1 ≤ \|t\| < D: "\|S\| ≪ D/\|t\|" | FIXABLE (N5, cosmetic) | The claim is not right near \|t\| ≈ D. There f′ = t/(2x) approaches 1 at the support edge x = D/2, and the n = 1 Poisson term is not ≪ 1. It is not needed: the trivial bound \|S\| ≤ D gives ε D²(D + U/Δ_par)K ≤ 2ε D²(U/Δ_par)K, because D ≤ G = U^h ≤ U^{1−d_prev} (h < r at every rung, and h < 1 − h at the elementary rung). My bookkeeping uses the trivial bound here. |
| 2h | Bound (1) | HOLDS | Immediate. |
| 2i | Bound (2), exponent pair (k, k + 1/2) | HOLDS | (R/D)^k D^{k+1/2} = R^k D^{1/2}; partial summation over the smooth weight. vdC (1/6, 2/3) holds for every R ≥ D: the third-derivative test gives N λ^{1/6} + N^{1/2}λ^{−1/6} with λ = t/N³, uniformly. For Bourgain see 5a. |
| 2j | Bound (3): Mellin shift, pole, Minkowski, shifted window, Hölder | HOLDS | Pole residue w̃_D(1 + πit) = D^{1+πit}w̃(1+πit) ≪_B D(1+\|t\|)^{−B}. For \|v\| ≤ R/2, the shifted window πt − v ⊂ [(π − ½)R, (2π + ½)R] ⊂ [0, 7R], so the full ∫₀^{7R}\|ζ\|^A ≪ R^{M(A)+ε} applies; no short-interval moment is needed. The tail \|v\| > R/2 is O(D^{1/2}R^{−98}) by convexity. Hölder with p = A/2 and \|U\|^{2q} ≤ K^{2q−2}\|U\|² gives exactly ε D R^{2M/A}K^{1+2/A}(R + U/Δ)^{1−2/A}. This bound has no range restriction in R ≥ D. |
| 3a | §7 extraction count | HOLDS | Caro–Wei on the graph "within Δ_n" gives an independent set ≥ N²/(N + 2E) = N²/(C_diag + C_off). Independence in that graph is exactly Δ_n-separation, so only pairs within Δ_n matter. N ≍ K G/log. O(1) dyadic pigeonhole. |
| 3b | Four conditions | HOLDS | Lemma A: r > (3−5h)/2. Disjointness: β ≥ h(2−h), so that Δ_n ≥ G_{n+1}. Packing: K_{n+1} ≤ 9V_{n+1}/Δ_n. CS: C_max = 2r + 2h − (2−h)r in log_{V_n}. Also needed and true: β + 2h < 2 (margin 0.28); D ≤ U/Δ_par (row 2g); C_diag = r + h < C_max; 2r < C_max. |
| 3c | m + E_spac ≡ C_max (zero slack) | FIXABLE (N3) | Confirmed identically at tight packing. For general β: m + E_spac = 3h − 1 + r + β(1−h)/(2−h) < C_max ⟺ β < (2−h)(1−r), which is strict packing. So the spacing term is slack exactly when packing is. Taking β = (2−h)(1−r) − η′ makes both strict. It costs a·η′ in E_off (T_D grows), which the strict master inequality at h* + η absorbs for small η′. Summing O(log²U) dyadic (M, D) terms costs only U^{o(1)}, so a fixed positive slack suffices. The file says "perturbation" but keeps tight packing in every formula and quotes positive CS margins at tight packing. Those margins are wrong: I get CS = 0 (±10⁻¹⁶), Pack = 0. |
| 3d | Master quadratic per (a, b) | HOLDS | Re-derived: (h − D*) + 2r ≤ C_max ⟺ D* ≥ (2−h)r − h ⟺ (1+2a)((2−h)r − h) ≤ (1−b)r. With r = (3−5h)/2 this is the stated quadratic. Elementary: 10h² − 25h + 9. All six reduced integer quadratics and discriminants match (265, 1500, 68145, 3745, 854065, 4313265). |
| 3e | Six roots and margins at h* + η, own code | HOLDS | Roots: 0.436058970, 0.425403331, 0.423394197, 0.422544936, 0.422184816, 0.422117593. Independent bookkeeping maximises the slack over (r, β), evaluates E(D) exactly over R ∈ [D, T_D] with min(trivial, pair/moment), and includes the trivial low-t range. Thresholds: 0.436082, 0.425415, 0.423378, 0.422553, 0.422189, 0.422131 (grid resolution about 2·10⁻⁵). At h* + 10⁻³ the min slack is +1.44·10⁻³ (Elementary) and +1.46·10⁻³ (the other five). At h* − 10⁻³ it is ≤ −3.6·10⁻³ (all six). The file's figure "10,001 points" was not reproduced exactly (see 3c). |
| 3f | Sum over M: max of m + min(2r, E(G/M)) | HOLDS | The maximum is at D = D* where E_off(D*) = 2r, and its value is h − D* + 2r = C_max at h*. My worst D at h* + 10⁻³ is 0.27 to 0.28 for the moment/pair rungs, matching D* = (2−h)r − h. E is increasing in D, including past the kink at β + h − 1 ≈ 0.30 > D*. Every T_{D*} > 1 − d_prev, as claimed. |
| 3g | Seeding (generation 0 → 1) | FIXABLE (N2) | "K₁ ≥ V₁^{0.4449} with spacing V₁^{0.556}" is impossible (0.4449 + 0.556 > 1). Plain greedy thinning also cannot guarantee near-tight packing. Fix: Brun–Titchmarsh occupancy. GM/GT Thm 1.1(i) gives PNT in all intervals for θ > 17/30, which I read in GT. |
| 3h | Stationarity, convergence, uniformity | HOLDS | With h, r, β fixed and strict slacks, every generation n ≥ 1 is the same homogeneous inequality in log V_n. Polylogs, O(1) factors and U^ε losses are absorbed once V₁ is large. GT is used only at the single θ = h (and θ′ = h − η under N1), so F2 is moot. There is no transient beyond the seed, so F3 is moot. |
| 4a | Lemma A: spacing, disjoint windows | HOLDS | Δ ≥ G makes the windows (c + G/2, c + G] disjoint. |
| 4b | Lemma A: interval (y, y + y^h/16] and deficit transfer | FIXABLE (N1) | (i) A deficient window does not make every short subinterval deficient (see Verdict, point 1), so "I_c ⊂ E(Y, h)" is unproved, and false in general. (ii) GT's intervals have length exactly x^θ; "length constant 1/16 does not affect μ" is not GT's statement. The F1 tiling fixes both. |
| 4c | μ(h) = (3/2)(1−h) on (0.417, 0.459) | HOLDS (as an upper bound) | Table 1 transcribed afresh from the GT TeX, 4·10⁵ σ-points. The sup equals (3/2)(1−h) to grid accuracy at all 43 h; the argmax is σ* = (3/2)(1−h) in Ivić's [4/5, 7/8). The next-best σ (more than 0.01 away) is lower by about 0.008. The ε-infimum is harmless: no jump at the threshold. 1 − h = 0.578 is not binding. Agrees with an earlier independent transcription. It should read μ(h) ≤ (3/2)(1−h); it is a bound, not an equality. |
| 5a | Bourgain exponent pair: range R ≥ D, R ≫ D² | HOLDS | Bourgain (arXiv TeX): (5.1) \|S\| ≪ M^{1/2}T^{13/84+ε} for 0 < α = log M/log T ≤ 1/2, i.e. every T ≥ M². This is Thm 4 plus §4 for F = log x, which is our case. Theorem 6 states (13/84 + ε, 55/84 + ε) is an exponent pair. The text sketches the case M² > T via the B-process (B(k, k+½) = (k, k+½)). So R ≥ D is covered, with R ≥ D² proved in full in the paper. In our use, only R ≥ D² matters where the bound binds. Bookkeeping that uses the pair only for R ≥ D² and vdC below gives the same threshold, 0.423378. |
| 5b | Heath-Brown M(12) ≤ 2 | HOLDS (secondhand) | TY §2.1 lists M(A) ≤ 2 + 3(A−12)/22 on 12 ≤ A < 178/13, closed at 12, crediting Heath-Brown and Ivić. The 1978 paper was not read. |
| 5c | Ivić M(178/13) ≤ 29/13 | HOLDS, with a correction (N6) | TY quotes the branch 2 + 3(A−12)/22 only for A < 178/13 (open). M(178/13) ≤ 29/13 then follows from convexity of M. Simpler: TY Thm 2.2 at A = 178/13 ∈ [866/65, 14) gives M ≤ 3303/1482 = 2.2287 < 29/13 directly. Ivić's book was not read. |
| 5d | TY Thm 2.2; is A → 14⁻ legitimate? | HOLDS | Read in the TeX: Theorem 2.2 (label M_bound_larger_A; theorems numbered by section, §2 = Applications) gives M(A) ≤ (16A+35)/114 on [866/65, 14), and (176677A + 358428)/1246476 on [14, 15.37…). At A = 14 the second branch equals 259/114 exactly, so M(14) ≤ 259/114 holds outright and the limit is not needed. The limit argument is also valid, since the root is continuous in (a, b). The proof uses the convex hull H of exponent pairs, which includes the TY/Bourgain-derived pairs. I read the opening of the proof, not the proof of their exponent pairs. |
| 5e | Ivić A(σ) ≤ 3/(2σ) range | HOLDS (secondhand) | GT Table 1: Bourgain on [1867/2347, 4/5) and Ivić on [4/5, 7/8). σ* ∈ (0.845, 0.867) ⊂ [4/5, 7/8). The file's "Ivić on [4/5, 1]" is broader than the table, but only the [4/5, 7/8) part is used. ANTEDB was not consulted. |
| 5f | GT Thm 1.2 and (1.9) | HOLDS | Read verbatim (TeX): μ(θ) ≤ inf_ε sup_{0≤σ<1, A(σ) ≥ 1/(1−θ)−ε} μ_{2,σ}(θ), and (1.9) is the max(1−θ, sup_{σ>1/2}) form. E_δ uses intervals of length exactly x^θ, measured by Lebesgue measure, with μ = sup_δ μ_δ. |

## Required fixes

**N1 (Lemma A, replaces the I_c argument; this is F1).** Fix θ′ = h − η with η small, so that tiles z^{θ′} = o(G). Alternatively keep θ = h and enlarge the window to G = C·Y^h.

For a bad c, the window W = (c + G/2, c + G] has Λ-mass ≤ G/8 + o(G); prime powers contribute O(Y^{1/2} log Y). For t ∈ [0, ℓ₀), with ℓ₀ = (c + G/2)^{θ′}, tile W by z₀ = c + G/2 + t, z_{j+1} = z_j + z_j^{θ′}. The complete tiles have total length (1/2 − o(1))G, so some tile has mass ≤ (1/4 + o(1))·its length. Its start z_j(t) is then in E_{1/2}(·, θ′).

The maps t ↦ z_j(t) have derivative 1 + o(1), so \|E_{1/2} ∩ W\| ≥ (1 − o(1))ℓ₀. Disjoint windows give #bad ≪ Y^{μ(θ′) − θ′ + ε} = Y^{(3−5h)/2 + 5η/2 + ε}. Take η smaller than the Lemma A slack. μ is continuous at h, since σ*(θ′) stays in [4/5, 7/8).

**N2 (seeding).** Take β strictly below tight (N3), so that r + d_prev < 1, and use d₁ = d_prev.

Partition the children's range [u₀ + u₀²/G₀, u₀ + 2u₀²/G₀], of length ≍ V₁ = u₀^{1.3}, into cells of length s = V₁^{d_prev}. One cell corresponds to an m-interval of length H ≍ s·u₀^{−0.6}, which tends to infinity (H ≈ u₀^{0.12}). By Brun–Titchmarsh it holds ≤ 2H/log H primes. GM/Huxley gives ≥ G₀/(4 log u₀) primes in the window. So the number of occupied cells is ≫ G₀/H ≍ V₁^{1 − d_prev}. Every other occupied cell gives K₁ ≫ V₁^{1−d_prev} ≥ V₁^{r + slack} points, s-separated, all good for Lemma A at generation 1 (d_prev ≈ 0.556 > h). Replace the decimals 0.4449 / 0.556.

**N3 (strictness).** State the parameters explicitly: β = (2−h)(1−r) − η′ and r = (3−5h)/2 + η″ at h = h* + η, with η′, η″ small depending on η. Then all four conditions are strict.

Sample point (TY rung, h = 0.423118): r = 0.44371, β = 0.87321. Margins: LemA +1.5e−3, Pack +2.5e−3, CS +1.5e−3, Disj +0.21.

Delete or correct the quoted tight-packing margins. At tight packing CS = 0 exactly.

**N4 (partner injectivity, one line).** For fixed u ≠ u′, each m has at most one partner m′ (and vice versa), because two children of one parent differ by ≥ U²/G² > 2Δ_n. Children of the same parent never collide, for the same reason. This makes "k collisions" mean k distinct positions.

**N5 (cosmetic).** In the 1 ≤ \|t\| < D range, replace "\|S\| ≪ D/\|t\|" by the trivial bound. It suffices since D ≤ G ≤ U/Δ_par.

**N6 (citations).**
- M(14) ≤ 259/114 holds directly at A = 14 from TY Thm 2.2's second branch.
- For the Ivić rung, cite TY Thm 2.2 at A = 178/13 (stronger), or the convexity limit of the branch 2 + 3(A−12)/22 (open at 178/13).
- In Lemma 5.1, state that the x′ are integers, which is what makes a ≥ 1.
- Write μ(h) ≤ (3/2)(1−h), not "=".

**Remark (not claimed, not certified).** TY Thm 2.2's later branches (A > 14) may give slightly lower roots of the same quadratic. I have not refereed this.

## Sources

- **Gafni–Tao, arXiv:2505.24017 (TeX e-print).** Read: §1 (Table 1 in full, the definitions of A(σ), E_δ and μ, Thm 1.1, Thm 1.2 with (1.9) and the remarks after it, the statement of Thm 1.3). Partially read overall: the §2 proofs were not re-read (the earlier referees read them).
- **Bourgain, "Decoupling, exponential sums and the Riemann zeta function", arXiv:1408.5794 (TeX dated 2016-02-22).** Read: the end of §3 (Thm 4, (3.13)–(3.19)), §4 in full, §5 in full (Theorem 6 and its proof sketch on ranges). Not read: §1–§2 (decoupling) and the bulk of §3. The JAMS published text was not compared.
- **Trudgian–Yang, "Toward optimal exponent pairs", arXiv:2306.05599 (TeX dated July 2024).** Read: §2.1 (the moment table, Thms 2.1 and 2.2 verbatim, the corollary values) and the opening of the proof of Thm 2.2 (§5.2). Not read: §3 to §4 (their exponent pairs and the proofs).
- **Not read (taken secondhand):** Heath-Brown 1978 (via TY §2.1); Ivić's book (moments via TY §2.1, zero density via GT Table 1); Montgomery–Vaughan (standard form); Guth–Maynard (via GT Thm 1.1 and its remark); ANTEDB.
- **Also read:** the version reviewed (in full), the reviews of the rung 0.4536933, `gap-ladder/NOTE.md` §§5–10.

## Scripts (not kept)

- Lemma 5.1 on exact high-precision tuples.
- The quadratic closed forms; independent §6–§7 bookkeeping with optimised (r, β); thresholds; margins at h* ± 10⁻³; tight-packing zero-slack check; Bourgain restricted-range check.
- Lemma A's μ(h) from GT Table 1 (fresh transcription), ε-infimum check, cross-check with an earlier transcription.
