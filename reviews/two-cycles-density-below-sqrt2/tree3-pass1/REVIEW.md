# TREE3 referee report (independent, adversarial), 2026-11-29

Independent adversarial referee report, 2026-11-29, on `TREE3.md` (with its certificate, brute-force scripts, `BASE.md`, `TREE2.md`,
Lemma 7 of `TREE1.md` and `V_CHECK.md`). Scripts here: `ref_lemmaS3.py` → `.out`, `indep_cert.py` → `.out`, `certify_tree3.rerun.out`
(the certificate re-run; byte-identical to `certify_tree3.out`, exit 0).
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Overall verdict

**VERIFIED: c = 10873/10000 = 1.0873 is proved, given BASE.md and its cited inputs (and Lemma 7, V_CHECK).**
I derived every new piece myself before comparing it with the text and found no gap that needs repair. Only cosmetic
issues (C1–C6 below). The ceiling of this cut is set by SA; I find it in [1.0873297, 1.0873313], consistent with "≈ 1.08733".

## 1. Lemma S′ — VERIFIED (PROOF l.85–116)

Statement as given (l.85–92). Own derivation:
- Step 1 (S0): h < A by minimality; hq ≥ A is a divisor so hq > B; q ≤ B (as n_{≤B} ≥ A), q a divisor so q < A; q > B/h > B/A.
- Step 4 (g = h_{≤B/q} < A/q): m ≥ 1 primes of h above B/q (h > B/q > g). m ≥ 3 ⇒ (B/q)³ < h < A ⇒ q³ > B³/A ≥ A³: contradicts
  q < A — uses B³ ≥ A⁴. m = 1 is S1 (q² > qP > B), m = 2 is S2 (P₁² < P₁P₂ < A ⇒ q > B/√A).
- Step 5 (g > B/q): q′, h′ exist (g > B′ > A′ > 1); q′ < A′ and q′ > B/A; h′ avoids [A″, B″] with A″ = A′/q′ > 1.
  Three exclusions, each re-derived:
  (a) g′ > B″ ⇒ a third jump prime q″ ∈ (B/A, A″) ⇒ (B/A)³ < qq′q″ < A ⇒ B³ < A⁴;
  (b) m′ ≥ 2 ⇒ B″² < h′ < A/q ⇒ B² < Aqq′² < A²q′ < A⁴/B (q′ < A/q < A²/B) ⇒ B³ < A⁴;
  (c) M′ = h/(h′q′) > 1 ⇒ its prime > q′ > B/A and M′ < Aq/B ⇒ q > B²/A², with q < A/q′ < A²/B ⇒ B³ < A⁴.
  All three contradictions are strict, so B³ ≥ A⁴ (non-strict, S3) suffices. Result h = tPq′ with the T conditions.
- Exhaustive: g < A′ or g > B′ (g is a divisor of h). Exclusive: S1/S2 have g = t < A′, T has every prime of h ≤ B/q (P < q′ <
  A/q < B/q) so g = h > B′; S1 vs S2 by m.
- Gap prime: S1/S2: t's primes ≤ B/q < p₀, so n_{<p₀} = t, t < A/q < (A/B)p₀; T: t's primes ≤ B/(qq′) < P < q′, t < A/(qq′) <
  (A/B)P; p₀ > B/A in all three (q < A, resp. qq′ < A).

**Own brute force** (`ref_lemmaS3.out`; independent checker: every type tested over ALL choices of the named primes, the
number of matching (type, choice) pairs must be exactly 1; checks h < A, q < A, hq > B, q > B/A, the per-type facts
q² > B / q > B/√A / q < A²/B, and n_{<p₀} = t, tB < Ap₀, p₀A > B; exact arithmetic throughout):

| set | instances | S1 | S2 | T | of which q not the largest small prime | of which B³ = A⁴ exactly | failures |
|---|---|---|---|---|---|---|---|
| genuine squarefree integers, targeted (A ≤ 10¹³; boundary A = m³, B = m⁴), many small primes | 26,838 | 14,715 | 8,556 | 3,567 | 9,272 | 7,919 | **0** |
| abstract integer log-sizes, exhaustive a ≤ 12, ≤ 5 primes | 82 | 82 | 0 | 0 | 15 | 28 | **0** |
| abstract integer log-sizes, random, a ≤ 3000, clustered at z₀, a − z₀, 2a − b, b/2, b/3 | 1,034 | 980 | 32 | 22 | 164 | 426 | **0** |
| **controls B³ < A⁴** (integers / exhaustive abstract / random abstract) | 35,732 / 480 / 18,132 | | | | | | **4 / 0 / 540** |

