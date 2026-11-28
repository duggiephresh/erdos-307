# Review of the sub-exponential density bound for 2-cycles (C61), two passes

Date 2026-11-28. Independent review of `two-cycles/SUBEXP.md`: Theorem, N(x) ≤ x·exp(−((1−2ε)/√6 + o(1))√(log x·log₂x)), hence the constant 1/√6. [W] is `two-cycles/WINDOW.md`.
Pass 1 reviewed a short sketch of the argument (a gap in the case analysis, two gaps in the incomplete-sum lemma, a citation to repair); the note was then written out in full with those fixes,
and pass 2 reviewed the written note line by line. Files in this directory: `check_lemmas.py`, `check_lemmas.out`, `check_weil.py`, `check_weil.out` (pass 1) and `check3.py`, `check3.out` (pass 2).

**Final verdict: VERIFIED** (after both passes; the written proof is complete modulo the cited inputs Estermann/Weil, Canfield–Erdős–Pomerance/Rankin, Mertens and Ufnarovski–Åhlander).

# Pass 1 (review of the sketch)

## Overall verdict on the sketch: GAP (fixable). No false step found. The constant 1/√6 is right.
- The outline is sound. the [W] "+1 per modulus" loss (the x·D₂/P term, which forced θ = 1/4) is replaced by a Weil error on k ≥ 3 prime variables. That raises θ to 1/3, so c = √(θ/2) = 1/√6 ≈ 0.408, against the [W] 0.354.
- **Case 1 is wrong as written**, but it can be repaired with tools already in the sketch (§3).
- There are two minor gaps in Lemma 2, both fixable (§2).
- What exists is a sketch. It should be written out as a full proof and refereed again before it is cited as a theorem.

## 1. Lemma 1 (Σ p_i⁻¹ ≡ C_d (mod d²)): VERIFIED
- **ℓ | a ⇒ ℓ ∤ m, ℓ ∤ u.** Correct, because gcd(a, b) = 1. This holds even without the cycle: for squarefree b, gcd(b, b′) = 1 (check (2b): 0 of 2000).
- **[W] Lemma 1.2 gives a ≡ ℓb (mod ℓ²).** Yes. Its only hypotheses are a = ℓM and a′ = b: (ℓM)′ = M + ℓM′ ≡ M (mod ℓ), so b ≡ a/ℓ (mod ℓ), so a ≡ ℓb (mod ℓ²). This is valid for every prime ℓ | a, including ℓ = 2 and ℓ = P⁺(a). [W] already uses exactly this in the proof of Lemma 1.3.
- **Both cycle relations are used, and both hold in a 2-cycle.** a′ = b gives the congruence. a = b′ = m′u + mu′ gives the expansion. Dividing by the unit mu gives m′/m + Σ p_i⁻¹ ≡ ℓ (mod ℓ²). CRT over the ℓ² then gives a unique C_d mod d², depending only on (m, d).
- **Cleaner form:** σ(b) ≡ ℓ (mod ℓ²) for every ℓ | a, then split σ(b) = σ(m) + σ(u). Lemma 1 is [W] Lemma 1.3 rewritten for k primes. It is not new mathematics.
- **Numerics.**
  - (ℓM)′ ≡ M (mod ℓ): 0 failures in 20,000 random M, including non-squarefree M.
  - The equivalence [b′ ≡ ℓb (mod ℓ²)] ⟺ [Σ p_i⁻¹ ≡ ℓ − m′m⁻¹ (mod ℓ²)]: 0 mismatches in 138,689 cases (random squarefree b = mu, ℓ | b′). The condition was true in 15,685 of them.
  - No 2-cycles are known, so this tests the algebra, not the cycle hypothesis. The cycle hypothesis enters only through Lemma 1.2, which is checked above.

