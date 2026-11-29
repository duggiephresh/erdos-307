# REVIEW of TREE2.md (Theorem B, c = 10773/10000)

Independent adversarial referee report, 2026-11-29, on `TREE2.md` (with `certify_tree2.py`/`.out`, `BASE.md` and Lemma 7 of
`TREE1.md`). Every piece below was derived by the referee before comparing it with the text.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Overall verdict

**VERIFIED, given BASE.md and its cited inputs.** "c = 1.0773 is proved" holds on the same footing as BASE's 1.04
and TREE1's 1.0475. I found no fatal or repairable defect. There is one caveat that the author already discloses
(§11): Theorem V's Cases 1, 2, 2′ and 3 are run at θ = 1.0773 > 1. Only their numerical side conditions can be checked
from BASE, and I re-checked those. The internals of ELEM §3–4 at θ > 1 were outside what I was allowed to read. They
carry exactly the status BASE gives them at θ = 1.04.

## Per item

**1. Lemma S: VERIFIED** (PROOF l.101–121).
- Hypotheses: 1 < A < B, B² ≥ A³, n squarefree, n has no divisor in the closed interval [A, B], and n_{≤B} ≥ A. Prefix
  products are taken in increasing order of the primes.
- I re-derived every step. (S0): q ≤ B because n_{≤B} ≥ A, and q ∉ [A, B] gives q < A.
- Step 3 is the only place where B² ≥ A³ is used to bound a complementary divisor. The chain B/A < q < A²/B is correct.
- Step 4: P₁P₂ > B²/q² > B²/A² ≥ A.
- Step 5: Lemma 6(i) is applied to h with the window [A/q, B/q). Every prime of h is < hq/B < A²/B ≤ B/A. A/q > 1.
- Step 6: tq < hq²/B < A³/B ≤ B.
- Brute force (`brute_lemmaS.py`, `brute_lemmaS_b2.py`):
  - Genuine squarefree integers, exact arithmetic: 18,817 instances satisfy the hypotheses. These cover all subsets of
    up to 6 of the first 14 primes on a rational (A, B) grid, the boundary B = A^{3/2} with A = s², and random primes
    below 400. **Zero violations.**
  - Abstract exact sizes, including several primes below the jump, mid-size primes below q that are not the largest
    small prime, and the boundary 2b = 3a: 5,195 instances. **No genuine violation.** The only failures are exact ties
    size(P) = size(q), which cannot happen for distinct primes.
  - Controls with B² < A³ produce violations by the thousand, for example n = 2·3·7, A = 10, B ≈ 12.4 has two primes
    above B/q. So the hunt can detect failures, and the hypothesis is used essentially.

**2. Corollary C: VERIFIED** (l.126–129).
- Z = P − 1 > B/A − 1 = e^{z₀S} − 1 > 4XL. Lemma 1 applies at Z because P > Z is a prime of n.
- n_{≤Z} = n_{<P} divides t, because the primes below P lie among the primes below q, which are {P} ∪ primes(t) by (S3).
- So m_{≤Z} ≥ Z/(4XL·t) > (B/(2q))/(4XL·A/q) = e^{z₀S}/(8XL).
- The forced-large member is m, the other member, at cutoff P − 1. The constants are right.
- (Aside: Lemma 1(i) also forces t to have a prime below P. This is harmless.)

**3. JJ (empty): VERIFIED** (l.256–261).
- Let X be the member with the smaller P, so Z = P_X − 1. Then a_{≤Z} | t_a and b_{≤Z} | t_b, because Z < P_a and Z < P_b.
- This gives (B/q_X − 1)/(4XL) < A²/(q_X q_Y), so q_Y < 4XL·A²/(B − q_X) ≤ 8XL·A²/B, using q_X < A ≤ B/2.
- With q_Y > B^{1/2} this gives 3w₂/2 − 2w₁ < o(1), which contradicts JJ. The certified margin is +0.142523, and my
  grid-free bound is ≥ +0.142518.
