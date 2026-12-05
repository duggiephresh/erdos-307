# Referee A: report on the exponent pair (2/7, 4/7) for Merikoski's Lemma 16 sums (C87 (i))

Independent referee report (Referee A), 2026-12-05, on the first version of the proof. The proof was read against
J. Merikoski, arXiv:1907.02246 v3 ([M]); the checks were redone with the referee's own scripts in this folder:

- `ref_local.py`: brute-force duals and Proposition L numerics. Outputs: `ref_local_sp.out` (mode `sp`),
  `ref_local_L.out` (mode `L 5 7 11 13 17 19 23`), and `ref_local_deg.out` (degenerate shifts, p ≤ 29; produced by a
  variant of `ref_local.py` that was not kept; included as a record, the `L` mode covers the same kinds of shift).
- `ref_arith.py`: (6.10)–(6.13) rederived from scratch. Output: `ref_arith.out`.

Run with `/usr/bin/python3` (numpy needed for `ref_local.py`; `ref_arith.py` uses the standard library); each takes
under a second. `ref_local_sp.out` and `ref_arith.out` were produced by re-running the scripts for publication;
`ref_local_L.out` re-ran byte-identical.

Section numbers in this report are those of the version reviewed. In the published note
(`../../../square-moduli/NOTE.md`), in which the repairs below are applied: version §3.1–3.6 = note §4.1–4.6 and §4.7;
version §4.1–4.6 = note §5.1–5.5 and §7; the averaging of the secondary term = note §6; the δ bookkeeping = note §8.

