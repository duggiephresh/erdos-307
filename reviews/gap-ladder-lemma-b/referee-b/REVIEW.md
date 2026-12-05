# Referee B: Lemma B and the tree rung (5 − √13)/4 under RH (2026-12-05)

Independent referee report (Referee B) on an earlier version of the proof of C92, written before reading Referee A's report. The repairs are applied in `../../../gap-ladder/NOTE.md` (§§5–6). The report is kept as written, apart from paths and a few phrases. Editor's note: the intermediate write-up and Lemma B′ mentioned below belong to an exponent 1/3 that is superseded by C93 and is not part of this repository; Lemma B is used by C92 and, through its parts 1–3, by C93.

Claim reviewed: the version under review (Lemma B + Caro–Wei + Lemma A → h = (5 − √13)/4 ≈ 0.348612 under RH), including the
Referee A fixes appended to it. I read Referee A's report only after doing my own pass. Lemma B is also restated in an
intermediate write-up (where it feeds a Lemma B′); I checked that version too.
Background read: the proof of C91 (Lemma A, chain, loss argument).
Checks: by hand, plus scratch scripts (not kept): the recursion iterated exactly (sympy/numpy),
eigenvalues of the linearised map, brute-force collision counts on adversarial and real-tree parent sets.

**Verdict: ACCEPT WITH FIXES.** I agree with referee A. I found no fatal error and no further substantive issue. Every step of
Lemma B is correct as stated, the Caro–Wei extraction is exact, and the recursion and its fixed point are right. The fixes
needed are referee A's 1–4 (losses, generation 1, u₀ size, sign of D), which are bookkeeping. Note: if Lemma B′ is accepted
(a separate review, not kept here), this rung is superseded by 1/3 + ε. Lemma B stays as the deterministic reduction that B′ uses.

## Lemma B, re-derived independently

1. **Same parent.** g − g′ is a nonzero integer, so |c − c′| = u²|g − g′|/(gg′) ≥ U²/G² ≥ 100U > Δ. Correct.
2. **Linearisation.** (c − c′)·gg′/u² = (u − u′)gg′/u² + g′ − (u′/u)²g, exactly. The two error pieces are each ≤ G²/U,
   so |g′ − (u′/u)²g| ≤ 2G²/U ≤ 0.02. Since g′ ∈ −u′ + ℤ, there is at most one partner. Correct.
3. **Pigeonhole.** r points in a half-open window of length G/2 have a gap d ≤ G/(2(r − 1)) ≤ G/m for r ≥ m ≥ 2. The
   −u′ cancels in a = x′_{j+1} − x′_j, so a ∈ ℤ, and subtracting gives |(u′/u)²d − a| ≤ 4G²/U. Correct.
4. **Interval.** |u′ − √(a/d)u| ≤ 4G²u²/(dU(u′ + √(a/d)u)) ≤ 16G²/d. A Δ_par-spaced set meets it in
   ≤ 1 + 32G²/(dΔ_par) points. a ≤ 4d suffices (5d is safe). Correct.
5. **Sum over (d, a) and m.** Σ_{d≤G/m} 5d ≤ 6G²/m² and Σ_d 5d·32G²/(dΔ_par) ≤ 160G³/(mΔ_par). Correct.
6. **Total.** 𝒞 − N = Σ_u Σ_{u′≠u} r(u, u′) = Σ_u Σ_{m≥1} #{u′ : r ≥ m}. The m = 1 term is ≤ K², and
   Σ_{m≥2} min(K, 6G²/m²) ≤ 2√6·G√K (split at m₀ = G√(6/K)). The harmonic sum is ≤ log G, since r ≤ G/2 + 1. Correct.

**Caro–Wei.** 𝒞 counts ordered pairs including the diagonal, so N + 2E = 𝒞 and α ≥ N²/𝒞. Correct.

## Tree recursion (re-derived)

- log M = 2(κ + γ) − max(κ + γ, 2κ, 3κ/2 + γ, κ + 3γ − L_{n−2}). This gives the version's three-term min (the N term is
  dominated).
- With 2γ_{n+1} = L_n − κ_n, L_n = 2L_{n−1} − γ_n, and the middle term binding: rρ = r/2 + h, ρ = 2 − h, 2h = 1 − r.
  These give 4h² − 10h + 3 = 0, so h = (5 − √13)/4 = 0.3486122 (sympy).
- Slack in the other terms: 2h/ρ = 0.4222 and (r − h + 1/ρ)/ρ = 0.3389, both above r = 0.3028. Packing:
  r ≤ 1 − 1/ρ = 0.394. All confirmed.
- Clean model (γ₁ = 1/2, κ₀ = 0, generation 1 without Lemma B): γ_{n+1}/L_n = 0.348611 at step 5, and Σγ/ΣL = 0.349236 at
  step 10 and 0.348612 at step 30. The middle term binds from step 2 (as referee A says, not step 3).
- Hypotheses, asymptotically: γ_n/L_{n−1} = h < 1/2 (needed for G ≤ √U/10); γ_{n+1}/L_{n−1} = hρ = 0.576 < 1 (Lemma A
  spacing); γ_{n+1}/L_n = h < 1/2 (Lemma A window). All hold.
- End state: D_n ≤ D_{n−1}G_n and S_n ≥ S_{n−1}V_{n−1} on every path, so log D/log S → Σγ/ΣL → h.
- Referee A's correction to "Bottleneck" (issue 6): with β = 0, the K² term binds, giving 2h² − 7h + 2 = 0 and
  h = (7 − √33)/4 = 0.31386. Confirmed by solving and by iteration.

## Numerics (independent of referee A's)

X(u) = all integers in the window (or primes for the real tree), Δ = U, exact sorted sweep.
- **Integer-structured Farey parents** u = c·p/q (q ≤ F, c divisible by lcm(1..F), so every ratio is rational with small
  height), at G = √U/10. F = 12 (K = 46): 𝒞 − N = 30,966. F = 20 (K = 128): 199,480. Against K^{3/2}G = 3.1·10⁶ and
  1.45·10⁷. Random and integer-random sets at the same parameters give 0.70–0.96 of the Farey counts.
- **Real two-generation tree** (u₀ = 10⁸ + 0.371, primes in the gen-1 window, 300 of the 4,681 children as parents,
  U = 5.8·10¹⁰): 𝒞 − N = 0, 150 and 4,868 for G = 2000, 8000 and 24,000. Against K^{3/2}G = 1.0·10⁷ to 1.2·10⁸.
- Lemma B held everywhere, with large room.

## Issues

1. **FIXABLE**, as in referee A 1–4. Write out the loss paragraph, use the sibling spacing at generation 1, require
   u₀ ≥ u*, and add the mirrored window for D < 0. The intermediate write-up already contains the generation-1 and u₀ fixes and
   claims only D > 0, which is consistent.
2. **COSMETIC.** The middle term binds from step 2. a ≤ 4d. Lemma A needs two dyadic applications. "Bottleneck" should be
   restated with the K² cap of 0.3139.
3. **COSMETIC.** "Start from a clean state (u₀ > max P∪Q)": a small state such as P = {2}, Q = {3} has u = 2/5, which is not
   clean. Cite the greedy chain into the clean regime (as the proof of C91 does) for the existence of clean states.

## Literature
I did not repeat referee A's search for Lemma B. Its ingredients are standard: Caro–Wei (Caro 1979, Wei 1981; cited from
memory) and gap-pigeonhole to rationals a/d. This collision count in this setting was **not found in the sources
searched** (my arXiv queries are listed in a separate review, not kept here).
