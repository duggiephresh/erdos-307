# Review of the short Kloosterman bound for cube-free moduli (C71), two passes

Date 2026-11-28. Independent review (not human-reviewed; see the AI-use statement in `ACKNOWLEDGMENTS.md`) of `kloosterman/CUBEFREE.md`: Theorem 1 (iterated $q$-van der Corput), Corollaries 2 and 3 (pass 1),
and Corollary 4 (pass 2, as part of the review of `two-cycles/NEAR_ONE.md`; its outcome is reproduced in Section B below). [K] is `two-cycles/SUBEXP.md`.
Files here: `referee_checks.py` (algebra and local sums, written from scratch; `referee_checks.out`) and `referee_mechanism.py` (the shift by $\ell$ at work; `referee_mechanism.out`).
Pass 1 read the note, its numerics and the abstract of Cochrane–Granville–Zheng (arXiv:2601.10927, abbreviated CGZ below); it did not read the full text of that paper, Irving, Heath-Brown 1978,
Kerr–Shparlinski, Korolev or Cochrane–Pinner.

**Final verdicts: Theorem 1 and Corollaries 2–3 VERIFIED; Corollary 4 VERIFIED (both cases).** The one statement that was false as first phrased (two regimes conflated, see the
Overall verdict) is corrected in the note.

# A. Pass 1: Theorem 1, Corollaries 2 and 3
## Overall verdict (pass 1)
**Theorem 1 and Corollaries 2–3: VERIFIED** (every line checked by hand; the algebra is confirmed exhaustively by machine on small primes).
Corollary 4 is VERIFIED apart from Case A, which rests on [K] Lemma 2. I did not re-check that lemma.
**One statement was FALSE as first phrased:** "primes ℓ ≤ N^{1−ε} ⇒ δ(η) ≥ 2^{−1/η}η²/(1+η)". The bound 2^{−1/η}η²/(1+η) holds
only as the smoothness κ → 0. When primes go up to N^{1−ε}, δ decays roughly like 2^{−(1−η)/(ηε)} (details in §4; the exact value for Corollary 4 is in Section B). The body of the note states the two regimes
separately and is correct; a summary line had put them side by side, and the note now keeps them apart (Corollary 3).
**Novelty:** the ℓ² → ℓ shift makes this a plausible genuine extension for moduli with large prime squares (ℓ up to N^{1−ε}, against ℓ ≲ N^{1/2}
on the CGZ route). The ingredients are standard, and I have not certified it against the literature (§7).

### 1. Differencing step and ℓ² → ℓ: VERIFIED
- Lemma 2(a): (x+ℓc')(x̄ − ℓc'x̄²) = 1 + ℓc'x̄(1 − x x̄) − ℓ²c'²x̄² ≡ 1 (mod ℓ²). So (n+ℓt)⁻¹ ≡ n̄ − ℓt n̄² (mod ℓ²), with the sign correct.
  Checked exhaustively for ℓ ≤ 31: 0 violations.
- One shift c = ℓc' (ℓ ∥ c, other shifts units): Φ ≡ ℓc'·Ψ (mod ℓ²) with Ψ = Σ_T ±(x+c_T)⁻² mod ℓ. Since ℓ·X mod ℓ² depends only on X mod ℓ,
  the phase is e(a c'Ψ(x)/ℓ). The modulus drops to ℓ and the phase is ∝ n̄² (for k = 1: a c' x̄²/ℓ, a Gauss-type sum).
- Two shifts divisible by ℓ, or one divisible by ℓ²: Φ ≡ 0 (mod ℓ²). The second-order terms cancel exactly (c_i + c_j − (c_i+c_j) = 0).
- The local sum vanishes unless ℓ | u. Reason: F(y+ℓz) does not depend on z.
- Degeneracy: Lemma 2(c), the generating-function argument Π(1 − Y^{b_i}) = (1−Y)^j·unit in F_ℓ[Y]/(Y−1)^ℓ, is correct. So Λ ≢ 0 for j < ℓ.
  Machine check: all 56,337 tuples with ℓ ≤ 7 and j < ℓ are non-degenerate. Degeneracy does occur at j = ℓ (b = 1,…,1), so the threshold
  "degenerate only when ℓ ≤ k" is sharp.

