# TREE4 referee report (REVIEW_MAIN): Theorems D1 (c = 1.0976) and D2 (c = 1.1123)

Second independent referee report, 2026-11-29, on `TREE4.md` (with `certify_tree4.py`), on the base of `BASE.md` §§1–5, Lemma 7,
`TREE2.md`, `TREE3.md` and `V_CHECK.md`. The first report was not consulted. BASE's cited external inputs (Estermann, SUBEXP Lemmas,
ELEM statements, the Ψ bound) were taken as given.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Verdicts

| mode | claim | verdict |
|---|---|---|
| **D1** | Σ* (row 5) rebuilt on Lemma N; rest as TREE3; c = 10976/10000 | **VERIFIED** (given the inputs) |
| **D2** | also row 8b rebuilt on Lemma N; c = 11123/10000 | **VERIFIED** (given the inputs) |

No fatal or repairable defect found. Cosmetic remarks at the end.

## 1. Lemma N and the jump modulus (priority 1)

**(N1).** d = tq (S1, S2), tq′q (T). From Lemma S′: t < A/q (S1, S2), t < A/(qq′) (T), so d < A; d | X squarefree,
gcd(X, Y) = 1. Every prime of X below p₀ is a prime of t (Lemma S′ "gap prime": X_{<p₀} = t), and the jump primes q (and q′)
exceed p₀ (S1: q > P; S2: q > P₂ > P₁; T: q > q′ > P). Hence X_{<p₀} = t = d_{<p₀}, i.e. X_{≤Z} = d_{≤Z} for **every**
Z < p₀, in particular Z = Π₀ ∈ [p₀/2, p₀). Correct.

**(N2).** Using max(0, x) ≥ x the left side is ≥ log(d/t) + ½ log p₀.
- S1: log q + ½ log P > log q + ½(log B − log q) = ½ log B + ½ log q > ¾ log B (P > B/q, q² > B). ✓
- S2: log q + ½ log P₁ > ½ log B + ½ log q > log B − ¼ log A (P₁ > B/q; q² > B²/A from P₁P₂ < A, P_i > B/q). ✓
- T: log q + log q′ + ½ log P > log B − ½ log P > log B − ¼ log A (P > B/(qq′); P < q′ and q′² < qq′ < A). ✓
All three steps use only strict inequalities of Lemma S′, so they hold at B³ = A⁴.

**Count.** Checked line by line:
- *Choice of f.* Π₀ ≥ p₀/2 > B/(2A) = e^{z₀S}/2 > 8XL (I1). Cor. C′ at Z = Π₀ gives Y_{≤Π₀} ≥ Π₀/(4XLt) (X_{≤Π₀} | t).
  Lemma 7 (cutoff Π₀) gives divisor ratios ≤ 8XL·t. Both branches give f ≤ Π₀^{1/2} and log f ≥ ½log Π₀ − log t − o(S), so
  min(φ, π₀ − φ) ≥ max(0, π₀/2 − τ) − o(1) (the o(1) are log 2/S, log(8XL)/S: uniform, right direction). ✓
- *Pin.* Lemma 1(iv) second statement at Z = Π₀ (p₀ > Π₀ is a prime of X; Π₀ ≥ 8XL so A₁ = σ(X_{≤Π₀}) ≥ 1/(2X) for every
  cycle): σ(Y_{≤Π₀}) lies in an interval of length ≤ 8X²L/Π₀ fixed by X_{≤Π₀} = d_{≤Π₀}. The r_i exceed e^{z_cut S} (Y = b) or
  Be^{ε₁S} (Y = a), both > B > Π₀, so Y_{≤Π₀} = f·m_{≤Π₀} with gcd(f, m) = 1 and σ(f) = σ(Y_{≤Π₀}) − σ(m_{≤Π₀}) lies in an
  interval determined by (d, m). Lemma 2(b): ≤ 4F²|I| + 1 ≤ F·e^{−(min(π₀−φ, φ) − o(1))S}, uniformly in (d, m). ✓
