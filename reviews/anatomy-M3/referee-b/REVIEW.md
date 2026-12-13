# Referee report M3 (referee b): C104 (second pass), C105, C106 — NOTE-4 §3.1–§3.3

Reviews claims C104 (second pass), C105, C106 of section M (statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../anatomy/NOTE-4.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Date 2026-12-13. Sources: the CLAIMS rows rows C104–C106, NOTE-4 §1, §3.1–§3.3,
the review-items list items A11–A13 and C.1, the shipped `exact_checks.py`, `exact_checks.out` and `identities.py`.
For C104 I did my own computations and my own proof for ℓ > 3 *before* reading the first-pass report
(`reviews/anatomy-three-prime/REVIEW.md`). I read it afterwards to check its ℓ = 2, 3 repairs and to compare. I read no other batch-3 report.

My scripts and outputs are in the scratch folder
(`c104.py/.out`, `c105.py/.out`, `c105b.out`, `c105c.out`, `c106.py/.out`, `c106_family.py/.out`). They used numpy and
sympy in the project .venv, run under nice 15 with one process; each took under 4 minutes. That folder is temporary. Copy it
next to this report if the scripts should be kept.

Labels: PROVED (re-derived here), COMPUTED (exact, my code), CHECKED-NUMERICALLY (finite range only).

---

## Summary

| Claim | Verdict | Most serious issue |
|---|---|---|
| C104 | ACCEPT WITH FIXES | The headline bound d·∏(e + 5) does **not** follow from the stated 3-adic local bound. (4e + 14)/3 > e + 5 for every e ≥ 2, so d = 3^e with e ≥ 2 is not covered. The bound is numerically true (true max = 3·3^e), but it is unproved as written. Also, the ℓ ≡ 1 (mod 3) closed form is false at e = 1. |
| C105 | ACCEPT WITH FIXES | The block bound is proved only when the frozen coordinates are units mod D (or have at most one coordinate ≡ 0 mod each p \| D), not for "the D^m residue vectors". The 2+2 constant 2 is proved only for odd d; my proof gives 4 at even d. |
| C106 | ACCEPT WITH FIXES | The note shows sharpness of 7/6 at a single modulus, which does not show sharpness of an exponent. I supply the general family (it contains the published one). The "H-refinement" is not a well-posed statement about residue counts until it is reformulated (fix below). |

---

## C104 — three same-side primes (second independent pass)

### What I can certify

**Theorem (PROVED).** Let N_d(S, T) = #{(a, b, c) ∈ ((ℤ/d)^×)³ : a + b + c ≡ S, abc ≡ T}, with T a unit. Then N_d is
multiplicative, and for every prime power ℓ^e ∥ d:

- N_{ℓ^e} ≤ ℓ^e[(2 − 2/ℓ)(1 + ⌊e/2⌋) + 2/ℓ] ≤ (e + 2)ℓ^e for ℓ ≥ 5;
- N ≤ ((4e + 14)/3)·3^e for ℓ = 3;
- N ≤ (e + 2)·2^e for ℓ = 2.

Hence **N_d(S, T) ≤ d · ∏_{ℓ^e∥d} c_ℓ(e)**, with c_ℓ(e) = e + 5 for ℓ ≠ 3 and c_3(e) = (4e + 14)/3. In particular
N_d ≤ (4/3)·d·∏(e + 5) and N_d ≤ d·∏(2e + 5), and N_d = d^{1+O(1/log log d)}.

The form N_d ≤ d·∏(e + 5) **without** the 4/3 factor is CHECKED-NUMERICALLY on every case I computed. It is not proved
at ℓ = 3 with e ≥ 2.

The use is PROVED. The core has s = A/M, t = B/N, h = M/N with gcd(d, MN) = 1. Append primes u, v, w to P. Then
[d | D_child and d | N² + M_child·B] ⇔ [1/u + 1/v + 1/w ≡ t⁻¹ − s and 1/(uvw) ≡ −ht], when t is a unit mod d.
If some ℓ | d divides t there are no solutions.

I re-derived this: s_child = s + Σ1/u, t_child = t, h_child = h·uvw. Then D_child ≡ 0 ⇔ s_child·t ≡ 1, and
N² + M_child·B ≡ 0 ⇔ h_child⁻¹ + t ≡ 0. The map (u, v, w) ↦ (1/u, 1/v, 1/w) is a bijection on units. So the number of
closable residue triples is exactly N_d(t⁻¹ − s, −ht).

### Gaps and fixes

1. **(Moderate — the stated bound does not follow from the proof.)** NOTE-4 §3.1, the C104 row and the first-pass
   report all say "hence N_d ≤ d∏(e + 5)". At ℓ = 3 the proved local factor is (4e + 14)/3. This is ≤ e + 5 only for
   e ≤ 1 (e = 2: 22/3 > 7). So for 9 | d the product inequality fails termwise. For d = 3^e no slack elsewhere can make
   up for it.
   - The true 3-adic maxima are 3, 9, 54, 162, 729, 2187, 6561 for e = 1..7 (COMPUTED, `c104.out`), i.e. 3·3^e for
     e ≥ 5. These are far below (e + 5)3^e, so the statement is almost certainly true. But a proof needs either a
     sharper 3-adic argument or a change of statement.
   - **Fix (minimal):** state N_d ≤ d·∏ c_ℓ(e) as above, or N_d ≤ (4/3)·d·∏(e + 5). Both are proved, and nothing
     downstream uses the exact constant.
   - **Alternative fix:** prove N_{3^e} ≤ (e + 5)3^e. In the κ ≥ 3 sub-case, a square-class argument like the −3 law
     should kill half the strata; I did not complete this.
2. **(Minor — false as stated.)** "For ℓ ≡ 1 (mod 3) the maximum is ((ℓ − 1)e − 2)ℓ^{e−1}" (NOTE-4 and the C104 row)
   fails at e = 1.
   - At ℓ = 7, 13, 19, 31, 37, 43, 61, 67, 73, 79 and 97 the formula gives ℓ − 3. The true maxima are 9, 18, 24, 39, 45,
     54, 72, 81, 87, 93 and 114.
   - The first-pass table restricts it to e ≥ 2. The restriction was lost when the note was repaired.
   - It also holds in every e ≥ 2 case I computed: 7², 7³, 7⁴, 13², 13³, 19², 31², 37², 43².
   - **Fix:** add "e ≥ 2". Label it COMPUTED (a closed form fitted to the checked range), not proved. Only "grows
     linearly in e" is needed for "the factor e + 1 is needed", and that follows from the e ≥ 2 values.
3. **(Minor.)** The proof lives only in the referee report (`reviews/.../REVIEW.md` §2), and the ℓ = 2 and ℓ = 3 cases
   are written there as sketches.
   - I checked the ℓ = 3 case split independently: S a unit gives W squarefree mod 3; S = 3σ gives W ≡ (a − T)³ mod 3;
     I also checked the identity W(σ + 3x) = 4(σ³ − T) + 27x²(x − σ) and the κ ≤ 2 / κ ≥ 3 split.
   - I also checked the ℓ = 2 substitution a = S + 2m and the double root of f mod 2.
   - I found no error. The final constants at ℓ = 2, 3 rest on the same layer-cake count as ℓ ≥ 5.
   - Recommendation: move the proof into NOTE-4 as an appendix rather than citing a referee report.

### My independent proof for ℓ ≥ 5 (agrees with the first pass)

- Fix a unit a. Put σ = S − a and π = T/a. Then b solves b² − σb + π ≡ 0, so (2b − σ)² ≡ a⁻¹W(a) with
  W(a) = a(a − S)² − 4T. Hence N = Σ_a r(a⁻¹W(a)), where r(x) ≤ 2ℓ^{⌊v(x)/2⌋} for v < e and r(x) = ℓ^{⌊e/2⌋} for
  x ≡ 0.
- The discriminant of W is 16T(S³ − 27T). W′ = (a − S)(3a − S), and W(S) = −4T is a unit. A triple root mod ℓ would
  force S ≡ 0 and then T ≡ 0, which is impossible. So every residue class mod ℓ carries at most 2 roots of W (over the
  algebraic closure of ℚ_ℓ).
- In a double class with roots α₁, α₂ and δ = v(α₁ − α₂), we have n_{2m} := #{a : v(W(a)) ≥ 2m} ≤ ℓ^{e−m}.
  - For m ≤ δ the two balls coincide.
  - For m > δ the set lies in 2 balls of radius 2m − δ, and 2ℓ^{δ−m} ≤ 1.
  - For conjugate roots, v(a − α₁) = v(a − α₂), so the set is one ball.
- A simple class has n_{2m} ≤ ℓ^{e−2m}.
- Layer cake, with one double class, one simple class and ℓ − 3 non-root unit classes:
  N ≤ 2(ℓ − 3)ℓ^{e−1} + 2[ℓ^{e−1} + ⌊e/2⌋(ℓ − 1)ℓ^{e−1}] + 4ℓ^{e−1} = ℓ^e[(2 − 2/ℓ)(1 + ⌊e/2⌋) + 2/ℓ].
  This is exactly the stated bound. Other root configurations give less.

### Computed (`c104.out`)

- Exact max_{S,T} N_{ℓ^e} for:
  - 2^1..2^12 (1, 4, then 1.5·2^e);
  - 3^1..3^7;
  - 5^1..5^5 (6, 40, 225, 1125, 5625);
  - 7^1..7^4 (9, 70, 784, 7546);
  - 11^1..11^3; 13^1..13^3;
  - all primes 17..97;
  - 17², 19², 23², 29², 31², 37², 43².
- The reduction S ∈ {0} ∪ {ℓ^k}, via N(S, T) = N(λS, λ³T), is exact.
- Every case satisfies the stated local bound and (e + 5)ℓ^e.
- The shipped maxima (6, 9, 40, 54, 70, 225) are reproduced.

### Comparison with the first pass (read after my check)

- We agree on the derivation of the closing conditions, the ℓ > 3 proof and the numerical maxima.
- The first pass missed gap 1: it asserted the ∏(e + 5) consequence although its own ℓ = 3 constant exceeds e + 5.
- Gap 2 is a transcription loss in the note, not a first-pass error.

---

## C105 — bilinear and block bounds

### What I can certify

(a) **PROVED.** Let L ≥ 1, and let c, f, g, h have no common prime factor dividing L. Then
#{(x, y) mod L : cxy + fx + gy + h ≡ 0} ≤ 𝔅(L) = Σ_{x mod L} gcd(x, L) = L∏(1 + e(1 − 1/p)). The bound is attained.

- The count is multiplicative by CRT, and primitivity is a per-p condition.
- At p^e with c a unit: (cx + g)(cy + f) ≡ fg − ch, and #{XY ≡ K} = Σ_X [gcd(X, p^e) | K]·gcd(X, p^e) ≤ 𝔅(p^e).
- At p^e with p | c (the case the sketch omitted):
  - If g is a unit, cx + g is a unit for every x, so each x has exactly one y: p^e ≤ 𝔅 solutions.
  - The case f a unit is symmetric.
  - If p divides c, f and g, then h is a unit and there are no solutions.
- The closed form of 𝔅 follows from Σ_k p^k·#{v(x) = k}.

(b) **PROVED (restricted).** Take a core with gcd(D, uv) = 1, and m ≥ 3 moving primes in blocks U, V, both non-empty.
The number of residue vectors whose frozen coordinates are units mod D satisfies ubC + v²E ≡ 0 (mod D) for at most
D^{m−2}𝔅(D) of them. More precisely the count is ≤ φ(D)^{m−2}𝔅(D). The same bound holds for vectors in which at most
one frozen coordinate is ≡ 0 mod each p | D. This covers every vector of **distinct primes**, because a prime is
≡ 0 mod p only if it is p.

- The identities DU = ubC + v²E and DV = u²C + avE come from b·(1st) + v·(2nd) and a·(2nd) + u·(1st).
- The two congruences are equivalent through u·X ≡ b·Y and v·Y ≡ a·X (mod D). The differences are vED and uCD.
- Freezing step: gcd(D, uv) = 1 and ab ≡ uv (mod p) for each p | D, so a and b are units mod every p | D. This disposes
  of the flagged case "a prime of D divides the core".
- Freeze all but two U-coordinates x, y. The coefficients are c = ubC₀, f = g = ubU₀, h = v²E. This is primitive at p:
  - if no frozen U-coordinate is ≡ 0 mod p, f is a unit;
  - if exactly one is, C₀ = U₀′ is a unit, so c is a unit.
- So (a) applies and the fraction of vectors is 𝔅(D)/D² = D^{−1+o(1)}.

(c) **PROVED with constant 4 at even d; with 2 only CHECKED-NUMERICALLY.** The 2+2 case: unit reciprocal residues x, y
on P and z, w on Q, and T = t + z + w. The child is closable mod d iff x + y ≡ T⁻¹ − s and xy ≡ −hT·zw.

- For each fixed T the solutions are the pairs (x, z) with x(σ − x) ≡ κz(τ − z), where κ = −hT.
- At odd p: complete squares to get X² − κZ² ≡ σ² − κτ².
  - If κ is a square, this becomes UV ≡ K: at most 𝔅(p^e).
  - If κ is a non-square (an unramified norm form): at most p^e(1 + 1/p).
  - If K ≡ 0: at most p^{2⌊e/2⌋}.
  - So the count is ≤ 𝔅(p^e) per T.
- At p = 2: σ and τ are even, and halving them gives X² − κZ² ≡ K' exactly mod 2^e. Then:
  - #{X : X² ≡ c mod 2^e} ≤ 4·2^{⌊v/2⌋};
  - #{Z : v(K' + κZ²) ≥ 2m} ≤ 2·2^{e−m};
  - so the count is ≤ 4(1 + ⌊e/2⌋)2^e ≤ 4𝔅(2^e) per T.
- Totals: at most 𝔅(d)·4^{[2|d]} per T, and d·𝔅(d)·4^{[2|d]} in all.
- COMPUTED (`c105.out`, `c105c.out`): the per-T maximum never exceeded 𝔅(d), and the total never exceeded d𝔅(d), for
  d = 4, 5, 7, 8, 9, 11, 12, 13, 15, 16, 20, 21, 25, 27, 32, 45. So 2d𝔅(d) is very likely true but is not proved at
  even d.

(d) **Mixed triple, PROVED (sympy agrees).** b·eq1 + v·eq2 = −(Dxy − ub(x + y) − v²), and
(Dx − ub)(Dy − ub) = (ub)² + Dv² on that locus. The factors have the same sign because the right side is positive when
D > 0. Note the note claims no positivity, so item A12's "positivity at j = 0" has nothing to check.

### Gaps and fixes

1. **(Moderate.)** "at most D^{m−2}𝔅(D) of the D^m residue vectors". The freezing proof fails for arbitrary residue
   vectors with two frozen same-side coordinates ≡ 0 mod some p | D: then c, f and g are all ≡ 0 mod p and h = v²E can
   be ≡ 0 too.
   - **Fix:** restrict to unit vectors, or to vectors of distinct primes, as in (b).
   - The unrestricted statement held in every case I tested: D = 3, 4, 5, 8, 9, 12, 25, 27 with (k, l) up to (3, 1) and
     (2, 2), and D = 4, 8, 9 with blocks of 4–5 (`c105.out`, `c105b.out`). The largest test, D = 27 with (4, 1), was
     stopped unfinished.
2. **(Minor.)** The 2+2 constant 2 is proved here only for odd d. **Fix:** state 4d𝔅(d), or keep 2 and label it
   checked numerically.
3. **(Wording.)** "every split with at least four moving unit residues pays d^{−1+o(1)}" is ambiguous.
   - The 2+2 fraction is (count)/φ(d)⁴ = d^{−2+o(1)}, i.e. no gain over the two-congruence baseline. In the
     arbitrary-block setting the fraction is D^{−1+o(1)}.
   - "Every split" also needs an argument: any split with ≥ 4 moving residues contains a 3+0, 0+3 or 2+2 sub-split.
     Freeze the rest and use C104 (or its P↔Q mirror) or (c). The count is then ≤ φ(d)^{m−3}·d^{1+o(1)}.
   - **Fix:** state it as "admissible vectors ≤ d^{m−2+o(1)}, i.e. no local gain beyond d^{o(1)}", with this freezing
     sentence.
4. **(Minor.)** The row's "maxima 5, 8, 9, 20, 21 EXACT" is confirmed. I extended it: L = 2, 6, 7, 12, 16 give
   3, 15, 13, 40, 48 = 𝔅(L).

---

## C106 — the ramified 2+1 exception

### What I can certify

- **Setting (PROVED).** x, y, z are the *inverses* of the added primes mod d: two on P and one on Q. Then T = t + z is
  t_child. Closable mod d means d | D_child and d | N_child² + M_child·B_child. This holds iff x + y ≡ T⁻¹ − s and
  xy ≡ −hT(T − t), and then [T(x − y)]² ≡ F(T).
  - sympy agrees with the identity.
  - The note never says the residues are inverses. Without that, "T = t + z" is wrong. **Fix:** say so.
- **Bound (PROVED).** N_d = #{admissible ordered unit triples} ≤ ∏_{p^e∥d, p odd} 2(1 + 4Σ_{k=1}^{e} p^{k/6})p^e
  ≤ ∏ 10(e + 1)p^{7e/6}. So N_d = d^{7/6+o(1)}. If d is even, N_d = 0: t a unit forces z = T − t to be even.
  - For odd p, N_{p^e} = Σ_{T, T−t units} r(F(T)). The factor T⁻² is a square unit, and y is a unit because xy is.
  - F = 4hT⁴ − 4htT³ + s²T² − 2sT + 1 has unit leading coefficient and constant term 1. So F = 4h∏(T − α_i) with the
    α_i integral.
  - A 4-fold root mod p would need F ≡ 4h(T − ρ)⁴. Comparing coefficients gives t = 4ρ, s = 8hρ³, s² = 24hρ² and
    4hρ⁴ = 1, hence 16 ≡ 24, i.e. p | 8. This is impossible for odd p. So the claim "four would force a fourth power"
    is correct, and a fourth power is impossible.
  - Hence each class carries ≤ 3 roots. If v(F(T)) ≥ k, then v(T − α_i) ≥ k/3 for some α_i in that class. So
    n_k ≤ 4p^{e−⌈k/3⌉}, and N ≤ 2Σ_k n_k p^{k/2}.
  - The note's constant 96(e + 1) is valid (it is weaker than mine).
- **Squarefree d (PROVED).** N_p ≤ 2p: r ≤ 2, and r = 1 at roots. So N_d ≤ 2^{ω(d)}d = d^{1+o(1)}.
- **Prime-power refinement (PROVED).** The gain at p^e is ≤ 4(e + 1)p^{max_k(⌊k/2⌋ − ⌈k/3⌉)} ≤ 4(e + 1)p^{⌊e/2⌋/3}.
  This gives the ∏p^{⌊v_p(d)/2⌋} part.
- **Sharpness (PROVED, general family; COMPUTED instances).** Let p ≥ 5 with (3/p) = 1. Let q ∈ ℤ_p be a root of
  3q² + 6q − 1 = 0, and set h = 1/(4q), s = (1 + 3q)/(2q), t = 3 + q.
  - Then F = 4h(T − 1)³(T − q) exactly (sympy: the difference reduces to 0 modulo 3q² + 6q − 1).
  - If q, 1 − q and 2 + q are units, every T ≡ 1 mod p^{⌈e/3⌉} has F(T) ≡ 0 mod p^e. That is p^{e−⌈e/3⌉} values of T,
    each giving p^{⌊e/2⌋} solutions x.
  - So N ≥ p^{e−⌈e/3⌉+⌊e/2⌋}, which equals d^{7/6} when 6 | e.
  - The published (s, t, h) at 11⁶ is exactly this family: q ≡ 1378413, t = q + 3.
  - COMPUTED: N = 20,292,426 at 11⁶ (the shipped count is reproduced) and N = 66,090,154 ≥ 13⁷ at 13⁶.
- **"P-residues agree mod √d" (PROVED, with a precision fix).** At 11⁶, 19,488,502 of the 20,292,426 triples have
  F(T) ≡ 0 mod d, i.e. x ≡ y mod 11³. The other 803,924 = 0.45·d do not. So the statement is true of the excess over d,
  not of every triple. Since x, y are inverse residues, x ≡ y mod 11³ ⇔ the primes agree mod 11³ ✓.

### Gaps and fixes

1. **(Moderate.)** "7/6 is sharp" is supported in the note by one modulus. **Fix:** state the general family above,
   for p with (3/p) = 1 and 6 | e. It contains the shipped instance.
2. **(Moderate — not well posed as written.)** "the gain over d is at most min(H, ∏p^{⌊v_p(d)/2⌋})^{1/3}, where H bounds
   the difference of the two same-side primes". Residue counts mod d do not see prime sizes.
   - **Fix (PROVED form):** restrict to triples with gcd(x − y, d) ≤ H. Two distinct primes with |u − v| ≤ H have
     gcd(u − v, d) ≤ H, and gcd(x − y, d) = gcd(u − v, d).
   - On the T with v_p(F(T)) = k < e, v_p(x − y) = k/2. On F(T) ≡ 0, v_p(x − y) ≥ ⌈e/2⌉.
   - The local gain exponent ⌊k/2⌋ − ⌈k/3⌉ ≤ (k/2)/3. Then the restricted count is ≤ d^{1+o(1)}·H^{1/3}, and the min
     with ∏p^{⌊v_p(d)/2⌋/3} comes from the prime-power refinement.
3. **(Minor.)** The constant "≤ 96(e + 1)p^{7e/6} at p^e" is valid but unexplained. My derivation gives 10(e + 1).
4. **(Minor.)** review-items list item A13 mentions a "realisation remark (adjusting h by zero-sum pairs)". No such remark
   is in NOTE-4 §3.3, so there is nothing to check. Remove it from the checklist, or add the remark to the note.
5. **(Minor.)** At p = 3 the maxima are only (2/3)·3^e (COMPUTED, e ≤ 6). The family needs (3/p) = 1, and the 3-adic
   behaviour is harmless. No fix needed.

### Computed (`c106.out`, `c106_family.out`)

- max over (t, h), with s = 1, of N_{p^e}:
  - 3¹–3⁶: (2/3)·3^e;
  - 5¹–5⁴: 5, 40, 225, 1125;
  - 7¹–7³: 9, 77, 686;
  - 11¹–11³: 14, 220, 3509;
  - 13¹–13²; 17²; 19².
  - Every case is ≤ 1.06·d^{7/6}, and all are far below the proved bound.
- The normalisation s = 1 uses the symmetry (s, t, h) → (λs, t/λ, λ⁴h). It and the r(F) formula were checked against a
  direct count in 16 random cases.
- d = 8, 16: zero admissible triples.
