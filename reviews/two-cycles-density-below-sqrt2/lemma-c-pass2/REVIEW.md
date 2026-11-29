# REVIEW_MAIN_LEMMA: adversarial referee report on LEMMA_C.md (Lemma C, the single-shift composite q-vdC count)

Second independent referee report, 2026-11-29, on `LEMMA_C.md` (with SUBEXP §§1–2). The first report was not consulted, and the
referee wrote their own scripts rather than reuse `lemma_test.py`. Line numbers (l.) refer to the version reviewed; section numbers are those of the
published note, in which the corrections listed here have been applied. Scripts (each run once, well under ten minutes):

- `r_local.py` → `r_local.out` (2 s): the local complete sums, **every** additive twist y via FFT, ℓ ≤ 211 (e = 1),
  ℓ ≤ 53 (e = 2, ℓ ∤ j), ℓ ≤ 37 (e = 2, ℓ ∥ j).
- `r_vdc.py` → `r_vdc.out` (95 s): (R), V2/V3 phase reduction, the per-shift bound on C_j, (E), (V) and the mutation, for
  d ∈ {105, 385, 1001, 1155, 2310, 4199}, every q₁ | d and every q′ | d².
- `r_count.py` → `r_count.out` (5 s): S(h) for all h mod d² and exact k = 3 counts for d = 7·11·13, 5·7·31, 7·11·17, with
  boxes above and below the single-shift threshold.

## 0. Verdict

**VERIFIED** (the lemma as stated is true and the proof is correct in substance), with four corrections. None changes the
statement, the saving ε₁, the margin 3ε₁ or the dependence on k:

1. **The cited Weil–Bombieri bound is misstated, and the misstated form is false.** The correct theorem gives exactly the
   constant 4√ℓ that the proof uses, so the local claim |K_ℓ| ≤ 4√ℓ still holds, with no room to spare in the constant.
   See §3.
2. In the e = 2, ℓ ∥ j subcase the inner Weil constant is 3√ℓ, not 2√ℓ. The result is still ≤ 4ℓ^{3/2} (§3).
3. **Small statement gap in Lemma C step 3.** Lemma C2 is stated for q′ > ⌊P_i^{1/2}⌋. Lemma C needs it for
   q′ > Y = ⌊(min P_i)^{1/2}⌋, and that range is wider for the larger boxes. The proof of C2 only uses
   q′ ≥ ½e^{4ε₁S}, which (C2) gives for every box. Fix: in C2, replace "q′(h) > Y" by "q′(h) > Y₀ for any Y₀ ≥ ½e^{4ε₁S}".
   No cost.
4. **The o(S) is real but very slow** (§6): η(x) ≍ λ/(ε₁ log S) relative to the saving. That is legitimate for an
   asymptotic theorem. At ε₁ ≈ 10⁻⁶ it means "x ≥ exp exp(10⁷-ish)". Say so if anyone reads the constant as effective.

I tried to break every step on the attack list. None broke. The r′ = 1 gap that an earlier referee found in a draft of
the lemma (step 4) is genuinely repaired (§4).

## 1. Classical theorems cited, and whether their hypotheses hold

