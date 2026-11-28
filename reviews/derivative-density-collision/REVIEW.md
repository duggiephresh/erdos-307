# Review of claims C48–C51: collision bounds for the derivative-density asymptotic (`derivative-density/collision/NOTES.md`)

Date 2026-11-28. Independent and read-only. Scope: the five claims of the note. The numerics were re-run with an independent script (not kept
here). Theorem 1, Theorem B and the EXTEND ranges are taken as given; neither the note nor this review re-proves them.

| # | claim | verdict |
|---|---|---|
| 1 | (E) is false (Prop. F) | **VERIFIED** |
| 2 | (E′) repair, Theorem E′ | **VERIFIED** (conditional, as stated: needs (E′_η) and Theorem B, whose Halász step is still SKETCH) |
| 3 | Theorem R | **VERIFIED** for μ²(m′)=1. Rests on Cochrane–Zheng otherwise (cited, not checked). One harmless misstatement in Lemma 0 |
| 4 | Theorem C | **GAP**: (SK²) is stated for squarefree q, but the full-family conclusion (θ₀ = 1/5, the S/X bracket) needs it for every q = m′ |
| 5 | kills (m = ab; diagonal dominance) | **VERIFIED** (m = ab). The diagonal-dominance kill is a correct assessment, not a theorem; its literature claim was not checked |

## 1. Proposition F: VERIFIED
- **Admissibility.** k = ⌈(1−θ)/θ⌉ gives (1−θ)(k+1)/k ≤ 1, so y^{k+1} ≪ X and L₀/2 > 2y > P⁺(m). Also mp ≤ X, and
  m ≤ (2y)^k ≤ X^{1−θ} for c_k small. L₀ ≍ X^θ, so p > X^θ and M > X^{1/2} (θ < 1/2). The m are squarefree. So the
  subfamily lies inside the long-axis family.
- **Counts.**
  - σ(m) = Σ1/ℓ ∈ [k/(2y), k/y], so m′ ≍ kM/y.
  - (2y)^k L₀ = X, so z ≤ kX/y + (2y)^k ≪ X/y.
  - D ≍ (y/log y)^k · L₀/log L₀ ≍ X/(log X)^{k+1}.
- **Pigeonhole.** The number of distinct values is at most max z, so E ≥ D²/max z ≫ Xy(log X)^{−2k−2}.
  - The exponent bound holds: (1−θ)/k ≥ θ(1−θ) ⇔ k ≤ 1/θ, which is true since ⌈1/θ⌉ − 1 ≤ 1/θ.
  - The family spans ≤ k dyadic blocks. Cauchy–Schwarz gives one block with E_M ≥ k^{−2}·total, and the full-family
    R only increases E.
- **The weaker bound also fails.** X^{1−ε}L^{1/2} < X^{1+θ(1−θ)} iff θ < 1/2.
- **Numerics.** Reproduced independently at θ = 0.4: E/D = 1.80, 2.24, **2.7957**, 3.71 at X = 10^8 … 10^11. The
  10^10 value matches run_F.txt exactly. 10^12 (5.26) was not re-run because of memory.
- **Caveat on the numerics.** At these sizes D/max z ≈ 0.03–0.11 < 1, so the pigeonhole bound is not yet binding, and
  E/X is roughly flat (4.2→4.8·10⁻⁴). The numerics show a growing excess of collisions, but they do not *witness* the
  polynomial excess. The proof is what carries the claim, and it is rigorous.

## 2. Theorem E′: VERIFIED (conditional)
- **Proof steps.**
  - |{z ~ Z : s² | z, s ~ S}| ≪ Z/S.
  - Cauchy–Schwarz on z ~ Z gives (Z/S)^{1/2}X^{η/2}(D + D²/Z)^{1/2} ≤ X^{η/2}((ZD/S)^{1/2} + D S^{−1/2}).
  - With Z ≤ X^{1+o(1)}, D ≤ X, S ≥ L^{1/2−ε} ≥ X^{θ/2−ε} and O(log³X) dyadic (M, S, Z), the tail is
    ≪ X^{1+η/2−θ/4+o(1)}, which is o(X) for θ > 2η. Correct.
- **Consistency with Prop. F.** That family has Z ≍ X/y and D²/Z ≍ Xy/polylog, the same order as the pigeonhole
  lower bound. So (E′) is not contradicted.
- **(E′) is a hypothesis, not evidence.**
  - Run_G bins by σ with Z = the z-range of the bin, not dyadic z. It shows off-diagonal/(D²/Z) up to 75, absorbed by
    X^η at these sizes only.
  - A family whose values fill only a thin subset of [Z, 2Z] (for example a fixed residue class to a large modulus)
    would break (E′). No such family is known, but nothing rules one out.
  - "Full asymptotic" also inherits Theorem B's SKETCH status.

## 3. Theorem R: VERIFIED (squarefree m′); mod Cochrane–Zheng otherwise
- **Gcd handling.** The completion bound |𝒦_m(h)| ≪ (S/q+1)q^{1/2+2ε}(h,q)^{1/2} is right, including g = (h,q) > 1.
  The mod-g factor is a Ramanujan sum, and an incomplete sum of period q/g gives (Sg/q+1)(q/g)^{1/2} ≤
  (S/q+1)(gq)^{1/2}. Σ_{|h|≤H}(h,q)^{1/2} ≪ Hτ(q) is correct.
