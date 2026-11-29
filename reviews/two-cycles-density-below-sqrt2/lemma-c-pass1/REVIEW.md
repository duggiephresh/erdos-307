# REVIEW of LEMMA_C.md (Lemma C, the single-shift counting lemma)

Independent adversarial referee report, 2026-11-29, on `LEMMA_C.md` (with `lemma_test.py`/`.out`, SUBEXP Lemmas 1–3 and BASE §2.3).
Scripts: `review_check.py` (parts local, vdc, shape, count) → `review_check_{local,vdc,shape,count}.out`, each under 20 s.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Overall verdict

**Lemma C is proved as stated, modulo one wording repair** (item 1b below: the threshold Y in Lemma C2 versus the Y
used in Lemma C step 3). The repair changes no constant or exponent. The proof also rests on two classical inputs taken
on trust: Estermann [E] and Weil/Bombieri [W]. I re-derived every step of C1 (R, E, V1–V5), C2 (steps 1–6) and C
(steps 1–4) and found no mathematical error. Numerically I found no counterexample and no structural blow-up: the
large-frequency part of the exact count sits at least 20× below the lemma's error term at every size I tested.

Two points about strength, not correctness:
- The error term ∏P_i·e^{−kε₁S} carries **no factor 1/d**, unlike BASE Lemma 3 (∏P_i·d^{−1}e^{−(k−2)ε₁S}). So, summed
  over a family of moduli, it costs the full family size: the condition is kε₁ ≥ c + λ_𝒟, not (k−2)ε₁ ≥ c.
  LEMMA_C.md §4 states this correctly.
- Lemma C is weaker than the trivial bound M ≤ ∏_{i≠i₀}P_i·(P_{i₀}/d² + 1) unless max_i P_i < e^{(kε₁ − o(1))S}. By (C2)
  that needs k > 8 at least. For k = 1, 2 the lemma is true but vacuous (item 1).

## Item 1: reduction to exponential sums. VERIFIED, with one REPAIRABLE wording gap (1b)

(a) The reduction is right. Orthogonality mod d² gives M = d^{−2}Σ_h e(−hC/d²)∏S_i(h) (l.142). q′(h) = d²/gcd(h, d²) | d²,
every prime of q′ appears to power 1 or 2, and exactly φ(t) residues h have q′(h) = t (h = (d²/t)u, u a unit mod t).
- **Small q′ (q′ ≤ Y).** h = 0 (t = 1), h = d²/2 (t = 2, multiplicity φ(2) = 1) and every other small reduced modulus fall
  into step 2 (l.146–148) with the right multiplicity. [M2] gives |S_i| ≤ 2τ(d)P_i/q′ once Y·W(Y) ≤ min P_i. Step 1 checks
  that condition, and the case P > e^{S²} is handled.
- **Main-term factor.** c_k(d) = Σ_{t|d²} t^{1−k} ≤ τ(d²) for every k ≥ 1. ✓
- **Large q′.** They are bounded by #h·max|∏S_i|/d² ≤ max_h ∏_i|S_i(h)|. This is exactly the product of the k pointwise
  bounds. No Parseval is used, correctly: Lemma C's error has no 1/d.
- **k = 1.** The lemma claims M ≤ e^{o(S)}P(d^{−2} + e^{−ε₁S}). The truth is M ≤ P/d² + 1, and (C2) gives Pe^{−ε₁S} ≥ e^{7ε₁S} ≥ 1.
  So the claim is TRUE and weaker than trivial.
- **k = 2.** The trivial bound is P₁(P₂/d² + 1). The lemma's error P₁P₂e^{−2ε₁S} is larger than P₁ by (C2). TRUE, vacuous.
  In general the lemma is non-trivial only when max P_i < e^{kε₁S}.

(b) **Gap (REPAIRABLE).** Lemma C step 3 (l.149–150) applies Lemma C2 to every variable i on all h with
q′(h) > Y := ⌊(min_j P_j)^{1/2}⌋. But C2 (l.105–107) is stated only for q′(h) > ⌊P_i^{1/2}⌋, with P_i the variable's own
box. If P_i > min P_j, the frequencies with ⌊(min P)^{1/2}⌋ < q′ ≤ ⌊P_i^{1/2}⌋ are not covered by C2 as written.

The proof of C2 uses q′ > Y only in step 4 (l.118–119), through N_e/q′ ≤ N_e/Y and Y ≥ ½e^{4ε₁S}. Exact repair text for
l.105: *"Let Y₀ ≥ ½e^{4ε₁S}. Then for every h with q′(h) > Y₀: |S(h)| ≤ e^{η₁(x)S}·P·e^{−ε₁S}."* In step 4 replace Y by Y₀.
In Lemma C step 3, take Y₀ := ⌊(min_j P_j)^{1/2}⌋, which is ≥ ½e^{4ε₁S} by (C2) for the smallest box. Nothing else changes.