| Theorem | Exact statement used here | Hypotheses | Hold? |
|---|---|---|---|
| **Estermann (1961)**, Mathematika 8, 83–86 | For all m ≥ 1: \|K(u, v; m)\| ≤ τ(m) m^{1/2} gcd(u, v, m)^{1/2} | none (any m, including non-squarefree) | yes. Used with gcd(a, q′) = 1. The y = 0 term is a Ramanujan sum c_{q′}(a) = μ(q′), of size ≤ 1. |
| **Bombieri (1966)**, Amer. J. Math. 88, Thm 5 (curve P¹, genus 0); equivalently Grothendieck–Ogg–Shafarevich for the Artin–Schreier sheaf ℒ_ψ(f) | If f ∈ F_ℓ(x) is not of the form h^ℓ − h + c over F̄_ℓ, with poles P₁…P_m on P¹ (∞ included) of orders d_i and D = Σd_i, then \|Σ_{x∈P¹(F_ℓ)∖poles} e(f(x)/ℓ)\| ≤ (D + m − 2)√ℓ | f is not Artin–Schreier-degenerate. This holds whenever some pole order is prime to ℓ. | yes: pole orders are 1 or 2 < ℓ for ℓ ≥ 3 |
| **Cochrane–Pinner (2006)**, JNT 116, the "deg/l*" form | (max(deg g, deg h) + l* − 2)√ℓ + δ, with **l* = number of distinct poles of f on P¹, including ∞ when deg g > deg h**, δ = 1 if deg g ≤ deg h, else 0 | the same | yes, **but LEMMA_C.md quotes l* as "distinct roots of Q", i.e. it omits the pole at ∞** |
| Elementary ℓ-adic stationary phase (Taylor to first order mod ℓ²) | Σ_{x mod ℓ²} e(F(x)/ℓ²) = ℓ Σ_{u mod ℓ, F′(u)≡0} e(F(u)/ℓ²) | F has ℓ-integral Taylor coefficients (unit denominators); ℓ odd | yes: the ℓ = 2 case is treated trivially |
| [M2] = SUBEXP Lemma 2 (previously refereed) | \|S(h)\| ≤ τ(d)(P/q′ + W(q′)) | — | used only for main-term frequencies; unchanged from SUBEXP |

The two shapes, under the correct theorem:
- f = b/(x(x+s)) + yx with s ≢ 0, b ≢ 0. If y ≢ 0: poles 0, −s, ∞, all of order 1. So D = 3, m = 3, and the bound is
  **4√ℓ**. If y ≡ 0: D = m = 2, the bound is 2√ℓ, plus 1 for the excluded point ∞, so 2√ℓ + 1.
  LEMMA_C.md's form gives (3 + 2 − 2)√ℓ = **3√ℓ**, which is **false**: `r_local.out` [A] finds 8 pairs (ℓ, b) with
  |K| > 3√ℓ + 1. The first is ℓ = 103, and the maximum is |K| = 3.354√ℓ at ℓ = 149, b = 45, y = 104. Its own test [1a]
  stopped at ℓ ≤ 43 and so missed this. The *claimed* bound 4√ℓ is never exceeded, and the theorem guarantees that.
- f = b/x² + yx. If y ≢ 0: poles 0 (order 2) and ∞ (order 1), D = 3, m = 2, bound **3√ℓ**. If y ≡ 0: √ℓ + 1.
  Measured maximum: 2.651√ℓ ([B]).

The author's remark "the constant is not load-bearing: any C^{ω}ℓ^{e/2} would do" is correct. So this error in the citation
does not hurt the lemma, but the quoted statement should be corrected.

## 2. Step-by-step

**(R) r′ ≤ d²/q₁. VERIFIED.** Take a prime ℓ | q₁ with ℓ ∤ q′. Then v_ℓ(d²/q′) = 2, so q′ ≤ d²g₁²/q₁² and
r′ ≤ d²g₁/q₁² ≤ d²/q₁. Checked for every (q₁, q′) of the six test d's: 0 violations. For g₁ = 1 we get r′ = q′ ≤ d²/q₁², and
the vdC step with step 1 is Weyl differencing for Kloosterman-type phases. Branch E covers small q′ in any case.

**V1 (vdC with step g₁). VERIFIED.** H = ⌊N/g₁⌋, the shifts jg₁ < N lie inside J, and u runs over ≤ N + (H − 1)g₁
integers. Cauchy–Schwarz gives (N + (H − 1)g₁)H^{−1}(C₀ + 2Σ|C_j|), and N ≥ g₁ ⇒ N/H ≤ 2g₁, so the factor is ≤ 3g₁.
The constant is correct.