Controls fail (no type fits), so the test can fail and the hypothesis is used. On the author's tests: brute_lemmaS3 part 1
(integers) only ever produces S1; its part 2 uses floats (exp(40x)), not exact; brute_lemmaS3b covers S2/T on real integers.
Adequate, but my run is the stronger evidence (every type, boundary B³ = A⁴ exactly, q not largest, choice uniqueness).

## 2. Corollary C′ and Lemma 7′ — VERIFIED (l.129–136)

- Lemma 7′ is exactly step (2) of Lemma 7's proof (TREE1 §5.2): the induction uses only r_j ≤ K·max D_{j−1} = K·r₁⋯r_{j−1}
  (and r₁ ≤ K). I re-checked all three cases of the induction. Statement correct as stated (ratio ≤ K).
- Cor. C′: for p₀/2 ≤ Z < p₀: Z > B/(2A) > 4XL, p₀ > Z is a prime of n, n_{≤Z} | n_{<p₀} = t, Lemma 1(ii) gives m_{≤Z} ≥
  Z/(4XL t). With Z = p₀ − 1 and t < (A/B)p₀: m_{<p₀} > e^{z₀S}/(8XL). The dyadic box Π₀ of p₀ satisfies p₀/2 ≤ Π₀ < p₀.

## 3. Σ* new Step 1 — VERIFIED (l.138–156)

- a_{≤B} ≥ mid > A (ω(mid) → ∞, BASE §5.3 steps 1–4, c-free apart from I1); no divisor in W_a ⊇ [A, B] ⇒ jump prime q_a < A
  with a_{≤q_a} > B.
- Claim: if every prime p ≤ q_a of a had p < K₀·a_{<p}, Lemma 7′ (N = a_{≤q_a}) gives ratio ≤ K₀; since a_{≤q_a} > B ≥ K₀A
  (SA: K₀A/B = 32XL·e^{−(z₀−d_min−ε₁)S} → 0, fixed positive margin over finitely many bands), the smallest divisor ≥ A is
  < K₀A ≤ B: a divisor in [A, B], contradicting "not row 4".
- For the p found: p ≥ K₀a_{<p} ≥ K₀ > 8XL; Lemma 1 at Z = p − 1 gives b_{≤Z} ≥ K₀/(8XL) = 4D₀e^{ε₁S} ≥ D₀; Lemma 7 (n = b,
  m = a) gives d′ < 8XL·a_{<p}·D₀ ≤ p·e^{−ε₁S}/4 ≤ q_a e^{−ε₁S}/4 ≤ Q e^{−ε₁S}/2. So d′ ∈ 𝒟_Q = [D₀, Qe^{−ε₁S}], squarefree, | b.
- Step 2 is TREE2's verbatim: (H1) R_i ≥ q_a/2 > Q/2 ≥ ½d′e^{ε₁S}; (H2) r_i ≥ q_a > B/A; the cofactor description
  (A-smooth × < k primes in (A, 2e^{11S}]) does not need Lemma S (a has no prime in [A, Be^{ε₁S}]); ≥ k primes ≥ q_a exist
  (a_{<q_a} < A holds ≤ w₁/z₀ mid primes). Saving d_min + 1/(2w₁) (IIb2). Role of SA: only K₀A ≤ B. Correct.

## 4. Row 8a — VERIFIED (l.181–201)

- Constraints re-derived: ρ ≥ w₂/2, π ≥ w₂ − ρ, π ≤ ρ, τ ≤ w₁ − ρ (Lemma S′ S1); δ ≥ π − τ (Cor. C′ at P − 1, Y_{<P} | v);
  δ ≥ ρ − π − τ (Lemma 1 at q − 1: X_{≤q−1} = tP exactly, Y_{≤q−1} | v, q − 1 > 4XL).
- Pin 1 (2Π ≤ Q): P ≤ 2Π ≤ Q < q and X has no prime in (P, q), so X_{≤Q} = tP; Lemma 1(iv) at Q with t and Y_{≤Q} = v_{≤Q}
  fixed: 1/P ∈ I₁(t, v_{≤Q}), |I₁| ≤ 8X²L/Q; Lemma 2(c) gives Σ1/P ≤ e^{o(S)}e^{−min(ρ−π,π)S}. Edge 2Π > Q: ρ − π < log 2/S,
  trivial bound ≤ 1 costs only o(1). Pin 2 (cutoff B, TREE2 (T5)) fixes v and tPM, pins q.
