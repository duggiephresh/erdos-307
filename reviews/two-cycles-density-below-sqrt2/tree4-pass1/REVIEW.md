# REVIEW of TREE4.md (Theorems D1, D2): independent referee, 2026-11-29

Independent referee report, 2026-11-29, on `TREE4.md` (with `certify_tree4.py` and both outputs; `brute_modulus` and
`extremal_sigma` judged but not used as evidence), on the base of `BASE.md`, `TREE1.md`–`TREE3.md` and `V_CHECK.md`.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Overall verdicts

- **D1 (c = 1.0976): proved (given BASE and its cited inputs,** plus Lemma 7, V_CHECK and the TREE3 parts are listed as
  verified base: Lemma S′, Cor. C′, Lemma 7′, rows 8a, 8b, JJ).
- **D2 (c = 1.1123): proved (given BASE and its cited inputs,** same base, with row 8b replaced by Lemma N).
- No step fails. Three cosmetic points (end). One referee only.

## My scripts (this folder; one process at a time, nice -n 19)

| script | what it does | result |
|---|---|---|
| `ref_lemmaN.py` → `ref_lemmaN.out` (31 s) | my own brute force. Types by **running the proof of Lemma S′** (g = h_{≤B/q}, second jump q′, ...), not by testing the type conditions; then checks every type inequality, the gap-prime facts, (N1), and (N2) exactly | main: 0 typing failures, 0 violations |
| `ref_cert.py D1/D2` → `ref_cert_D1.out`, `ref_cert_D2.out` (15–19 s) | (A) exact interval bisection over **every real β** in [R1lo − ε, R2hi] ⊇ all band ends; (B) exact minima on the author's band grid; (C) c + 10⁻⁴ and the ceilings | ALL CERTIFIED (both) |
| `rerun_certify_D1.out`, `rerun_certify_D2.out` | the author's certify_tree4.py rerun | byte-identical to the author's .out, exit 0 |

Brute-force counts (main run, B³ ≥ A⁴):

| set | S1 | S2 | T | of which exactly B³ = A⁴ | min (N2) slack, log A units |
|---|---|---|---|---|---|
| integers, all subsets ≤ 6 of 14 primes, (A,B) incl. (m³, m⁴) | 1,242 | 0 | 4 | S1 751 | S1 0.0247, T 0.0733 |
| targeted integers (Miller–Rabin primes, A ≤ 10⁹; half with A = m³, B = m⁴) | 12,860 | 2,849 | 1,669 | S1 6,414 / S2 2,072 / T 1,320 | **S1 4.9·10⁻⁵, S2 2.25·10⁻⁵, T 4.7·10⁻⁴** |
| exhaustive integer-level grid (a = 36, b ∈ {48 = 4a/3, 50, 54, 60}, ≤ 4 primes; a = 24, 30 at b = 4a/3, ≤ 5 primes) | 8,603 | 94 | 32 | S1 5,707 / S2 88 / T 30 | S1 0.0278, S2 0.0417, T 0.0556 |
| random exact levels clustered at the extremal points | 2,284 | 164 | 132 | — | S1 6.6·10⁻⁵, S2 0.0098, T 0.0083 |