## 2. Lemma 2 (Fourier + Parseval): VERIFIED with two fixable gaps
- **Incomplete sums, non-squarefree q₁.**
  - Estermann (1961) gives |K(a, b; q)| ≤ τ(q)·q^{1/2}·gcd(a, b, q)^{1/2} for **every** q, not only squarefree q. So completing the incomplete sum gives |Σ_{n∈I} e(h·n̄/q₁)| ≤ |I|·|c_{q₁}(h)|/q₁ + O(q₁^{1/2}τ(q₁)·log q₁) when (h, q₁) = 1. The precise citation is Estermann. I could not check the Korolev 2017 reference itself.
  - **The complete sum** is Σ_{(n,q₁)=1} e(hn̄/q₁) = c_{q₁}(h) = μ(q₁) for (h, q₁) = 1. So |·| ≤ 1. VERIFIED.
  - **GAP (minor).** S_i runs over (n, d) = 1, but the phase has period q₁ = d²/gcd(h, d²), which can miss primes of d. Then the coprimality condition is not periodic mod q₁. Möbius over the missing primes multiplies the error by 2^{ω(d)} = z^{o(1)}. This is harmless, because it is absorbed into z^ε.
  - **Numerics:** max |S|/bound = 0.40–0.89 over d ∈ {65, 77, 143, 210}, P up to 10⁴. The large-q₁ values have |S|/√q₁ ≤ 1.8.
- **Small/large split (q₁ ≤ z^{2/3−ε}).**
  - Small q₁: q₁^{3/2+o(1)} ≤ z^{1−3ε/2+o(1)} < P_i, so |S_i| ≤ 2P_i/q₁. Summed: (1/d²)·Σ_{q₁|d²} φ(q₁)·∏(2P_i/q₁) ≪ 2^k·∏P_i/d²·∏_{ℓ|d}(1 + O(ℓ^{1−k})) ≪_k ∏P_i/d². VERIFIED. This step needs only k ≥ 2.
  - Large q₁: q₁^{1/2+o(1)} ≤ D₂z^{o(1)}, and P_i/q₁ ≤ 2z^{2/3+ε} ≤ z^{1−ε} = D₂z^ε, using ε ≤ 1/6. So the L^∞ bound for S₃, …, S_k is VALID even though P_i/q₁ can be large.
- **Parseval.** Σ_h |S_i|² = d²·Σ_c N_c², where N_c = #{n : n̄ ≡ c} ≤ P_i/d² + 1. So (1/d²)·Σ_h |S_i|² ≤ P_i(P_i/d² + 1) = P_i + P_i²/d². VERIFIED, numerically in 5 cases too.
  - **GAP (presentation).** In the P_i > d² branch, Cauchy–Schwarz gives (D₂z^ε)^{k−2}·P₁P₂/d², not (D₂z^ε)^{k−2}·√(P₁P₂). That term is ≤ ∏P_i/d² because P_i ≥ z > D₂z^ε for i ≥ 3. So it folds into the main term and the stated bound for M is true. The step should say so.

## 3. Assembly
- **Case 1: GAP, fixable.**
  - [W] §§4–5, run with threshold Z, bounds the cycles with **min**(P⁺(a), P⁺(b)) > Z by x·L^{5/4}·log₃x·Z^{−1/4}. At Z = z^{4/3} that is x·z^{−1/3+o(1)}. VERIFIED for that subcase.
  - Case 1 is defined by **max** > Z, though. Take the mixed subcase, P⁺(b) > Z ≥ P⁺(a) with P⁺(a) ∈ (z, Z]. [W] then gives only ≍ x·z^{−1/4}, through Q = min(p, r). And if Theorem 2 picks b's divisor, a's largest prime is useless for Count 2.
  - **Fix.** Classify each member as one of three types:
    - L: it has a prime > Z;
    - M: P⁺ ≤ Z and it has ≥ k primes in (z, Z];
    - S: everything else.

    If either member is S, the Case 2 bound applies. Otherwise apply Theorem 2. The member that does **not** carry the divisor supplies the variables: Count 1/2 if it is L, giving x/Δ + x·D₂/P ≤ x·z^{−1/3−2ε}; Lemma 2 if it is M. Every combination gives ≪ x·z^{−1/3+ε}·(log x)^{O(k)}. The sketch's sentence "by the k = 1 bound of [W]" does not cover this.
- **Case 2: VERIFIED.**
  - Write n = s·q₁⋯q_j, with s z-smooth, j < k and q_i ∈ (z, Z]. Then Σ Ψ(Xx/(q₁⋯q_j), z) ≤ Σ_j (log(4/3) + o(1))^j·Xx·e^{−(1+o(1))u log u}.
  - The shift u → u − O(k) is o(u log u). The member determines the cycle, so a ≤ Xx is fine.
