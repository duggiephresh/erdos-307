# Review of the local-class sieve and Theorem L (C64)

Date 2026-11-28. Independent review of `two-cycles/LOCAL_CLASSES.md`, one pass, about 1.5 hours. Every step of §§1–7 was re-derived by hand and the checks listed under Numerics were run.
Inputs not re-proved: (W1), which is the Claim of `SHARPER.md` §1 (refereed) with general weights `a_ℓ ≤ 3/ℓ`, `Π(1+a_ℓ) ≤ K log t`, whose proof goes through verbatim; Lemma S2 of `SHARPER.md` (refereed);
Brun–Titchmarsh; the Halberstam–Richert upper-bound sieve; Ψ bounds.

## Verdicts

| item | verdict | novelty |
|---|---|---|
| Lemmas 1–3 (congruence, CRT, one class mod ℓ²) | VERIFIED | congruence is Bonfioli's; the class-of-p reformulation is a one-line consequence |
| Lemma 4 (sieve with square moduli) | VERIFIED (two harmless slips) | new: Bonfioli has no density sieve |
| Cor. 6, `≪ x log₂x / log x` | VERIFIED | new as a method statement; the bound is dominated by the refereed LOG_POWERS.md Thm 1/2 |
| Lemma 7, Cor. 8, Cor. 9 (one-variable shell) | VERIFIED | new; replaces LOG_POWERS.md Lemmas D1 and D2 |
| Lemmas 10, 11 and Theorem L | VERIFIED; exponents recomputed and correct | new: improves LOG_POWERS.md Thm 2 from `(log₂x)¹⁴(log₃x)²` to `(log₂x)³(log₃x)⁴ log₄x`; the power of `log x` (3) is unchanged |
| §§8–10 (ceiling, ℓ > y^{1/2}, barrier) | not claims; correctly labelled HEURISTIC | — |

## Details

**Lemma 3.** `N ≡ ℓn (mod ℓ²)` is equivalent to `(m′ − ℓm)p ≡ −m (mod ℓ²)`. The degenerate cases (ii) and (iii) follow from
`gcd(m, m′) = 1`. The weight is `1/φ(ℓ²)`. Checked.

**Lemma 4.**
- (a) and (b): BT mod `ℓ²` and mod `d²` with `y/d² ≥ y^{0.1}`. The greedy `d` lies in `(y^{1/4}, y^{0.45}]`. `Σ_{d>Y} 1/(dφ(d)) ≪ 1/Y`. Correct. Square moduli genuinely remove the Rankin/Dickman step.
- (c) Slip: for `ℓ ∈ S\E` with `z ≤ ℓ ≤ V_N` only the class `c_ℓ` is sifted (`ω = 1`, not 2), because primality sieves only `ℓ < z`. This is harmless: `Π_{z≤ℓ≤V_N}(1 − 1/ℓ)` and `Π(1 − 1/(ℓ−1))` are both `≍ 1`. The algebra `1/(d_E φ(d_E)) · Π_{E}(ℓ−1)/(ℓ−2) = w̃(E)` is correct. The sieve level is fine (HR Thm 2.2, `V_N ≤ X^{2/5}`).
- (d) `σ(N) = 1/(σ(m) + 1/p)`. `θ ≤ y^{-0.4}` because (a) has removed `(V_N, y^{0.45}]`. The slack is `≤ 3/y + X_m y^{-0.4} ≤ 1/V_N`. Correct.

**Cor. 5, Cor. 6.** Cor. 5 uses integrality, `E ≥ V_N/m`. For Cor. 6: per `m`, `Σ_P π(2P) ℓ₂/log P ≪ ℓ₂ π(x/m)/log(x/m)`, then `SHARPER.md` Lemma S2. Correct.

**Lemma 7.**
- (0) `d ≥ V^{0.85}/log V`, and `d_r = 1` is impossible.
- Case A gives `δ_r ≤ 3η/V`.
- Case B(i) and B(ii) thresholds as in `SHARPER.md` Case B. Case B(ii) gives `δ_r ≤ 2ηV^{-3/4}`, and (W2) applies with `U = V^{2/3}`, `T = V` (needs `T ≤ U^{3/2}` and `|J| ≤ 1/U`, both true).
- The `6/s_0` part: for `t ≤ 0.4 log V`, `d_r ≤ e^{1.0163·0.4 log V}`, so `s_0 ≥ V^{0.43}`. This uses integrality, as the note says. For `t > 0.4 log V`, `σ(d_0)` lies in a window of length `(1+ρ)/t`, so (W1) at level `t` gives `Σ 18C(2+ρ)/t² ≪ (2+ρ)/(log V log₂V)`.