- *Folding.* m = Y/(f r₁⋯r_k) contains Y_{≤Π₀}/f, Y's primes in (Π₀, B] (all < B < e^{(β+ε)S} since w₂ ≤ β − 2ε₁), Y's
  primes above B other than the r_i; by (B) all < e^{(β+ε)S} except P₁(Y), P₂(Y), which are < 2e^{10S} (non-H). So m = e·s as
  Lemma 4(b) (t = β + ε, λ = 1, j = 3) needs; m ≤ Xx/(F∏R) and log(Xx/(F∏R)) = L + O(kS) (F < A, r_i < e^{10S}). Lightness of
  Y is indeed never used. ✓
- *Congruence/Lemma 3.* SUBEXP Lemma 1 with d | X, Y = (fm)·r₁⋯r_k; Lemma 3 at λ = w₁ (d < A), (H1) R_i ≥ ½Be^{ε₁S} > ½de^{ε₁S},
  (H2) ✓. Σ_{d∼D} d^{−2} ≤ 1/D, Σ d^{−1} ≤ 1. Total saving 1/(2(β+ε)) + gain + min(λ_D, (k−2)ε₁), which is ≥ the stated
  1/(2(β+ε)) + min(λ_D + gain, (k−2)ε₁). ✓
- *Classes.* D, Π₀, F, R_i, type, X-role: e^{o(S)} classes; d summed; per-cycle relation λ_D + gain ≥ Λ − o(1) witnessed by
  any cycle of a nonempty class, with uniform o(1). ✓

So the uniform saving ≥ 1/(2(β+ε)) + 3w₂/4 (S1) and ≥ 1/(2(β+ε)) + w₂ − w₁/4 (S2, T) holds (with K1: 3.19998 ≥ c).

## 2. Author's flagged points (priority 2)

- **(N1)** a's primes up to Π₀ coincide with d's: yes, in fact for every Z < p₀ (above). The pin interval is a function of
  d_{≤Π₀} and m_{≤Π₀}; within a class only cycles with this d contribute to the d-term, so summing d is legitimate.
- **Folding b's small part into m:** legitimate (above); it replaces TREE3's separate g₁, g₂ sums and needs neither lightness
  nor Mertens.
- **(N2) for type T:** correct; it uses P < q′ < q and qq′ < A exactly as stated. The T bound is not sharp (brute-force
  minimum margin ≈ 0.002 log A) but only a lower bound is needed.

## 3. Variables of b in Σ* (priority 3)

Row 5 is defined by a's big primes, but Lemma N with X = a, Y = b takes b's variables from (Supply): after row 3 fails, b has
≥ k primes above e^{z_cut S} = Be^{2ε₁S}, in every band and every sub-case (types S1/S2/T of a). Boxes R_i ≥ ½Be^{2ε₁S} ≥
½·d·e^{ε₁S} because d < A < B (z₀ > 3ε₁, I1): the e^{ε₁S} margin of (H1) holds with room e^{(z₀+ε₁)S}. They are coprime to d
(gcd(a, b) = 1) and lie above Π₀. Hypotheses on a: no divisor in W_a ⊇ [A, B] (not row 4) and a_{≤B} ≥ mid > A (BASE §5.3
steps 1–4); S3 in every band (certificate). ✓ For D2 row 8b with Y = a: case III gives a ≥ k primes above Be^{ε₁S} ✓; with
Y = b: Supply ✓.

## 4. Mode D2: replacing row 8b (priority 4)