- **Case 3: VERIFIED with the fix above.**
  - Theorem 2 is applied with K = log(Xx)/log(2Δ²) ≍ u and 2XKΔ³ = D₂, so the a-window is (Δ, D₂]. The b-window (Δ, 2KΔ³] lies inside (Δ, D₂].
  - The symmetric case swaps roles correctly: for ℓ | b, b ≡ ℓa (mod ℓ²) by Lemma 1.2, so Σ r_i⁻¹ ≡ ℓ − m_a′/m_a. It uses m_a ≤ Xx/∏R_i and costs only a factor X.
  - **Main term:** Σ_m Σ_{d>Δ} ∏P_i/d² ≤ x/Δ.
  - **Error:** (x/∏P_i)·D₂·(D₂z^ε)^{k−2}·√(P₁P₂) ≤ x·z^{(1−2ε)(k−1)+ε(k−2)−(k−1)} = x·z^{−εk} ≤ x·z^{−1/3−ε}. Re-derived.
  - Δ ≍ (D₂/(XK))^{1/3} gives x/Δ = x·z^{−1/3+2ε/3+o(1)}. The (log z)^k boxes and k! orderings cost exp(O_k(log₂x)).
- **Balance: VERIFIED.**
  - log z = √((3/2)·L·log₂x) gives u log u = (1/2)√(2/3)·√(L log₂x) = (1/√6)·√(L log₂x), and (1/3)·log z = (1/√6)·√(L log₂x).
  - With ε → 0 slowly, c = 1/√6. This matches the [W] own optimality formula c = √(θ/2) at θ = 1/3.
  - θ = 1/3 is the ceiling of this method: Weil needs d ≤ D₂ < z ≈ P_i.

## 4. Novelty
- **Lemma 1.**
  - The mod-ℓ version is Bonfioli lem:anatomy (Lean: q | a′ ⟺ Σ p⁻¹ ≡ 0 (mod q)).
  - The mod-ℓ² coset structure is observed in prose.
  - The mod-d² cycle congruence is [W] Lemma 1.3. Writing it as σ(b) ≡ ℓ (mod ℓ²), split over k primes, is a reformulation and not a new result. I found no k-prime counting use of it in Bonfioli.
  - Bonfioli's rem:a9ceiling sets aside the Kloosterman literature, but only for his setting, where moduli are ≤ a power of log X. Here the moduli are powers of z, so the Kloosterman input is new to this project, not something Bonfioli ruled out.
- **The result.** It is a constant improvement, 0.354 → 0.408, in the same √(log x·log₂x) shape. Pollack, arXiv 2610.05661 (2026-10-05), proves x·exp(−(1/2 + o(1))·log x·log₃x/log₂x) for the analogous amicable problem. I took that from the [W] correction note and did not re-read it. That shape is far stronger.
- So the theorem is a correct-looking incremental step in a shape far weaker than Pollack 2026 (amicable). It is worth recording as a technique: Weil/Estermann removes the "+1" loss.

## Summary
| Part | Verdict |
|---|---|
| Lemma 1 | VERIFIED (Lemma 1.2 hypotheses suffice; algebra checked numerically; not new beyond [W] Lemma 1.3) |
| Lemma 2: Weil/Estermann, non-squarefree q₁; Ramanujan sum | VERIFIED (cite Estermann 1961); minor GAP: 2^{ω(d)} factor from (n, d) = 1 not periodic mod q₁, absorbed in z^ε |
| Lemma 2: split, L^∞, Parseval | VERIFIED; presentation GAP: P_i > d² branch gives P₁P₂/d², which folds into the main term |
| Case 1 | **GAP, fixable**: [W] needs min(P⁺) > Z; the mixed L/M subcases need the type L/M/S partition (the fix is in §3) |
| Case 2 | VERIFIED |
| Case 3 (incl. symmetric case, the m- and d-sums) | VERIFIED given the fix |
| Balance, c = 1/√6 | VERIFIED |
| Novelty | Incremental constant gain; Kloosterman input new to the project |

**the theorem: GAP (fixable). I expect it to stand with c = 1/√6 once Case 1 is rewritten with the L/M/S partition and Lemma 2 is written out in full.**


# Pass 2 (review of the written note)

## Overall verdict: VERIFIED (no gap found that affects the result). Cosmetic corrections are listed in §7.
For every fixed ε ∈ (0, 1/12], N(x) ≤ x·exp(−((1−2ε)/√6 + o_ε(1))·√(log x·log₂x)) follows from the written argument, and
so does the theorem. The only external inputs are Estermann/Weil [E], CEP/Rankin [Ψ], Mertens and Ufnarovski–Åhlander
(through [W]). None of the original papers was re-read; see §2 for what I could reach.

