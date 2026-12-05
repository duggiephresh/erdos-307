# Referee B: independent report on the exponent pair (2/7, 4/7) for Merikoski's Lemma 16 sums (C87 (i))

Date: 2026-12-05
Target: the first version of the proof (the version Referee A reviewed)
Independence: written without reading Referee A's report. Worked from the proof and J. Merikoski, arXiv:1907.02246 v3
([M]); own scripts, none of the author's reused.
Scripts and outputs: `propL_check.py` (output `propL_check.out`), `propL_exhaustive.py` (output
`propL_exhaustive.out`), `arith2.py` (output `arith2.out`). Run with `/usr/bin/python3` (numpy); each takes under a
second. `propL_exhaustive.py` imports `propL_check.py`, which prints its own results first, so `propL_exhaustive.out`
begins with a copy of `propL_check.out`. The outputs were produced by re-running the scripts for publication; apart
from that copy and the wording of labels they agree with the referee's original outputs.

Section numbers in this report are those of the version reviewed. In the published note
(`../../../square-moduli/NOTE.md`), in which the repairs below are applied: version §3.2–3.5 = note §4.2–4.5; version
§4.2, §4.3 = note §5.2, §5.3; point 4 = note §6; point 5 = note §5.5 and §7; point 6 = note §8.

Labels: PROVED (argued here in full), COMPUTED (script here), READ (from the source), INFERRED.

## Verdict

**VERIFIED, with two repairs that are routine but needed (points 4 and 6).**

- With those repairs, the bound S ≪ (N/b)^{2/7} q1^{2/7} X^{O(δ)} + (N/b)^{1/2} Q1^{1/2} + (zero-frequency term) holds
  for every sum (6.9) in Merikoski's family.
- Putting it into (6.10)–(6.13) turns 19σ + 90ϖ + 71δ < 1 into **18σ + 80ϖ + Cδ < 1, with C ≤ 66** (C ≈ 64.1 under the
  natural granularity). The second constraint, 10σ + 40ϖ + 33δ < 1, is unchanged.
- So C < 71: a δ-room computed with 71 still covers it.

## (a) The sum, written down before reading the proof (READ, [M] §6, around (6.9))

- **The sum.** S_{ℓ,r²,u²} = Σ_n C(n) ψ_N(n) Φ_ℓ(n; h1, r², q0², u²v1², q2²) · conj Φ_ℓ(n; h2, r², q0², u²v2², s2²)
  = Σ_n C(n) ψ_N(n) e_{d1}(c1/n) e_{d2}(c2/(n+τ)).
- **The moduli.** d1 = r²q0²u²[v1², v2²], d2 = [q2², s2²] and τ = ℓr². C(n) is a union of at most (q0², ℓ) classes mod
  b = q0². q0 is coprime to everything else, and so is r. u is coprime to v1, v2, q2 and s2. But v2 and q2 can share
  primes, and so can v1 and s2.
- **Local phases.** Every prime appears squared. At p², the local phase is f_p = A/x + B/(x+τ), with A and B linear forms
  in (h1, h2). Working out the CRT inverses:
  - at p | r, and at p | u, the phase is (unit)·Δ/x with Δ = h1v2²s2² − h2v1²q2²;
  - at p | (v1, v2) or p | (q2, s2), the form is Δ/p²;
  - at a prime of v1 or q2 only, the form is ∝ h1; at a prime of v2 or s2 only, it is ∝ h2;
  - at "mixed" primes (p | v1 and p | s2, or p | q2 and p | v2), A ∝ h1 and B ∝ h2 sit at different poles, unless p | ℓ.
- **Ranges (Type II).** N = X^{1/2−γ}, M = X^{1/2+γ}, with γ ≤ σ. R = X^{1/2−2ϖ−2γ−(2..3)δ} and
  Q = X^{4ϖ+2γ+(2..3)δ}. W = M²X^{−2δ}/(R²Q²) = X^{2γ−4ϖ+O(δ)}. UV = Q/q0². h ≤ H ≍ RQ²/(Mq0²). |ℓ| ≤ L = N/R.
- **Worst modulus.** At q0 = 1: [d1, d2]/b ≤ RUV²Q² = X^{1/2+18ϖ+4γ}. Against N, this gives exponent ratio 0.624 at the
  binding point.

## (b) What a BA-step has to prove here

It must give a bound (N/b)^κ q1^λ with κ + λ smaller than Lemma 16's in the range log(N/b)/log q1 ≈ 0.62–0.65, and that
bound must hold:

- uniformly over all (h1, h2, v, q2, s2, ℓ, τ), including τ ≡ 0 mod p, vanishing coefficients and degenerate shifts;
- with a zero-frequency term no worse than Merikoski's (N/(q0²R))(Δ, r²);
- with every exceptional piece (Q1, P0 and degenerate-shift primes) summable over the h-family;
- with every factorisation it uses actually available from the smooth modulus.

## Point-by-point

### 1. Exact stationary phase mod p² — VERIFIED (PROVED + COMPUTED)

- **Argument.** For x0 ∈ ℤ_p that is not a pole mod p, the Taylor coefficients f^{(k)}(x0)/k! of a rational function
  with p-integral coefficients are p-integral. So f(x0 + pt) ≡ f(x0) + pt f′(x0) (mod p²) exactly. The t-sum gives
  p·1[f′(x0) ≡ −y (p)], and the phase does not depend on the lift.
- **What it covers.** No Hessian enters, so the formula is indifferent to colliding or degenerate critical points. It
  holds for every f in the family, including τ ≡ 0 mod p or mod p², A ≡ ±B, and A ≡ 0 mod p.
- **Sup bound.** |Φ_p| ≤ #roots of the numerator of f′ + y, which is ≤ 4 when f′ mod p is non-constant.
- **COMPUTED.** Max deviation from brute force is 5e-15. Tested on p = 5…31, 13 phase types per p, and all y for p ≤ 13
  (so every branch value is included).

### 2. Sup-norm extraction (Irving / Wu–Xi A-step) — VERIFIED (PROVED)

- **The worry.** The killed factor depends on the dual variable h.
- **Why it is fine.** It depends on h only through h·t_p mod p^{e_p}, with t_p a fixed CRT unit. So
  Ψ2(h) = ∏_{p|Q1r1} Φ_p(h t_p) is exactly periodic with period Q1r1², and bounded by C^ω.
- **The lemma.** Re-derived: |Σ_I Ψ1Ψ2|² ≤ (2J/L)‖Ψ2‖²_∞ (J‖Ψ1‖² + Σ_{0<|t|<L} |Σ Ψ1(n) conj Ψ1(n + tQ)|), with
  2J/L ≤ 4Q. Only periodicity and boundedness of Ψ2 are used.
- **Supporting steps, all checked:**
  - the smooth weight ψ̂(hN/q1) is removed first by partial summation, which costs its total variation, O(1);
  - in step 2 the pulled-out factor ∏_{p|r2} Φ_p(h)Φ̄_p(h + c1) depends on t1, which is fixed there;
  - p | c1·t_p ⟺ p | t1;
  - the four-term assembly J Q1r1² + J^{3/2}r2 + J²s^{−1/2} + J^{3/2}s^{1/2} and the conversion to Theorem B's four terms;
  - the trivial-bound fallback when a shift exceeds the interval.

### 3. Proposition L (curve count) — VERIFIED (PROVED + COMPUTED)

- **Unfolding.** Re-derived: the j-sum gives p·1[x1 − x2 − x3 + x4 ≡ −u (p)].
- **Components.** 𝒞 is the fibre product over P¹_λ of four finite flat covers (f′ − c). So 𝒞 is finite flat over P¹_λ,
  every irreducible component dominates P¹_λ, and x1 is non-constant on each component. A non-constant map from a
  projective curve to P¹ is onto, so every component has a point with x1 = ∞.
- **Pole argument.** There λ = f′(∞) = 0, while x2, x3, x4 sit over −c1, −c2, −c1 − c2 ≠ 0. They are not ∞, since
  f′(∞) = 0, and not poles of f′, since f′ = ∞ there. So Λ has a pole and is non-constant. The case c1 + c2 ≡ 0 is
  handled the same way through x2 = ∞.
- **Degrees.** deg x_i ≤ D³, so #V_u ≤ 4D³ ≤ 256 for every u (pass to the normalisation if a component is singular).
- **Degenerate shifts.** |E_p| ≤ #components ≤ D⁴.
- **COMPUTED.**
  - Exhaustive over all shift classes (c1, c2) mod p with p ∤ c1c2, each lifted mod p², for p = 13…31 and 5 phases per
    p. Adversarial phases included: A ≡ B, A ≡ −B mod p, τ ≡ 0 mod p and mod p², B = 0.
  - Also all (c1, c2) for p ≤ 11, and the structured shifts c1 ≡ ±c2 and c1 ≡ 2c2.
  - Result: max_u |L_p(u)|/p ≤ 9.6, and max #V_u ≤ 10 (p ≤ 19). Both are far below 256.
  - Degenerate shifts: p ∥ c gives O(p). c1 ≡ c2 ≡ 0 gives |L_p| ≈ 6p², i.e. |Ĝ_p| = O(1), as predicted on E_p.