Row 8b's class (case III, one light member Y, jumper X of type S2/T) satisfies Lemma N's hypotheses: X has no divisor in
[A, B] (a: W_a ⊇ [A, B]; b: not row 6), X_{≤B} > B ≥ A. The class is unchanged, only its count; coverage (rows 0–9 tested in
order, row 8 split by the unique Lemma S′ type) is unchanged. Row 8b's count was not used by any other row (rows 8a, 9 and Σ*
use Lemma S′ and Cor. C′, not 8b's modulus h). Nothing is lost. (Lemma N would in fact also cover row 8a and the JJ class,
but S3 is still needed for Lemma S′ itself, so the D2 ceiling 1/2 + √6/4 stands as the author says.)

## 5. Computations (priority 5)

All under `nice -n 19`, one heavy process at a time.

**Author's scripts re-run** (`rerun_author_D1.out`, `rerun_author_D2.out`, `rerun_author_brute.out`): both certificates exit 0
and are byte-identical to the committed `.out` files; `brute_modulus.py` exit 0, 0 main-run violations, its controls fail.

**Own brute force for Lemma N** (`ref_lemmaN_brute.py` → `ref_lemmaN_brute.out`). Written from the statements, with my own
implementation of Lemma S′ typing (all of S′'s inequalities checked per type). For each n it enumerates **every** maximal
divisor-free window and places (A, B) at the extreme corners (hardest for (N2)) and, for abstract levels, also on 3b = 4a
exactly (hardest for S′). Exact integers/Fractions throughout.

| set | instances | S1 / S2 / T | S′, N1, N2 violations | min N2 margin (log A units) S1 / S2 / T |
|---|---|---|---|---|
| all subsets (2–7) of the first 15 primes | 9,316 | 8,719 / 317 / 280 | 0, 0, 0 | 0.0021 / 0.024 / 0.0061 |
| targeted random integers (primes ≤ 2·10⁵) | 6,268 | 5,248 / 210 / 810 | 0, 0, 0 | 2.3·10⁻⁶ / 2.4·10⁻⁴ / 0.0065 |
| abstract exact levels at the extremal points | 67,086 | 46,950 / 9,057 / 11,079 | 0, 0, 0 | 3.7·10⁻⁶ / 5.0·10⁻⁵ / 0.0022 |

Controls (each fails, so the search has teeth), counts per row: C1 B³ < A⁴ typing fails 873,420 / 320,765 / 1,604,721;
C2 (N2) with ¾ → 4/5 and A^{1/4} → A^{1/5} fails 3,085 / 3,359 / 27,008; C3 d := t fails on every instance; C4 t dropped
from d breaks (N1) 614 / 1,582 / 32,757; C5 TREE3's h in place of d (S1) fails 8,239 / 3,822 / 26,979. The S1 and S2 minima
→ 0 confirm the constants ¾ and −¼ are sharp; none is crossed.

**Own exact certificate** (`ref_cert.py` → `ref_cert.out`), independent of the author's script:
- (G) own root enclosure (scale 10¹⁸), own grid (180,988 / 194,819 bands, same counts as the author), every inequality exact
  at every band end: all OK; minima agree with the author's to all printed digits (D1: LJ2 +2.2633·10⁻⁵ at β = 0.999984;
  D2: SB1 +1.2738·10⁻⁴, JJ +2.398·10⁻⁴, LJ1 +2.473·10⁻⁴, S3 = JJ3 +4.795·10⁻⁴, all at β ≈ 0.99993).
- (C) **between grid points**: each inequality, as a function of a real β with the parameters defined from β itself, is
  proved positive on all of [R1 − ε, R2 + ε] by rigorous interval bounds (z_cut, w₁, w₂ increasing, s decreasing; adaptive
  bisection). All pass in both modes (tightest certified lower bounds: D1 LJ2 +1.4·10⁻⁸; D2 LJ1 +2.9·10⁻⁷, JJ +6.8·10⁻⁷,
  S3 +1.4·10⁻⁶, SB1 +2.4·10⁻⁶). So the result does not depend on the grid. F, zc, IIa, Fg, Fg2 are identities/monotone:
  F ≡ 0 on (r₁, r₂) (z_cut = 1/(2c − β) there), ≥ 0 outside; IIa = ε₁ − ε/(2β(β+ε)) > 0 for β ≥ 0.62.