## 1. Lemma 1 (k-prime congruence via CRT): VERIFIED
- **Step 1.** Take ℓ | a. Then ℓ ∤ b, because gcd(a, b) = 1 ([W] Lemma 1.1).
- **Step 2.** [W] Lemma 1.2 gives (ℓM)′ = M + ℓM′. So b ≡ a/ℓ (mod ℓ), hence a ≡ ℓb (mod ℓ²).
- **Step 3.** a = b′ = b·σ(b) for squarefree b, so σ(b) ≡ ℓ (mod ℓ²).
- **Step 4.** σ is additive over the coprime split b = m·p₁⋯p_k. CRT over the coprime moduli ℓ² then gives a class
  C_d(m), which depends only on (m, d).
- **Symmetric case.** It is correct as written: b ≡ ℓa (mod ℓ²) and b = aσ(a). The same function C_d serves both cases.
- No restriction to ℓ ≠ 2 or ℓ ≠ P⁺ is needed, and none is used.
- For k = 1 this is exactly [W] Lemma 1.3.
- The algebra was already checked numerically in pass 1 (§1), so that check was not re-run.

## 2. Lemma 2 (incomplete Kloosterman sum, every q | d²): VERIFIED
- **Reduction to q₁ = q/gcd(h, q).**
  - (n, d) = 1 holds iff (n, q₁) = 1 and (n, d₂) = 1, where d₂ = d/rad(q₁).
  - Möbius over e | d₂ gives n = en′, and (n, q₁) = 1 iff (n′, q₁) = 1. The new phase h₁ē is a unit mod q₁.
  - This is the first referee's non-periodicity point, now fixed correctly.
- **Completion.**
  - The identity T = q₁⁻¹ Σ_t (Σ_{n∈J} e(−tn/q₁))·K(c, t; q₁) is correct, and the sign conventions match.
  - At t = 0, K(c, 0; q₁) = c_{q₁}(c) = μ(q₁) when (c, q₁) = 1, so the term is at most |J|/q₁.
  - For t ≢ 0, the geometric-sum bound is |Σ| ≤ 1/|sin πα| ≤ 1/(2‖α‖), and Σ_{t≠0} 1/(2‖t/q₁‖) ≤ q₁(1 + log q₁).
  - Hence |T| ≤ |J|/q₁ + c_E·τ(q₁)·q₁^{1/2}·(1 + log q₁). The case q₁ = 1 is trivial.
- **Assembly.**
  - Σ_{e|d₂}(P/e + 1)/q₁ ≤ τ(d₂)·P/q₁ + τ(d₂)/q₁.
  - Since c_E ≥ 1, 1/q₁ ≤ W′, so the 1/q₁ term folds into the doubled W.
  - τ(q₁) ≤ τ(q) and τ(d₂) ≤ τ(d). The τ(d) factor equals the first referee's 2^{ω(d)}.
- **[E] statement.**
  - I could not reach Estermann 1961 itself.
  - Secondary sources found by web search state |S(m,n;c)| ≤ τ(c)·(m,n,c)^{1/2}·c^{1/2}, attributed to IK Cor. 11.12, for general c.
  - arXiv 1612.05905 (Korolev) quotes IK Cor. 11.12 in the form √gcd(m,n,q)·q^{o(1)} for every q ≥ 1, with no restriction to prime powers.
  - A 2003 paper (Acta Univ. Sapientiae / ELTE) proves ≤ 2·(m,n,p^α)^{1/2}·p^{α/2} for odd prime powers.
  - The proof's robustness remark is correct: any c_E = τ(q)^{O(1)}, or even q^{o(1)} uniformly, changes only the o(1). It enters only through W* = D₂·z^{o(1)}.
  - So the exact constant is not load-bearing.
- **My numerics** (`check3.out`), with gcd(u, q) = 1, using K(u, v) = K(1, uv):
  - **2-powers 2⁹–2¹²:** max|K|/√q = 2.828 = 2√2. This is the known 2-adic constant, and it is below τ(q).
  - **Odd prime powers up to 3⁸, 5⁵, 7⁴, 11³, 13³:** max|K|/√q = 2.000.
  - **Mixed moduli up to 44100 = (2·3·5·7)²:** the worst ratio |K|/(τ(q)·√q) is 0.50. No violation; this extends the author's q ≤ 300 check.