- **(S/q+1)q^{1/2} ≪ P^{1−δ/2}.** This follows from S ≪ (qP)^{1/2} and q ≤ (2P)^{2−δ}. The sum over m ≤ X/P gives
  X P^{−δ/4}. (s, q) = 1 holds automatically, since gcd(m, m′) = 1 for squarefree m.
- **Lemma 0 misstatement (harmless).** It says Y/q ≤ x + 1. In fact Y/q = x + 1/σ(m) ≤ x + P⁺(m) < 2x, because
  σ(m) ≥ 1/P⁺(m) and P⁺(m) < p ≤ x. The h = 0 term is still ≪ x/S. This also covers the small-σ(m) case that breaks
  (E). Fix the line.
- **Limits.**
  - n′ = nσ(n) ≥ n/P⁺(n) and n′ < 2qp ≤ 2p^{3−δ} give P⁺(n) ≥ n^{1/(4−δ)}, so P⁺(n) ≥ n^{1/4} is correct.
  - Below u = 1/3, σ(m) ≤ X^{3u−1} forces every prime factor of m ≥ X^{1−3u}, i.e. rough m, with relative density
    ≍ 1/log X. Correct.
  - The 0.2–0.5 subfamily shares in run_R are finite-size, since X^{1−3u} is tiny at 2·10^7.
- **Not checked.** The prime-power complete-sum bound (Cochrane–Zheng) and the Theorem 1 small/medium-d ranges on
  p-blocks (P, 2P].

## 4. Theorem C: GAP
- **The squarefree arguments are sound.**
  - Trivial tail when q ≤ x^{1−2δ}.
  - Otherwise ≤ 3x^δ pieces of length ≤ q.
  - (I) needs S ≤ L²X^{−10ε}. (II) uses (0.2) and Σ_{m~M}σ(m) ≪ M, and needs S ≥ M^{1/2}X^{2ε}.
  - The two ranges cover iff 2θ > (1−θ)/2, i.e. θ > 1/5.
  - The gcd step ("only shortens the count") is loosely argued, but it does close. Large g = (h,q) costs
    X^ε S q^{−1/2}g^{−1/2} ≤ X^ε x^{δ/2}S^{1/2}, using S ≤ 2qx^δ.
  - Bracket arithmetic checked: ρ(5) = 3.547·10⁻⁴; 0.428250(1−ρ(5)) = 0.42810; +(6/π²)ρ(5) gives 0.42831–0.42832.
- **The gap.**
  - the proof states (SK²) "for every q ≥ 1", then says to state it for squarefree q and apply it only on μ²(m′) = 1.
  - the note states it for squarefree q only.
  - Either way, the m with m′ not squarefree (a positive proportion) are not covered, so "θ₀ = 1/5 for Theorem A's
    asymptotic" and "S/X ∈ [0.42810, 0.42832]" do not follow as written.
- **Repair: either**
  - (a) state (SK²) for all q (a stronger and less standard conjecture), **or**
  - (b) restrict Theorem C to μ²(m′) = 1, cover the rest by Theorem A′/A (θ > 11/36 or 1/3), and recompute the
    bracket with the weaker cutoff on that part.
- Precision is otherwise fine: (a, q) = 1, |I| ≤ q, coprimality (s, q) = 1, and ε-uniformity are all stated.

## 5. Kills: VERIFIED
- **m = ab (a < b < p).** q = a + b < 2b < 2p ≤ 2x, so q ≤ x^{2−δ} and the pair sits in the per-modulus range of
  Theorem A (and of Theorem R).
  - n < p³ gives P⁺(n) > n^{1/3}.
  - Pedantic note: this is P⁺ > n^{1/3}, not the global stratum P⁺ > X^{1/3}. The per-m range is what matters.
- **Diagonal dominance.** "Pairs with a solution" = E − D, so proving it is the energy bound itself. The circularity
  remark is correct.
  - The claim "known L^{1+ε}, needed L^{1−δ}" for the multilinear-surface count is unsourced and was not checked.

## Must the naive collision reduction be restated? YES
1. **(E) is false.** Prop. F gives E_M ≥ X^{1+θ(1−θ)−o(1)}.
2. **The general form is vacuous where it would help.**
   - The implication "E_M ≪ X^{1+η} ⇒ θ₀ = 2η" has, at θ = 2η, the lower bound E_M ≥ X^{1+2η(1−2η)} > X^{1+η} for every
     η < 1/4.
   - For η ≥ 1/4 it gives θ₀ = 1/2, which is worse than 1/3.
   - So the implication is logically valid, but its hypothesis is false in every range where it would help.
3. **What to use instead.**
   - Take (E′_η) as the hypothesis (Theorem E′).
   - Numerical checks of (E) near X = 10⁸ sit below the range where the counterexample m appear, so "(E) holds numerically" must not be stated.
   - Any bound of the type E_M ≪ X + M²L/Q must allow Q ≍ kM/y, not Q ≍ M.
4. **What stands.** The headline verdict (θ₀ = 1/3; 11/36 on μ²(m′) = 1) is unaffected.
