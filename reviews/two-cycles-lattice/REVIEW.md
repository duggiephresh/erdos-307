# Review of Theorem U (C74), 2026-11-28

Independent review of `../../two-cycles/LATTICE.md`. I read the note, the author's certifier (`certify_U.py`, `certify_U.out`) and soundness test
(`soundness_check.py`, `.out`), and checked the inputs taken from `FREE_WINDOWS.md` ([F]: Lemmas F, F′, C and the case structure of §5) against
that note. I re-derived every step below by hand. My own scripts are in this folder.

**Overall verdict: VERIFIED.** Proved: N(x) ≤ x·exp(−(θ+o(1))√(log x·log₂x)) for every θ < 0.80044648.
The enclosure 0.80044648 ≤ θ_U ≤ 0.80044648971 is confirmed (two independent exact certifications of the lower bound; an exact evaluation at a rational point for the upper bound).

**One framing correction.** The theorem is *not* free of Kloosterman sums. Estermann's complete Kloosterman bound (Weil) enters through Lemma C of [F]
(that is, [K] Lemma 3). Lemma C is used in Case 1 (the K options and the free k-prime windows E3/E4) and in the Case 2 counts (Count 2, Lemma C for a).
What is true is narrower:
- The short Kloosterman bound of C71 is not used (nor C72, C73).
- The new lattice lemmas are elementary: they use only the box principle and the divisor bound.

## 1. Lemma L, Cor. L′, Lemma R (+ congruence, Lemma M): VERIFIED
**Lemma L.** I re-derived it line by line.
- (a) The trivial bound J ≤ M holds, since x is a unit and N ≤ q. Both early-exit regimes check out: 8N² > Mq gives X > M/2, and
  MN > q²/64 gives X > q/16.
- (b) T ≥ 4. δ₂ ≤ 1 comes from M ≤ N. δ₁ ≤ 1 is equivalent to Mq ≥ 8N² (cube both sides). ⌈1/δ₁⌉⌈1/δ₂⌉ ≤ 4/(δ₁δ₂) = T,
  so with T+1 points the pigeonhole step applies.
- (c) δ₁qM + δ₂qN = 4q√(MN/T), so H/q ≤ 6X (this uses MN ≤ q²).
- (d) (t₀u+K′)(t₀v+L′) = t₀F + K′L′. The bound |g_f| ≤ 15q³ holds.
- When g_f = 0 there are at most 2 pairs: if u is fixed, use N ≤ q; if v is fixed, y is a unit, so x is fixed mod q, and M ≤ q.
- No step uses primality.

**Cor. L′.** This is the per-x / per-piece bound; the last piece, which may be shorter than M, is correctly handled by the per-x count.

**Lemma R.**
- The "always" bound holds.
- (i) (n₁−A)(n₂−A) ≡ A² for units.
- (ii) For ℓ | g, 1−Cn₁ is a unit mod ℓ², so n₂ ≡ φ(n₁) mod g². The lifted equation (u+α)(v+β) ≡ λ′ mod h² holds.
- The h = 1 case is handled separately.
- Summing over g² classes gives g² + P₁P₂/q + X, since g^{2/3}h^{2/3} = q^{1/3}.
- Minor: C′ is not made explicit, which is harmless.

**Congruence ([K] Lemma 1, k = 2).** I re-derived it directly: σ(b) ≡ ℓ mod ℓ² for ℓ | a, so p̄₁+p̄₂ ≡ ℓ−σ(m). Hence
gcd(d, C_d(m)) = gcd(d, m′).

**Lemma M.** VERIFIED (the CRT step included).

**Numerical tests (`lemma_tests.py` → `lemma_tests.out`, exact integer counts):**
- Lemma L, full statement with the true τ*(q), exhaustive for all q ≤ 12 (includes 4 and 9), all λ, M ≤ N ≤ q, K, L:
  189,558 cases, 0 violations.