- **Completion.** The completion step is re-derived: |Σ_I G| ≤ C^ω(|I|g/s + s log s²), with g ≤ (s, t1)(s, t2), and the
  averages Σ_t (s, t)^{(1/2)} ≤ Lτ(s) hold.

### 4. Averaging the secondary term N^{1/2}Q1^{1/2} over the h-family — REPAIRABLE (repair PROVED here)

The version reviewed wrote out only the r-part. Q1 is the product of primes where the local form vanishes exactly once.
Group them by the classification in (a):

- **Δ-type primes** (r, u, (v1, v2), (q2, s2)). The condition is p ∥ Δ*, where Δ* = Δ/g² (g = (v1, v2)(q2, s2)) has a
  coefficient prime to these primes. For fixed h2, #{h1 ≤ H : d | Δ*} ≤ H/d + 1, and d ≤ |Δ*| ≤ 2HVQ. So
  E[d-part^{1/2}] ≤ τ·(1 + (HVQ)^{1/2}/H) = τ·(1 + (VQ/H)^{1/2}).
- **h1-only and h2-only primes.** d | h_i with 0 < |h_i| ≤ H forces d ≤ H, so E ≤ τ: free.
- **Mixed primes.** If p ∤ τ, two conditions are needed (p | h1 and p | h2): free. If p | ℓ, the condition is one linear
  form, but d | (ℓ, v1v2q2s2). Averaged over the v, q2, s2 tuples, (ℓ, ·)^{1/2} costs O(τ), because p | v has density
  ≈ 1/p in Merikoski's sets. In any case L < H at the binding point.
- **Joint condition.** Writing h_i = d_i k_i and counting the remaining Δ-type congruence in one variable gives
  Pr ≤ 1/d + 1/(H·max(d3, d4)). So the joint expectation is still ≤ τ^{O(1)}(1 + (VQ/H)^{1/2}).
- **Size of the cost.** At q0 = 1, V = 8ϖ and H = 6ϖ + γ in exponents of X, so the cost is X^{(6ϖ+γ)/2} ≈ X^{0.028}.
  For q0 > 1 and in the branch q0² > Q/W it is smaller, since V decreases.
