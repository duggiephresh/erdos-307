# REVIEW_MAIN: adversarial referee report on TREE7.md (Theorem G, c = 1.22472)

Second independent referee report, 2026-11-29, on `TREE7.md` (with `certify_tree7.py`), on the base of `BASE.md` §§0–2, 4.1–4.3,
TREE5 §§3–4, TREE6 §§3–4, Lemma 7, TREE3 §4, `V_CHECK.md` and SUBEXP Lemmas 2–3. The first report was not consulted.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Verdict: VERIFIED (modulo the cited inputs of §1 of the proof)

I could not break Theorem G at c = 1.22472. Every step I checked holds, and the margin is real but thin:
the minimum of row J − c is **+9.87·10⁻⁶ in saving units** (the "+2.42·10⁻⁵" in the proof is the squared form
3/2 − (c + 1.5ε₁)²). J fails at c = 1.22473, so 1.22472 is the largest 5-digit value. The ceiling of the tree is √(3/2).

## Attack points

1. **Lemma 3 with variables at different sizes.** SUBEXP Lemma 3 (read in full) needs only Y·W_q(Y) ≤ min P_i, and the
   error factors P_i/Y + W_q(q) for i ≥ 3 use Y = ⌊(min P)^{1/2}⌋, so large P_i only help. BASE (3.1) (H1), (H2) are
   lower bounds on each P_i, and min P_i = R_k for the top variables. Moduli used: W rows d ≤ B = e^{(κ−2ε₁)S}, so
   2d·e^{ε₁S} ≤ e^{(κ−ε₁)S}·2 ≤ R_k. J rows d < A with A_X ≤ κ_X − 3ε₁ − 0.19 (WIN). LL rows d = Y_{≤Z} < e^{A_X S}. All are
   below level κ_X with margin ≥ ε₁. λ = 11 covers every modulus (≤ e^{10S}). Bookkeeping: (2L)^{2k} boxes, (2τ(d))^k,
   O(L)-many boxes for D, Π₀, F: all e^{o(S)} for fixed k. Error saving (k−2)ε₁ = 1.29998 ≥ c (K1). OK.
2. **Cofactor.** m = X/(f∏r_i) has P⁺(m) < r_k ≤ 2R_k and m ≤ 𝐗x/(F∏R_i), so log y = L − O(kS) with a fixed
   O-constant (k is fixed, R_i ≤ 2e^{10S}, F ≤ e^{11S}). Lemma 4(a) (λ = 1) is stated uniformly for log y = L + O(S) with a
   fixed constant and t in a compact positive range. The range is [1/(2c), 10 + o(1)], or [1/(2c), 11] as in the proof. OK.
3. **Small/degenerate members.** A non-H member has ω ≥ (L − 2S)/(10S + 1) → ∞ > k, so k top primes exist. A tiny k-th
   prime falls in row T. Row T is valid all the way down (κ_X → 0): by monotonicity Ψ(𝐗x/∏R, max(2R_k, e^{S/(2c)})) ≤
   y·e^{−(c−o(1))S}, and the tuples number ≤ 2^k∏R_i. H members: Theorem V Cases 2, 2′, 3 cover every cycle with at
   least one H member. Prop. F was only ever used inside Case 1 (both non-H), which TREE7 replaces entirely. The V_CHECK
   conditions at θ = c hold: (M−η)/6 = 1.65 ≥ c, M − 4c > 0, 3c ≤ 11, and M − 5c − η = 3.78 ≥ c. OK.
4. **Upper bound on κ.** Non-H means P₁ < e^{10S}, so R_k < e^{10S} and κ ≤ 10. The cap of 11 is looser than needed. OK.
5. **Row W.** W_X = [e^{(c−1/(2κ))S}, e^{(κ−2ε₁)S}] has log-width ≥ √2 − c − 2ε₁ = 0.1894. Saving 1/(2κ) + A_X = c is an
   identity. The congruence is SUBEXP Lemma 1 with d | Y, gcd(a, b) = 1. Lemma 1 / near-miss is not needed in W. OK.
6. **Row J.** The counted member X supplies κ_X, and the jumper Y is the member Lemma U is applied to. Lemma U needs only
   1 < A < B. I re-proved U0–U4 and T1–T4 from the TREE5 text, and they hold. Pin: Z = Π₀ ≥ p₀/2 > e^{z_X S}/2 > 8𝐗L, and
   p₀ < q_j < A < R_k. So X_{≤Π₀} = f·m_{≤Π₀}, and Y_{≤Π₀} = t_{≤Π₀} = d_{≤Π₀} (T3). Corollary C′ and Lemma 7 at Π₀ give
   min(φ, π₀ − φ) ≥ π₀/2 − τ/2 − o(1) in each of the four f-cases (τ < π₀ + o(1) by U2). Credit ≥ log(d/t)/S + ½π₀ >
   ¾ℓ > ¾B_X. Saving: 1/(2κ_X) + ¾(κ_X − 2ε₁). OK.
