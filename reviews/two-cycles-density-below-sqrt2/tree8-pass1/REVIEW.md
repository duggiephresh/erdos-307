# REVIEW_TREE — adversarial referee of TREE8.md (Layers 0 and 1)

Independent adversarial referee report, 2026-11-29, on `TREE8.md` (with `certify_tree8.py` and its outputs, `brute_tree8.py`,
`tree8_sim.out` and the statement of Lemma C), on the base of TREE7, BASE Lemmas 1–4, 6, TREE5 Lemma U, TREE3 Cor. C′ and row 8a,
and Lemma 7.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Overall verdicts

- **Layer 0: c = 1.29099 proved (given BASE and its cited inputs).** No failing step found. Two wording repairs (R1, R2 below), neither changes a number.
- **Layer 1: c = 1.41420 proved given Lemma C.** The application of Lemma C checks out, including the four points the Lemma C referee raised.

## Per item

1. **Count G2 (§3, l.83–107): VERIFIED.** Pin 1 fixes (d, m) and restricts f₁ through Lemma 1(iv) at Z₁. Pin 2 fixes (d, m, f₁) and
   restricts f₂ at Z₂. The two pins restrict different variables, applied one after the other. Y_{≤Z₁} = f₁·m_{≤Z₁} because f₂'s primes and
   the r_i are above Z₁, and X_{≤Z_i} = d_{≤Z_i} is a function of d. The pinned boxes satisfy F₁F₂ < A² ≤ e^{2cS} ≤ e^{11S}. The congruence
   (mod d²), the cofactor saving (Lemma 4(a) at κ_Y) and the pins enter as independent factors. The δ lower bounds are properties of a
   non-empty class (as in TREE3 8a), not a second use of the pin. (H1) for d = X_{≤B_Y}: X is light for W_Y, so d < e^{A_Y S}, and
   A_Y = μ − 2ε₁ − z_Y ≤ μ − 4ε₁ by WIN applied to Y's window. Fact L is **not** used for (H1) (l.125). It is used only for
   μ ≤ κ_X + 2ε₁ (l.112). Re-derived Fact L in this direction: "X light for W_Y" gives κ_X ≥ B_Y − log2/S = μ − 2ε₁ − o(1). Correct.
2. **Lemma CJ (§4, l.117–151): VERIFIED.**
   - G₁ = min(2π, ζ) − τ: δ ≥ π − τ comes from Cor. C′ at Π₀ when p₀ ≤ Z. The edge 2Π₀ > Z is handled (l.133–135).
   - G₂: pin 1 is on p₀ at Q_j, and is omitted when 2Π₀ > Q_j (then ρ_j − π ≤ log4/S). Pin 2 is on q₁⋯q_j at Z, with 2Q₁ ≤ Z.
   - S1 closed form min(2ρ, ζ) − τ: re-derived in all four sub-cases of 2Q₁ ≤ Z. Also re-derived the 2Q₁ > Z case, using Lemma 1(ii) at Q₁ or at Z with Y_{≤Z} | tp₀.
   - Neither gain depends on the type.
   - Depth ≥ 2 is covered by (J2) + T′ alone: the certificate uses only the J2 closed form for j ≥ 2. Confirmed.
3. **Facts N, N′, (J2), (M2): VERIFIED.**
   - Proofs re-derived. "q₁ below the top" holds because Y_{≤q₁} = h₁q₁ < A².
   - Own exact brute force: `rbrute.py` → `rbrute.out`. It is an independent Lemma U implementation on real squarefree integers (primes < 3000, A ≤ 10⁷, wide and narrow windows). It found 29,002 jumpers (S1 1,167, M2 109, depth ≥ 2 27,726) and **0 violations** of U1–U4, q₁-below-top, the N′ structure, (J2), (M2) and the S1 ¾-bound.
   - Controls fail as they must: J2 with 6/7 fails 14,543 times; S1 with 5/6 fails 1,167 times; M2 with tp₀³ fails 107 times.
   - Mutation: p₀ := max Π violates (M2) 67 times.
   - Weakness: wide windows gave few jumpers.
4. **Row JL S1 (§4.1): VERIFIED.**
   - The branches are exhaustive: Fact L, then Fact N (μ < A_X or μ ≥ B_X − o(1)), then Fact N′ on μ < A_X.
   - Each bound holds on its whole branch with the same class parameters. Branch B: min(2ρ, ζ) ≥ μ − 4ε₁. Aii: τ ≥ z_X. Ai: ζ < B_X < 2ρ, f decreasing.
   - The ⅔T′ + ⅓CJ mixture is a convex combination of two valid lower bounds for the same refined class; the τ terms cancel.
   - Closed forms at κ = √(3/5):
     - J2 = B = 1/(2κ) + 5κ/6 → √(5/3).
     - Aii: 3/(4κ) + 5κ/4 ≥ 3c/2 ⇔ c ≤ √15/3 = √(5/3).
     - The equality point μ = κ, ρ = π = κ/2, τ = κ/6 is feasible and gives T′ = CJ = √(5/3) exactly. So the ceiling is genuine for this tree.