- No ordering among q_a, q_b, or between P and the other q, is used. P_a ≠ P_b by coprimality. The "3w₂ > 4w₁" asked about is this
  inequality.

**4. Counts: VERIFIED.**

Σ* (§7, l.144–177):
- I re-derived the chain d′·e^{ε₁S} < 8XL·A·D₀·e^{ε₁S}/q_a < Q·16XL·e^{(w₁+d_min+ε₁−w₂)S} ≤ Q. It uses q_a·Q > q_a²/2 > B/2
  and SA.
- Lemma 7 is applied with n = b, Z = P_a − 1, and K < 8XL·A/q_a, because a_{≤Z} | t_a by (S3).
- The variables are the k smallest primes ≥ q_a. Note that r₁ = q_a, so R₁ = Q. They are mid primes because a has no
  prime in [A, Be^{ε₁S}], and there are enough of them.
- (H1): R_i ≥ r_i/2 > Q/2 ≥ ½d′e^{ε₁S}. (H2): via I1.
- 𝒟_Q depends only on class data. Injectivity and the union bound are correct. c′ = (A-smooth part) × (< k big primes),
  counted by Lemma 4(b) with t = w₁, λ = 1, j = k.
- Lemma 3 is used with λ = w₁. The saving is min(d_min, 2.96) + 1/(2w₁) ≥ c + ε₁.
- Also checked: a in row 5 is a jumper, because log(u·mid) ≥ L − O(kS).

LL (§8.1):
- X is the member with the smaller box, and the modulus is y = Y_{≤B} < A.
- The pin σ(f) ∈ I(y) comes from Lemma 1(iv) at B, in its symmetric form, with length ≤ 8X²L/B. Lemma 2(b) counts f.
- The case analysis φ ≤ w₂/2 versus φ > w₂/2 with φ ≤ δ is correct. The saving is ≥ w₂ + 1/(2(β+ε)), margin +0.275.

LJ (§8.2, both orientations):
- The modulus is v = Y_{≤B} < A. v ≥ e^{z₀S}/(8XL) by Corollary C, because P < B, so Y_{<P} | v.
- q ∈ (B/A, A), so min(ρ, w₂ − ρ) ≥ z₀ − o(1).
- (T4): the split n_{≤A} / n_{>A} is unique because X has no prime in [A, B]. For X = b, b's primes in (B, e^{z_cut S}]
  go into m₂.
- (T5): Lemma 1(iv) at B, fixing Y_{≤B} and X_{≤B}/q. The interval depends on (σ(u) + σ(M), σ(v)), and σ(v) ≥ 1/(2X)
  by Lemma 1(iii). Lemma 1 is symmetric, so X = b is fine.
- Step 2 is uniform in (u, n, v). Step 3 sums M by injectivity into 𝒩(Y_u), using Lemma 4(b) with λ = 1.
- Saving: 1/(2(β+ε)) + z₀ + min(δ, 2.95) ≥ 1/(2(β+ε)) + 2z₀.

All Lemma 3 uses have modulus ≤ A < B ≤ e^{1.478S}. (H1) holds because R_i ≥ ½Be^{ε₁S}, and (H2) holds.

**5. Coverage, classes, union bound: VERIFIED.**
- Rows 4 → 5 → 6 → {7, 8, 9}. "Light" means n_{≤B} < A. "Jumper" means n_{≤B} ≥ A, and then n_{≤B} > B.
- The four light/jumper combinations exhaust rows 7–9, and row 8 covers both orientations.
- Both members have no divisor in [A, B] in rows 7–9: for a because W_a ⊇ [A, B], for b by not-row-6.
- Lemma 1 at B needs a prime above B, and a has ≥ k of them.
- Classes number e^{O(k log₂x)} = e^{o(S)} for fixed k = 296,000. The o(1) is uniform: the compact t-range [0.338, 1.4781]
  for Lemma 4, λ = 1, and finitely many bands.

**6. Re-parametrised BASE rows: VERIFIED numerically; one item inherited.**

