# REVIEW of TREE6.md (Theorem F, Lemma T). Independent referee, 2026-11-29. 

Independent referee report, 2026-11-29, on `TREE6.md` (with `certify_tree6.py` and both outputs; `brute_T.py`, `step_a6.py` judged
but not used as evidence). Scripts here: `ref_cert.py` → `ref_cert.out`; `ref_bruteT.py` → `ref_bruteT_G1G3.out`, `ref_bruteT_G4.out`,
`ref_bruteT_G5.out`; the fine certificate re-run once → `rerun_fine.out` (byte-identical to `certify_tree6_fine.out`, exit 0).
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Overall verdict

- **c = 12071/10000 = 1.2071: proved (given BASE and its cited inputs)**, with TREE5's Lemma U / Lemma N′ as the stated base.
- **c = 12070/10000 = 1.2070 (ε₁ = 10⁻⁵, k = 380,000): proved (given BASE and its cited inputs).**
- No BROKEN step. Only cosmetic remarks (end of file). The margins of the three binding inequalities are tiny (7.6·10⁻⁶ at
  c = 1.2071) but fixed and positive; this affects only x₀, which the theorem does not claim.

## 1. Combinatorial facts T1–T4 — VERIFIED

Derived from Lemma U's construction (TREE5 §3), before reading the author's derivation:
- D₀ | X: p₀ ∈ Π ⊂ primes of h_j; every q_i is excluded from h_i = (G_{i−1})_{<q_i} ⊇ G_i ⊇ … ⊇ h_j, so p₀ ∉ {q_i}, the q_i are
  distinct, X squarefree. D₀ > B: p₀ > B_j = B/(q₁⋯q_j) (definition of Π) — (U4). p₀² < D₀ ⇔ p₀ < q₁⋯q_j, true as p₀ < q_j (U3).
- d = t·q₁⋯q_j | X, d < A (U1); X_{<p₀} = t (U2); primes of d/t are the q_i > p₀ (U3). t < (A/B)p₀ (U2), so τ < π₀ − z₀ + o(1).
- The quantity case (ii) needs is λ_{D_d} + min(φ, π₀ − φ) ≥ log d/S + π₀/2 − τ/2 − o(1) (Lemma N′'s symmetric pin)
  = log(d/t)/S + π₀/2 + τ/2 − o(1) ≥ (log D₀ − ½log p₀)/S − o(1) > ¾·log D₀/S − o(1) ≥ ¾ℓ − o(1).
  The step uses only p₀² < D₀ and π₀ ≥ log p₀/S − o(1); it holds for **every** type (S1 included: D₀ = Pq, P < q). The author's
  line 130 is exactly this chain. For S1 it is stronger than TREE5's ¾log B because D₀ > B.
- Own brute force (`ref_bruteT.py`, Lemma U re-implemented from its statement; exact integers / exact rational levels):
  G1 1,567,655 integer jumpers (all subsets 2..7 of the first 17 primes × 96 (A,B), B/A down to 1.001), G2 32,706 constructed
  nested integer jumpers (A up to 10¹⁸, B/A − 1 down to 10⁻⁴, depth ≤ 7, up to 4 gap-level primes within factor 1 + 10⁻⁶),
  G3 13,411 random integer jumpers, G4 3,332 level jumpers (z₀ down to 10⁻⁶, depth ≥ 9, m up to 9), G5 15,800 extremal families
  (balanced S1/S2, deep chains at B/A, depth ≥ 9). **0 violations** of U0, T1, T2, T3, T4, T4′ (form with τ/2), D₀ < A², t < (A/B)p₀.
  Controls that fail as they must: exponent 0.76 in T4 (92,933 / 3,774 / 116 / 27 / 7,665 failures; min T4 slack 3·10⁻¹⁰ in levels:
  T4 is sharp), D₀ > B²/A, q₁⋯q_j > B, depth ≥ 3 reached. Mutation test (p₀ := largest prime of t): 488,366 mutated instances,
  0 pass T1–T4 — the checker can fail.
- brute_T.py (author): sound test, genuine controls; its decompose() is copied from TREE5, so it is not independent of TREE5's
  code; mine is.

## 2. Case (i) — VERIFIED

- (H1): r_i > e^{λS} = e^{(ℓ+2ε₁)S}, R_i ≥ r_i/2, D₀ ≤ 2D = 2e^{ℓS}; so R_i ≥ ½D₀e^{ε₁S}·(e^{ε₁S}/2) ≥ ½D₀e^{ε₁S} once e^{ε₁S} ≥ 2.
  The ε₁ gap is real. (H2) trivial.
- Variables: the k smallest primes of Y above e^{λS}; λ is a function of the class (D is class data), so the choice is a function
  of (Y, class) and Y ↦ (c, r) is injective. One class per box D; O(L) boxes.
- Nonempty only if λ < β + ε: by (B) Y has ≤ 2 primes ≥ e^{(β+ε)S} < k. Then D₀ ≤ 2D < e^{(β+ε)S} ≤ e^{(R2+ε)S}, inside
  Lemma 3's fixed range (λ₃ = 2). Error term ∏R·D₀⁻¹e^{−(k−2)ε₁S}, Σ_{D₀∼D} D₀⁻¹ ≤ 1: saving (k−2)ε₁ ≥ c by K1 (refereed SUBEXP
  Lemma 3); K2b only matters for the claim's version and holds.