Labels: PROVED (checked or reproved by the referee), COMPUTED (referee's script), READ (from [M]), INFERRED.

## Overall verdict: VERIFIED. Two small repairs, neither changes the result.

Theorem B / Corollary B′ hold: S ≪ (N/q1)|K(0)| + q1^ε X^{O(δ)} (N^{2/7}q1^{2/7} + N^{1/2}Q1^{1/2}) for
q1^{5/9} ≤ N ≤ q1^{3/4}, with Pólya–Vinogradov above 3/4. Put into (6.9)–(6.13), this gives **18σ + 80ϖ + O(δ) < 1** in
place of 19σ + 90ϖ + 71δ < 1 (COMPUTED).

Repairs:

- (a) The averaging of the secondary term was only sketched in the version reviewed. A short Cauchy–Schwarz argument
  closes it (item 4).
- (b) The δ coefficient is untracked. That is harmless for the exponent, because δ → 0 is free in [M].

The θ figures of the version reviewed are an upper envelope at fixed σ = 1/20.31; the sieve still has to be rerun.
Prior art was not checked.

## Before reading: what had to be proved

(a) **The sum (READ, [M] §6, around (6.9)).** S_{ℓ,r²,u²} = Σ_n C(n) ψ_N(n) e_{d1}(c1/n) e_{d2}(c2/(n+τ)).

- τ = ℓr², d1 = r²q0²u²[v1², v2²], d2 = [q2², s2²]. C(n) is ≤ (q0², ℓ) classes mod q0².
- N = X^{1/2−γ} with γ ∈ [2ϖ + δ, σ]. R = X^{1/2−2ϖ−2γ}, Q = X^{4ϖ+2γ}, W = X^{2γ−4ϖ}.
- U = W and V = Q/(q0²W) on the principal branch. H = X^{γ+6ϖ}, L = N/R.
- Every prime is p ≍ P^{1/2} = X^{O(δ)}, each p in its own dyadic interval I_j. So p = 2, 3 never occur, and any target
  divisor size can be hit within a factor X^{O(δ)}.
- Lemma 16 gives N^{1/2}(d1d2)^{1/6}. With d1d2 ≤ RUV²Q², this is the q-analogue of the pair (1/6, 2/3) = AB(0, 1).

(b) **What a BA step needs.**

- Poisson to a dual sum of length q1/N whose coefficients are bounded and factor by CRT.
- Two A-steps on the dual, with shifts that leave a periodic block pulled out.
- Square-root cancellation O(p) for the complete sum mod p² of the 4-fold correlation of local duals, uniformly in the
  frequency, at generic shifts.
- The degenerate shifts must be summable.
- The result is BA²B(0, 1) = (2/7, 4/7), i.e. S ≪ N^{2/7}q1^{2/7}.

The proof follows exactly this plan.

## Item 1: p-adic stationary phase mod p². VERIFIED

- **PROVED.** For f = A/x + B/(x+τ), the Taylor coefficients of 1/(x0 + pt) are integers (geometric series). So
  f(x0 + pt) ≡ f(x0) + pt f′(x0) (mod p²) holds exactly for every p, p = 2 included.
  - The formula Φ_p(y) = Σ_{f′(x0)≡−y} e_{p²}(f(x̃0) + y x̃0) holds whether or not the critical point is degenerate.
  - |Φ_p| ≤ #roots of yx²(x+τ)² − A(x+τ)² − Bx² ≤ 4. This polynomial is non-zero once f′ ≢ const.
- **PROVED.** The classification "f′ ≡ const mod p ⇒ p | content of f" is correct, including the case τ ≡ 0 (mod p),
  where f = Aτ/(x(x+τ)) + (A + B)/(x+τ).
- **COMPUTED.** The formula matches a brute-force dual to 2e-13 for p ∈ {2, 3, 5, 7, 11, 13} (`ref_local_sp.out`). The
  phase types tested include τ ≡ 0 (mod p), A ≡ 0 (mod p) and A + B ≡ 0 (mod p²).
- Small primes are irrelevant to the application, since every prime is ≍ X^{cδ}. The p-odd step in Prop. L is
  therefore automatic.

## Item 2: the two A-steps and the sup-norm extraction. VERIFIED

**The A-step lemma (PROVED).** Redone: |Σ_I Ψ1Ψ2|² ≤ 4Q‖Ψ2‖²(J‖Ψ1‖² + Σ_{0<|t|<J/Q} |corr_t|). Ψ2 needs only a sup
bound.

**Assembly (PROVED).**

- The steps are Q = Q1r1², then Q = r2², then completion mod s². Each p | s has p | c_i ⇔ p | t_i.
- The averages Σ_{0<t<L}(s, t)^{(1/2)} ≤ Lτ(s) hold even when L < s, because t ≠ 0.
- This gives |Σ_IΦ|² ≪ J Q1r1² + J^{3/2}r2 + J²s^{−1/2} + J^{3/2}s^{1/2}. With J = q1/N, that is Theorem B term by term.

**Optimisation (PROVED by hand).**

- ρ = q1^{2/7}N^{−3/14}, s = (q1N)^{1/7}, r2 = s^{1/2}.
- The term q1^{1/2}s^{−1/4} is dominated iff N ≥ q1^{5/9}.
- Both shifts fit inside the dual length iff N ≤ q1^{3/4}.
- In the r1 = 1 branch, the third term grows like ρ^{1/6} while the first grows like ρ, so the third stays dominated.
- r1, r2, s ≥ 1 is consistent, since m = (q1/Q1)^{1/2} = r1r2s.

**Factor sizes.** All primes are ≍ P^{1/2}, so each target size is reached within a factor X^{O(δ)}.
C^{ω(q1)} = O_δ(1).

**Range.** In the family, log(N/b)/log q1 ∈ [0.624, ~0.95]. On the part above 3/4, Pólya–Vinogradov is the smaller
bound.

## Item 3: completion and the 4-fold correlation (Prop. L). VERIFIED

**Unfolding (PROVED).** Write y = y0 + pj. The j-sum forces x1 − x2 − x3 + x4 ≡ −u (mod p), so |L_p(u)| ≤ p·#V_u.

**Curve argument (PROVED).**

- 𝒞 is the fibre product of four finite maps P¹ → P¹_λ (via f′). It is finite and flat over P¹_λ, so every component
  dominates P¹_λ, and therefore also P¹_{x1}.
- So every component has a point with x1 = ∞. There λ = f′(∞) = 0. If c1, c2, c1 + c2 ≢ 0, then x2, x3, x4 are finite
  there, so Λ has a pole on every component.
- If c1 + c2 ≡ 0, use x2 = ∞ instead, which needs p odd.
- Hence #V_u ≤ deg(polar divisor of Λ) ≤ 4D³ ≤ 256.

**Degenerate shifts (PROVED).** The bound becomes |Ĝ_p| ≤ κ on at most D⁴ classes mod p. The subset expansion of the
completion step gives |I|g/s + s log s.

**COMPUTED (`ref_local_L.out`, `ref_local_deg.out`).**

- p ≤ 13: all (c1, c2) mod p² tested exhaustively. p = 17–29: about 3,600 shifts each, with adversarial families
  c2 = ±c1, ±2c1, c1 + c2 ≡ 0, and p | c1 or p² | c1.
- Five or six phase types were used, including D = 2 cases.
- Generic shifts: max_u |L_p(u)|/p ≤ 9.9 (bound 256).
- Degenerate shifts: at most 13 bad classes mod p (bound 256), with |L| ≤ 2.8p² on them and ≤ 12p off them.
- No counterexample found.

## Item 4: degenerate shifts and the N^{1/2}Q1^{1/2} term. VERIFIED (sketched in the version reviewed; closed here)

**Where Q1 comes from.**

- At primes of r and u, the local coefficient is ∝ Δ = h1v2²s2² − h2v1²q2². This holds for u too, through the CRT units.
- At primes of v1 only or q2 only, it is ∝ h1, and similarly for h2.
- At common primes of q2 and s2 it is ∝ Δ′ = h1v2² − h2v1². If p | ℓ there, it is a different linear form in h1, h2.

**Bound (PROVED, sketch).**

- Write Q1^{1/2} ≤ (Δ, (ru)²)^{1/2} · (rest)^{1/2}. Cauchy–Schwarz over the tuples reduces to E[(Δ, (ru)²)] ≤
  Σ_d d·Pr(d | Δ).
- Pr(d | Δ) ≤ 2/d for d ≤ H, ≤ 1/H for H < d ≤ Y = HVQ, and 0 beyond Y because Δ ≠ 0. So E ≤ τ·(2 + VQ).
- The rest averages to X^ε, since its moduli are ≤ q2 = X^{0.052} < H = X^{0.058}. Δ = 0 makes those primes P0, not Q1.
- Loss ≤ (VQ)^{1/2} = X^{0.058}.
- The sharper count of the version reviewed gives (VQ/H)^{1/2} = X^{0.029}; rederived.

**Margin (COMPUTED), exponents at (σ, ϖ) = (1/20.31, 1/703.4).**

| quantity | exponent |
|---|---|
| threshold | 0.4508 |
| leading term | 0.4508 |
| secondary, sharper count | 0.3698 |
| secondary, Cauchy–Schwarz bound above | 0.3987 |
| refined r-part + trivial q2/s2 part | 0.4219 |

All are below 0.4508. The margin is ≥ X^{0.029} even in the worst variant.

**Zero frequency (PROVED).** At m-class primes of r, Φ_p(0) = 0, because f′ = −α/x² has no zero. The h = 0 term is
therefore ≤ C^ω (N/(bR))(Δ, r²), which is Merikoski's second term. So 10σ + 40ϖ < 1 is unchanged (0.549 at the point
above).