## Item 2: the van der Corput step. VERIFIED

**V1 (l.47–52).**
- Every m ∈ J equals u + hg₁ for exactly H pairs, with u in a range of N + (H−1)g₁ integers.
- Cauchy–Schwarz then gives |ΣF|² ≤ ((N + (H−1)g₁)/H)·(N + 2Σ_{j≥1}|C_j|).
- The j = 0 term is ≤ HN, (H − |j|) ≤ H, and C_{−j} = conj C_j.
- H = ⌊N/g₁⌋ ≥ N/(2g₁) when N ≥ g₁, so the prefactor is ≤ 3g₁. ✓
- Numerically: the exact V1 inequality has max ratio 0.500, attained at H = 1 where it is trivially tight. The rounded form
  has max 0.250, over 10,094 cases with adversarially chosen a (`review_check_vdc.out`).

**V2 (l.54–58).** The phase identity is right. A frequency −ajg₁ū/q′ equals −ajū/r′, and an inverse mod q′ reduces to the
inverse mod r′.

**V3 (l.60–64).** Shape of the moduli:
- rad q′ = rad r′·g₁*. A prime ℓ | q′ with ℓ ∤ r′ has v_ℓ(q′) = v_ℓ(g₁) = 1.
- The Möbius step over e′ | g₁* is correct, with s = jg₁/e′ an integer and e′ a unit mod r′. ℓ | b ⟺ ℓ | j for ℓ | r′. ✓

**Your case ℓ | g₁ with ℓ² | q′.** Then ℓ ∥ r′ and ℓ ∤ g₁*, so ℓ ∤ e′. Hence ℓ | s always, and the local phase is
b x̄²/ℓ + yx/ℓ. This is the "ℓ | s" branch of V4 (quadratic Gauss/Salié shape), bound ≤ 2√ℓ. ✓

**Re-chosen per q′.** The shift is not fixed globally: g₁ = gcd(q₁, q′) is chosen per frequency. Only two facts enter C2:
- g₁ ≤ q₁, and
- (R) r′ ≤ d²/q₁, which holds for every q′ | d² (proof l.40–41 re-derived; e.g. q′ = ℓ₁²ℓ₂ with ℓ₁ | q₁, ℓ₂ ∤ q₁ gives
  g₁ = ℓ₁, r′ = ℓ₁ℓ₂).

So (C1), stated in d and q₁ only, suffices uniformly.