### 2. Completion and Weil (Lemma 2(c), Lemmas 3–4): VERIFIED
- Lemma 3. In (T), (H) and (F, e=1) the Weil sums are over y ∉ E. They differ from the sums over non-poles by at most |E| ≤ 2^k terms, which the
  proof accounts for. The degree bound deg G ≤ 2^k + 1 is right. Non-degeneracy holds because a pole of order μ ∈ {1, 2} with μ < ℓ rules out the
  form A^ℓ − A + c; this is why ℓ > 2 is needed.
- (F, e=2) uses stationary phase: the solutions y of aR(y) ≡ u are zeros of a nonzero numerator of degree ≤ 2^{k+1}, so |L| ≤ 2^{k+1}ℓ. Correct.
- Lemma 4 is the standard completion. The CRT factorisation of q F̂(u) is correct, the unit twists leave gcd(u, ℓ^e) unchanged, and the
  u = 0 term, the ρ | u restriction and the gcd-sum bound τ(Q₀)(1 + log q) all check out.
- Machine check, exhaustive over shifts, a and u for ℓ ∈ {3, 5, 7}, k ≤ 2, e ≤ 2:
  - max |L|/bound is ≤ 0.5 in every class;
  - the H-class vanishing for ℓ ∤ u is exact.
  the note's own Part A reaches 0.995 in (k=1, e=2, F). That is consistent: the zero-count bound 4ℓ is attained up to phases.
- Caveat (secondhand source): the Weil/Bombieri constant (2 deg − 1)√p is quoted through CGZ's citation of Cochrane–Pinner. Any bound C(deg)√p
  suffices, so this is not a gap.

### 3. Iteration bookkeeping: VERIFIED
- Lemma 1 (step-r Weyl–vdC; induction via (avg X)² ≤ avg X²): correct, with the exponent 2^{k+1} − 1. Numerically, max LHS/RHS = 0.39 over
  60 random cases.
- Tuples with some t_j = 0 contribute ≤ Σ N/(2H_j) ≤ Σ r_j.
- The local classification gives the ℓ-part of g equal to ℓ^{min(e, v_ℓ(Πc))}, using min(e, Σ min(v_i, e)) = min(e, Σ v_i).
- R ≤ g_t ≤ q_♭ R Π gcd(q, t_i), and the average of Π gcd(q, t_i)^{1/2} is ≤ τ(q)^k. Both correct.
- Small primes ℓ ≤ max(k, 2) are put trivially in T with K_ℓ = ℓ^e, which costs q_♭ ≤ Π_{ℓ≤k} ℓ² = O_k(1).
- Note: the precise statement has N(q_♭R/q)^{1/2}. An abbreviated form of the statement omits q_♭, which is harmless.
- A_k = 2^{(k+2)ω} q_♭ τ^k (1 + log q) is q^{o(1)} only asymptotically. At any computable size it is astronomically large, so Theorem 1 is
  numerically vacuous and asymptotically correct.

### 4. Shift choice and δ(η): Corollaries 2–3 VERIFIED; the combined claim, as first phrased, FALSE
- Corollary 2 (greedy initial segments of the prime list with multiplicity, so ℓ² ∥ q contributes ℓ twice; P_j the first product > W^j) gives
  W^j < P_j ≤ yW^j and r_j < yW ≤ N. The case r_j = 1 is allowed. R ≤ yW^k gives N(R/q)^{1/2} ≤ N/W. All correct.
- Corollary 3: δ_k(η, κ) is correct. δ(0.4) = 0.0375, δ(0.3) = 0.0125 and δ(0.2) = 1/480 are re-derived. The lower bound 2^{−1/η}η²/(1+η) is
  re-derived for the limit κ → 0.