7. **Row LL, Fact L.** Proved independently. If r_k(Y) ≤ B, then Y_{≤B} ≥ Y/(2e^{10S})^{k−1} ≥ x·e^{−(2+10k)S}/2^k > A.
   This uses only Lemma 1.0 (total mass L − 2S ≫ kS) and non-H. So κ_a ≥ κ_b − 2ε₁ − o(1) and vice versa, and
   ζ ≥ κ_X − 4ε₁ − o(1). (H1) holds via "Y light for W_X". The credit split on φ_X ≤ or > ζ/2 is correct, including
   φ_X > ζ (then the pin factor exceeds 1, which the credit absorbs because φ_Y ≥ φ_X). OK.
8. **Coverage/order.** Rows T → W(b) → W(a) → J(b) → J(a) → LL are deterministic yes/no tests. After both W rows fail,
   each member is a jumper or light for the other's window. J(X) needs only "not W(X)", which is tested earlier.
   Exhaustive. OK.
9. **Own certificate** (`ref_cert.py` → `ref_cert.out`, ALL PASS). It uses exact convex minimisation with a rational
   √ bracket (no AM–GM quoted), plus 200,000 monotone-split cells covering [1/(2c), 10] with fine cells around √(2/3).
   Margins: J +9.87e-6, LL +0.1895, WIN +0.1895, K1 +0.0753, plus the H, D, pin and H2 side conditions. The author's
   script re-runs byte-identical (exit 0).
10. **Hidden assumptions.** No θ ≤ 1 step: Lemma 1, Lemma 2, Lemma 3 and Lemma U are θ-free, and Lemma 4(a) is used at
    λ = 1. Strictness: WIN has a fixed positive minimum, and the rows are compared as ≥ c − o(1). No circularity: k is
    chosen after ε₁ and c, the o(1) depends on (k, ε₁, c) only, and x₀(k) is not claimed.

## Simulation (`ref_sim.py` → `ref_sim.out`; written independently of tree7_sim.py)

**Model.** Prime levels are integers in units of 10⁻⁴, with k_model = 3. Each member's body is replicated to mass ≥ 10
levels, so total mass ≥ 2 holds, as required. Lemma 1 is imposed at every cutoff, as a chain condition on
both members together. σ(a)σ(b) = 1 enters only through this, its level-scale consequence. Adversarial κ choices were:
near √(2/3), near 1/(2c), κ_a = κ_b ± few units, and supplier/sparse member pairs aimed at J and LL.

**Results.** 131,670 accepted configurations over 3 seeds: 1,574 T, 125,953 W, 861 J, 3,312 LL. **0 violations** of
coverage, (H1) margins, T1–T4 and U0, Y_{<p₀} = t, the Lemma 7 pin claim, the J credit, Fact L, Lemma 1 at ζ, or the LL
credit. Worst J − c = +2.5e-5 (structural bound with the model's ε₁ compensated); worst actual J = +8.9e-5.

**Controls.** At c = 1.2248 the J worst is −5.5e-5, as it must be. Mutations each produce violations: LL counting the
larger part (1,118), f := whole g in J (592), t := Y_{<q_j} (596). An earlier version raised 25 violations. They came from
equal model levels (p₀ and q_j at the same level) and from a seed granularity coarser than TOL. Both were model artefacts,
and they vanished once the model was fixed. No Fact L failure ever appeared.

## Cosmetic issues (no effect on the result)

- Count G proof, "since F ≤ Z ≤ e^{11S}". In row LL the pin factor f = X_{≤Z} can exceed Z. The bound actually used there
  is F ≤ 2e^{A_Y S} ≤ e^{11S}, which LL states. Count G should require F ≤ e^{11S} rather than imply F ≤ Z.
- §6 "margin +2.42·10⁻⁵" is the squared form. In saving units the margin is +9.87·10⁻⁶.

## Not checked

- Internals of the cited inputs: Estermann, the Ψ bound (CEP/Rankin), SUBEXP Lemma 1's proof, Theorem V's H-case sub-lemmas
  (FREE F′, SMOOTH Lemma 2, WINDOW Lemmas 4.1/4.2), and BASE Lemma 2(b) beyond reading.
- The author's brute_U7.py and tree7_sim.py were not re-run.
- §2 (Stage A), §8 (extremal analysis), §9 (conditional layer), §10.
- Explicit x₀.