- Band-independent: K1, K2 (D2: 3.2 > 3.198657, tight but K1 is the refereed requirement), λ ≤ 2, E, T3 threshold, first
  band, H steps (incl. V_CHECK's 10 − 5c − 1/10 ≥ c + 1/10), V_CHECK ℓ₀ − 0.1 > 0 and s(ℓ₀ − 0.1) > c, c ≤ 1.65: all OK.
- (B) Binding: at c + 10⁻⁴, D1 fails LJ2 (−6.77·10⁻⁴); D2 fails S3 = JJ3 (−3.2·10⁻⁴), JJ, LJ1, SB1. Float ceilings of the
  inequality lists: 1.0976032 (D1), 1.1123599 (D2); closed forms without ε-terms 1/2 + √70/14 = 1.0976143 and
  1/2 + √6/4 = 1.1123724 confirmed.

## 6. θ ≤ 1, strictness, o(1) direction (priority 6)

- Lemma N uses Lemma 4(b) only at λ = 1 and t = β + ε ∈ [0.625, 1.60] (compact, inside its range), Lemma 3 at λ = w₁ ≤ 0.80,
  Lemmas 1, 2, 7, S′ (θ-free). No θ ≤ 1 assumption. β and w₂ exceed 1 in upper bands; nothing in Lemma N or Lemma S′ needs
  w₂ ≤ 1. Inherited θ = c > 1 points (Theorem V, ELEM Prop. 3.1) are covered by V_CHECK, whose numerical conditions I re-checked
  at both c.
- Strictness: S3 ≥ 0 suffices (Lemma S′ and (N2) use only strict consequences); d < A is strict (Lemma S′); I1, JJ* have fixed
  positive minima absorbing log(8XL)/S; SB1, SB2, LJ1, LJ2, IIa, IIIb enter savings ≥ c − o(1), which the theorems allow.
- o(1): every o(1) in Lemma N (dyadic boxes, 8XL, 4XL) lowers the saving and is uniform over the e^{o(S)} classes. None is
  used in the favourable direction.

## 7. Cosmetic remarks (no effect on the verdicts)

1. Lemma N's statement min(λ_D + gain, (k−2)ε₁) is weaker than what the sum gives (gain + min(λ_D, (k−2)ε₁)); harmless.
2. Step A's E2 uses t = 1; for an actual cycle Lemma 1(i) forces X_{≤Π₀} > 1. As a level-0 stand-in this is fine, but say so.
3. The (N2) T bound is not sharp (observed minimum margin ≈ 0.002·log A); the text only says S1 is sharp, which is right.

## 8. Not checked

- Step A (§2: E1, E2 configurations, the attempts table, `extremal_sigma.py`): motivational, not load-bearing; not re-derived
  or re-run.
- TREE3's Lemma S′ proof, rows 8a and 9, Cor. C′, Lemma 7′ were read and used, not re-refereed (my brute force re-tested S′'s
  typing and inequalities with 0 violations as a by-product).
- BASE's cited inputs (SUBEXP Lemmas 1–4 internals, Estermann, Ψ, Theorem V/ELEM sub-lemmas), Prop. F's per-m uniformity, and
  inherited rows 0–4, 6, 7 beyond confirming their numerical conditions at the new c.
- x₀(k) is not computed (as the author says; the theorems are not explicit).

## Files (this directory)

- `REVIEW.md` (this report).
- `ref_lemmaN_brute.py` → `ref_lemmaN_brute.out` (own brute force for Lemma S′ typing, (N1), (N2), controls C1–C5; ~4 min).
- `ref_cert.py` → `ref_cert.out` (own exact grid + continuous-β certificate, binding checks, both modes; ~1 min).
- `rerun_author_D1.out`, `rerun_author_D2.out`, `rerun_author_brute.out` (author's scripts re-run; exit 0).