- Precision issues. "κ = 0" is literally vacuous, so δ(η) is a limit over κ → 0. Also, the "weakest smoothness" regime κ = η(1−ε) needs
  k > (1−η)/(ηε) − 1, which gives a much smaller δ. The best δ_k with κ = η(1−ε), computed:

| η | ε | best δ | k | compare 2^{−1/η}η²/(1+η) |
|---|---|---|---|---|
| 0.4 | 0.5 | 5.0e−3 | 3 | 2.0e−2 |
| 0.4 | 0.1 | 7.2e−8 | 15 | 2.0e−2 |
| 0.3 | 0.1 | 1.1e−10 | 24 | 6.9e−3 |

  So "ℓ ≤ N^{1−ε} AND δ(η) ≥ 2^{−1/η}η²/(1+η)" is false. The true exponent for that smoothness is δ_k(η, η(1−ε)), which tends to 0 as ε → 0.
- Corollary 4 uses k = ⌈4/(ηε)⌉ and δ* = η2^{−k}/(k+2), which already reflects this correctly.

### 5. Uniformity in h; small primes: VERIFIED
- h enters only through a_ℓ = h·(q/ℓ^e)⁻¹, a unit mod ℓ, and every local bound is uniform in units a. So the result is uniform in h with (h, q) = 1
  and in the interval. Corollary 4 handles gcd(h, d²) > 1 by Möbius over e | d₂; I checked that reduction.
- Degenerate shifts at primes ℓ ≤ k are absorbed in the trivial bound (q_♭), and no counting is needed. Correct.

### 6. Numerics: consistent
- All algebraic identities and local bounds pass (§1–§2).
- Mechanism test, q = ℓ²m with ℓ ≈ N^{0.83} (ℓ ∈ {1009, 2003, 4001}, m ∈ {2, 6, 30}): one vdC step with r = ℓ gives the average differenced sum
  4–60, below the predicted N(g/q)^{1/2} + (q/g)^{1/2} ≈ 130–320 (trivial bound N = 4000–21000). max over random h of |S| is about 0.2–1.2·√N,
  which is plausible.
- These are random-h checks, not adversarial ones. the note's Part B ratio of 0.004 is a weak test because the Lemma 4 bound is loose.