- **Degenerate frequencies** (large gcd(h, d²), i.e. small q₁).
  - These fall into Lemma 3's small-q₁ branch. There each |S_i| ≤ 2τ(d)·P_i/q₁ is used in absolute value, and the sum Σ_{t|q} φ(t)·t^{−k} gives c_k(d) ≤ ζ(2).
  - No cancellation is assumed, so the possible vanishing of μ(q₁) is irrelevant.
  - Numerically, Lemma 2 holds at every h for d ∈ {30, 42, 66, 70, 105, 210} and P from 50 to 60000. The max ratio is 0.11, and it is attained at degenerate h (q₁ ≤ d).

## 3. Lemma 3 and Lemma 4: VERIFIED
- **Lemma 3.**
  - **Orthogonality.** The sign of e(−hC/q) is correct, and exactly φ(t) residues h have q₁(h) = t.
  - **Small branch.** Y·W(Y) ≤ min P_i gives W(q₁) ≤ P_i/q₁. The bound φ(t) ≤ t gives (2τ)^k·ΠP_i/q·Σ_{t|q} t^{1−k}, which is ≤ ζ(k−1) ≤ ζ(2) for k ≥ 3.
  - **Large branch.** For i ≥ 3 the L^∞ bound uses q₁ > Y and W increasing. For i = 1, 2, Cauchy–Schwarz and Parseval give Σ_c N_c² ≤ (P/q + 1)·P, hence √P + P/d.
  - **The P_i > d² branch.** It appears explicitly as the P_i/d terms. In (4.4) it becomes the 2/Δ term, multiplied by (4τ*W*/z)^{k−2} ≤ 1. So it is at most the order of the main term. The first referee's presentation gap is fixed.
  - **Numerics** (k = 3, exact max_C M by FFT for d ∈ {30, 42, 70}): far below the bound, and below the trivial ΠP/q. The bound is valid and lossy, as the author says.
- **Lemma 4.**
  - The decomposition n = s·q₁⋯q_j is correct. Every argument of Ψ is ≥ y/Z^{k−1}, and the sum of reciprocals is ≤ (Σ1/q)^j/j!.
- **Uniformity of [Ψ].**
  - u_w ≥ u − 4(k−1)/3, so u_w·log u_w = (1 + o(1))·u·log u. Also z = exp(√(1.5·L·log₂x)) ≫ (log x)².
  - This is inside the de Bruijn / CEP range (y ≥ (log x)^{1+δ}), and Rankin's method alone gives the upper bound there.
  - Mertens gives Σ_{z<q≤z^{4/3}} 1/q → log(4/3).

## 4. The L/M/S table: VERIFIED, complete
- The types are exhaustive and exclusive. If either member is S, the cycle lies in S_b ∪ S_a.
- Otherwise a has a prime > z > Δ, so [W] Theorem 2 applies.
  - Its K satisfies K ≤ K₀ because a ≤ Xx, and σ(b) ≤ X.
  - The b-window (Δ, 2KΔ³] lies inside (Δ, D₂] because X > 1.
- All 4 L/M pairs × 2 outcomes, checked one by one:

| b \ a | outcome "divisor of a" → variables from b | outcome "divisor of b" → variables from a |
|---|---|---|
| L, L | A_L (Count 1, p = P⁺(b) > Z) | B_L (Count 2, r = P⁺(a) > Z) |
| L, M (**the case that broke the original Case 1**) | A_L | B_M (k primes of a in (z, Z], congruence mod d², d \| b) |
| M, L | A_M | B_L |
| M, M | A_M | B_M |

- In every cell the variables come from the member **without** the divisor, and that member's type decides the count. Nothing uses max(P⁺) or min(P⁺).
- **[W] Lemma 4.1 hypotheses:** D₁ = Δ is an integer, Δ < D₂ (because D₂ ≥ 2Δ³), and real D₂ is allowed. The statement matches the [W] text.
- **Union bound.** The parameters are independent of the cycle, so overlaps only over-count.
- **A_M injectivity.** The data (P, m, p₁ < … < p_k) determine b. Since d | a, gcd(d, b) = 1, so the p_i and m are coprime to d.

## 5. Optimisation: VERIFIED
- **(3.1).**
  - D₂ = 2X·K₀·Δ³ ≤ 4X·z^{1−2ε}·L^{−2} ≤ z^{1−2ε}, and Y = Z/D₂ ≤ 2L³·z^{1/3+2ε}.
  - Y·W(Y) ≤ z^{1/2+3ε+o(1)} ≤ z^{3/4+o(1)} < z/2, using ε ≤ 1/12.
  - τ* and 3^{ω*} are exp(O(log z/log log z)), which is z^{o(1)}.