- Independence / no double counting: the count is Σ_t (1/t-weighted) Σ_{P ∈ pin1(t, v_{≤Q})} Σ_{n ∈ 𝒩} #{q ∈ pin2(t,P,n_{≤A},v)},
  then r by Lemma 3 mod v². Each constraint restricts a different variable conditionally on variables already fixed (pin 1:
  P given t, v; pin 2: q given t, P, M, v; congruence: r given cofactor and v; Lemma 4(b): n). These are two different
  necessary conditions (two cutoffs) satisfied by every cycle; nothing is used twice. Injectivity X ↦ (t,P,q,n,r) and
  (T4) M = n_{≤A} as TREE2. Lemma 4(b) at t = β+ε (M's primes < A < e^{βS} since w₁ < β: margin ≥ 0.327, my check).
  Lemma 3 (λ = w₁, H1 via R_i ≥ ½Be^{ε₁S} > ½ve^{ε₁S}, H2).
- Minimisation, re-derived: min(w₂ − ρ, ρ) = w₂ − ρ (ρ ≥ w₂/2). If π ≤ ρ/2: G ≥ (w₂−ρ) + π + (ρ−π−τ) = w₂ − τ; if π > ρ/2:
  G ≥ (w₂−ρ) + (ρ−π) + (π−τ) = w₂ − τ (δ < w₁ < 3.09 so the cap is inactive). τ ≤ w₁ − ρ ≤ w₁ − w₂/2 ⇒ G ≥ 3w₂/2 − w₁,
  attained at ρ = π = w₂/2, τ = w₁ − w₂/2, δ = z₀. LJ1 = 1/(2(β+ε)) + 3w₂/2 − w₁ ≥ c, my exact min +0.101403 (β = 0.977461).

## 5. Row 8b — VERIFIED (l.203–229)

- Counted member Y (light; a or b). Variables: a's k primes above Be^{ε₁S} (case III) or b's Supply. Modulus d = X_{<q} < A ≤ B,
  squarefree, coprime to Y; (H1) R_i ≥ ½Be^{ε₁S} > ½de^{ε₁S}; Lemma 3 at λ = w₁. Congruence SUBEXP Lemma 1 (roles as needed).
- f exists: Cor. C′ at Π₀ gives g = Y_{≤Π₀} ≥ Π₀/(4XLt); Lemma 7 (n = Y, m = X, cutoff Π₀) gives ratio ≤ 8XL·X_{≤Π₀} ≤ 8XLt.
  Either f = largest divisor ≤ Π₀^{1/2} (≥ Π₀^{1/2}/(8XLt)) or f = g ∈ [Π₀/(4XLt), Π₀^{1/2}); in both min(φ, ζ−φ) ≥ ζ/2 − τ
  − o(1). Deterministic choice, so each cycle lies in one class.
- X_{≤Π₀} = d_{≤Π₀}: all primes of X below p₀ < q lie in d (for T, q′ > P = p₀ > Π₀). So the Lemma 1(iv) interval for σ(g)
  at Z = Π₀ (> 8XL; p₀ > Π₀) depends only on d (and Π₀); σ(f) = σ(g) − σ(g₁) is pinned given (d, g₁); Lemma 2(b) gives
  Σ1/f ≤ e^{o(S)}e^{−min(φ,ζ−φ)S}. Summation order Σ_d Σ_{g₂} Σ_{g₁} Σ_{f∈pin(d,g₁)} Σ_m is legitimate; Σ1/g₂, Σ1/g₁ ≤
  ∏_{p≤B}(1+1/p) = O(S). m by Lemma 4(b) (t = β+ε, j = 3; for Y = b, b's primes in (B, e^{z_cut S}] are smooth).
- Saving re-derived: λ_D + (ζ/2 − τ) (τ cancels; if ζ/2 − τ < 0 the true gain ≥ 0 only helps):
  S2: π₁ + π₂ + π₁/2 ≥ 2.5π₁ ≥ 2.5(w₂ − ρ) ≥ 2.5z₀. T: π + ρ′ + π/2 = 1.5(π+ρ′) − 0.5ρ′ ≥ 1.5(w₂−ρ) − 0.5(w₁−ρ) = 1.5w₂ − 0.5w₁ − ρ
  (π + ρ′ > w₂ − ρ, ρ′ < w₁ − ρ), and ρ < 2w₁ − w₂ (q < A²/B) gives ≥ 2.5w₂ − 2.5w₁ = 2.5z₀. LJ2 = 1/(2(β+ε)) + 5z₀/2 ≥ c, my exact min +0.072465 (β = 0.990601); cap 3.09 > c.

## 6. Row 9 (JJ) — VERIFIED (l.234–242)

X = member with the smaller gap prime (needed so that Z = p_X − 1 < p_Y and Y_{≤Z} | t_Y); X_{≤Z} = t_X; Lemma 1 at Z (> 4XL)
and t_X < (A/B)p_X give t_Y > B/(8XLA), using only the common gap-prime conclusion for X, so all nine type pairs reduce to the
type of Y: S1 (q_Y > B^{1/2}) needs B^{3/2} ≥ 8XL·A² (JJ); S2 (q_Y > B/√A) needs B² ≥ 8XL·A^{5/2} (JJ2); T (q_Y, q′_Y > B/A)
needs B³ ≥ 8XL·A⁴ (JJ3, strict, unlike S3). Fixed positive margins 0.1014 / 0.2304 / 0.2028 absorb log(8XL).

## 7. Coverage, classes, union bound — VERIFIED (l.266–273)

Light (n_{≤B} < A) / jumper (n_{≤B} > B) is a property of each member (n_{≤B} ∈ [A,B] impossible); Lemma S′ gives a unique type
for each jumper, so rows 7, 8a, 8b, 9 partition case III; both orientations (X = a or b) are covered by symmetric text.
Classes: TREE2's list + boxes T, Π, Π₀, D, F (O(L) each) + (2L)^k boxes, k = 310,000 fixed: e^{O(k log L)} = e^{o(S)}.
Uniformity: pins uniform in the fixed data; Lemma 3 for d ≤ e^{1.5142S}, Lemma 4(b) on [0.330, 1.515] at λ = 1.

## 8. Inherited rows at c = 1.0873 — VERIFIED

H cases: M − 3c = 6.738 ≥ c, M − 5c − η = 4.4635 ≥ c + η, M − 2c − η = 7.725, 3c = 3.262 ≤ 11, M − 4c = 5.651; θ ≤ 1.65.
Row 2: Case 1 only for β₃ ∉ (r₁, r₂); T3 threshold 1/(2c) = 0.4599 < R1 − ε; ℓ₀ − 0.1 = 0.3599 > 0; s(ℓ₀ − 0.1) = 1.389 > c;
bands cover [R1 − ε, R2) ⊇ (r₁, r₂). Prop. F: identity F = 0 on the bands, first band +3.2·10⁻⁶, γ ∈ [0.330, 0.757] ⊂ (0, 11].
Lemma 3 modulus range λ = 1.5142 (fixed); K1 (k−2)ε₁ = 3.09998 ≥ 3.09 ≥ c; K2 3.1 > 3.0283; E 5.7·10⁻⁶ < ε₁; Lemma 4 t-range
[0.3302, 1.5142]; IIa +4.27·10⁻⁶, IIb2 +10⁻⁵, IIIb +0.2528, I1 +0.2528. TREE2 used Lemma S/STR only in rows 5, 8, 9, all
replaced; rows 0–4, 6, 7 contain no other c-dependent condition.

## 9. Certificate — VERIFIED

`certify_tree3.py`: Fractions in every decision, all 170,751 band ends (parameters are constant per band; the cofactor
saving is evaluated at β + ε), every inequality matches its use in the proof (S3 non-strict, JJ*, SA, I1 strict). Re-run:
byte-identical output, exit 0. `indep_cert.py` (own code, root enclosures at 10⁻¹⁵ and 10⁻¹⁸): same minima to 9 digits — SA
+0.000150807 (β = 1.116071), LJ1 +0.101403, LJ2 +0.072465, JJ +0.101396, JJ2 +0.230401, JJ3 = S3 +0.202792, IIa +4.268·10⁻⁶,
IIb2 +10⁻⁵, F 0; extras not in the author's script: w₁ < β (+0.327), 3.09 − (w₂ + ε₁) (+1.576). Control c = 1.0874: SA
−3.4997·10⁻⁴ over the full band range (author scanned only ±4000 bands near the minimum; full scan agrees). SA ceiling
(ε₁ = 10⁻⁵): c ∈ [1.0873297, 1.0873313].

## Cosmetic (no effect on the result)

- C1 l.232: "sample minima +3·10⁻⁶ and +0.000000" — check_counts.out has S2 at +0.001433 (only T reaches 0).
- C2 l.118–124: brute_lemmaS3 part 2 is floating point (exp(40x)), not exact; its integer part 1 never produces S2 or T.
- C3 certify_tree3.py docstring cites "PROOF.md Sec. 2 / Sec. 4" for the parameters / inequality list (now §5 / §7).
- C4 §6.2: the bounds Σ1/g₁, Σ1/g₂ ≤ e^{o(S)} deserve one line (Mertens: ∏_{p≤B}(1+1/p) = O(S)).
- C5 §6.2 class list: box T is determined by d (harmless).
- C6 §6.1 relies on w₁ < β for M's smoothness (always true: β + 1/(2β) ≥ √2 > c + ε₁); not in the certificate (my check +0.327).

## Not checked

BASE's cited inputs (SUBEXP Lemma 3 internals, Estermann, the Ψ bound, WINDOW/FREE/LATTICE/SMOOTH lemmas, ELEM Prop. 3.1 internals, Prop. F's
per-m uniformity), Theorem V beyond V_CHECK's statements; TREE2 rows 0–4, 6, 7 beyond their re-parametrisation (taken as
verified); no x₀ (the result is asymptotic, k = 310,000).