### 7. Novelty: plausible, not certified
- CGZ (arXiv 2601.10927, 16 Jan 2026). I read only the abstract, which concerns characters with squarefree q and smoothness N^{1−ε}.
  Two independent readings of that paper (by the author and by an earlier reader) agree on three points:
  - SK² follows via their Theorem 4;
  - their pieces must be shifted away whole, or lie in a completed Q < N (Lemma 5's Q log Q/N);
  - so ℓ² | q forces ℓ ≲ N^{1/2}.
  Neither reading reports a mechanism for shifting by ℓ alone. I could not confirm this from the text of Cochrane–Granville–Zheng myself.
- So does CGZ Theorem 4 already give ℓ ≤ N^{1−ε} for squares? On those reads, no. For squarefree q, CGZ's main theme (smoothness N^{1−ε}) has
  the same shape as the note's Corollary 3. The note's genuine increment is for prime squares, plus a cleaner exponent 2^{−1/η} (about 64^{−1/η} for CGZ;
  same order, since 4^{−2/δ} with δ = 2η/3 gives 64^{−1/η}). On the exponent, the note's advantage is a better constant in the exponent, not a new order.
- Irving (arXiv 1403.8031) states that non-squarefree moduli would need a prime-power version of his lemma. This supports the view that the
  cube-free extension is not in Irving.
- The ℓ² → ℓ expansion itself is the standard p-adic (Postnikov / Heath-Brown / Gallagher–Iwaniec) device. Korolev (arXiv 1604.02300) treats
  short Kloosterman sums to powerful moduli by Postnikov's method, a different regime. Nunes (Forum Math. Sigma) treats Kloosterman-type
  correlations mod prime powers for smooth moduli. I did not read Kerr/Shparlinski, Korolev or Nunes in detail.
- **Precise claim I would endorse:** for cube-free q all of whose prime factors (including those ℓ with ℓ² ∥ q) are ≤ N^{1−ε}, with N ≥ q^η,
  |S| ≤ N q^{−δ_k(η, η(1−ε)) + o(1)}, uniformly in h. This appears to improve the CGZ-derived range (ℓ ≲ N^{1/2} for prime squares).
  It is new relative to the sources read here, pending a literature check of the prime-power Kloosterman work (Korolev, Nunes, Shparlinski and coauthors).

## Table (pass 1)
| Part | Verdict |
|---|---|
| 1 differencing / ℓ² → ℓ / degeneracy | VERIFIED |
| 2 completion, Weil, Lemma 2(c) | VERIFIED (Weil constant secondhand, robust) |
| 3 k-fold bookkeeping | VERIFIED (A_k = q^{o(1)} asymptotic only) |
| 4 shift choice | VERIFIED; the first phrasing "ℓ ≤ N^{1−ε} with δ ≥ 2^{−1/η}η²/(1+η)" FALSE as one statement (δ depends on ε) |
| 5 uniformity in h, small primes | VERIFIED |
| 6 numerics | consistent, no counterexample |
| 7 novelty | plausible genuine gain for large prime squares vs CGZ; literature not certified |

# B. Pass 2: Corollary 4

**Corollary 4: VERIFIED.**

**Möbius reduction.** This is [K] Lemma 2's reduction. The coefficient h_1ē is coprime to q_1, and J_e = (P/e, 2P/e].

**Case A (q_1 ≤ P^{2−ε}).** [K] Lemma 2 gives τ(d)(P/q_1 + q_1^{1/2+o(1)}). Then q_1^{1/2} ≤ P·q_1^{−ε/4}, because
(2−ε)(2+ε) ≤ 4.

**Case B (q_1 > P^{2−ε}).**
- Terms with e > P^{ε/2} contribute at most τ(d)·P^{1−ε/2}, which is ≤ τ(d)·P·q_1^{−ηε/2} because q_1 ≤ P^{1/η}.
- For e ≤ P^{ε/2}, apply Corollary 2 with y = P^{1−ε}. Then:
  - W ≤ q_1^{1/(k+2)} ≤ P^{ε/4}, since 1/(η(k+2)) ≤ ε/4 by the choice k = ⌈4/(ηε)⌉;
  - yW ≤ P^{1−3ε/4} ≤ N_e;
  - y/q_1 < P^{−1}, so 1/W ≤ P^{−1/(k+2)};
  - the exponent is 2^{−k}/(k+2) in P, which is at least δ* in q_1 because P ≥ q_1^η.
- The hypotheses of Theorem 1 and Corollary 2 hold:
  - q_1 is cube-free;
  - every prime of q_1 is ≤ y ≤ N_e;
  - each r_j < yW ≤ N_e;
  - small primes ℓ ≤ k go into q_♭ = O(1).

**Correction recorded.** δ* does not shrink like 2^{−(1−η)/(ηε)}; it shrinks like η·2^{−⌈4/(ηε)⌉}/(k_0+2).
(1−η)/(ηε) is Corollary 3's threshold for k, not this exponent. This is harmless: any fixed δ* > 0 suffices, through condition (K) of Lemma 3′ in `two-cycles/NEAR_ONE.md`.


The exponent chain of this section (that $1/(\eta(k_0+2))\le\varepsilon/4$, that $\min(\varepsilon/4,1/(k_0+2))=1/(k_0+2)$, that $(2-\varepsilon)(2+\varepsilon)\le4$, and that $\delta^*\le\min(\varepsilon/4,\eta\varepsilon/2)$)
was confirmed by a short script (`corollary4_chain.py`, `corollary4_chain.out`).

# C. Residual dependencies
- The Weil-type bound for rational phases and Estermann's bound: constants quoted from secondary sources, robust (any $C(\deg)\sqrt p$ suffices).
- Novelty and priority against the literature were not certified (MathSciNet not queried; the sources listed in `kloosterman/CUBEFREE.md` §6 were checked at the level stated there).