I re-checked each of these at c = 1.0773:
- Row 0: 2 > c.
- §4.1, at M = 10 and η = 0.1:
  - M − 3c = 6.768;
  - M − 5c − η = 4.5135 ≥ c;
  - M − 2c − η = 7.745;
  - 3c ≤ 11.
- §4.2: γ ∈ (0, 11], the T3 threshold, and Case 1 ⇔ t ∉ (r₁, r₂).
- Prop. F:
  - the identity β/2 + 1/(2z_cut) = c, and the first band, where z_cut = β;
  - the third exponent, which is 2×F;
  - z_cut ≤ β;
  - Lemma 4 at t = z_cut ∈ [0.677, 1.478]. This t is missing from PROOF §2's list, which is cosmetic.
- IIa: (H1) via e^{z_cut S} = Be^{2ε₁S}; λ = w₂ + ε₁ ≤ 1.47800; margin ε₁ − ε/(2β(β+ε)) > 0 (E: 5.46e−6 < 1e−5).
- IIb-1: (H1) via Be^{ε₁S}.
- K1: 2.95998 ≥ c. K2: 2.96 > 2.95601.
- Lemma 6(i) for u < A in the Σ structure.

Not re-certified, because it is outside my read scope: that ELEM §3–4 (Theorem V) and ELEM Prop. 3.1, including the per-m
uniformity used in Prop. F, contain no hidden θ ≤ 1 or θ ≤ 1.04 constraint beyond those numerical conditions. BASE
asserts this at 1.04 (refereed). TREE2 inherits it at 1.0773 and says so.

**7. Certificate: VERIFIED.**
- certify_tree2.py uses only Fractions in its decisions. The root enclosure is asserted. The bands cover [R1 − ε, R2).
- Each inequality matches the proof. STR is 2z₀ − w₁ = 2w₂ − 3w₁, and JJ is w₂/2 − (w₁ − z₀) = 3w₂/2 − 2w₁.
- Checking only at band left ends is what the proof needs: every parameter is a function of β_j, and β₃ ∈ [β_j, β_j + ε).
- Rerun: the output is byte-identical (`certify_tree2.rerun.out`), exit 0.
- My own check (`indep_check.py` → `indep_check.out`) uses a separate bisection enclosure. It gives the same 160,289
  band ends and the same minima: STR +0.000231622, LJ +0.000239122, SA +0.050727, JJ +0.142523, IIa +4.5e−6,
  IIb2 +1e−5, IIIb +0.2752, I1 +0.2752, F = 0.
- It also adds a grid-free rigorous lower bound on every ε-box of [R1 − ε, R2 + ε]: STR ≥ +2.24e−4, LJ ≥ +2.32e−4,
  SA ≥ +0.0507, JJ ≥ +0.1425.
- The closed form of STR at β = 1, 3/2 + 2/(2c − 1) − 3c − 7ε₁ = +0.000231628, matches. The ceiling (2c − 1)² = 4/3
  falls between c = 1.07735 and 1.0774.

## Cosmetic (none affects correctness)
- C1: §1 and §11 still call Lemma 7 "under referee". TREE1.md now carries a VERIFIED referee note.
- C2: §2's Lemma 4 t-list should include z_cut (Prop. F).
- C3: Σ* step 2 should say explicitly that r₁ = q_a and R₁ = Q.
- C4: JJ should state that q_X < A ≤ B/2 is used in passing to 8XL·A²/B.
- C5: Lemma 7's hypothesis "some prime exceeds Z" is not used by its proof. TREE1's referee noted the same.

## Not checked
- The cited inputs, taken as BASE takes them: ELEM §3–4 and Prop. 3.1 internals at θ = 1.0773; SUBEXP Lemma 3 internals;
  Estermann; the Ψ bound; WINDOW Prop. 3.1; Lemmas 1–6 beyond their statements, though I used them as stated.
- That x₀(k) is finite in any explicit sense. Nothing explicit is claimed.
- Literature and novelty.