All correct. (W2): `H ≤ 3 log(3/2) + o(1) < 1.3`. Correct.

**Cor. 8, Cor. 9.** Shifting `ρ → ρ + k` is valid. `H′ ≪ log₂V/log V`. The bound `ρ ≤ 6X_m` comes from `σ(d) ≤ X_m` on the shell. Correct.

**Lemma 10.** Correct. `∫ s² D ≪ (1+H)³` because `T_H(j) ≤ 2e^{−(j−1)}` once `j − 1 ≥ e²H`.

**Lemma 11.**
- (i) and (ii): Ψ and Markov at `σ(n) > 1/V`. Correct, including the case `M/q < 2P`.
- (iii): `1 − σ(d_1)f ≤ 1/V_N + 1.5/V ≤ 3/V`. Lemma 10 per `d_1`. The Rankin split at `M^{1/2}` gives `e^{−u_M/2}`. The weights `ℓ^{β−1}` satisfy (2.1) with `a_ℓ ≤ e/ℓ`.
- Slip: Lemma 10's `X/y` term contributes `(M/(d_1 log Q))·(log Q/2P)`, not `·(1/P)`. Negligible.

**Theorem L, exponents recomputed.**
- Ingredients per dyadic `P`: `P_0 ≤ Cℓ₂/log P`, `π(2P)M ≤ 4x/log 2P`, `(log Q log V)^{-1} ≤ 2u²/(log 2P)²`.
- `P`-sum lemma checked, including the `16∫` comparison: `P ≥ exp(3√L)` means the sum starts at `s ≍ √L`, and `(t/(t−1))⁴ ≤ 16`.
- Term (i): `e^{−uv_0/2} ≤ e^{−v_0}L^{−50/21+o(1)}` because `v_0 ≥ 1/21`, giving `≪ xℓ₂/L³`.
- Term (ii): `≪ xℓ₂u⁴/L⁵`, negligible.
- Term (iii): `≪ x · ℓ₂ · u² · X_m log X_m · (1+H)³ / L³`, with `u = 100ℓ₂`, `X_m = log₃x + C₀`, `H ≤ log u + O(1) = log₃x + O(1)`.
- Hence `x(log₂x)^{1+2}(log₃x)^{1+3}(log₄x)/(log x)³` = **`x(log₂x)³(log₃x)⁴log₄x/(log x)³`**, as claimed.
- Small `P` gives `xe^{−√L/6}`; `m ≤ P^{1/20}` gives `x^{0.98}`; the `y^{−1/5}` term gives `xe^{−0.6√L}`.

**Novelty, exactly.** Bonfioli has:
- the unsquared congruence `∂(β) ≡ β/r (mod r)` (inside Cor. splitexact) and `N′ − 2N ≡ N/ℓ`;
- the split sieve "each odd `r` costs `1/r`" (Prop. splitsieve, Cor. splitexact);
- "Legendre adds nothing";
- the mod-`ℓ²` cosets.

All of these are in a fixed-support, finite-search setting. Bonfioli has no density count and no sieve in the largest prime. New in the note:
- reading the congruence as one reduced class of `p` mod `ℓ²` and using it inside the `(m, p)` density sieve (Lemma 4, with square moduli replacing Rankin);
- Lemma 7, the integrality-based one-variable shell;
- Cor. 6 and Theorem L.

Theorem L is a loglog-power improvement only (and is superseded by C61). Cor. 6 is weaker than results already refereed.

## Numerics re-run
- `classcheck.py` (`two-cycles/`): re-run, output identical to `classcheck.out`.

## Minor items (all incorporated in the note)
- Lemma 4(c): correct the description of $\omega$ (done in the note).
- Lemma 11(iii): $1/P$ should be $\log Q/P$ (done).
- State (W1) for general weights as a lemma, citing the Claim of `SHARPER.md` §1 (the proof is verbatim; done in the note as a citation).