- **Worst case (COMPUTED, `arith2.py`).** Over γ ∈ [2ϖ, σ], the secondary term sits below the leading term A′ by at least
  X^{0.041} (ϖ = 1/703) or X^{0.040} (ϖ = 1/950). In closed form the gap is 2/7 − 1/4 + 6γ/7 + 15ϖ/7 > 0 (see the
  editor's note). So the secondary term adds no constraint.

### 5. Exponent arithmetic and range — VERIFIED (COMPUTED, independent implementation)

- **Setup.** `arith2.py` redoes (6.10)–(6.12) symbolically, with the general per-sum bound N^a(d1d2)^b X^{cδ}. It uses
  Merikoski's conventions: R and Q at their upper ends, U ≤ W, V ≤ X^δQ/W, counts = square roots of sizes.
- **Validation.** It reproduces Merikoski exactly: (a, b, c) = (1/2, 1/6, 1/6) gives 19γ + 90ϖ + 71δ < 1.
- **The B-process bound.** (a, b) = (2/7, 2/7) gives **18γ + 80ϖ + Cδ < 1**. Closed form:
  −5N + 20R + 40Q − 18M + (15 + 7c)δ < 0, i.e. C = (95 + 7c)/1.5.
- **Other branches.** The branch q0² > Q/W is smaller by the factor (W/Q)^{9/7} ≤ 1, and q0 > 1 is monotone better. Both
  PROVED by exponent comparison.
- **Range.** min log(N/b)/log q1 over q0 ∈ [1, Q^{1/2}] and both branches:
  - 0.6239 at (σ, ϖ) = (1/20.31, 1/703);
  - 0.6217 at (σ, ϖ) = (1/19.655, 1/950);
  - always ≥ 5/9, and rising to ≈ 0.94 at γ = 2ϖ.
- **Möbius pieces.** Measured against the full modulus [d1, d2]/b, removing P0 lowers the length by e ≤ π and the modulus
  by π². Since the ratio exceeds 1/2, the ratio only rises. Above 3/4, Pólya–Vinogradov gives q1^{1/2} ≤ (N/b)^{2/7}q1^{2/7}.
  The zero-frequency terms are linear in the decomposition and add up exactly.
- **Corollary B′.** Re-derived:
  - ρ = N^{−3/14}q1^{2/7};
  - T3 ≤ T1 ⟺ N ≥ q1^{5/9};
  - shifts fit ⟺ N ≤ q1^{3/4};
  - when Q1 > ρ² and r1 = 1, T3 = q1^{5/12}Q1^{1/12} ≤ N^{1/2}Q1^{1/2} again ⟺ N ≥ q1^{5/9}.
- **Zero frequency.** The Ramanujan sum c_{p²}(unit) = 0 at m-class primes of r. What remains is ≤ C^ω (N/b)(Δ, r²)/r²,
  which is Merikoski's term.

### 6. δ coefficient — REPAIRABLE (repair given)

- **The gap.** The version reviewed did not track it.
- **Source of the loss.** Primes lie in (P^{1/2}, 2^K P^{1/2}], so p ≤ y := X^{δ(1/4+ϖ)+o(1)}. Choose r1 ≤ target
  (greedy, within a factor y), then s | m/r1 within a factor y of (m/r1)^{2/3}, and r2 = m/(r1s). The worst term then
  loses y^{2/3} (from r2^{1/2}). So the S-level loss is X^{cδ} with c ≈ 1/6, and c ≤ 1/3 even if one uses Merikoski's
  cruder y = X^{δ/2}.
- **Result (`arith2.py`).** C = 64.1 (c = 1/6), 64.9 (c = 1/3), 65.7 (c = 1/2).
- **No other δ-dependent losses:** C^{ω} and 3^{ω} are O_δ(1) because ω ≤ 2/δ; q1^ε is harmless; the y^c in the range
  condition has slack (ratio 0.62 vs 5/9).
- **So a choice made with 71 survives.** ϖ = 1/950, σ = (1 − 80ϖ)/18 − 71ε/18 = 1/19.655 − …, with δ = ε, is covered
  because C ≤ 66 < 71. Caveat: this is a bound, not an optimised one.

## Minor remarks

- The version reviewed says the ratio for the P0 pieces "only rises". That is correct when q1 means the full modulus
  [d1, d2]/b; with Merikoski's reduced q1 it would read differently. The wording should say which q1 is meant.
- Theorem B was not tested end to end numerically: at testable sizes the constants C^ω dominate. Its ingredients
  (stationary phase, sup-norm extraction, Prop. L, completion) were each checked separately, as above.

## Prior art (short; primary sources where reachable)

- **Li (arXiv 2505.23779, 2025).** Reaches 1/2 + 1/700, i.e. ϖ = 1/1400. From the abstract, the gain comes from Harman's
  sieve devices; whether Li changes Lemma 16 was not verified from the full text by this referee.
- **Wu–Xi (ANT 15 (2021), arXiv 1603.07060).** Arithmetic exponent pairs for trace functions to squarefree smooth
  moduli, via A and B processes with Deligne. They do not cover square moduli.
- **Prime-power moduli p^n with n large.** Blomer–Milićević (p-adic analytic twists) and Milićević (sub-Weyl,
  prime-power moduli) do p-adic van der Corput / stationary phase there. That is a different setting from products of
  many distinct p² with rational phases. These two were not re-read for this report.
- **Heath-Brown.** His q-van der Corput is A-process only.
- **Conclusion.** A mod-d² B-process / exponent pair (2/7, 4/7) for these sums was **not found in the sources searched**.

## Editor's note (publication)

- The closed form of the gap in point 4 was printed as 2/7 − 1/4 + 2γ/7 + 15ϖ/7. The script `arith2.py` computes
  (2/7)(N + R + W + 2V + 2Q) − N/2 − (V + Q − H)/2 = 2/7 − 1/4 + 6γ/7 + 15ϖ/7, whose minimum 1/28 + 27ϖ/7 at γ = 2ϖ gives the
  printed 0.0412 and 0.0398; the coefficient 2γ/7 was a typo and is corrected above. The conclusion is unaffected.
- Whether Li changes Lemma 16: the earlier recomputation of Li's sieve in this repository (C86, `twist-ladder/NOTE.md`)
  read Li's §2–3; Li's Lemmas 2.1–2.3 are Merikoski's Propositions 3–7, so Lemma 16 is unchanged in Li.
- All three repairs (point 4, point 6, the P0 wording) are applied in the published note (§6, §8, §5.3).
