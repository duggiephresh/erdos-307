# REVIEW of TREE1.md (Theorem A, c = 419/400 = 1.0475)

Independent referee report, 2026-11-29, on `TREE1.md` (with `certify_tree.py`, `certify_tree.out` and `BASE.md`). Files:
`certify_tree_rerun.out` (the certificate re-run; byte-identical to `certify_tree.out`), `ref_check.py` → `ref_check.out` (the
referee's own exact-rational check, written from scratch; 2.8 s).
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Overall verdict: VERIFIED. "c = 1.0475 is proved" holds, conditional on BASE.md and its cited inputs, exactly as BASE's c₀ = 1.04 is.

I found no fatal and no repairable defect, only cosmetic points (listed at the end). Rows 6 and 7 are new; I checked them line by line.
Everything else is BASE's argument. Each numerical fact it uses holds at the new parameters, and I checked that independently
in exact arithmetic.

---

## 1. Lemma 7 (PROOF l. 187–205): VERIFIED

My own derivation, before comparing with the author's:
- **Step 1.** Let r | n_{≤Z} be prime, with r − 1 > 4XL. Lemma 1 (1.1) at Z′ = r − 1 is legitimate:
  - Z′ > 4XL;
  - r | n and r > Z′, so the member n has a part above Z′;
  - Lemma 1 holds for any real cutoff.

  This gives a_{≤Z′}·b_{≤Z′} ≥ Z′/(4XL). Here n_{≤Z′} = n_{<r} (n is squarefree and r is prime), and m_{≤Z′} | m_{≤Z} because Z′ < r ≤ Z.
  So r ≤ 1 + 4XL·n_{<r}·m_{≤Z} ≤ 8XL·n_{<r}·m_{≤Z}. If r − 1 ≤ 4XL, then r ≤ 8XL ≤ K·n_{<r} trivially (K ≥ 8XL, since m_{≤Z} ≥ 1).
- **Step 2.** This is the standard induction ("each new element ≤ K × the product of the earlier ones ⇒ consecutive subset products
  have ratio ≤ K"). I checked the three cases (l. 199–205): the predecessor arguments are right, and r_j ∉ D_{j−1} gives x₂ > r_j strictly.
  The base case D₀ = {1} is vacuous.
- **Edge cases.**
  - Z below the least prime of n: n_{≤Z} = 1, so the statement is vacuous.
  - m_{≤Z} = 1: K = 8XL still dominates.
  - Smallest prime of n: n_{<r} = 1, and step 1 gives r ≤ 8XL·m_{≤Z}. This is consistent with Lemma 1(i).
  - Which member: the proof is symmetric in n and m.
  - The hypothesis "some prime of a or b exceeds Z" is never used. Step 1 supplies its own prime r > r − 1. The hypothesis is
    harmless but superfluous.
  - The "squarefree/coprime" assumptions are used only through n_{≤r−1} = n_{<r}, the subset-product structure, and Lemma 1, which
    needs a cycle in 𝒞*(x).
- **Breaking attempts.** No genuine 2-cycles are available to test on, so step 1 cannot be tested numerically. Step 2 is pure
  combinatorics. I tested it exhaustively on every set of ≤ 4 primes below 60, with K set to the minimal step-1 constant: 3,213 sets
  and 0 violations (ref_check.out, part D).
- **o(1) bookkeeping.** Each Lemma 1 application is exact; only the factor 8XL = e^{o(S)} appears once. So there is no accumulation
  over the ≤ 2L primes. The author's remark (l. 216–218) is correct.

## 2. Σ₂′ (rows 6–7): VERIFIED

**Branch v ≤ e^{ζS} (row 6, l. 132–183).**
- **Class.** The class fixes boxes V, F, R₁, …, R_k. The sum runs over v (the modulus), f (pinned), c′ (cofactor) and r (Lemma 3).
- **Lemma 3 hypotheses.** r_i > e^{z₀S}, so R_i ≥ ½e^{z₀S} = ½e^{(ζ+ε₁)S} ≥ ½·v·e^{ε₁S}. This is (H1), and it uses v ≤ Z: the branch
  condition is exactly what (H1) needs. (H2) follows from I1 (z₀ − 3ε₁ ≥ 0.343). Also d = v ≤ e^{ζS} is within λ = 1.3593.
- **Cofactor.**
  - c′ = a/(f∏r_i). Its primes are > Z and are either < e^{w₁S}, or among the < k big primes in (e^{(w₂+ε₁)S}, 2e^{10S}). No prime
    lies in W_a, because the cycle is not in row 4.
  - So Lemma 4(b) applies with t = w₁, λ = 1 and j = k. log y = L + O(kS), and the O-constant is fixed because k is fixed.
- **Injectivity, congruence and modulus.**
  - a ↦ (f, c′, r) is injective.
  - SUBEXP Lemma 1 with the roles exchanged: v | b is squarefree, r_i ∤ f c′, and gcd(a, b) = 1, so (r_i, v) = 1. The class is C_v(f c′).
  - No freedom is used twice:
    - the pin constrains f given v;
    - the congruence constrains r given (v, f c′);
    - c′ is counted by Lemma 4.
  - Each cycle is counted at least once, which is all an upper bound needs.
- **Pin and Lemma 1(iv) with a and b exchanged.** This step is truly symmetric:
  - Lemma 1's hypothesis is symmetric.
  - Its identity δ₀ = A₂σ(b) + A₁B₂ can equally be written B₂σ(a) + B₁A₂.
  - (iii) gives both A₁ ≥ 1/(2X) and B₁ ≥ 1/(2X).
  - So, given v = b_{≤Z}, σ(f) ∈ [(1 − 4XL/Z)/σ(v), 1/σ(v)), an interval of length ≤ 4XL/(Zσ(v)) ≤ 8X²L/Z. BASE already uses
    this exchanged form in the III(b) swap (BASE l. 577).
  - Lemma 1 applies at Z because Z = e^{ζS} ≥ 8XL and a_{>Z} > 1 (a has mid primes).
  - Lemma 2(b) on squarefree f ∈ (F, 2F] then gives the count min(F, 4F²|I| + 1).
- **Sum.**
  - Σ_{v∼V}(v⁻² + v⁻¹e^{−2.72S}) ≤ V⁻¹ + e^{−2.72S}, and #f/F ≤ min(1, 4F|I| + 1/F) = e^{−(max(0, min(γ′, ζ−γ′)) − o(1))S}.
  - The saving is therefore 1/(2w₁) + min(δ + max(0, min(γ′, ζ − γ′)), 2.72). This matches l. 174.
- **Case analysis.**
  - Lemma 1 (1.1) at Z gives γ′ + δ ≥ ζ − o(1).
  - f | u gives γ′ < w₁ − z₀.
  - If γ′ ≤ ζ/2: δ + γ′ ≥ ζ.
  - Otherwise: δ + (ζ − γ′) ≥ 2(ζ − γ′) > 2(ζ − (w₁ − z₀)).
  - So s ≥ 1/(2w₁) + min(ζ, 2(ζ − (w₁ − z₀)), 2.72) − o(1). In ref_check I evaluated this with the 2.72 term included: min margin
    +0.207254 at β = 1.09794, the same as the author.
- **Remark.** Row 6 never uses "no divisor in [e^{d_min S}, Z)". It needs only v ≤ Z. This is fine.

**Branch v > e^{ζS} (row 7, l. 207–214).**
- Lemma 7 applies with n = b and m_{≤Z} = a_{≤Z} = f.
- The divisors of v go from 1 < A = e^{d_min S} (d_min ≥ ε₁ > 0) up to v > Z, and none lies in [A, Z). So the first divisor ≥ A is ≥ Z,
  and its predecessor is < A. Hence Z/A < 8XL·f, i.e. γ′ > ζ − d_min − o(1).
- Combined with f ≤ u < e^{(w₁−z₀)S}, this gives ζ − d_min − (w₁ − z₀) < o(1).
- That contradicts S2 (2z₀ − w₁ − d_min − ε₁ = ζ − d_min − (w₁ − z₀)). Its minimum is +0.0236157 at β = 1.07664, which I
  recomputed independently.
- The bound u < e^{(w₁−z₀)S} is BASE §5.3 step 5 (Lemma 6(ii) with a mid prime q). Its hypothesis "u's primes ≤ ratio
  e^{(z₀+ε₁)S}" holds.
- **Coverage.** Rows 5 / 6 / 7 partition BASE's Σ. Row 5's window is half-open [A, Z), a subset of BASE's closed window, so
  BASE's Σ₁ count still applies. Rows 6 and 7 split the complement by v ≤ Z versus v > Z.

## 3. Re-parametrisation: VERIFIED

Here is every place BASE uses a number that depends on c₀, with its status at c = 1.0475. "ref" marks values recomputed exactly in
ref_check.out.

| BASE place | inequality needed | status at 1.0475 |
|---|---|---|
| §1.2 discard | 2 > c | ok |
| §4.1 H cases | M−3c ≥ c (6.8575); M−5c−η ≥ c (4.6625); 3c ≤ 11 (windows); Case 2(i) split at M−2c−η = 7.805 | ok (ref) |
| §4.2 Case 1/T3 | γ = c − 1/(2t_b) ∈ (0, 11]; bands cover (r₁, r₂) | ok (ref; my own bisection enclosure of r₁ and r₂, 6,239 bands) |
| §4.3 Prop F | F1 (window) = 0; F2: 1/(2z_cut) + β/2 ≥ c; F3: 1/z_cut − c + β ≥ c; γ ∈ (0, 11]; Lemma 4 at t = z_cut | ok. All three exponents are ≥ 0 exactly in every band, including bands 0–1, where z_cut = β (ref) |
| §5.2 IIa / §5.4 IIb-1 | (H1) via z_cut = w₂ + 2ε₁; w₁ + 1/(2(β+ε)) ≥ c; Lemma 3 at λ = w₂ + ε₁ ≤ 1.35922; Lemma 4 at t = β + ε ≤ 1.35944 | ok, margin 7.59·10⁻⁶ (ref, exact conversion) |
| §5.3 steps 1–5 | z₀ ≤ ratio of W_a (identity); ω(mid) → ∞ (no c) | ok |
| §5.3 Σ₁ (row 5) | d_min + 1/(2w₁) ≥ c (by definition); d_min > 0; (H1) for d′ < Z | ok, margin 10⁻⁴ |
| §5.3 Σ₂ | I3a, I3b | **no longer used** (rows 6–7 replace it); I3a/I3b are used nowhere else in BASE |
| §5.5 III(a) | z₀ > 2(w₁ − z₀) ⇔ 3w₂ − 5w₁ > 0 (I2, strict, against o(1)) | ok, +0.0011258 (ref) |
| §5.5 III(b) | (H1): e^{z_cut S} > u·e^{z₀S}; min(w₂, 2z₀) + 1/(2(β+ε)) ≥ c; w₂ + 1/(2(β+ε)) ≥ c (swap) | ok, +0.181 / +0.343 |
| §5.6 III(c) | (P1)–(P3) structural, using only z₀ > 0 and w₁ < w₂ (I1/ord); (H1) via w₂ + ε₁ = w₁ + z₀ + ε₁; T: β > w₁; θ₀ max = (c+ε₁)²/2 = 0.548733, so λ ∈ [0.4513, 1] compact; Lemma 4 at t = β + ε; Lemma 5 at (z, w) = (z₀, w₁), fixed per band; 2.72 ≥ w₁ (the min(δ, 2.72) step); the I4 algebra needs z₀ > w₁/2 (follows from I2); final 1/(2(β+ε)) + 3w₂ − 4w₁ ≥ c | ok. I computed the inner ρ-minimum by breakpoints, not by the I4 = I2 algebra, and it equals 3w₂ − 4w₁ in every band; final margin +0.0011758 with the exact β → β+ε loss (ref) |
| §5.6′ (alt.) | I1, I2, E, K1, Lemma 4 at λ = 1 and t ∈ [0.7355, 1.3594] | ok |
| §5.7 III(d) | as III(c), plus (H1) via z_cut = w₂ + 2ε₁ > u·e^{z₀S}, and p₁, M_b < e^{w₁S} < e^{z_cut S} (ord) | ok |
| §2.3 k | K1: (k−2)ε₁ = 2.72 ≥ c; K2: kε₁ = 2.7202 > 2(w₂max + ε₁) = 2.718450 (fails for the old k = 26,602) | ok (ref) |
| §2.4 Lemma 4 range | t ∈ [0.36783, 1.35944], compact, away from 0 | ok |
| §3 E | ε/(2β²) ≤ 9.242·10⁻⁵ < ε₁ | ok |

**III(c)/(d): my decision on "only side conditions re-checked" (PROOF l. 311).** BASE §5.6, §5.6′ and §5.7 do go through verbatim.
Their proofs contain no numeric fact beyond the list above:
- structural facts that hold for any parameters with 0 < ε₁ < z₀ and w₁ < w₂;
- T (θ₀ < 1) and a compact λ-range;
- K1;
- E;
- I2 (strict, used for z₀ > w₁/2);
- the final inequality, which is I2c.

PROOF's certificate covers T, θ₀max, I1, I2 and I2c. I re-derived the final inequality without the I4 shortcut. The phrase "only side
conditions re-checked" undersells it: the value inequality I2c is also certified.

**Did PROOF fail to re-certify any BASE inequality?** No. The only BASE numbers it does not carry over are I2's margin 0.0764 and
III(c)'s "+0.0764". Neither is needed: the proof only needs "> 0 against o(1)" for I2 and "≥ 0" for I2c.

## 4. Certificate: VERIFIED

- **Exact arithmetic.** certify_tree.py uses Fractions in every decision; floats appear only in printing.
- **Root enclosure.** The enclosure is sound: s_lo ≤ √disc ≤ s_hi is asserted, and R1 = c − s_hi ≤ r₁, R2 = c + s_hi ≥ r₂.
- **Coverage.** The bands cover [R1 − ε, β_J + ε) ⊇ (r₁, r₂).
- **Evaluation points.** Each inequality is evaluated at β_j with the band's own parameters, which is how the proof defines them.
  Where the proof writes β + ε, the script uses b + eps.
- **Conservative conversion.** I2c uses ε/(2β²) ≥ the exact loss ε/(2β(β+ε)).
- **Re-run.** Output is byte-identical (0.5 s).
- **My independent check** (ref_check.py: different root enclosure via rational bisection, own formulas, own list of inequalities, the
  ρ-minimum by breakpoints) reproduces every margin to all printed digits:
  - I2: +0.00112582 at β = 0.99974
  - S1: +0.20725388
  - S2: +0.02361565
  - IIa: +0.00000759
  - F: 0 exactly
  - Forced supply: all three exponents ≥ 0 in all bands
  - E: 9.242·10⁻⁵
  - K1: 2.72
  - K2: 2.7202 > 2.718450
  - θ₀max: 0.548733
- **Robustness (not needed by the proof).** With the parameters recomputed continuously inside each band, the interval lower bounds
  stay positive: I2 ≥ +0.000876 and S2 ≥ +0.02342. So nothing depends on the grid.
- **Ceiling.** The I2 ceiling of this tree on the ε = 10⁻⁴ grid is c ≈ 1.0476125. This matches PROOF's claim that 1.0477 fails.

## 5. Coverage, classes, uniformity: VERIFIED

- **Coverage.** Rows 0–12 are tested in order. Each test is a yes/no property of the cycle, so the rows are exclusive and exhaustive.
  Rows 6 and 7 split by v ≤ Z versus v > Z. The labelling α₃ ≤ β₃ is BASE's, and Lemma 7 does not depend on it.
- **Classes.** Rows 6 and 7 add only the boxes V and F (O(L) each). The total is e^{O(k log₂x)} = e^{o(S)} for fixed k = 27,202.
- **Uniformity.** The o(1) terms are uniform:
  - Lemma 4 on compact t- and λ-ranges;
  - Lemma 3 for d ≤ e^{1.3593S};
  - Lemma 5 for fixed (z₀, w₁) per band, over finitely many bands;
  - the strict margins (I1, I2, S2, T) are fixed positive rationals over finitely many bands;
  - Lemmas 1, 2 and 7 are explicit.

## Cosmetic points (no effect on correctness)

1. Lemma 7's hypothesis "some prime of a or b exceeds Z" (l. 187) is unused; it could be dropped.
2. In the row 6 table entry (l. 70), the saving should read min(ζ, 2(ζ − (w₁ − z₀)), 2.72). The text at l. 180 has the 2.72 term.
3. §1 (l. 35) says "boundedly many explicit cutoffs per prime". It is one cutoff, r − 1, per prime of n_{≤Z}, and the number of
   primes is unbounded. This is harmless, because each application is exact.
4. l. 311 undersells the III(c)/(d) check: I2c, the value inequality, is certified as well as the side conditions.

## Not checked

- BASE.md itself and its cited inputs: ELEM Theorem V internals at θ = c > 1 (taken verbatim, as BASE does at 1.04), SUBEXP Lemmas 1
  and 3, Estermann, the Ψ bound, and the proofs of Lemmas 4–6. I used them only as stated.
- §§7–9 of the version reviewed (a model-game profile location, an unused pin variant, sketches). They are not part of the claim and are omitted from the published note.
