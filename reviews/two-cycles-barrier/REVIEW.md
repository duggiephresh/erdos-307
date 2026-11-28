# Review of the barrier theorem for frame-counting arguments (C60)

Date 2026-11-28. Independent review of `two-cycles/BARRIER.md` (Definition 1, Lemma 1, Theorem B, Corollary C, Lemmas 4, 5, 6, 8, §6 numerics).
The independent scripts, both in this folder, are `check_seed.py` / `check_seed.out` (exact arithmetic; needs sympy) and `toy_chain.py` / `toy_chain.out`
(the construction run with real primes at Q_L = 10^6, with 4 pins; needs mpmath and sympy). Run them with `python3 -I`.

**Overall verdict: VERIFIED, with minor wording and constant gaps.** I found no mathematical error. The construction is correct,
the exponent count is right, and the stated limits are accurate. The fixes needed are cosmetic (listed at the end).

## 1. Definitions — VERIFIED (wording note)
- I re-derived the cycle equations. With b = mp and a = kr, b' = a gives kr − m'p = m, and a' = b gives mp − k'r = k. The determinant is
  m'k' − mk = −Δ. Cramer's rule gives p = (mk' + k²)/Δ and r = (m'k + m²)/Δ, and since m' = mσ(m) we get Δ = mkδ. This matches Def. 1.3.
  Since mk' + k² > 0 and p > 0, Δ > 0.
- Δ ≠ 0 was checked (Proposition 4 of `SHARPER.md`). So (m, k) determines (p, r), hence (a, b), and the map cycle ↦ (m, k) is injective.
- Condition 5 is σ(b) > 1, which is equivalent to b < a. The identity (σ(m) + 1/p*)(σ(k) + 1/r*) = 1 and the real-form cycle equations
  were checked exactly on random rationals (`check_seed.out`).
- I found no real-number cycle condition missing from conditions 1–5. Wording issues:
  (i) "squarefree, coprime" are integer conditions, not real-number ones. The definition is really "the frame-method
  conditions, minus integrality", and it should say so.
  (ii) Any fixed-modulus congruence is a consequence of integrality and so is *not* covered. For example, a parity condition
  follows from kr − m'p = m with p and r odd. The constructed frames have m' odd automatically, but the parity of ω(k) is not
  controlled. The definition excludes these correctly ("and what follows from it"), and the note now names congruences explicitly.
  (iii) The box bounds b only. Since kr* = mp*(σ(m) + 1/p*) ≈ 1.034·mp*, a version that bounds max(a, b) ≤ x changes
  only a constant.

## 2. Lemma 4 — VERIFIED
- The interval is q ∈ [c/(D − 0.6/Q'), c/(D − 0.9/Q')].
  - Left end ≥ 0.94Q/0.9 = 1.044Q.
  - Right end ≤ 1.06Q/0.59 = 1.797Q < 2Q. This uses Q^{1/3} ≥ 90.
  - Length ≥ 0.3c/(Q'D²) ≥ (0.3·0.94/0.81)·Q^{2/3} = 0.3481·Q^{2/3}. The constant is correct.
- Huxley with ε = 1/24 means h ≥ y^{5/8}. This is the all-intervals asymptotic π(y) − π(y − h) ~ h/log y for h ≥ y^{7/12+ε}
  (Huxley 1972). I confirmed this form in several secondary sources (arXiv 2407.05651, math/0409258); as in the note, the original was not read.
- Using the exponent 7/12 < 2/3 is correct.
- The step 0.348Q^{2/3} ≥ (2Q)^{5/8} needs Q ≥ about 3.3·10^15. This is a fixed constant, covered by "Q_* large", and the note should state it.
- The prime count is h/(2 log y) ≥ Q^{2/3}/(5.75 log 2Q) ≥ Q^{2/3}/(6 log 2Q). This is correct.
- Remark 3's range θ > 12/17 is correct (it comes from 2 − 1/θ > 7/12).
- Toy run: all 4 pins landed in I ⊂ (Q, 2Q), and every new deficit fell in the next window. The prime counts in I were 458 and 9834, against
  lower bounds of 115 and 1879.

## 3. σ-range bookkeeping / induction — VERIFIED
- Step 1: D_0 ∈ [0.62, 0.89]/Q_L, with Q_L < Q_*^{4/3} bounded. The fillers lower the deficit by o(1). So the deficit lands in W_L.
- Step j: the deficit is in W_j, and Lemma 4 sends it to W_{j−1}.
- σ(M) stays in [31/30, 31/30 + 0.01] and σ(K) in [0.9654, 0.978] throughout, because the pins add ≤ 2/Q_* and the fillers add o(1).
  So Lemma 4's hypotheses hold at every step.
- The interval is never empty: it contains ≥ Q^{2/3}/(6 log 2Q) − (K_m + K_k) admissible primes.
- The disjointness of the blocks (2Q_j < Q_j^{4/3}) and the placement of G_{Q_L} strictly between blocks L and L−1 are both correct.
- Toy run: σ(m) = 1.0333, σ(k) = 0.96774. Both are consistent.

## 4. Multiplicity, fillers, exponent — VERIFIED (constant-dependence nit)
- F_m and F_k depend only on x, m_0, k_0(Q_L) and L, not on the pins, so there is no circularity.
- n_m ∈ (F_m, 2^K F_m] gives m ∈ (X_m, 2^{K+L} X_m].
- Multiplicity: given (m, k) with (m_0, k_0) fixed, only the choice of pin among the primes in each block is ambiguous. That gives
  ∏(1 + f_j) ≤ 2^{K_m+K_k}. This is correct.
- Telescoping: ∏ Q_j^{2/3} = ∏Q_j · ∏(Q_j/Q_{j−1}) = Π_m^nom Π_k^nom · Q_L/P. So the count is ≥ X_m X_k/(m_0 k_0 P) × losses.
  The losses are (log x)^{O(1)} · (7 log 2P)^{−L} with L ≤ 3.476 log₂x + O(1), which is ≥ exp(−3.6(log₂x)²) up to a polylog.
  So exp(−4(log₂x)²) holds.
- The p* and r* sizes are x^{α,β}(log x)^{±3} (2^L = (log x)^{2.43}). mp* ≤ x holds once C_0 ≥ 6. P⁺ < P < min(p*, r*).
- Nit: Q_* was called "absolute", but the step from 6 log to 7 log, and Lemma 6's Y_0(e, K), need Q_* and x_0 to depend on K_m + K_k ≈ 1/μ, i.e. on (α, β).
  The theorem already allows C and x_0 to depend on (α, β), so this is harmless. Say so explicitly.

## 5. Seed — VERIFIED (exact)
- s_k has 55 primes (7..271).
- (31/30)σ(s_k) < 1 ≤ (31/30)(σ(s_k) + 1/277), where 277 is the next prime.
- D_s = 0.0024130665… and σ(s_k) = 0.9654067…, so Q_* > 0.89/D_s = 368.8.
- Greedy run at Q = 10^6: 9505 primes adjoined, D_0·Q = 0.6657 ∈ [0.62, 0.89], and σ(k_0) = 0.96774129 < 30/31.
- Constructed frames:
  - σ(m) ≥ 31/30 > 1, so condition 5 holds.
  - All primes are ≤ 2P^{0.8} < P < p*, r*, so the P⁺ conditions hold.
  - Coprime and squarefree by the avoidance rules.
  - δ ∈ [0.6, 0.9]/P > 0.
- Lemma 8, checked exactly: (Σ_{i≤55} 1/p_i)² < 3.96, and ∏_{i≤56} p_i > 10^105.6.
- §6: 2·3·…·19 = 9699690 > 8·10^6, and Σ_{i≤14} 1/p_i = 1.640 < 1.68 < 2√0.97 = 1.970. So 0 coprime frames is forced, as claimed.

## 6. Stated limits — VERIFIED
- The theorem is clearly scoped as being about a method, with no claim about cycles. It lists what it does not limit: integrality, primality of p*,
  the pattern sieve, mixed-box arguments, and properties the special frames violate (30 | m, one prime per block, a fixed seed).
- Corollary C is logically sound: S ⊇ 𝔉 implies #S ≥ #𝔉.
- Suggested wording fixes:
  (a) The statement about existence should read "conjectured not to exist" (Ufnarovski–Åhlander), not "none are conjectured to exist", which is ambiguous.
  (b) Add "congruence conditions" to the not-limited list (see 1(ii)).
  (c) Remark 4 calls the matching upper bound an "anticoncentration" problem. Caution: Erdős–Kátai (as quoted by Koukoulopoulos 2014,
  Thm 1.1; see `two-cycles/NOTES.md` §6) gives a concentration function of the limit law ≍ 1/log(1/ε) ≫ ε. So
  uniform anticoncentration at scale ε is false. Any upper bound must exploit the specific target 1, the x-dependent window and the coprime
  2D structure. The heuristic count for near-miss pairs remains heuristic.

## 7. Novelty — GAP (unresolved, not a flaw)
- Limited searches on lower bounds for integers with Σ1/p in short windows, on Huxley, and on amicable-number method limits found nothing matching Theorem B.
- Pollack, *Amicable numbers* (arXiv 2610.05661, 2026) gives a new **upper** bound on A(x). Its abstract has no barrier or lower-bound statement.
- Koukoulopoulos 2014 and Erdős–Kátai 1979 bound the concentration of the **limit** law. That is not a count of integers ≤ x in a power-small,
  x-dependent window.
- The multi-scale pinning device resembles greedy Egyptian-fraction and "approximate a target by Σ1/p" constructions, and is likely folklore.
- The claim in the note ("no prior statement found; novelty unclear") is appropriately modest and accurate as far as I checked. A specialist check
  remains advisable before any claim of novelty.

## Edits made to the note after this review (all cosmetic)
1. Def. 1 gloss: say "frame-method conditions minus integrality and its consequences (including congruences)".
2. State Q_* ≳ 3.3·10^15 (for the Huxley step), and that Q_* and x_0 depend on (α, β) through K_m + K_k.
3. Wording: "conjectured not to exist".
4. Remark 4: add the Erdős–Kátai caution.