- Cofactor c = Y/∏r_i: primes ≤ e^{λS} or > r_k, all < e^{(β+ε)S} except P₁(Y), P₂(Y): Lemma 4(b), t = β + ε, j = 3 → K.
- Union bound: D₀ is a function of X, hence of the cycle, hence of Y; summing over all squarefree D₀ ∼ D over-counts, valid.
  Σ_{D₀∼D} D₀⁻² ≤ 1/D gives the modulus saving ℓ ≥ w₂ − o(1) (D₀ > B, D₀ ≤ 2D). No pin; K + ℓ is exactly cofactor + modulus.
  Congruence: SUBEXP Lemma 1 with d = D₀ | X, Y = c·∏r_i, gcd(a,b) = 1.

## 3. Case (ii) — VERIFIED

- m (Lemma N′'s cofactor Y/(f∏r_i), standard variables) has its primes above e^{λS} among Y's primes above e^{λS}: fewer than k,
  all ≤ 2e^{10S} (non-H). So m = s·e, s e^{λS}-smooth, e with < k primes in (e^{λS}, 2e^{11S}]: exactly Lemma 4(b)'s hypothesis
  with j = k (fixed); its constant e^H is independent of j. If λ ≥ β + ε use (B) instead (t = β + ε, j = 3).
- t = min(λ, β + ε) ∈ [w₂,min − o(1), R2 + ε] = [0.531, 1.883] ⊂ [0.5, 2]: fixed compact range, λ_Ψ = 1,
  log(Xx/(F∏R)) = L + O(kS) with k fixed. Uniform.
- Everything else is Lemma N′ verbatim (modulus d < A ≤ B with standard variables (H1); Cor. C′ and Lemma 7 at Π₀; pin via
  Lemma 1(iv), X_{≤Π₀} = d_{≤Π₀}; Lemma 3 at λ = w₁; Σ d⁻² ≤ 1/D_d). The flag is a property of Y: restricting the m-sum to the
  structured set is legitimate (it is an upper bound over a superset of the class's m).
- Closing: λ < β + ε: 1/(2u) + ¾u − (3/2)ε₁ with u = ℓ + 2ε₁ ≥ √(3/2) − 1.5ε₁ (AM–GM) ≥ c (T2). λ ≥ β + ε:
  K + ¾ℓ ≥ K + ¾(β + ε − 2ε₁) ≥ c (T3; its continuous minimum is again √(3/2) − 1.5ε₁ − c). ℓ is bounded (D₀ < A²: ℓ < 2w₁),
  so nothing escapes the compact ranges. The case split is exhaustive for every λ, including λ > β + ε (case (i) then empty).

## 4. Rebuilt tree — VERIFIED

Rows 0–4, 6, 7 as TREE2. Row 5: BASE §5.3 steps 1–4 (c-independent apart from z₀ > 0) make a a jumper; Y = b has Supply.
Rows 8, 9 (case III): Y = a has its k primes above Be^{ε₁S} (case III), Y = b has Supply; row 9 X := a. Lemma U needs only
1 < A < B (ord). Every cycle lands in some row and some Lemma T class. Classes: TREE2's list × X-role × D, D_d, Π₀, F (O(L) each) ×
flag: e^{o(S)} for fixed k. Margins: ord, I1 are compared with o(1) (fixed positive minima); IIIb, T2, T3 enter savings
≥ c − o(1). Nothing of size ε₁ has to beat a non-o(1) loss: the only ε₁-uses are the H1 gap (e^{ε₁S} ≥ 2) and the fixed margins.

## 5. Inherited conditions at 1.2071 and 1.2070 — VERIFIED

V_CHECK list (H cases need c ≤ 1.65; Case 2(i) 7.486, 2(ii) 6.379, 3.865 ≥ θ + η, 3c = 3.62 ≤ 11, M − 4c = 5.17; T3 threshold
1/(2c) = 0.414 < R1 − ε = 0.531; Case 1 only off-band), Prop. F identity and Fg/Fg2, IIa (ε₁ > ε/(2β₀²)), K1, K2, K2b, Lemma 3
range 1.883 ≤ 2, Lemma 4 ranges: all re-checked. The three near-binding inequalities are certified for **all real β**, not only
at band ends (§6).

## 6. Certificate — VERIFIED

- certify_tree6.py: exact Fractions in every decision; bands [R1 − ε, R2) ⊇ (r₁, r₂); per-band parameters are functions of the band
  end only, so band ends are exactly what the proof uses; z_cut = min(…) handles the first band. Rerun of fine mode: identical.
- `ref_cert.py` (independent, exact, valid for all real β): on the branch z_cut = 1/(2c − β),
  z₀ = 1/(2c − β) + 1/(2β) − c − 3ε₁ is strictly convex with minimum (3 + 2√2)/(4c) − c − 3ε₁ at β* = 2c/(1 + √2); outer branches
  (z_cut = β) by monotonicity. IIIb = z₀ + ε₁ − ε/(2β(β+ε)) (identity, asserted at band ends).
  | c, ε₁ | ord min | I1 min | IIIb lower bound | T3/T2 | IIa |
  |---|---|---|---|---|---|
  | 1.2071, 10⁻⁶ | +1.0562·10⁻⁵ | +7.562·10⁻⁶ | +1.068·10⁻⁵ | +0.017643 | +1.13·10⁻⁷ |
  | 1.2070, 10⁻⁵ | +1.8357·10⁻⁴ | +1.536·10⁻⁴ | +1.847·10⁻⁴ | +0.017730 | +1.14·10⁻⁶ |
  These agree with the author's band-end minima (the band end 0.999994 sits at β*). Controls fail: c = 1.20711 (ord −9.4·10⁻⁶)
  and c = 1.2071 with the coarse ε₁ = 10⁻⁵ (ord −1.6·10⁻⁵) — so 1.2071 genuinely needs the fine layer.
- Ceiling: with ε₁ → 0, min z₀ = (1 + √2)²/(4c) − c = 0 ⇔ c = (1 + √2)/2 ⇔ (2c − 1)² = 2. 1.2071 is 6.78·10⁻⁶ below it.

## Cosmetic remarks (no effect on validity)

1. l. 106: "for x large" should say e^{ε₁S} ≥ 2 is what is needed. l. 115: Σ_{D₀∼D} D₀⁻¹ ≤ 1 suffices (1 + 2S is harmless).
2. l. 127 / §5 l. 187: λ itself can exceed R2 + ε (ℓ < 2w₁); only t = min(λ, β + ε) enters Lemma 4. State it that way.
3. I1's "z₀ > 3ε₁" is stronger than Lemma T needs (Π₀ > 8XL needs z₀ > 0 only); harmless.
4. The table row "T2 left end" in the certificate is informational; the real T2 check is the band-independent AM–GM line.

## Not checked

TREE5's Lemma U and Lemma N′ were taken as base (I re-derived U1–U4 as used, and N′'s symmetric-pin bound, not N′ line by line);
BASE's cited inputs (SUBEXP Lemma 3 internals, Estermann, Ψ bound, ELEM internals beyond CHECK.md); Stage A/C claims and step_a6.py's
numbers (analysis, not used by the proof); explicit x₀. My brute-force set G4 was cut to 10,000 draws (≤ 13 primes) to fit the
time limit after a 16-prime version exceeded 10 minutes.
