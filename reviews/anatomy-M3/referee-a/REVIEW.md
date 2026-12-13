# Referee report, packet M3 (C104 second pass, C105, C106), referee A, 2026-12-13

Reviews claims C104 (second pass), C105, C106 of section M (statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../anatomy/NOTE-4.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Sources: the CLAIMS rows rows C104–C106, NOTE-4 §3.1–§3.3, the review-items list
items 11–13 and C.1. Following instructions, I did the C104 check on my own first and only then read the first-pass report
(`reviews/anatomy-three-prime/REVIEW.md`); §1.4 below compares the two. I read no other batch-3 report.
Scripts are in a scratch folder (not shipped) (`n3.py`, `n3b.py`, `b22.py`, `t21.py`, `fam.py`,
`blk.py`; erdos-307 .venv Python, nice 15, one process). I reran `anatomy/exact_checks.py` sections [3.1]–[3.3]; my results agree.

## Summary

| Claim | Verdict | Most serious issue |
|---|---|---|
| C104 | ACCEPT WITH FIXES | The stated ℓ = 3 local bound ((4e + 14)/3)·3^e is **larger** than (e + 5)·3^e for every e ≥ 2, so "N_d ≤ d∏(e + 5)" does not follow from the local bounds as written. The first-pass report makes the same deduction and did not catch this. The inequality is true numerically (true max 3·3^e for e ≤ 8) but is not proved. There is also a missing e ≥ 2 in the ℓ ≡ 1 mod 3 closed form. |
| C105 | ACCEPT WITH FIXES | The block bound's freezing argument works only for **unit** residue vectors (or needs a separate argument), but the claim counts "of the D^m residue vectors". The 2+2 sketch is completable, and I complete it below. One wording problem ("pays d^{−1+o(1)}"). |
| C106 | ACCEPT WITH FIXES | The proof is completable with a better constant (8(e + 1) in place of 96(e + 1)). "7/6 is sharp" is backed by one modulus only. I supply the infinite family (every d = p^{6k} with p ≡ ±1 mod 12). The "realisation remark (zero-sum pairs)" named in review-items list does not appear in NOTE-4. |

## 1. C104: three same-side primes (second pass)

### 1.1 The use statement (derivation)
I rederived it by hand. Appending u, v, w to P gives M₁ = Muvw and s₁ = s + 1/u + 1/v + 1/w. For a later 1+1 close mod d we need
d | D₁ = M₁N(1 − s₁t) and d | N² + M₁B = N²(1 + h·uvw·t). With M, N units this is equivalent to
s₁t ≡ 1 and h·uvw·t ≡ −1. Writing (a, b, c) = (1/u, 1/v, 1/w), the conditions are a + b + c ≡ t⁻¹ − s and abc ≡ −ht. If ℓ | gcd(t, d), then s₁t ≡ 1 mod ℓ
is impossible. **Correct.** (The modulus d is the child's gap, which depends on the triple. NOTE-4 treats it as fixed;
the first-pass report §1 "Caveat" says the same.)

### 1.2 The counting theorem: my own check
- *Multiplicativity:* CRT. **Correct.**
- *Reduction:* the maximum over S equals the maximum over S ∈ {0, ℓ^k}, because (a, b, c) ↦ λ(a, b, c) maps (S, T) to (λS, λ³T). I used this to compute exact maxima (`n3.py`, `n3b.py`):

| ℓ | e = 1, 2, … | max / ℓ^e |
|---|---|---|
| 2 | 1..13 | 0.5, 1, then 1.5 |
| 3 | 1..8 | 1, 1, 2, 2, 3, 3, 3, 3 |
| 5 | 1..6 | 1.2, 1.6, then 1.8 |
| 7 | 1..4 | 9, 70, 784, 7546 |
| 11 | 1..3 | 15, 220, 2541 |
| 13 | 1..3 | 18, 286, 5746 |
| 19, 31 | 1..2 | 24, 646; 39, 1798 |

  Every value is ≤ the stated local bound and ≤ (e + 5)ℓ^e. The NOTE's values 6, 9, 40, 54, 70, 225 are reproduced.
- *ℓ > 3:* I set N = Σ_a r(W(a)/a), with W(a) = a(a − S)² − 4T and W′ = (a − S)(3a − S). The only possible multiple root mod ℓ
  is S/3, where W″ = −2S. Abel summation over the valuation strata gives
  N ≤ 2[φ(ℓ^e) + Σ_{k ≤ e/2} ℓ^{e−2k}R(2k)(ℓ^k − ℓ^{k−1})]. The ball argument (factor W over ℤ_ℓ into a simple root times a quadratic
  g; if v(a−α₁) + v(a−α₂) ≥ j then a lies in one ℤ_ℓ-ball of radius ⌈j/2⌉, or, in the split case with j > 2δ, in two balls) gives
  R(2k) ≤ ℓ^k + 1. Summing gives exactly ℓ^e[(2 − 2/ℓ)(1 + ⌊e/2⌋) + 2/ℓ] ≤ (e + 2)ℓ^e. **Correct.**
- *ℓ = 2:* bound (e + 2)2^e against a true value of 1.5·2^e. I did not re-derive the 2-adic Newton-polygon step line by line. The numbers
  are consistent with it up to e = 13.
- *ℓ = 3:* the identity W(σ + 3x) = 4(σ³ − T) + 27x²(x − σ) for S = 3σ checks in sympy (`blk.py`, output 0).

### 1.3 Gaps in C104
1. **(Moderate; deduction error.) The ℓ = 3 factor exceeds e + 5.** (4e + 14)/3 ≤ e + 5 holds only for e ≤ 1. At
   e = 2 it is 22/3 > 7, and at e = 8 it is 15.33 > 13. So "N_d ≤ d∏(e + 5)" is not a consequence of the three local bounds as
   stated, in either NOTE-4 or the first-pass report (§2, line "Hence N_d ≤ d∏(e + 5)"). The true maxima are 3^{e+1} ≤ (e + 5)3^e
   for e ≤ 8, so the inequality is very likely true, but it is unproved. **Fix (any one):**
   - (a) state N_d ≤ (4/3)·d·∏(e + 5);
   - (b) state d·∏_{ℓ≠3}(e + 5) × ((4e + 14)/3 at ℓ = 3);
   - (c) state d·∏(2e + 5);
   - (d) tighten the ℓ = 3, κ ≥ 3 bookkeeping to reach ≤ (e + 5)3^e.

   Every downstream use (d^{1+O(1/log log d)}, "no local choice gains more than d^{O(1/log log d)}") is unaffected.
2. **(Minor; misstatement.) The closed form ((ℓ − 1)e − 2)ℓ^{e−1} for ℓ ≡ 1 mod 3 fails at e = 1.** At ℓ = 7 it gives 4 against a true 9.
   At ℓ = 13 it gives 10 against 18, at ℓ = 19 16 against 24, and at ℓ = 31 28 against 39. It holds at every e ≥ 2 I computed:
   7²–7⁴, 13²–13³, 19², 31². The first-pass table says e ≥ 2, but the C104 row and NOTE-4 §3.1 drop it. **Fix:** add "e ≥ 2".
3. (Presentation.) NOTE-4 points to a referee report for the proof. A released claim should carry the proof (the
   first-pass §2) in the note or an appendix.

**Certified statement.** For d ≥ 1, S ∈ ℤ/d, T ∈ (ℤ/d)^×: N_d(S, T) ≤ d·∏_{ℓ^e∥d, ℓ≠3}(e + 5)·∏_{3^e∥d}(4e + 14)/3
≤ (4/3)·d·∏(e + 5) = d^{1+O(1/log log d)}. The local bounds hold as stated. For ℓ ≡ 1 mod 3 and e ≥ 2 the maximum is
((ℓ − 1)e − 2)ℓ^{e−1} (COMPUTED in the ranges above). The use statement holds as given.

### 1.4 Comparison with the first pass (read after the check above)
I agree with its ℓ > 3 proof, its derivation, its ℓ = 3 identity and its tables. My ℓ = 3 values 3, 9, 54, 162, then 3^{e+1}, match. It
missed gap 1: its own §2 lists ((4e + 14)/3)·3^e and then asserts ∏(e + 5). My verdict differs only by that fix.

## 2. C105: bilinear and block bounds

### 2.1 Primitive bilinear bound: PROVED in full
Both sides are multiplicative, so it suffices to work at p^e. For fixed x the congruence (cx + g)y ≡ −(fx + h) has
gcd(cx + g, p^e)·[gcd | fx + h] solutions.
- *c a unit:* x ↦ cx + g is a bijection, so the count is ≤ Σ gcd = 𝔅(p^e).
- *p | c, g a unit:* each x gives one y, so the count is p^e ≤ 𝔅.
- *p | c, f a unit:* the symmetric argument in y gives p^e.
- *p | c, f, g:* primitivity makes h a unit, so there are no solutions.

𝔅(p^e) = p^e + e(p^e − p^{e−1}) is correct. The NOTE's sketch covers only the case of a unit c; the non-unit case is the 4-line argument above.
**Add it.** The exact maxima 5, 8, 9, 20, 21 are reproduced by the shipped script.

### 2.2 Block identities
I rederived both by hand:
- DU = ubC + v²E and DV = u²C + avE;
- uX − bY = vDE, so uX ≡ bY (mod D), where X = ubC + v²E and Y = u²C + avE.

If gcd(D, uv) = 1 then also gcd(D, ab) = 1 (since ℓ | D and ℓ | b imply ℓ | uv), so X ≡ 0 ⇔ Y ≡ 0. **Correct.**

### 2.3 Freezing argument (REVIEW item 11)
For a pair x, y in U, C = xy·e_{k−3}(R) + (x + y)·∏R (no constant term). The coefficient f = g = ub·∏R is a unit
**provided the frozen residues are units** and ℓ ∤ ub.
- *A prime ℓ | D dividing the core* (REVIEW's question). Argue prime by prime (CRT) and freeze on whichever side has a unit coefficient:
  - if ℓ | u (so ℓ | b, ℓ ∤ v), freeze in V when |V| ≥ 2; if |V| = 1, X ≡ v² ≢ 0 mod ℓ and the count is 0;
  - if ℓ | v, the same with U.

  So the bound D^{m−2}𝔅(D) holds for **unit** residue vectors, without assuming gcd(D, uv) = 1 (use the single congruence D | X).
- **Gap:** the claim says "of the D^m residue vectors". With non-unit residues the frozen congruence can be non-primitive, and
  the argument says nothing. Numerically the all-residue count stays ≤ 0.8 of the bound for D ∈ {3, 4, 5, 8, 9} and every split with
  m ≤ 6 (`blk.py`), but this is not proved. **Fix:** restrict to unit residues (moving primes coprime to D), which is the case of interest.

### 2.4 Mixed triple (REVIEW item 12)
I verified by hand that b·eq1 + v·eq2 = −(Dxy − ub(x + y) − v²), and that (Dx − ub)(Dy − ub) = (ub)² + Dv² on that locus. The identities script agrees.
- *Positivity for D > 0:* Dxy − ub(x + y) = v² > 0. If both factors were negative, then Dy < ub and x(Dy − ub) − uby < 0, a contradiction. So both
  factors are positive. **Correct.**
- For D < 0 there is no positivity statement. None is claimed in the row; NOTE-4 says nothing about "j = 0" here.

### 2.5 Two plus two (REVIEW item 11, "Cauchy–Schwarz step")
I reconstructed it with reciprocal residues x, y on P and z, w on Q, and τ = T − t:
- closability means x + y = σ := T⁻¹ − s and xy = −hT·zw, with z + w = τ;
- for fixed T the count is #{(x, z) : x(σ − x) ≡ −hT·z(τ − z)}.

For p odd, completing squares gives X² + cY² ≡ N mod p^e with c a unit:
- if −c is a non-square the count is ≤ p^e(1 + 1/p);
- if −c is a square it becomes a product count, ≤ 𝔅(p^e).

So the count per T is ≤ 𝔅. The factor 2 covers p = 2, which I did not prove by hand. Numerically the maximum over **all** (σ, τ, c)
is ≤ 2𝔅(d) for every d ≤ 40 and for d = 45, 49, 64, 81 (`b22.py`; at d = 64 the maximum equals 𝔅(64)). Summing over at most φ(d) values of T
gives ≤ 2d𝔅(d). **Fixes:**
- replace "collision count" with the quadratic-form argument above, and add the 2-adic case;
- "pays d^{−1+o(1)}" is ambiguous. The admissible fraction of the φ(d)⁴ unit vectors is d^{−2+o(1)}, which matches the two-congruence baseline (no gain). Say that.

**Certified statement (C105).**
- (i) The primitive bilinear bound holds as stated, and is sharp at the listed L.
- (ii) For unit residue vectors, with m ≥ 3 and both blocks non-empty, at most φ(D)^{m−2}𝔅(D) ≤ D^{m−2}𝔅(D) satisfy D | ubC + v²E.
- (iii) The mixed-triple identity holds, and both factors are positive when D > 0.
- (iv) The 2+2 count is ≤ 𝔅(d) per T for odd d, so ≤ d𝔅(d) in total. The 2-adic factor 2 is COMPUTED to 2⁶ only.

## 3. C106: the ramified 2+1 exception

### 3.1 Derivation
Closability for reciprocal residues x, y (P) and z (Q) means x + y = T⁻¹ − s and xy = −hT(T − t), with T = t + z. Then T²(x − y)² = F(T).
Rederived by hand; the identities script agrees. **Correct.** A remark worth adding: for even d, T = t + z is even, so there are **no**
admissible triples. Hence only odd d matter, and 2 is invertible.

### 3.2 The d^{7/6+o(1)} bound: completed proof
Let p be odd and let r be a root of F mod p of multiplicity m. Over ℤ_p, F = G·H, where G is monic of degree m with all roots ≡ r and H is a unit on
that class. If v(F(T)) ≥ k then v(T − α_i) ≥ k/m for some root α_i, so T lies in one of m ℤ_p-balls of radius ⌈k/m⌉.
- **m ≤ 3 for p odd.** If F ≡ 4h(T − r)⁴ mod p, comparing coefficients gives 4hr⁴ = 1, s = 8hr³ and s² = 24hr², which together force 16 ≡ 24, so p = 2.
  F mod p is never 0, since its constant term is 1. So the "four would force a fourth power" step is **correct**.
- Hence #{T mod p^e : p^k | F(T)} ≤ 4p^{e−⌈k/3⌉}, since the multiplicities sum to at most 4.
- The square-root count is r(n) ≤ 2p^{k/2} at valuation k < e (and 0 if k is odd), and p^{⌊e/2⌋} if v(n) ≥ e.

The local count is therefore ≤ 2p^e + Σ_{k even, 1 ≤ k < e} 8p^{e − ⌈k/3⌉ + k/2} + 4p^{e − ⌈e/3⌉ + ⌊e/2⌋}
≤ 8(e + 1)p^{7e/6}. So the NOTE's 96(e + 1) is valid but generous. CRT then gives d^{7/6}·∏8(e + 1) = d^{7/6+o(1)}. **PROVED.**

### 3.3 Refinements
- *∏p^{⌊e/2⌋}:* every exponent above is ≤ e + ⌊e/2⌋/3. For even k ≤ 2⌊e/2⌋ we have k/2 − ⌈k/3⌉ ≤ k/6, and ⌊e/2⌋ − ⌈e/3⌉ ≤ ⌊e/2⌋/3.
  So the gain is ≤ (∏p^{⌊v_p(d)/2⌋})^{1/3}·d^{o(1)}, and squarefree d gives d^{o(1)}. **Correct.**
- *The H refinement:* v_p(F(T)) = 2v_p(x − y) and gcd(x − y, d) = gcd(p₂ − p₁, d) ≤ |p₂ − p₁| ≤ H, so only strata with k ≤ 2v_p(gcd) count.
  Summing over the divisor g of d gives ≤ τ(d)·d^{1+o(1)}·H^{1/3}. **Correct**, once read as "triples whose residues come from primes with
  |p₁ − p₂| ≤ H", equivalently gcd(x − y, d) ≤ H. The claim should say this, since as written it mixes residues and primes.

### 3.4 Sharpness
I recounted the 11⁶ family independently and got 20,292,426 ≥ 11⁷. The Taylor valuations are 7, 6, 6, 0, 0. **Confirmed.**

One modulus does not establish an exponent, so here is the general family:
- F(1) = F′(1) = F″(1) = 0 solves to 16h² − 24h − 3 = 0, i.e. h = (3 ± 2√3)/4, with t = (1 + 12h)/(4h) and s = 3/2 + 2h.
- Scaling T shows this is the only case. It requires 3 to be a square mod p, i.e. p ≡ ±1 mod 12, and then gives an exact ℤ_p triple root.
- For d = p^{6k} the T with v(T − 1) ≥ 2k already give ≥ p^{4k}·p^{3k} = d^{7/6} triples.

Checked (`fam.py`):
- 11⁶, sign +: (9, 6, 1), which is the NOTE's family, count 20,292,426;
- 11⁶, sign −: (8, 9, 6), count 20,614,528;
- 13⁶, both signs: count 66,090,154 ≥ 13⁷ = 62,748,517.

For p ≡ ±5 mod 12 there is no triple root even mod p, so no gain (multiplicity ≤ 2). **Fix:** add this family to make "7/6 is sharp" a proof.

Small-modulus exhaustive maxima (`t21.py`; 3², 3³, 3⁴, 5², 5³, 7², 11², 13²) are all ≤ 1.82d, i.e. no gain at small e, as predicted.

### 3.5 Other items
- "The two P-residues agree mod √d in the family" is correct for the excess part. With an exact triple root, v(F) ∈ {0} ∪ [6, ∞) near T ≡ 1.
  The excess comes from v(F) ≥ 6, where x − y ≡ 0 mod 11³.
- The "realisation remark (adjusting h by zero-sum pairs)" listed in review-items list item 13 is **not in NOTE-4**. Either add it or drop it from the review table.

**Certified statement (C106).**
- For odd d and unit s, t, h, the admissible triples number ≤ ∏8(e + 1)·d·(∏p^{⌊e/2⌋})^{1/3} ≤ d^{7/6+o(1)}; there are none for even d.
- The H-refinement holds in the gcd(x − y, d) ≤ H form.
- The exponent 7/6 is attained on d = p^{6k} for every p ≡ ±1 mod 12. The family count at 11⁶ is EXACT.

## 4. What I computed (all reproducible from the scratch scripts)
- Exact max N_{ℓ^e} for C104: ℓ = 2 (e ≤ 13), 3 (e ≤ 8), 5 (e ≤ 6), 7 (≤ 4), 11 and 13 (≤ 3), 19 and 31 (≤ 2).
- The 2+2 per-T maxima for d ≤ 40 and d = 45, 49, 64, 81.
- Block counts over all and over unit residue vectors.
- Exhaustive 2+1 maxima at eight small prime powers.
- The 11⁶ and 13⁶ triple-root families.
- A sympy check of the ℓ = 3 identity.