**V2 (q₁-cancellation). VERIFIED.** a(overline{m+jg₁} − m̄) ≡ −ajg₁·overline{m(m+jg₁)} (mod q′), and g₁ | q′ ⇒ the phase
is −aj·overline{m(m+jg₁)}/r′. g₁ leaves the denominator and does not enter the numerator. Here is the case where ℓ | g₁ and
ℓ² | q′. Then v_ℓ(r′) = 1, s = jg₁/e′ ≡ 0 (mod ℓ), and the local shape is b/x² + yx. The coefficient b = −ajē′² is a unit at
ℓ iff ℓ ∤ j, so it is non-degenerate. This is handled correctly in V4 ("if ℓ | s").

**V3 (coprimality). VERIFIED.** rad q′ = rad r′ · g₁*: a prime ℓ | g₁ with ℓ ∥ q′ leaves r′, and one with ℓ² | q′ stays in r′.
The Möbius sum over e′ | g₁* is exact. `r_vdc.py` compares C_j computed directly with the reduced formula in **100,838**
shift cases (all q′ | d², including those with ℓ | g₁ and ℓ² | q′): **0 mismatches**.

**V4 (completion mod r′; local sums). VERIFIED** (with the citation correction of §1).
- Completion: (N′/r′ + 1 + log r′)·max_y|K(y)|. The N′/r′ term is present. Σ_{y≠0}1/(2‖y/r′‖) ≤ r′(1 + log r′) is correct.
- e = 1, ℓ ∤ j: ≤ 4√ℓ by Bombieri (§1). Measured maximum 3.354√ℓ (ℓ ≤ 211, every b and y).
- e = 1, ℓ | j: b ≡ 0, trivial bound ℓ = ℓ^{1/2}gcd(j, ℓ)^{1/2}.
- e = 2 forces ℓ ∤ g₁ (g₁ squarefree, g₁r′ | d²), so v_ℓ(s) = v_ℓ(j) = v_ℓ(b).
  - ℓ ∤ j: the critical-point polynomial y u²(u+s)² − b(2u+s) is non-zero mod ℓ and has degree ≤ 4, so |K| ≤ 4ℓ.
    **Measured 3.9991ℓ** (ℓ = 47, b = 288, y = 879). The bound is attained up to 2·10⁻⁴: it is sharp but proved by a root
    count, so it is safe. LEMMA's own sample (max 0.887) understated how tight it is.
  - ℓ ∥ j: K = 0 unless ℓ | y, and then K = ℓ·(a sum for b′/x² + y′x mod ℓ), which is ≤ ℓ·3√ℓ (not 2√ℓ as written) and so
    ≤ 4ℓ^{3/2}. Measured 2.121ℓ^{3/2}.
  - ℓ² | j: trivial bound ℓ² = ℓ·gcd(j, ℓ²)^{1/2}.
- ℓ = 2: |K| ≤ 2^e ≤ 4·2^{e/2}. Correct.