- Lemma L proof replay on 3,641 random instances, with moduli up to 2025 including 21 squares. In the 249 instances inside the
  box-principle regime, every intermediate claim held: T ≥ 4, δᵢ ≤ 1, t₀ exists, |F| ≤ H, H/q ≤ 6X, #f ≤ 2H/q+1, and J ≤ Σ 2τ(|g_f|).
- Cor. L′, N > q branch: 821 cases, 0 violations.
- Lemma R, exhaustive over d ∈ {2,3,5,6,7,10,11,13,14,15,21,30} (q = d²), all C, 32 (P₁,P₂) pairs (72,800 cases):
  - 0 violations of the "always" bound;
  - 0 violations of the φ-congruence when g > 1;
  - max J/(1+P₁P₂/q+min(P₂, g²+X)) = 0.81, so the bound holds even with C′ = 1 here.
- Lemma M: 105 cases, 0 violations.
- Lemma A's identity, over 58,452 squarefree b: 0 violations.

## 2. Proposition 2, the saving form, Lemma A: VERIFIED
**Lemma A.**
- a = m′p₁p₂ + m(p₁+p₂) and gcd(m, m′) = 1, so gcd(a, m′) = gcd(p₁+p₂, m′).
- a* is coprime to m′ because a is squarefree.
- m ≥ 2 is genuinely needed: m = 1 gives a* = 1.
- In use, m ≥ 2 always holds, because ω(b) > k ≥ 3.

**Proposition 2.**
- The cycle determines (m, p₁, p₂). Summing over (m, d) is a valid union bound.
- The three d-sums check out: Σ_{d>D₁} d⁻² ≤ 1/D₁, Σ d^{−2/3} ≤ 3D₂^{1/3}, and Σ 1 ≤ D₂.
- Degenerate term: min(P₂, g²)/g ≤ P₂^{1/2}. Lemma M then gives exactly ZD₂(P₂^{1/2} + P₂/Z).
- In (b), d | a* forces g = 1.

**Saving form.** LAT and LATP are correct. The ρ+σ−T term is redundant whenever the middle term is ≥ 0. Both forms are
non-decreasing in ρ, σ, γ.

**Case 1 margins.** I recomputed all of them:
- free lattice: 8η and 5η (16η/3);
- LP identities: λ−T₁ = 3C(K) − 3θ, and likewise for P₁, P₂⁽¹⁾, P₂⁽²⁾;
- LP margins: 12η, 16η, 8η, 16η.

## 3. Lemma F*: VERIFIED
**What H means.** H means P₁(n) ≥ e^{MS} with M = 6.

**The proof.**
- Take n₂ = (primes of a* that are ≤ q_k(a)). Then n₂ ≥ a*/Q, with Q < (2e^{MS})^{k−1} because a is non-H.
- a* ≥ a/(p₁+p₂) > √x/(4e^{MS}) because b is non-H.
- So log n₂ − log D ≥ L/2 − ((k+1)M+1)S − O(k) ≥ L/3.
- Lemma F then gives a divisor of a* in (D, 2R_kD].

**The restriction.** It needs both members non-H. This is automatic in Case 1, and the lattice options appear only in Case 1.
The mirror case (E7/E8, b* = b/gcd(b, m_a′)) is symmetric.

**Prop-3.1 windows.** These correctly stay on a (Prop 2(a), with the degenerate term).

## 4. Full-profile game equals the 4-parameter game: VERIFIED
- The only quantities that depend on y₁, y₂ are the Prop 2 savings, and they are non-decreasing in ρ, σ. This includes both
  degenerate caps, ρ+σ/2−T and ρ+ζ−T.
- The window exponents T and T₁ depend only on (λ, t) of the two members, through c_b(o) and c_a(o′).
- Lemma C, the free k-prime windows and the trivial counts do not involve y₁ or y₂.
- So V_full ≥ V_U, with equality at y₁ = y₂ = t, which is an admissible profile.
- Remark: only V_full ≥ V_U is used in the proof. The "equality" matters only for calling θ_U the exact value of this option set.