- **Error terms.**
  - 1/Y ≤ W*/P_i, so each factor is ≤ 4W*/z.
  - The d-sum gives 4D₂/z + 2/Δ, so the error is x·z^{−2ε(k−2)−2ε+o(1)} = x·z^{−2ε(k−1)+o(1)}.
  - k = ⌈1/(6ε)⌉ + 1 ≥ 3 gives 2ε(k−1) ≥ 1/3.
- **L-type term:** D₂/Z ≤ z^{−1/3−2ε}.
- **Main term:** 1/Δ ≤ 2L·z^{−(1−2ε)/3}.
- **Balance.** With log z = √(3/2)·√(L·log₂x):
  - u·log u = (1/(2√1.5) + o(1))·√(L·log₂x) = (1/√6)·√(L·log₂x);
  - (1/3)·log z = (√1.5/3)·√(L·log₂x) = (1/√6)·√(L·log₂x).
  - The binding term is z^{−(1−2ε)/3}, which gives (1−2ε)/√6. Letting ε ↓ 0 gives c = 1/√6.
- **My comparison.** The author's exponent 2ε(k−1) is a sharper bookkeeping than the sketch's εk. I re-derived it, and both choices work.

## 6. Credit and novelty: VERIFIED (one wording fix)
- **Credit.** The note builds on [W]; the first-pass findings are all incorporated, including the L/M/S partition.
- **First-pass findings, all implemented:**
  - the Estermann citation;
  - non-periodic coprimality, handled by Möbius and τ(d);
  - the P_i > d² branch;
  - the case analysis rewritten via L/M/S;
  - a conditional strengthening excluded and labelled open;
  - a full write-up;
  - the novelty note.
- **Novelty relative to Bonfioli, by topic.**
  - Mod-ℓ congruence: inside prop:close59, and lem:anatomy (Lean).
  - Mod-ℓ² cosets: observed in prose.
  - rem:whatcounting is only heuristic.
  - No result counts 2-cycles with Kloosterman/Estermann bounds. The k-prime Fourier/Parseval count is new relative to Bonfioli.
  - **Wording fix:** §7 says "there is no Kloosterman/Weil result". That is slightly inaccurate. prop:routeclosed works with inverse-phase sums e_r(t·u⁻¹) and Salié sums mod r. That result is heuristic/computational, on a different problem (the minus-layer density), with squarefree r, and it does no cycle count.
  - Suggested wording (adopted in the note): "no result applies Kloosterman/Estermann bounds to counting cycles; Kloosterman-type phases appear only in prop:routeclosed (heuristic, minus layer)."

## 7. Cosmetic corrections (none affects validity)
1. **Notation clash.** §4.2 "(log₂x + 2)" and §4.3 "log₂(Z/z) + 2" mean base-2 logarithms, but §0 defines log₂ = log log. Write log x/log 2 (adopted: the note writes lg). The counts stay ≤ 2L and ≤ log z, which are z^{o(1)} either way.
2. **[E] status line.** Add that IK Cor. 11.12 is confirmed through secondary quotation (general q; q^{o(1)} form), and that the 2-adic constant 2√2 < τ(2^j) was checked numerically up to 2¹².
3. **§7 Bonfioli wording,** as in §6 above (adopted).

## Summary
| Item | Verdict |
|---|---|
| Lemma 1 (CRT, k primes, both directions) | VERIFIED |
| Lemma 2 (all q \| d², completion, Ramanujan term, τ(d), degenerate h) | VERIFIED. [E] confirmed via secondary sources and numerics; the primary paper was not reached; the constant is not load-bearing |
| Lemma 3 (explicit constants, P_i > d² branch) | VERIFIED |
| Lemma 4 + [Ψ] uniformity | VERIFIED |
| L/M/S table (9 pairs × 2 outcomes; mixed L/M case) | VERIFIED, complete |
| Optimisation (z, Z, Δ, k, 2ε(k−1), (1−2ε)/√6) | VERIFIED |
| Credit | VERIFIED; the novelty sentence needs one wording fix |
| **Overall** | **VERIFIED.** the theorem stands, subject to the cited inputs [E], [Ψ] and UÅ |

Sources consulted (secondary): arXiv 1612.05905 (ar5iv), which quotes IK Cor. 11.12; ac.inf.elte.hu Vol. 22 (2003)
p. 151, odd prime powers. Not reached: Estermann 1961; the text of IK itself.
