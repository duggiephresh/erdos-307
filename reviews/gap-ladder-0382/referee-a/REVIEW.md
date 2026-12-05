# Referee A: the gap ladder under RH, the rung (3 − √5)/2 (2026-12-05)

Independent referee report (Referee A) on an earlier version of the proof of C91. The repairs it asks for are applied in `../../../gap-ladder/NOTE.md` (§§2–4). The report is kept as written, apart from paths and a few phrases. Section references (§1, §2, (a′), §3, §4) are to the version reviewed: its §2 is the note's §4, its "Inputs" are the note's §2 and Lemma A is the note's §3; its §§3–4 (a tree conditional on an unproved collision lemma, and optimality remarks) are not in the note and are not claimed. The exponent script and the real-prime chain script are `rungs.py` and `chain_rh.py` in `../../../gap-ladder/` (the exponent script was later rewritten for the standard library and extended).

Claim reviewed: assuming RH, for every ε > 0 there are infinitely many disjoint (P, Q) with 0 < |D| ≤ S^{(3−√5)/2+ε}, for both signs of D.
Read: the version under review (its inputs section, the re-check of the 2/5 rung, and the chain), and an earlier note with the one-step identities, the greedy chain into the clean regime and the 2/5 rung (not in this repository). I re-ran the exponent script and the real-prime chain script. Both outputs match the saved outputs byte for byte (the chain script takes 22 s).
My own checks were scratch scripts (not kept): random-state identity checks, and a log-level simulation of the chain with every polylog loss and constant left in.

**Verdict: ACCEPT WITH FIXES.** I found no fatal error. The argument is a valid pigeonhole against a fixed exceptional set. The exponent is the limit of the true log D / log S along the chain. The fixes below are about stating things fully, not about the mathematics being wrong.

## Check by check

1. **One-step identity: correct.** With M′ = Mx and A′ = Ax + M:
   - D′ = xD − MB = D(x − u).
   - u′ = M′B/D′ = ux/(x − u) = u + u²/g.
   - u = σ_Q·S/D exactly, so u ≍ S/D holds with a fixed constant.
   - Disjointness: if u > max P∪Q and the added x > u, then x ∉ P∪Q. Also u′ > x ⇔ g < u, which holds because g ≤ G ≪ u.
   - Script check: 0 failures in 3,000 random states for D′ = xD − MB = D(x − u), u′ = u + u²/g and u = σ_Q S/D.
2. **Selection step: correct.**
   - The siblings are c(g) = u + u²/g, with consecutive g differing by at least 2. So they are at least 2u²/G² apart and lie in [U, 3U], where U = u²/G.
   - Lemma A turns measure into a count properly. A bad c puts the whole interval [c, c + G′/16] inside the bad set E. That set is fixed before the family is looked at, and the intervals are disjoint by the separation condition. So #bad ≤ |E|/(G′/16). There is no gap between measure and discrete points.
   - The arithmetic checks out:
     - For the θ-mass deficit, 7G′/16 − 0.26G′ ≥ G′/9.
     - Chebyshev then gives |E| ≪ Y log²Y/G′.
     - Bad ≪ U_n log²U_n/G_{n+1}² = K G_n/(K′² log U_n), which is below half of the family size G_n/(4 log 4U_{n−1}).
   - Separation needs U_{n−1}/G_n ≫ polylog. The prime-power absorption needs G_{n+1} ≤ √U_n. In exponents that is γ_{n+1} = L_n/2 − γ_n/2 < L_n/2, so it holds asymptotically.
3. **Recursion: correct.**
   - Family size beating the bad count is the same as G_nG_{n+1} ≳ U_{n−1}·log^{3/2}. That gives γ_{n+1} = L_{n−1} − γ_n and L_n = 2L_{n−1} − γ_n.
   - Hence h_{n+1} = (1 − h_n)/(2 − h_n), giving 1/2, 1/3, 2/5, 3/8, 5/13, …. The fixed point solves h² − 3h + 1 = 0, so h* = (3 − √5)/2.
   - The linear map has eigenvalues φ and −1/φ.
4. **τ at the end state: correct.**
   - log D_n = log D_0 + Σγ_k and log S_n ≥ log S_0 + ΣL_{k−1}, with L growing like φⁿ. By Stolz–Cesàro the ratio of these sums tends to h*.
   - Cross-check: log u_n / log S_n → 1/φ, so τ → 1 − 1/φ = h*.
   - The per-step exponents (0.58, 0.38, …) are not confused with τ. The version under review keeps them apart.