5. **Row JJ (§5): VERIFIED, with REPAIR R1.**
   - Re-derived τ_U + τ_V ≥ π_U from Lemma 1(ii) at p_U − 1.
   - The average gives (√2 + √(3/2))/2 − 7ε₁/4 for every type pair.
   - R1: l.179 says "U is a class datum via the boxes Π₀". That is false when p_U and p_V lie in the same dyadic box. Fix: add the 1-bit label "which gap prime is smaller" to the class data.
6. **Coverage (§6): VERIFIED.**
   - The four light/jumper combinations are exactly JL(b), JJ, JL(a), LL.
   - The windows are functions of the top boxes. Rows are tested in order and are mutually exclusive.
   - Class count: j ≤ c/(√2 − c − 2ε₁) + 1 in Layer 0. In Layer 1, j ≤ c/(2ε₁) + 1, which is still fixed, and J^vdC does not need Q-boxes anyway.
7. **Layer 1 row J (§7): VERIFIED given Lemma C.**
   - (C1) is checked for every d in 𝒟 with the specific shift q₁(d) = least prime ∈ (Π₀, 2Π₀]. This is not an "optimal" q₁. The bound is max(2Π₀, 2D′Π₀^{−1/2}) ≤ e^{(κ−3ε₁)S}, because π < A_X ≤ κ − 4ε₁ and the branch condition ℓ − π/2 ≤ κ − 4ε₁. The spare ε₁ absorbs the boxes' o(1).
   - Error term: per d it is ∏R·e^{−kε₁S}, with no 1/d factor. Summed over #𝒟 ≤ 2D′, times #m ≤ (𝐗x/∏R)e^{−KS}, this gives x·e^{−(K + kε₁ − ℓ)S}.
     - ∏R cancels exactly, so very large variables (level up to 10) do not matter.
     - ℓ ≤ log(A²)/S ≤ 2c < 3. D₀ is the only family summed with Lemma C.
     - K1c (kε₁ ≥ c + 3) points the right way and is sufficient.
   - Main term: K + ℓ ≥ K + κ − 2ε₁.
   - Complementary branch: T′ ≥ K + ℓ − π/2 > K + κ − 4ε₁.
   - κ > 2: T′ ≥ 1.75.
   - "WIN implied by LL": z_X ≥ 2ε₁ ⇔ c + 4ε₁ ≤ min(κ + 1/(2κ)) = √2. Proved.
   - "Every count gives exactly √2 on the equal-body configuration" (§8) is analysis and is **not proved**. The claim that Lemma C cannot lift LL is likewise not proved.
8. **Certificates: VERIFIED, with REPAIR R2 (rigour only).**
   - Reran both: byte-identical outputs, exit 0 (`rerun_L0.out`, `rerun_L1.out`).
   - Box bounds are rigorous on boxes: lower ends of K, B and 1/(2μ) are used correctly, and f is bounded via monotonicity. M2 takes the min over schemes on straddling boxes, which is valid. Infeasibility tests are correct, including Fact N on boxes. The whole κ range is covered.
   - R2: the S1 box certificates do not relax the case conditions for o(1). Only M2 has SL. My own certificate `rcert.py` relaxes **every** case condition and constraint by s = 10⁻⁹ and charges it. It also uses integer isqrt and G₁ alone on straddling M2 boxes.
   - `rcert_L0.out` ALL PASS: J2 +7.2e-6 (squared form), S1-B (κ, μ) +1.6e-9, S1-Aii +1.2e-8, S1-Ai +3.0e-5, M2 5-D +5.0e-5, JJ +0.028.
   - Control `rcert_L0_control.out` at c = 1.291: J2, S1-B and S1-Aii FAIL as they must.
   - `rcert_L1.out`: (c + 4ε₁)² ≤ 2 margin +2.7e-5, K1 +3.09, K1c +0.0858. At c = 1.41421 it FAILs.
   - K-conditions: L0 (k − 2)ε₁ = 1.299998 ≥ c. L1: (k − 2)ε₁ = 4.499998 and kε₁ = 4.5 ≥ c + 3.
9. **Attack: no counterexample.**
   - `rattack.py` (floats, analysis only): local search over the S1 and M2 regions with the full T′ credit and the best CJ gain.
   - Found nothing below target. M2's minimum found was 1.3093, which agrees with "JL-M2 > 1.30".
   - The local search is weak at the kinks of the max. The analytic equality point (item 4) is the true S1 minimum, √(5/3), and it is not below c.
   - No real 2-cycles are available, so explicit integer cycle constructions were not attempted.

## Repairs
- R1 (l.179): include the label "p_U < p_V" in the class data.
- R2 (§9): state that the S1 branch conditions carry o(1). They do not affect the result: re-certified with explicit slack (`rcert.py`).

## Not checked
- Lemma C itself.
- BASE, TREE7 and Lemma U internals (taken as base).
- Theorem V's H cases.
- tree8_sim.py internals (only its output was read; it is an abstract model, not evidence).
- §8 and §11 analyses.
- The δ-bounds of CJ and the JJ inequality: checked by derivation only, not by brute force (they need actual cycles).

## Files
rcert.py → rcert_L0.out, rcert_L0_control.out, rcert_L1.out; rbrute.py → rbrute.out; rattack.py → rattack.out;
rerun_L0.out, rerun_L1.out.