Controls (must fail; they do): C1 (TREE3's modulus h = X_{<q} in (N2), S1) fails on 520 / 6,552 / 3,322 / 1,245 instances;
C2 (sharper constant: 0.76 log B for S1, log B − 0.24 log A for S2/T) fails on S1 6,985, S2 328, T 50 (targeted) and S1 168,
S2 1, T 1 (random); C3 (B³ < A⁴): typing by the proof of Lemma S′ fails on n = 2·3·5·29, A = 31, B = 54.87 (m = 3) and on 12
random-level instances (m = 3, m′ = 2, M′ > 1). (The integer and grid generators found no C3 failure; only the random one did.)

## Item 1. Lemma N (PROOF l.98–165): VERIFIED

Per type (X has no divisor in [A, B], X_{≤B} ≥ A, B³ ≥ A⁴; Lemma S′ data): S1 d = tq, p₀ = P; S2 d = tq, p₀ = P₁; T d = tq′q,
p₀ = P. Statement used by the count: log d + max(0, ½log p₀ − log t) ≥ log q (+ log q′) + ½log p₀, and
- S1: log q + ½log P > log q + ½(log B − log q) = ½log B + ½log q > ¾log B (P > B/q, q² > B);
- S2: > ½log B + ½log q > log B − ¼log A (q > B/√A, from P₁² < P₁P₂ < A and P₁ > B/q);
- T: log q + log q′ > log B − log P, so LHS > log B − ½log P > log B − ¼log A (P < q′ < q and qq′ < A give P < √A).
Derived independently; identical to l.112–117. The max(0, ·) only helps. Brute force above: 0 violations on 18,624 integer + 11,309
exact-level instances, all three types, 16,382 of them on B³ = A⁴ exactly; the controls fail.

The count (l.137–162), re-derived:
- **f exists** (l.138–142): Π₀ ∈ [p₀/2, p₀) as p₀ ∈ (Π₀, 2Π₀]; Cor. C′ gives Y_{≤Π₀} ≥ Π₀/(4XLt); Lemma 7 with K = 8XL·X_{≤Π₀} ≤ 8XLt
  gives the largest divisor f ≤ Π₀^{1/2} with f ≥ Π₀^{1/2}/(8XLt), or f = Y_{≤Π₀} ∈ [Π₀/(4XLt), Π₀^{1/2}). In both cases
  min(φ, π₀ − φ) ≥ max(0, π₀/2 − τ) − o(1). Correct.
- **Pin**: Lemma 1(iv) second statement at Z = Π₀ (> 8XL; p₀ > Z is a prime of X): σ(Y_{≤Π₀}) ∈ J(σ(X_{≤Π₀})), |J| ≤ 8X²L/Π₀,
  the interval depending on X_{≤Π₀} only. With (N1) and Y_{≤Π₀} = f·m_{≤Π₀} (r_i > B > Π₀), σ(f) ∈ I(d_{≤Π₀}, m_{≤Π₀}); Lemma 2(b):
  #f ≤ 4F²|I| + 1 = F·(32FX²L/Π₀ + 1/F) ≤ F·e^{−(min(φ, π₀−φ) − o(1))S}, uniform in (d, m). The ∅ convention for
  σ(d_{≤Π₀}) < 1/(2X) is right (Lemma 1(iii)).
- **Modulus / (H1), (H2)**: d | X squarefree, coprime to Y, d < A; variables of Y are above Be^{ε₁S} (Y = a) or e^{z_cut S} (Y = b),
  so R_i ≥ ½Be^{ε₁S} ≥ ½de^{ε₁S}; Lemma 3 at λ = w₁. SUBEXP Lemma 1 (roles exchanged when X = b): Σ r̄_i ≡ C_d(fm) mod d².
- **Cofactor** m = Y/(f∏r_i) (contains Y_{≤Π₀}/f, Y's primes in (Π₀, B], in (B, e^{z_cut S}] and the non-variable primes above):
  by (B) (valid for both members, α₃ ≤ β₃) m = e·s, s e^{(β+ε)S}-smooth, e | P₁(Y)P₂(Y) with primes in (e^{(β+ε)S}, 2e^{10S}]:
  exactly the Lemma 4(b) set with t = β + ε, **λ = 1**, j = 3 (≤ 2 exceptional top primes); m < Xx/(F∏R), log of which is
  L + O(kS) (F < A, R_i < 2e^{10S}, k fixed). Correct; Y need not be light.
- **Order / no double use**: Σ_d Σ_m Σ_{f pinned} max_C M_d(C; R): the pin uses (d_{≤Π₀}, m_{≤Π₀}) and f; the congruence class is
  then absorbed by the uniform-in-C Lemma 3; m is a plain count; F cancels (#f ≤ F·e^{−gain}, #m ≤ (Xx/(F∏R))e^{−1/(2(β+ε))}).
  Injectivity of Y ↦ (f, m, r) given the class is clear; summing over all squarefree d ∼ D only over-counts. Σ_{d∼D} d^{−2} ≤ 1/D,
  Σ_{d∼D} d^{−1} ≤ 1. Total saving 1/(2(β+ε)) + min(λ_D + gain, (k−2)ε₁) − o(1). Correct.
- **Minima** (l.135, §4): λ_D + gain ≥ (log q (+log q′) + ½log p₀)/S − o(1) ≥ Λ − o(1) by (N2); S1: ½w₂ + ½ρ with ρ ≥ w₂/2 gives 3w₂/4;
  S2: ρ + π₁/2 ≥ w₂/2 + ρ/2 ≥ w₂ − w₁/4; T: ρ + ρ′ + π/2 ≥ w₂ − π/2 ≥ w₂ − w₁/4. Re-derived, agree.

## Item 2. (N1), (N2): VERIFIED

(N1) (l.108–110): X_{<p₀} = t (Lemma S′ gap prime), and q (and q′ in T) exceed p₀, so for every Z < p₀ both X_{≤Z} and d_{≤Z}
equal t_{≤Z}; in particular for Z = Π₀. Hence the pin interval is a function of (d, Π₀, m). d < A: t < A/q (S1, S2), t < A/(qq′) (T).
Brute force checked "every prime of X below p₀ divides d" on every instance. (N2): item 1; type T uses q′ < q (q′ is a prime of
h = X_{<q}) and q′ < A/q, as stated.

## Item 3. Rows 5 and (D2) 8b: VERIFIED

- Row 5 (l.174–180): BASE §5.3 steps 1–4 (which use "a has < k primes above Be^{ε₁S}": ω(mid) → ∞) give a_{≤B} > A; not row 4
  gives no divisor of a in W_a ⊇ [A, B]; S3 holds in every band; so X = a fits Lemma N. **Y = b's variables come from Supply**
  (row 3 removed every cycle without it), independent of a's big primes, for every band β and any α-profile of a; (H1) holds since
  z_cut = w₂ + 2ε₁ > w₁ + ε₁ (I1). No unequal-body issue: (B) is the only body input and holds for both members.
- Row 8b in D2 (l.183–188): X ∈ {a, b} jumper of type S2/T, Y the light member: for Y = a the k primes above Be^{ε₁S} exist (case
  III hypothesis), for Y = b Supply. Lemma N does not use lightness. Both orientations covered; the congruence/pin are symmetric
  (BASE Lemma 1 and SUBEXP Lemma 1 are symmetric).
- The f, pin, cofactor, injectivity, order, minimisation points: item 1.

## Item 4. Coverage: VERIFIED

Rows 0–9 unchanged as tests; row 5 now splits only by a's (unique) Lemma S′ type; row 8 by the jumper's type (8a S1: TREE3 §6.1
unchanged; 8b S2/T: TREE3 §6.2 in D1, Lemma N in D2); row 9 empty (TREE3 §6.3, all type pairs); row 7 LL. D1 changes row 5 only;
D2 rows 5 and 8b; D2's 8b replacement covers both types S2, T and both orientations. Class count e^{o(S)} (adds X-role, type,
D, Π₀, F).

## Item 5. Inherited rows and conditions at 1.0976 / 1.1123, k = 320,000: VERIFIED

Exact, mine and the author's agree: K1 (k−2)ε₁ = 3.19998 ≥ c; K2 3.2 > 3.10011 / 3.19867; Lemma 3 λ = 1.5501 / 1.5993 (any fixed λ);
Lemma 4 levels {β+ε, z_cut} in [0.6251, 1.5994] (compact, λ = 1 only); V_CHECK: Case 1 used only for β₃ ∉ (r₁, r₂) (BASE §4.2's
algebra is θ-generic), T3 for t_b ≤ 1/(2c) = 0.4555 / 0.4495 < R1 − ε, ℓ₀ − 0.1 = 0.3555 / 0.3495 > 0, s(ℓ₀ − 0.1) = 1.4063 /
1.4305 > c, H cases valid for c ≤ 1.65 (M − 3c = 6.71 / 6.66, M − 5c − η = 4.41 / 4.34 ≥ c, M − 4c = 5.61 / 5.55, 3c ≤ 11);
Prop. F identity on [r₁, r₂] and first band +3.5·10⁻⁶ / +3.9·10⁻⁶; Fg, Fg2; IIa = ε₁ − ε/(2β(β+ε)) ≥ +4.0·10⁻⁶ / +3.6·10⁻⁶; E;
S3 +0.1189 / +4.80·10⁻⁴; JJ +0.0594 / +2.40·10⁻⁴, JJ2 +0.177 / +0.102, JJ3 = S3 (all strict, fixed margins); LJ1 +0.0594 /
+2.47·10⁻⁴; I1, IIIb ≥ +0.198.

## Item 6. Certificate: VERIFIED

certify_tree4.py: exact Fractions in every decision; every band end β_j of [R1 − ε, R2); the inequality list matches the proof
(D1 includes LJ2 for TREE3's 8b, D2 omits it correctly; SB2 tagged for 8b in D2; SA informational only). Rerun byte-identical.
My ref_cert.py is stronger in one respect: it certifies each inequality for **all real β** in the range (so independent of the
band grid), with IIa and F done in closed form. Binding / near-binding minima:
- D1: LJ2 +2.2633·10⁻⁵ (β = 0.999984), SB1 +0.029726, SB2 +0.088497: agree with PROOF l.217–219.
- D2: S3 +4.7950·10⁻⁴, JJ +2.3975·10⁻⁴, LJ1 +2.4725·10⁻⁴, SB1 +1.2738·10⁻⁴: agree with l.214–218.
- At c + 10⁻⁴, β = 1: D1 LJ2 = −6.77·10⁻⁴; D2 S3 −3.21·10⁻⁴, JJ −1.60·10⁻⁴, LJ1 −1.53·10⁻⁴, SB1 −7.26·10⁻⁵ (sharpness only).
- Ceilings (ε, ε₁ → 0): at β = 1, LJ2 = 0 ⇔ (2c−1)² = 10/7 ⇔ c = 1/2 + √70/14 = 1.0976143; S3, SB1, JJ, LJ1 all = (3 − 2u²)/(κu)
  with u = 2c − 1, zero ⇔ u² = 3/2 ⇔ c = 1/2 + √6/4 = 1.1123724. In both cases β = 1 is the critical point at c* (e.g.
  d/dβ[7/(4β) + 5/(2(2c−β))] = 0 at β = 1 iff u² = 10/7; d/dβ[3/(2c−β) + 2/β] = 0 iff u² = 3/2), so these are the minima.
  (2c−1)² − 10/7 = −6.8·10⁻⁵ at 1.0976, +4.1·10⁻⁴ at 1.0977; (2c−1)² − 3/2 = −3.5·10⁻⁴ at 1.1123, +1.35·10⁻⁴ at 1.1124.

## The author's scripts (judged, not evidence)

- brute_modulus.py: sound exact checks of (N1)/(N2), but it types by testing candidate type conditions (a configuration matching
  exactly one type is accepted without running Lemma S′'s construction); part 1 produces only S1; B³ = A⁴ is never hit exactly;
  C2 is tested for S1 only. My ref_lemmaN.py closes these gaps.
- extremal_sigma.py (Step A, l.51–96): motivation for the re-cut only; the proof of D1/D2 does not depend on it. I did not
  re-derive E1/E2 or the attempt table.

## Cosmetic (no effect on validity)

1. l.180: "The condition 'a has < k primes above Be^{ε₁S}' is kept only to keep rows 6–9 as in TREE3" is inaccurate: l.176 uses it
   (BASE §5.3 step 4: ω(mid) → ∞), and that is what gives a_{≤B} > A, a hypothesis of Lemma S′ for X = a.
2. l.118 "Both bounds are sharp": shown only for S1; for S2 (P₁ ≈ P₂ → √A, q → B/√A) and T the sharpness is a limit statement not
   demonstrated (my smallest slacks S2 2.3·10⁻⁵, T 4.7·10⁻⁴ are consistent with it). Not used.
3. l.157 "log(Xx/(F∏R)) = L + O(kS) as F ≤ Π₀ < A": also uses R_i < 2e^{10S} (non-H); worth saying.

## Not checked

BASE's cited inputs' internals (SUBEXP Lemma 3, Estermann, the Ψ bound, ELEM Prop. 3.1 and its sub-lemmas), Prop. F's per-m
uniformity; the TREE3 base material beyond re-checking its numerical conditions at the new c (my brute
force incidentally re-typed 29,933 jumpers by Lemma S′'s proof with no failure); TREE4 Step A (§2); x₀(k).