**V5 (sum over j). VERIFIED.** Σ_{j<H} gcd(j, r′)^{1/2} ≤ τ(r′)H, and g₁H ≤ N. Per-shift bound
|C_j| ≤ τ(g₁)(N/r′ + 2 + log r′)4^{ω(r′)}r′^{1/2}gcd(j, r′)^{1/2}: 0 violations, max ratio 0.944 (attained at r′ = 1, where C_j
is a sum of 1's, as it should be).

**(E) and (V) as stated. VERIFIED.** In 26,672 (d, q₁, q′, a, J) cases: (E) has 0 violations (max ratio 0.982), (V) has
0 violations (max ratio 0.120). **Mutation** (the draft's step 4: drop N r′^{−1/2}): 137 violations, all at r′ = 1 or small r′,
up to ratio 2.5. This reproduces the earlier referee's gap independently, and shows that the corrected (V) closes it.

## 3. Lemma C2 (pointwise on the S-scale)

- **Möbius truncation (attack point 5). VERIFIED.** (n, d) = 1 ⟺ (n, q′) = 1 and (n, d₂) = 1. Here e | d₂ is coprime to q′,
  so n̄ = ēm̄ and the coefficient h′ē stays a unit mod q′. The tail Σ_{e>G}(P/e + 1) ≤ τ(d)(P/G + 1) = τ(d)Pe^{−ε₁S} + τ(d),
  which saves exactly ε₁. For e ≤ G: N_e ≥ ½Pe^{−ε₁S}.
- **Branch E** (q′ ≤ N_e²e^{−4ε₁S}): N_e/q′ ≤ N_e/Y ≤ 2N_e e^{−4ε₁S} and τ(q′)q′^{1/2}log ≤ e^{o(S)}N_e e^{−2ε₁S}.
  Correct. Only q′ ≥ ½e^{4ε₁S} is used (see correction 3).
- **Branch V** (q′ > N_e²e^{−4ε₁S}): g₁ ≤ q₁ ≤ 2N_e e^{−2ε₁S}, using (C1) through N_e ≥ ½q₁e^{2ε₁S}. Then
  r′ ≥ q′/q₁ > ½N_e e^{−2ε₁S} ≥ ¼e^{5ε₁S}, and r′^{1/2} ≤ d/√q₁ ≤ 2N_e e^{−2ε₁S}. All three terms of (V)/N_e² are
  ≤ e^{o(S)}e^{−2ε₁S}, so |T_e| ≤ e^{o(S)}N_e e^{−ε₁S}. Correct. Every q′ falls into exactly one branch, and r′ = 1 can occur
  only in Branch E.

## 4. The repair of the r′ = 1 gap (attack point 4)

The repair is correct. The split is by the size of **q′**, not of r′: Branch V forces r′ ≥ ¼e^{5ε₁S}, so the completion
factor N r′^{−1/2} is ≤ N e^{−2ε₁S} wherever it is used. Every frequency with small r′ (including r′ = 1, q′ | q₁) has
q′ ≤ q₁r′ and lands in Branch E. There Estermann saves 2ε₁, and the main-term frequencies q′ ≤ Y are excluded from the claim.

"No doubling of k" is a reparametrisation, not a free gain. With margin μ and truncation G = e^{γS}, the saving is
min(γ, (μ − γ)/2), which is maximised at γ = μ/3 with saving μ/3. So margin 3ε₁ ↔ saving ε₁ is exactly the optimum.
The draft's "margin 2ε₁ → ¼ε₁" was a sub-optimal choice of G, not a different method. The price is a margin of 3ε₁ in the
admissibility rule instead of 2ε₁. At ε₁ = O(1/k) that is negligible in the levels. I agree with the author's accounting.

## 5. Lemma C (the count) and its assembly (attack point 7)

- Orthogonality mod d², and the count of h with q′(h) = t is φ(t). Correct.
- [M2] condition YW(Y) ≤ P: correct (P^{1/4} ≥ e^{2ε₁S} beats τ(d²)log P, with large P handled separately).
- Main term: |S_i| ≤ 2τ(d)P_i/q′ for q′ ≤ Y, giving a contribution ≤ (2τ(d))^k c_k(d)∏P_i/d². Correct, and uniform in C
  (the absolute value is taken).
- Error: d² frequencies × d^{−2} × ∏(e^{η₁S}P_ie^{−ε₁S}). **No Parseval** is used, so there is no exceptional pair of
  variables and no d^{−1}. Uniform in C, q₁ and d. The only gap is correction 3: C2 must be applied to the boxes with
  P_i > min P_j on the range Y < q′ ≤ ⌊P_i^{1/2}⌋. C2's proof covers that range unchanged.
- The requirement kε₁ ≥ c + λ_𝒟 belongs to the application (the sum over 𝒟), not to the lemma. The lemma delivers the error
  term ∏P_i e^{−kε₁S + o(S)} that this requirement assumes. I did not referee TREE8.md §7, which is where it is used.

## 6. ω(d) unrestricted (attack point 6)

All losses are explicit:
- the main term (2τ(d))^k c_k(d);
- per variable: τ(d) (Möbius over d₂), τ(q′)log q′ (Branch E), E^{1/2}(1 + log r′)^{1/2} = (τ(g₁)τ(r′)4^{ω(r′)})^{1/2}·O(S^{1/2})
  (Branch V);
- in total, e^{O(k·ω(d)) + O(k log S)}.

I find **no** 2^{ω} raised to a power growing with ω, no τ(d)^{2^k}, and no τ(d)^{k}·(something that is not O(k)). Each
loss is at most exponential in k·ω(d) with an absolute constant. Since d ≤ e^{λS} gives ω(d) ≤ (1 + o(1))λS/log(λS), the
loss is e^{O(kλS/log S)} = e^{o(S)} for fixed k and λ. **That is correct as an asymptotic statement.** Quantitatively, the
loss and the saving both scale with k: loss/saving ≈ C·λ/(ε₁ log S) with C ≈ 3. At ε₁ ≈ (c + 3)/k ≈ 10⁻⁶ and λ ≤ 3,
the loss is below the saving only once log S ≳ 10⁷, i.e. log log x ≳ 2·10⁷. This does not invalidate the asymptotic density
theorem. It does make it completely ineffective, which is also true of SUBEXP's version with its τ(d)^k.

## 7. Numerical test of the conclusion (attack point 8; `r_count.out`)

The test uses d = 7·11·13 (best q₁ = 91, threshold max(q₁, d/√q₁) = 105), d = 5·7·31 (q₁ = p₁·5 = 155, threshold 155) and
d = 7·11·17 (threshold 120). Boxes P = 8 … 2000 lie on both sides of the threshold and mostly below the Estermann threshold d.
- max over q′(h) > √P of |S(h)|/#n falls smoothly, roughly like P^{−1/2} (e.g. d = 1001: 0.41 at P = 100, 0.23 at P = 300,
  0.14 at P = 1000). No frequency with large reduced modulus shows anomalous size above the threshold.
- **Control 1** (main-term frequencies q′ ≤ Y): exactly 1.000 at every P. This shows that the test detects an absence of
  saving, and that the exclusion in C2(b) is necessary.
- **Control 2** (exponent-level method, constants dropped): it is non-trivial only above the threshold, at P = 300, 600
  (< d = 1001) for d = 1001 and from P ≈ 400 for the others, and it gives no saving (B0 = 1) at or below it. The single-shift
  method therefore beats Estermann in the window max(q₁, d/√q₁) < P < d, as claimed.
- With the full constants, the explicit chain is still trivial at these sizes (B ≈ 1.6–2.1). As expected, the τ·4^{ω}·log
  constants need far larger moduli. **The S-scale conclusion (e^{o(S)} factors) cannot be falsified numerically at any
  feasible size.** What the numerics test is every explicit inequality of C1, which all pass, together with the mutation
  that must fail and does.
- k = 3 counts: max_C|error|/∏#n falls from 7·10⁻² to 3·10⁻⁷ across the range. The main-term ratio max_C M/(∏#n/d²) tends
  to 1 for large P.

## 8. Summary of what to change in LEMMA_C.md

1. §0 [W]: cite Bombieri's (D + m − 2)√ℓ, or Cochrane–Pinner with l* including the pole at ∞. Shape 1 then gives 4√ℓ (not
   "3√ℓ + 1"), and shape 2 gives 3√ℓ. Record the counterexample ℓ = 149 to the quoted form.
2. V4, e = 2, ℓ ∥ j: replace ℓ(2√ℓ) by ℓ(3√ℓ).
3. C2: state it for q′ > Y₀ with any Y₀ ≥ ½e^{4ε₁S} (or Y₀ = ⌊(min_i P_i)^{1/2}⌋), so that Lemma C step 3 applies to every box.
4. §4 table: note that η(x) ≍ λ/(ε₁ log S), so the e^{o(S)} is ineffective at k = 4.5·10⁶.