## Item 5: the arithmetic. VERIFIED (COMPUTED, `ref_arith.py`, written independently)

- LHS = N/2 + R/2 + U/2 + L + ½[V + Q + bN + a(R + U + 2V + 2Q)] against MN²/(QR^{3/2}). It simplifies identically to
  the expression in the version reviewed.
- With (a, b) = (1/6, 1/2) it reproduces 19/90. With (a, b) = (2/7, 2/7) it gives **18γ + 80ϖ < 1**.
- The excess is linear and increasing in γ, so γ = σ binds. Below that, using min(B-process bound, Pólya–Vinogradov)
  never binds.
- The branch q0² > Q/W is smaller by a factor (W/Q)^{9/7}, which is X^{−0.015} here.
- At σ = 1/20.31: ϖ_max = 1/703.38, θ = 0.502843, τ = 0.598182. These match the version reviewed.

## Item 6: the range N ≥ q1^{5/9} X^{O(δ)}. VERIFIED (COMPUTED + PROVED)

- min over q0 of log(N/b)/log(d1d2/b) is 0.6239 at γ = σ. It rises in q0 on both branches, and rises as γ decreases.
- Q1 and P0 primes only shrink the true modulus.
- For the Möbius pieces: the length is N/e with e ≤ P0, and the modulus is ≤ d1d2/(bP0²). Since the ratio is > 1/2,
  (n − π)/(Q − 2π) ≥ n/Q. So "the ratio only rises" is correct, given that the range was computed against d1d2/b.

## Residual caveats (not errors)

1. The δ-dependence is not tracked.
2. Only (6.9)–(6.13) is redone. The σ_min(ϖ) trade-off of the sieve is not rerun, so the θ gain is unconfirmed here.
3. Prior art not checked. Exact p-adic stationary phase plus q-van der Corput for prime-power moduli has close relatives
   in the literature, e.g. Blomer–Milićević's p-adic methods. INFERRED, not checked.
4. Prop. L is proved for odd p. That is fine here: every prime is ≍ X^{cδ}.

## Editor's note (publication)

Caveat 1 is settled by Referee B's δ bound (C ≤ 66; note §8); caveat 2 by the sieve rerun in note §9 (ϖ = 1/950, not
the envelope 1/703); caveat 3 by the prior-art paragraph of note §12. The figures for ϖ = 1/703 above refer to the
envelope at Li's σ and are not the parameters finally used.