**Size rule from first principles.** (V) gives |T|²/N² ≲ g₁/N + r′^{−1/2} + r′^{1/2}/N, using g₁ ≤ q₁ and r′^{1/2} ≤ d/√q₁.
A saving e^{−2ε₁S} in |T|² therefore needs N ≥ max(q₁, d/√q₁)e^{2ε₁S} and r′ ≥ e^{4ε₁S}.
- (C1) supplies e^{3ε₁S}. One ε₁ is lost to the truncation e ≤ G = e^{ε₁S}, which leaves N_e ≥ ½max(·)e^{2ε₁S}. ✓
- r′ ≥ e^{4ε₁S} in Branch V follows from q′ > N_e²e^{−4ε₁S} and q₁ ≤ 2N_e e^{−2ε₁S}, giving r′ ≥ ½N_e e^{−2ε₁S} ≥ ¼e^{5ε₁S}. ✓
- Small r′ (including r′ = 1, q′ | q₁) is forced into Branch E, where Estermann is applied to q′ ≤ N_e²e^{−4ε₁S}. ✓
- The completion factor N r′^{−1/2} is kept. Its omission is correctly identified as false (their mutation test; my V5 check
  at r′ = 1 attains ratio 0.38, i.e. C_j are full sums of 1's).

## Item 3: local bounds. VERIFIED (inputs [W], [E] on trust)

**V4 completion (l.66–69).** φ has period r′, and |Σ_{J′}φ| ≤ (N′/r′ + 1 + log r′)·max_y|K(y)|. The CRT factorization
with twisted coefficients b_ℓ = bc_ℓ, y_ℓ = yc_ℓ is correct.

**Local cases.**

| case | bound | checked |
|---|---|---|
| ℓ = 2 | trivial | ✓ |
| e = 1, ℓ ∤ j | (deg + l* − 2)√ℓ + δ ≤ 3√ℓ (ℓ ∤ s) or ≤ 2√ℓ, √ℓ + 1 (ℓ \| s) | degree count re-done ✓ |
| non-degeneracy | pole of order 1 or 2 < ℓ for ℓ ≥ 3 | ✓ |
| e = 1, ℓ \| j | trivial | ✓ |
| e = 2 | ℓ ∤ g₁e′ since g₁r′ \| d², so v_ℓ(s) = v_ℓ(j) = v_ℓ(b) | ✓ |
| e = 2, stationary phase | F(u + ℓv) ≡ F(u) + ℓvF′(u) mod ℓ² for unit denominators; K_ℓ = ℓ·Σ_{F′(u)≡0} e(F(u)/ℓ²) | ✓ |
| e = 2, ℓ ∤ j | F′ ≡ 0 is a nonzero polynomial of degree ≤ 4 (y ≢ 0: leading coefficient y; y ≡ 0: b(2u + s), ℓ ≥ 3), so ≤ 4ℓ | ✓ |
| e = 2, ℓ ∥ j | the u-phase b′ū²/ℓ; the v-sum forces ℓ \| y; then ℓ·2√ℓ | ✓ |
| e = 2, ℓ² \| j | trivial | ✓ |

**Numerics** (`review_check_local.out`, FFT over y, independent code):
- e = 1, all ℓ ≤ 61 and all (b, s, y): 966,291 sums. The needed constant is max|K|/(√ℓ·gcd^{1/2}) = 2.905 (ℓ = 61).
  This is consistent with the degree-3 Weil bound 3√ℓ and below the claimed 4.
- e = 2, all ℓ ≤ 17, all (b, s) with v(b) = v(s): 27,168,326 sums. The needed constant is 2.000 (claim 4).

**V5 (l.87–91).** Σ_{e′} gives τ(g₁), and Σ_{j<H} gcd(j, r′)^{1/2} ≤ τ(r′)H. ✓ Numerically, the per-shift V5 bound has max
ratio 0.380 over 35,894 shifts, and the final (V) has max 0.015 with 0 violations.

**ω-dependence.**
- Per variable, the losses are E = τ(g₁)τ(r′)4^{ω(r′)} ≤ 24^{ω(d)}, the Möbius sums Σ_{e|d₂}, Σ_{e′|g₁*} ≤ τ(d), and
  (1 + log q′) ≤ 1 + 2λS.
- All of these enter additively (sums of τ(d) terms) or as a fixed power. None is raised to a power that grows with ω.
- The k-fold product gives e^{O(kω(d)) + O(k log S)}, with ω(d) ≤ (1 + o(1))λS/log S. This is e^{o(S)} for fixed k. ✓

## Item 4: margins and extremes. VERIFIED

- **Margin.** 3ε₁ in (C1) splits as ε₁ (truncation at G) + 2ε₁ (Branch E/V split at q′ = N_e²e^{−4ε₁S}). The saving is
  exactly ε₁ per variable. ✓
- **(C2).** It is used for Pe^{−ε₁S} ≥ 2, Y ≥ ½e^{4ε₁S}, r′ ≥ e^{4ε₁S} and τ(d) ≤ Pe^{−ε₁S}. ✓
- **"No doubling of k".** It holds relative to margin 2ε₁ with saving ε₁/2. Measured against the margin, the saving is
  margin/3. Any application must carry the 3ε₁ margin in its level inequalities; the application in TREE8.md is
  outside this report.
- **q₁ = 1.** Then g₁ = 1, r′ = q′, and (C1) is P ≥ d·e^{3ε₁S}. ✓
- **q₁ = d.** Then g₁ = rad q′, r′ = ∏_{ℓ²|q′}ℓ ≤ d, and (C1) is P ≥ d·e^{3ε₁S}. ✓
- **Best choice.** q₁ = d^{2/3} gives P ≥ d^{2/3}e^{3ε₁S}. This presupposes that d has a divisor at that level; for d with
  few large primes the admissible q₁ is constrained (§4's "best q₁" row is conditional on existence).

## Item 5: numerical attack. No counterexample; tests judged

**Exponential sums** (`review_check_shape.out`). I computed sup|S(h)|/#n over ALL h mod d² with q′(h) > ⌊P^{1/2}⌋, exactly by
FFT, for 10 moduli d (2–5 primes, primes ≤ 43, d² up to 5.9·10⁶) and P/Q ∈ {¼, …, 8}, where Q = min_{q₁|d}max(q₁, d/√q₁).
- At P = Q the sup ranges over 0.24–0.85. It is largest for d with tiny primes (105, 2310), where #n is small.
- The sup decays smoothly with P, roughly like (log d²/#n)^{1/2}, i.e. the size of a random sum.
- There is no jump at P = Q and no growth above it.
- Below threshold (P = Q/4) it is still < 1 for d with large primes. Cancellation persists numerically, as LEMMA_C.md also notes.

**Counts** (`review_check_count.out`). I computed exact max_C M_d(C; P, …, P) for k = 2, 3, 4 by FFT convolution, for 9 moduli.
- I also computed ERR := max_C|M − M_small|/#n^k, the large-q′ part, against the lemma's shape (Q/P)^{k/3}.
- ERR is 20× (d = 105, P = Q/2, k = 2) to 10⁷× below (Q/P)^{k/3} in every row, and it decreases with P faster than (Q/P)^{k/3}.
- The ratio d²·max_C M/#n^k, compared with how the primes grow (k = 4, P = 2Q):

  | d | 143 | 323 | 899 | 1763 | 105 | 385 | 1001 | 1155 | 2310 |
  |---|---|---|---|---|---|---|---|---|---|
  | ratio | 1.65 | 1.44 | 1.23 | 1.25 | 7.5 | 3.2 | 2.2 | 5.3 | 32 |

  The large values for 105, 1155 and 2310 come from M_small (small-q′ main-term frequencies built from tiny primes 2, 3, 5),
  which the lemma bounds by (2τ(d))^k c_k(d). ERR is tiny there too.
- No blow-up like a power of d/P was seen.

**The authors' tests** (`lemma_test.py`):
- [1]–[4] genuinely test the pieces of C1: local sums, phase identity, (R), and (E)/(V) with explicit constants. The
  mutation test is a valid control.
- [5] is an illustration only, with no pass criterion except the h = q/2 control.
- [6] is vacuous: the bound is 10⁴–10⁵× the count, which checks the assembly arithmetic only.
- V1 and V5 are not tested separately; (V) has slack 0.015. I tested both separately, as above.
- None of their tests probes the threshold shape; my shape and count parts do.

## Item 6: uniformity in ω and the k-condition. VERIFIED (application not checked)

- **Uniform in ω and q₁.** Lemma C is pointwise in d, uniform in C and in q₁ (any divisor, which may depend on d or on the
  class), and the losses are e^{O(kS/log S)}. Moduli with unboundedly many small primes and q₁ a product of many of them are
  fine for fixed k.
- **Summing over a family.** Over 𝒟 with |𝒟| ≤ e^{(λ_𝒟+o(1))S}:
  Σ_d M_d ≤ e^{o(S)}∏P·(Σ_d d^{−2} + |𝒟|e^{−kε₁S}).
  The error, times the ≤ x/∏P cofactors, is x·e^{−(kε₁ − λ_𝒟 + s_cof − o(1))S}. So a target saving c needs
  kε₁ ≥ c + λ_𝒟 − s_cof. The direction is right, and "c" is the target saving exponent.
- **Not checked.** The value λ_𝒟 ≤ 3 and (K1c) in TREE8 Layer 1, since TREE8.md is out of scope.

## Line-by-line notes (minor, none load-bearing)

- l.105 / l.149: the Y mismatch (item 1b, repair above).
- l.27: "max ratio 0.596" is their e = 1 range ℓ ≤ 43. Up to ℓ = 61 the ratio to 4√ℓ is 0.726, approaching 3/4 (degree-3 Weil).
  The bound still holds.
- l.111: ω(d) ≤ 2λS/log S is true with room (actually (1 + o(1))λS/log S).
- l.163–166 (§4 table, "best q₁"): conditional on d having a divisor at level ⅔ lev d; not part of Lemma C.

## What I did not check / took on trust

- **[E] Estermann.** |K(u, v; m)| ≤ τ(m)m^{1/2}gcd(u, v, m)^{1/2}, used with gcd(u, m) = 1 in the completion step (E) and in
  Branch E. Taken from the verified base (SUBEXP §1). The use matches.
- **[W] Bombieri/Weil, in the Cochrane–Pinner (JNT 116, 2006) form.**
  - Statement: for prime ℓ and f = P/Q ∈ F_ℓ(x) not of the form u^ℓ − u + c,
    |Σ_{Q(x)≠0} e(f(x)/ℓ)| ≤ (max(deg P, deg Q) + l* − 2)√ℓ + δ.
  - It is used for f = b/(x(x+s)) + yx and f = b/x² + yx with ℓ ≥ 3, ℓ ∤ b. The use matches.
  - Not re-read from the source (no network). Numerically consistent for all ℓ ≤ 61, and any C^{ω} constant would do.
- **[M2]** (= SUBEXP Lemma 2). I re-read its proof in SUBEXP as the verified base; not re-refereed.
- TREE8.md (the application, λ_𝒟, (K1c)), LEMMA_C.md §4 item "Moduli arising in the tree", and §5 (factorized and
  double-A versions, explicitly not used) were not checked.
- The numerics are at tiny sizes. They cannot see e^{o(S)} constants, so they test structure only.