## 5. Certification: VERIFIED (independent)
**The author's box bounds are sound (read line by line).**
- Each term is c + Σ(αv + β/v) with each variable appearing once, so the box minimum is the sum of per-variable minima.
- minfun is correct for every sign pattern of (α, β). The interior minimum 2√(αβ) is rounded down.
- Imposing t ≥ λ only shrinks the feasible set. The clip t₀ := max(t₀, λ₀) is valid.
- min/max are combined correctly.
- The symmetry cut λ_b ≥ λ_a is justified: the term list is mirror-closed (E1↔E2, E3↔E4, E5↔E7, E6↔E8, LP[o,o′]↔LP[o′,o]).
- The coefficients match §0 of the note, which I checked term by term.
- The reductions R1–R4 are correct.

**My own certificate.** `indep_certify2.py` → `cert_080044648.out`. It is written from §0 only and differs from the author's:
- the full domain, with no symmetry cut;
- my own reductions: λ ≥ 1/(2θ*); |λ_b−λ_a| < θ*; K/K forces min λ < 3θ*, so λ < 4θ*; E6/E8 force t < 4θ*;
- my own split rule and my own rational square root.

Result: **V_U ≥ 0.80044648 on the whole domain, 102,455 boxes, 38 s, exact Fractions.**

**Cross-checks.**
- My V agrees exactly with `certify_U.V` at 3,000 random points.
- My lower bound on a degenerate box equals the exact V (500/500).
- 0 soundness violations (3,000 boxes × 5 points), so the bound is neither vacuous nor unsound (`sanity_low.out`).
- A pure natural-interval version (`indep_certify.py`) also certifies 0.8, more slowly.

**Upper bound.** I found the minimiser myself by nested ternary search on t = λ (`indep_upper2.out`): ℓ = 1.1731793, h = 1.5367651.
Exact V there = 0.800446489708…, so θ_U ≤ 0.80044648971. No random perturbation within 1e−5, including t > λ, goes lower.
**The enclosure is confirmed.** The closed form for (ℓ, h) is supported numerically, not proved; cite the enclosure, not the closed form.

## 6. Inputs not used: VERIFIED, with the Kloosterman caveat above
- C71 and C72–C73 are not used: I checked every citation in §§2–4 of the note. Each one points to [W], [K] Lemmas 1/3, [S] Lemmas 0/2,
  [F] (Lemmas A, C, F, F′ and §5), or the lattice lemmas proved in the note.
- Estermann (Weil) **is** used, through Lemma C of [F]. The external standard inputs [Ψ], Estermann and Ufnarovski–Åhlander are cited as in
  the earlier notes.

**Indicative only (`lattice_only_estimate.out`, float, not a certificate).** Drop every Lemma C option from Case 1 (E3/E4 and every
LP pair with a K side). The game value stays ≈ 0.800446, attained at the mirrored optimum. So a Kloosterman-free version of
Theorem U with the same constant looks plausible. It would still need the Case 2 use of Lemma C for a (Count 2) replaced. That is
not done here.

## Per-part summary
| Part | Verdict |
|---|---|
| 1 Lemma L / L′ / R / congruence / M | VERIFIED |
| 2 Prop 2, saving form, Lemma A (m ≥ 2) | VERIFIED |
| 3 Lemma F* (non-H restriction automatic in Case 1) | VERIFIED |
| 4 full-profile game = 4-parameter game | VERIFIED |
| 5 certification, enclosure [0.80044648, 0.80044648971] | VERIFIED (independent) |
| 6 C71 not used | VERIFIED; "no Kloosterman" is FALSE as phrased (Estermann via Lemma C of [F]) |

**Proved constant: every θ < 0.80044648.**