5. **Negative D: valid.**
   - Ask that every node also be good for the mirrored window (c − G, c − G/2]. This doubles the bad count and changes no exponent.
   - The final prime x lies in [u_n − G_{n+1}, u_n), so −D_nG_{n+1} ≤ D′ < 0 and S′ ≥ S_n(u_n − G_{n+1}).
   - That x is not in P∪Q, because u_n − G_{n+1} ≫ u_{n−1} + G_n ≥ x_n.
   - So this is one more chain step with the same size bounds, and |D′| ≤ S′^{h*+ε} for late n.
6. **Numerics:** consistent with the exponents, but only weak evidence (issue 5 below).
   - My simulation keeps every polylog and constant in (K′ = 100, factor-4 scale slack, log² in G₁). Starting from u₀ = 10^16, 10^100 and 10^1000, τ goes 0.65 → 0.43 → 0.3826 → 0.38197 at steps 5, 10, 20 and 40.
   - So the losses do not compound into a power of S. The real chain's 0.894 → 0.613 in 5 steps is in line with this (the simulation gives 0.651 at step 5 from τ₀ = 0.894).

## Issues

1. **FIXABLE: the loss bookkeeping is argued for the model recursion, not the real one.** The e_n argument uses the model h_{n+1}, but the real γ_{n+1} = L_{n−1} − γ_n + δ_n, with δ_n = O(log L_n + log log u₀)/log u₀.
   *Fix:* add a sentence. Each error is injected through the matrix [[−1, 1], [−1, 2]], whose eigenvalues are φ and −1/φ. The sum Σ δ_k φ^{−k} converges, so the vector (γ_n, L_{n−1}) still lines up with the φ-eigenvector, and γ_n/L_{n−1} → h* exactly. The simulation confirms this.
2. **FIXABLE: the size of the starting point u₀ is not stated.** Lemma A needs (log U)³ ≤ G ≤ √U, separation ≥ G′/16, and G_n ≥ K′² log³U_n at every step. At u₀ = 10^16 with K′ = 100, step 2 already has G_2 > √U_2.
   *Fix:* start from a clean state with u₀ ≥ u*(K, K′). Such states exist because the greedy chain sends u → ∞. After that, every hypothesis improves with n.
3. **COSMETIC: constant slips.**
   - The family size should be G_n/(4 log 4U_{n−1}), not G_n/(4 log U_{n−1}): log of a node ≥ log U_{n−1}, so dividing by log U_{n−1} overstates the count. Use the upper end, u_{n−1} ≤ 4U_{n−1}.
   - U_n is defined from the actual node u_{n−1}, but the rule for G_{n+1} uses the scale U_{n−1}. The two differ by a factor up to 16.
   - (R2) is stated on [Y, 2Y], but Lemma A uses [Y, 4Y + G]. Split dyadically.
   - None of these moves an exponent.
4. **FIXABLE (citation): the inputs are quoted from memory.** The form used is the fixed-h, uniform-in-h mean square under RH: ∫_Y^{2Y}|ψ(y+h) − ψ(y) − h|² ≪ hY log²Y for 1 ≤ h ≤ Y. I believe this is standard: Selberg's δ-form, converted by Saffari–Vaughan. But the version under review did not re-read the source, and the statement to cite is that exact form with its range.
   *Fix:* cite the precise theorem. Any log power works, because only A = 1 in the exceptional measure matters.
5. **COSMETIC: what the numerics can show.**
   - The chain script's goodness test only looks for one prime in the upper half-window. The proof needs ≥ G/(4 log c) primes.
   - It uses K′ = 1 and G₁ = √u log u (the proof uses log²u).
   - "Tried 1" at every step means the selection mechanism was never used.
   - So the run confirms the identities and the bookkeeping, plus the fact that real primes behave like Cramér's model. It says nothing for the RH exponent itself. State it that way.
6. **COSMETIC: keep the out-of-scope claims marked as such.** The §3 aside (an unconditional tree at (3 − √5)/2) and the optimality claims in §2 and §4 are INFERRED and depend on an unproved collision lemma. Don't let them spread into summaries as results.
