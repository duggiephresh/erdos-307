# TREE2: Theorem B, c_B = 10773/10000 = 1.0773 (ceiling of this tree: 1/2 + 1/√3 = 1.0773503…)

2026-11-29. Part of the note set described in `README.md`, which states the status of each component. Labels such as "new, unrefereed" in the text record the state when it was written; the refereeing that followed is recorded in `README.md`.
Certificate: `certify_tree2.py` → `certify_tree2.out` (exact rationals, every band, all PASS).

**Bottom line.**
- **Certified: c = 1.0773** (complete modulo the inputs listed in §1, i.e. BASE.md's own dependencies plus Lemma 7 of
  TREE1.md, whose proof is re-checked in §6).
- **The double-jump case (both members' prefix products jump over [w₁, w₂]) CLOSES: it is empty** (§8.3). The tool is a
  structure lemma (Lemma S, §5): once 2w₂ ≥ 3w₁, a member with no divisor in the window whose prefix jumps must jump at a
  prime q > e^{w₂S/2}, and below q it has exactly one prime P > e^{w₂S}/q, the rest of its small part being < e^{w₁S}/q. Two
  jumpers then leave too little mass below the smaller P for Lemma 1.
- The binding inequality is **STR: 2w₂ − 3w₁ ≥ 0** (Lemma S), together with the light/jumper count LJ (§8.2), which saves
  exactly 1/(2(β+ε)) + 2z₀. Minimum margin at c = 1.0773: STR +0.000232, LJ +0.000239, both at β ≈ 1. At β = 1 STR is
  (2c − 1)² ≤ 4/3, so this tree cannot pass c* = 1/2 + 1/√3 = 1.0773503 (certificate: fails at c = 1.0774).
- Compared with TREE1.md (1.0475): the tree is re-cut. Σ₂/Σ₂′ and III(a)–(d) are replaced by one count Σ* and a
  light/jumper split LL / LJ / JL / JJ of case III. Neither I2 (3w₂ ≥ 5w₁), S1, S2 nor I3a is used.

---

## 0. Statement

Notation as BASE.md §0: L = log x, S = √(L log₂x), "level φ" = e^{φS}, "saving v" = a bound x·e^{−(v+o(1))S}.

> **Theorem B.** N(x) ≤ x·exp(−(1.0773 + o(1))·√(log x·log log x)) as x → ∞.

Not explicit, for the same reason as Theorem W (k = 296,000 auxiliary variables; x₀(k) not computed).

## 1. Inputs and status

Used exactly as in BASE.md (twice refereed), with c₀ replaced by c = 10773/10000:
- Lemma 1.0, §1.3 labelling, Lemmas 1–6, SUBEXP Lemma 1 (congruence), Lemma 3 (Estermann strictly above √q), Lemma 4(b) at λ = 1
  only, Prop. F (forced supply), the Theorem V steps of §4.1–4.2 at θ = c, and the counts IIa (§5.2) and IIb-1 (§5.4)
  verbatim. Lemma 1 and its proof are symmetric in (a, b); (iii)/(iv) are used in both orientations (as BASE §5.7 does).
- **Lemma 7** (TREE1.md §5.2, verified 2026-11-29, ../../reviews/two-cycles-density-below-sqrt2/tree1/REVIEW.md): used once, in Σ* (§7). Its proof is restated and re-checked in §6.
- **New here, unrefereed:** Lemma S (§5), the count Σ* (§7), and the case III split LL / LJ / JJ (§8). Every count is
  written out below.
- **Not used:** model-game options as black boxes, Lemma 5, Lemma 4 with λ < 1, the θ-split, inequality T, I2, I3a,
  TREE1's Σ₂′ and its S1/S2.

## 2. Parameters

- c = 10773/10000, ε₁ = 10⁻⁵, ε = ε₁/2 = 5·10⁻⁶ (band width), **k = 296,000**:
  (k − 2)ε₁ = 2.95998 ≥ c (K1, refereed SUBEXP Lemma 3) and kε₁ = 2.96 > 2(w₂,max + ε₁) = 2.95601 (K2, the draft version of BASE §2.3).
  Every "e^{−2.66S}" error term of BASE becomes e^{−2.95S}.
- r₁ < r₂ roots of t² − 2ct + 1, enclosed by rationals R1 ≤ r₁, R2 ≥ r₂ to 10⁻¹⁵: r₁ = 0.6765815, r₂ = 1.4780185.
- Bands β_j = R1 − ε + jε, j = 0, …, 160,288 (160,289 bands, covering [R1 − ε, R2) ⊇ (r₁, r₂)).
- In band β (BASE §3 with c₀ → c): z_cut = min(β, 1/(2c − β)), w₂ = z_cut − 2ε₁, w₁ = c − 1/(2β) + ε₁, z₀ = w₂ − w₁,
  d_min = max(ε₁, c − 1/(2w₁) + ε₁). **Write A := e^{w₁S}, B := e^{w₂S}** (exact real numbers, not rounded), so B/A = e^{z₀S}.
- Ranges: largest modulus exponent λ = w₂,max + ε₁ = 1.47800; Lemma 4 smoothness levels t ∈ {w₁, β + ε, z_cut} ⊂ [0.3382, 1.4781] (z_cut is used by Prop. F, row 3).

## 3. The case tree

Rows are tested in order; each test is a yes/no property of the cycle. "BASE §x" = that count verbatim with c₀ → c,
2.66 → 2.95.

| # | condition | count | saving | where |
|---|---|---|---|---|
| 0 | b ≤ x e^{−2S} | discard | 2 | BASE §1.2 |
| 1 | a member is H | Theorem V Cases 2, 2′, 3 at θ = c (M = 10, η = 1/10) | ≥ c | BASE §4.1 (6.768, 4.5135, 7.745 ≥ c) |
| 2 | both non-H, β₃ ∉ (r₁, r₂) | T3 / ELEM Prop. 3.1 | ≥ c | BASE §4.2 |
| 3 | band; b has < k primes > e^{z_cut S} | Prop. F | β/2 + 1/(2z_cut) = c | BASE §4.3 |
| 4 | band + Supply; a has a divisor in W_a = [A, Be^{ε₁S}] | IIa: count b, modulus d \| a | w₁ + 1/(2(β+ε)) ≥ c | BASE §5.2 |
| 5 | not 4; a has < k primes > Be^{ε₁S} | **Σ*: count a, modulus d′ \| b, d′ ∈ [e^{d_min S}, Q e^{−ε₁S}]** | d_min + 1/(2w₁) ≥ c | **§7** |
| 6 | not 4; a has ≥ k primes > Be^{ε₁S}; b has a divisor in W_b = [A, B] | IIb-1: count a, modulus d \| b | w₁ + 1/(2(β+ε)) ≥ c | BASE §5.4 |
| 7 | not 4, 6; a ≥ k such primes; **both members light** | **LL: count the lighter, modulus the other's small part, pin own small part** | w₂ + 1/(2(β+ε)) ≥ c | **§8.1** |
| 8 | same; **one light, one jumper** | **LJ: count the jumper X, modulus Y_{≤B}, pin X's jump prime** | 1/(2(β+ε)) + 2z₀ ≥ c | **§8.2** |
| 9 | same; **both jumpers** (the double jump) | **empty** (Lemma S + Lemma 1) | — | **§8.3** |

In rows 7–9 ("case III"), a has no divisor in [A, B] (not row 4) and b has none (not row 6). A member n is **light** if
n_{≤B} < A and a **jumper** otherwise; for a jumper, n_{≤B} ∉ [A, B] gives n_{≤B} > B. Rows 7–9 are the four combinations.

## 4. Inequalities and certificate

`certify_tree2.py` evaluates every parameter exactly (Fractions) at each of the 160,289 band ends β_j (the only values the
proof uses: parameters are defined from β_j, and counts use β_j ≤ β₃ < β_j + ε), and checks:

| name | inequality | used in | min margin (β) |
|---|---|---|---|
| F | β/2 + 1/(2z_cut) − c ≥ 0 | row 3 | 0 exactly (identity) |
| Fg, Fg2 | 0 < c − 1/(2z_cut) ≤ 11 | row 3 | +0.3383, +10.26 |
| zc | z_cut ≤ β | row 3, Supply | 0 |
| I1 | z₀ − 3ε₁ > 0 | windows, (H2) | +0.2752 |
| **STR** | **2z₀ − w₁ ≥ 0 (⇔ 2w₂ ≥ 3w₁ ⇔ B² ≥ A³)** | **Lemma S: rows 5, 8, 9** | **+0.000232 (β = 0.99995)** |
| **LJ** | **1/(2(β+ε)) + 2z₀ − c ≥ 0** | **row 8** | **+0.000239 (β = 0.99995)** |
| JJ | w₂/2 − (w₁ − z₀) > 0 (⇔ B^{3/2} > A²) | rows 5, 9 | +0.1425 |
| SA | z₀ − d_min − ε₁ > 0 | row 5 | +0.0507 |
| IIa | w₁ + 1/(2(β+ε)) − c ≥ 0 | rows 4, 6 | +4.5·10⁻⁶ (by definition of w₁; ε < 2β²ε₁) |
| IIb2 | d_min + 1/(2w₁) − c ≥ 0 | row 5 | +10⁻⁵ (by definition of d_min) |
| IIIb | w₂ + 1/(2(β+ε)) − c ≥ 0 | row 7 | +0.2752 |

Band-independent (also in the script): K1, K2, λ ≤ 2, E (ε/(2β²) < ε₁), Lemma 4 t-range, the H-step numbers, T3 threshold
1/(2c) < R1 − ε, first band β₀/2 + 1/(2β₀) ≥ c, 2 > c. Binding check: at c = 10774/10000, β = 1, 2w₂ − 3w₁ = −3.7·10⁻⁴.

Strictness: I1, JJ, SA are compared with o(1) terms and have fixed positive minimum margins (finitely many bands). STR is used
only in exact divisor combinatorics (Lemma S), where B² ≥ A³ is an exact statement about real numbers; non-strict suffices.
F, IIa, IIb2, IIIb, LJ enter savings ≥ c − o(1), which Theorem B allows.

## 5. Lemma S (structure of a jumper)

**Lemma S.** Let 1 < A < B with B² ≥ A³. Let n be squarefree with no divisor in [A, B] and n_{≤B} ≥ A. Let q be the
smallest prime of n with n_{≤q} ≥ A, and h := n_{<q}. Then:
- (S0) h < A, q < A and hq > B.
- (S1) h has exactly one prime factor P with P > B/q. Put t := h/P. Then t·q < A, i.e. t < A/q.
- (S2) B/q < P < q; hence Pq > B and q > B^{1/2}.
- (S3) The primes of n below q are exactly P and the primes of t.

*Proof.*
1. (S0) h < A by minimality of q. n_{≤q} = hq ≥ A is a divisor of n, so hq > B. q ≤ B because n_{≤B} ≥ A means q exists
   with q ≤ B; q is itself a divisor not in [A, B], so q < A.
2. For every divisor d | h, dq | n, so dq ∉ [A, B]: **d < A/q or d > B/q.**
3. *Every divisor d < A/q of h satisfies d < hq/B.* The complement h/d is a divisor. If h/d < A/q too, then
   h < A²/q². With h > B/q this gives q < A²/B. But q > B/h > B/A, so B/A < A²/B, i.e. B² < A³, contrary to the hypothesis.
   So h/d > B/q, i.e. d < hq/B.
4. *At most one prime of h exceeds B/q.* Two such primes P₁P₂ | h would give h ≥ P₁P₂ > B²/q² > B²/A² ≥ A (as B² ≥ A³),
   contradicting h < A.
5. *At least one does.* Otherwise every prime of h is < hq/B (step 3) < Aq/B < A²/B ≤ B/A. Then h has no divisor in
   [A/q, B/q) (step 2) and all its primes are ≤ (B/q)/(A/q), so Lemma 6(i) (BASE; A/q ≥ 1 as q < A) gives h < A/q,
   contradicting h > B/q.
6. Let P be the unique prime of h above B/q and t = h/P. All primes of h are < q, so P < q; P > B/q gives (S2). t·q is a
   divisor of n with tq = hq/P < hq²/B < Aq²/B < A³/B ≤ B; so tq ∉ [A, B] forces tq < A. (S3) holds because n_{<q} = h = tP. □

Applied with A = e^{w₁S}, B = e^{w₂S}: STR gives B² ≥ A³. Both members in rows 5, 7–9 have no divisor in [A, B] (W_a ⊇
[A, B]). Lemma S is pure divisor combinatorics, exact, with no o(1).

**Corollary C (mass below P).** Let {a, b} ∈ 𝒞*(x), n a member satisfying Lemma S's hypotheses with data (t, P, q), m the other
member. Then m_{<P} > e^{z₀S}/(8XL).
*Proof.* Z := P − 1 > B/A − 1 > 4XL, and P > Z is a prime of n, so Lemma 1 applies at Z: n_{≤Z}·m_{≤Z} ≥ Z/(4XL). By (S3),
n_{≤Z} | t, so m_{≤Z} ≥ (P − 1)/(4XL·t) > (B/(2q))/(4XL·A/q) = e^{z₀S}/(8XL). □

## 6. Lemma 7 (chain lemma; TREE1.md §5.2), re-checked

**Lemma 7.** Let {a, b} ∈ 𝒞*(x), Z > 0, n ∈ {a, b} with other member m, and suppose some prime of a or b exceeds Z (this hypothesis is not used in the proof). Then
consecutive divisors d_i < d_{i+1} of n_{≤Z} satisfy d_{i+1} ≤ K·d_i with K := 8XL·m_{≤Z}.

*Check of the proof.* (1) For a prime r | n_{≤Z}: if r − 1 > 4XL, Lemma 1 at cutoff r − 1 (hypotheses: r − 1 > 4XL; r is a
prime above the cutoff) gives n_{<r}·m_{≤r−1} ≥ (r−1)/(4XL), and m_{≤r−1} | m_{≤Z}, so r ≤ 1 + 4XL·n_{<r}m_{≤Z} ≤ K·n_{<r};
if r − 1 ≤ 4XL then r ≤ 8XL ≤ K·n_{<r}. (2) Induction over the primes r₁ < … < r_t of n_{≤Z}: D_j = D_{j−1} ⊔ r_jD_{j−1}
(disjoint: divisibility by r_j), and r_j ≤ K·max D_{j−1} by (1). For consecutive x < y in D_j: if y ∈ D_{j−1}, its predecessor
x′ in D_{j−1} has x′ ≤ x and y ≤ Kx′; if y = r_jy₀ with 1 < y₀ ∈ D_{j−1}, the predecessor x₀ of y₀ gives r_jx₀ ≤ x and
y ≤ Kr_jx₀; if y = r_j, with x₁ = max{d ∈ D_{j−1} : d < r_j} ≤ x: either x₁ = max D_{j−1} and y ≤ Kx₁, or its successor x₂ in
D_{j−1} exceeds r_j and y < x₂ ≤ Kx₁. In all cases y ≤ Kx. □ (I find the proof correct.)

## 7. Row 5: case Σ* (not IIa; a has fewer than k primes above Be^{ε₁S})

**Structure (BASE §5.3 steps 1–4, unchanged at this c).** a has no divisor in W_a ⊇ [A, B]; a = u·mid·big with mid = the
primes of a in (e^{z₀S}, A), ω(mid) ≥ (L − O(kS))/(w₁S) → ∞, and big = fewer than k primes in (Be^{ε₁S}, 2e^{10S}). In
particular a_{≤B} ≥ mid > A: **a is a jumper**, and Lemma S applies (STR): data (t_a, P_a, q_a), q_a > B^{1/2}.

**Step 1: a divisor of b in the modulus range.** Put Z₁ := P_a − 1 and D₀ := e^{d_min S}.
- By Corollary C, b_{≤Z₁} > e^{z₀S}/(8XL) ≥ D₀ for x large (SA: z₀ − d_min > ε₁ > 0).
- Lemma 7 (n = b, m = a, Z = Z₁; P_a > Z₁ is a prime of a): consecutive divisors of b_{≤Z₁} have ratio ≤ K = 8XL·a_{≤Z₁}.
  By (S3), a_{≤Z₁} | t_a, and t_a < A/q_a (S1), so K < 8XL·A/q_a.
- Let d′ be the smallest divisor of b_{≤Z₁} with d′ ≥ D₀ (it exists since b_{≤Z₁} ≥ D₀); its predecessor is < D₀, so
  d′ < K·D₀ < 8XL·A·D₀/q_a.
- Let Q be the dyadic box of q_a (q_a ∈ (Q, 2Q]). Then Q·q_a > q_a²/2 > B/2 (S2), so
  d′·e^{ε₁S} < 8XL·A·D₀·e^{ε₁S}/q_a < Q·16XL·e^{(w₁ + d_min + ε₁ − w₂)S} ≤ Q for x large, by SA (margin ≥ 0.0507).
So **b has a squarefree divisor d′ ∈ 𝒟_Q := [e^{d_min S}, Q·e^{−ε₁S}]**.

**Step 2: count a.**
- *Class (fixed):* the band, the case label, the dyadic box Q of q_a, the boxes R₁, …, R_k of the variables. (2L)^{k+1} =
  e^{o(S)} classes.
- *Variables:* r₁ < … < r_k, the k smallest primes of a that are ≥ q_a. In particular r₁ = q_a (so the box R₁ = Q). They exist: the primes of a below q_a are P_a and those
  of t_a (S3), and t_a < A/q_a < A/B^{1/2} contains at most (w₁ − w₂/2)/z₀ + 1 = O(1) mid primes, so at least
  ω(mid) − O(1) → ∞ mid primes are ≥ q_a. Boxes: R_i ≥ r_i/2 ≥ q_a/2 > Q/2 ≥ ½·d′·e^{ε₁S} for every d′ ∈ 𝒟_Q (H1), and
  R_i > ½e^{z₀S} ≥ ½e^{3ε₁S} (H2, by I1).
- *Cofactor:* c′ := a/∏r_i. Its primes are P_a, the primes of t_a, the primes of a in (r_k, A), and fewer than k big primes
  in (Be^{ε₁S}, 2e^{10S}). So c′ = e·s with s A-smooth and e having < k prime factors in (A, 2e^{11S}]. c′ ≤ Xx/∏R, and
  log(Xx/∏R) = L + O(kS). Lemma 4(b) (t = w₁ ∈ [0.338, 0.739], λ = 1, j = k): #c′ ≤ (Xx/∏R)·e^{−(1/(2w₁) − o(1))S}.
- *Injectivity:* a ↦ (c′, r₁, …, r_k) is injective.
- *Congruence:* for every squarefree d′ | b, Σ r̄_i ≡ C_{d′}(c′) (mod d′²) (SUBEXP Lemma 1, roles exchanged); (r_i, d′) = 1 since
  gcd(a, b) = 1.
- *Union bound:* every cycle of the class has some d′ ∈ 𝒟_Q dividing b (Step 1), so
  #class ≤ Σ_{c′} Σ_{d′ ∈ 𝒟_Q, μ²(d′)=1} M_{d′}(C_{d′}(c′); R).
- *Lemma 3* (λ = w₁; H1, H2 above): M_{d′} ≤ e^{o(S)}∏R·(d′^{−2} + d′^{−1}e^{−(k−2)ε₁S}). The ∏R cancels;
  Σ_{d′ ≥ e^{d_min S}} d′^{−2} ≤ 2e^{−d_min S}, Σ_{d′ ≤ A} d′^{−1} ≤ 1 + w₁S.
- **Saving:** min(d_min, (k−2)ε₁) + 1/(2w₁) − o(1) ≥ c − o(1) (IIb2; K1: 2.95998 ≥ c).

(This replaces BASE's Σ₁/Σ₂ and TREE1's Σ₂′: the divisor is now always found, because Lemma S makes a's mass below P_a
tiny, which by Lemma 7 makes b's divisors below P_a dense at scale A/q_a, and q_a > B^{1/2} lets the modulus range reach
above d_min + (w₁ − w₂/2).)

## 8. Case III (rows 7–9): not IIa, a has ≥ k primes above Be^{ε₁S}, b has no divisor in [A, B]

Both members have no divisor in [A, B]; both have no prime in [A, B] (for a: none in [A, Be^{ε₁S}]). Variables available:
- for a: the k smallest primes of a above Be^{ε₁S} (branch hypothesis); boxes R_i ≥ ½Be^{ε₁S};
- for b: the k smallest primes of b above e^{z_cut S} = Be^{2ε₁S} (Supply); boxes R_i ≥ ½Be^{2ε₁S}.
In both cases **R_i ≥ ½·d·e^{ε₁S} for every d ≤ B** (H1), and R_i ≥ ½e^{3ε₁S} (H2). For the counted member X, (B) says every
prime of X other than P₁(X), P₂(X) is < e^{(β+ε)S} (for a, via α₃ ≤ β₃).

Lemma 1 at Z = B is available throughout: B > 8XL, and a has primes above B.

### 8.1 Row 7 (LL): both light. Count the lighter member, modulus the other's small part, pin the counted small part

Let f_a := a_{≤B} < A and f_b := b_{≤B} < A. **Class:** band, label, boxes F_a ∋ f_a, F_b ∋ f_b, R₁..R_k. Let X be the member
whose box is not larger (F_X ≤ F_Y; ties: X = a), Y the other; f := f_X ∈ (F, 2F], y := f_Y ∈ (V, 2V], F ≤ V. Levels
φ = log F/S, δ = log V/S.
- *Variables* r_i: X's (see above). H1 holds for modulus y < A ≤ B.
- *Cofactor* m := X/(f·∏r_i): all primes > B (X has none in [A, B], and f contains all below A) and, by (B), < e^{(β+ε)S}
  except possibly P₁(X), P₂(X). m ≤ Xx/(F∏R); Lemma 4(b) (t = β + ε, λ = 1, j = 3): #m ≤ (Xx/(F∏R))·e^{−(1/(2(β+ε))−o(1))S}.
- *Pin:* Lemma 1(iv) at Z = B (fixing Y_{≤B} = y): σ(f) lies in an interval I(y) of length ≤ 8X²L/B. By Lemma 2(b), at most
  min(F, 4F²|I| + 1) squarefree f ∈ (F, 2F] have σ(f) ∈ I(y).
- *Congruence:* Σ r̄_i ≡ C_y(f·m) (mod y²). *Injectivity:* X ↦ (f, m, r) is injective; y is determined by the cycle.
- *Sum:* #class ≤ Σ_{y∼V} Σ_{f: σ(f)∈I(y)} Σ_m M_y(C_y(fm); R)
  ≤ Xx·e^{o(S)}·e^{−S/(2(β+ε))}·min(1, 4F|I| + 1/F)·(2/V + e^{−2.95S}) (Lemma 3, λ = w₁).
- *Saving:* 1/(2(β+ε)) + min(δ + max(0, min(φ, w₂ − φ)), 2.95) − o(1). Lemma 1 at B gives f·y ≥ B/(4XL), so φ + δ ≥ w₂ − o(1);
  φ ≤ δ < w₁ < w₂. If φ ≤ w₂/2: δ + φ ≥ w₂ − o(1). If φ > w₂/2: δ + w₂ − φ ≥ w₂ − o(1).
  **Saving ≥ w₂ + 1/(2(β+ε)) − o(1) ≥ c** (IIIb, margin +0.275; 2.95 > c).

This is BASE III(b)'s count (swapped version, BASE §5.5) with "small part" = everything below B instead of below e^{z₀S}.

### 8.2 Rows 8 (LJ): X a jumper, Y light. Count X, modulus Y_{≤B}, pin X's jump prime at cutoff B

X ∈ {a, b} is the jumper (both orientations are covered by the same text), with Lemma S data (t, P, q); u := X_{<q} = tP;
M := the product of X's primes in (q, A); X_{≤B} = u·q·M. Y is light: v := Y_{≤B} < A.

- **Lower bounds.** By Corollary C, v ≥ Y_{<P} > e^{z₀S}/(8XL) (P < q < A ≤ B, so Y_{<P} | v). And q ∈ (B/A, A) by (S0)
  (q > B/h > B/A).
- **Class (fixed):** band, label, boxes U ∋ u, V ∋ v, Q ∋ q (level ρ = log Q/S), R₁..R_k. M gets no box.
  Every nonempty class has δ := log V/S ≥ z₀ − o(1) and ρ ∈ [z₀ − o(1), w₁).
- **Variables** r₁ < … < r_k: X's (above). **Modulus** v (< A; H1, H2 hold). Put Y_u := Xx/(u·Q·∏R_i) and
  𝒩(y) := {n ≤ y squarefree : n = e·s, s e^{(β+ε)S}-smooth, e with < 3 primes, all in (e^{(β+ε)S}, 2e^{11S}]}.
- **Step 0 (tuples).** X = u·q·M·m₂·r₁⋯r_k with m₂ := X_{>B}/∏r_i. X ↦ (u, q, M, m₂, r) is injective. For fixed v let 𝒯(v) be
  the set of tuples (u, q, M, m₂) arising from cycles of the class with Y_{≤B} = v. Given a tuple, r satisfies
  Σ r̄_i ≡ C_v(uqMm₂) (mod v²) (SUBEXP Lemma 1), (r_i, v) = 1, r_i ∈ (R_i, 2R_i]. So
  #class ≤ Σ_{v∼V} #𝒯(v)·max_C M_v(C; R).
- **Step 1 (properties of a tuple), with n := M·m₂.**
  - (T2) n ≤ Y_u, since X ≤ Xx (Lemma 1.0), q > Q, r_i > R_i.
  - (T3) n ∈ 𝒩(Y_u): n | X, and by (B) every prime of n except possibly P₁(X), P₂(X) is < e^{(β+ε)S}; those two are
    < 2e^{10S} (non-H).
  - (T4) *Unique split.* M's primes are < A; m₂'s primes are > B (X has no prime in [A, B]; for X = b the primes of b in
    (B, e^{z_cut S}] are in m₂). Since A < B, M = n_{≤A} and m₂ = n_{>A}: (u, q, n) determines the tuple.
  - (T5) *Pin.* Lemma 1(iv) at Z = B, fixing Y_{≤B} = v and all of X_{≤B} = uqM except q: 1/q lies in an interval
    I(u, M, v) = I(u, n_{≤A}, v) of length 4XL/(B·σ(v)) ≤ 8X²L/B. σ(v) ≥ 1/(2X) holds for every v with 𝒯(v) ≠ ∅ (Lemma 1(iii)),
    and the length bound then holds for every (u, M), arising or not.
- **Step 2 (pin count, uniform).** For every (u, n, v): #{q ∈ (Q, 2Q] prime : 1/q ∈ I} ≤ 4Q²·8X²L/B + 1
  = Q·(32X²L·Q/B + 1/Q) ≤ Q·e^{−(min(w₂ − ρ, ρ) − o(1))S} ≤ Q·e^{−(z₀ − o(1))S} (Lemma 2(c); ρ < w₁ gives w₂ − ρ > z₀).
- **Step 3 (sum over M by injectivity).** By (T2)–(T5):
  #𝒯(v) ≤ Σ_{u∼U} Σ_{n∈𝒩(Y_u)} #{q : 1/q ∈ I(u, n_{≤A}, v)} ≤ Q·e^{−(z₀−o(1))S}·Σ_{u∼U} #𝒩(Y_u).
  Lemma 4(b) (t = β + ε, λ = 1, j = 3; log Y_u = L + O(kS) since u, Q < A and k fixed; 𝒩 = ∅ if Y_u < 1):
  #𝒩(Y_u) ≤ Y_u·e^{−(1/(2(β+ε)) − o(1))S}. With Σ_{u∼U} 1/u ≤ 1:
  #𝒯(v) ≤ (Xx/∏R)·e^{−(1/(2(β+ε)) + z₀ − o(1))S}, uniformly in v.
- **Step 4 (Lemma 3, v-sum).** max_C M_v ≤ e^{o(S)}∏R(v^{−2} + v^{−1}e^{−2.95S}) (λ = w₁);
  Σ_{v∼V}(v^{−2} + v^{−1}e^{−2.95S}) ≤ 2e^{−δS} + e^{−2.95S}.
- **Saving:** 1/(2(β+ε)) + z₀ + min(δ, 2.95) − o(1) ≥ **1/(2(β+ε)) + 2z₀ − o(1) ≥ c − o(1)** (LJ, margin +0.000239;
  2.95 > z₀).

Inputs: Lemma S, Corollary C, Lemma 1(iii)–(iv), Lemma 2(c), Lemma 3, Lemma 4(b) at λ = 1, SUBEXP Lemma 1, (B). This is BASE
§5.6′'s argument (verified for III(c)) with: the pinned prime = the jump prime q instead of the smallest mid prime; the
modulus = all of Y below B (Y may have mid primes); the lower bound on the modulus from Corollary C (δ ≥ z₀) instead of
(P2) (δ ≥ 2ρ − w₁); and written for X = b as well (BASE's unchecked III(d) remark, here written out: for X = b the pin
fixes a_{≤B} = v, the variables come from b's Supply, and (T4) uses that b has no prime in [A, B]).

### 8.3 Row 9 (JJ, the double jump): empty

Both members are jumpers; Lemma S gives (t_a, P_a, q_a) and (t_b, P_b, q_b). Let Z := min(P_a, P_b) − 1. Then Z > B/A − 1 >
4XL and a prime lies above Z, so Lemma 1 gives a_{≤Z}·b_{≤Z} ≥ Z/(4XL). By (S3), a_{≤Z} | t_a and b_{≤Z} | t_b, so by (S1)
  a_{≤Z}·b_{≤Z} < A²/(q_a q_b).
Say Z + 1 = P_X; by (S2) P_X > B/q_X. Hence (B/q_X − 1)/(4XL) < A²/(q_a q_b), i.e. q_Y < 8XL·A²/B for x large (q_Y is the
other jump prime; here q_X < A ≤ B/2 gives B − q_X ≥ B/2, so 4XL·A²/(B − q_X) ≤ 8XL·A²/B). But q_Y > B^{1/2} (S2). So B^{3/2} < 8XL·A², i.e. (3w₂/2 − 2w₁)·S < log(8XL), contradicting JJ
(w₂/2 − (w₁ − z₀) = 3w₂/2 − 2w₁ ≥ 0.1425) for x large. **Row 9 is empty.** □

**Why TREE1's tree stops and this closes.** In TREE1's tree every count tried reproduces I2 at "jump prime ≈ z₀". Lemma S
shows a jump prime near z₀ is impossible once 2w₂ ≥ 3w₁: the jump prime exceeds B^{1/2}, and below it the jumper's mass is
one prime P plus a part < A/q. The idea (Lemma 7 forcing the other member's part below the jump prime
to level ≥ w₂ − w₁, then a forced modulus plus pin) is exactly what LJ uses (Corollary C is that statement, at the prime P);
in JJ it is not needed, because the forced mass cannot be supplied by a second jumper at all.

## 9. Coverage, classes, union bound

- **Coverage.** Rows 0–9 are tested in order; each is a yes/no property of the cycle; rows 7–9 are the four light/jumper
  combinations of case III. So every cycle of 𝒞*(x) lies in exactly one row.
- **Classes:** (L/log 2 + 2)^6 descriptors (§4.1), 160,289 bands, ≤ 12 labels, (2L)^k boxes R_i, boxes U, V, F, Q
  (O(L) each), 4 choices of which top primes go to e: e^{O(k log₂x)} = e^{o(S)}.
- **Uniformity:** Lemma 4(b) on compact t-ranges with λ = 1 only; Lemma 3 for d ≤ e^{1.478S} (fixed k); Lemmas 1, 2, 7, S
  explicit; the pin count of §8.2 Step 2 uniform in (u, n, v).
- Each class is bounded by counting one member (which determines the cycle): #𝒞*(x) ≤ e^{o(S)}·x·e^{−(c−o(1))S}. With
  Lemma 1.0 and N ≤ 2#𝒞: **Theorem B.** ∎

## 10. (omitted)

The working version located two model-game profiles in the tree here; that check is informational and is omitted.

## 11. Honesty: what is proved, what is not

- **Largest c with a complete proof here: 10773/10000 = 1.0773**, modulo the inputs of §1. The same tree works for every
  rational c < 1/2 + 1/√3 with ε₁ small enough; it cannot reach 1/2 + 1/√3 = 1.07735 (STR fails at β = 1).
- **Conditional / not independently refereed:**
  - Lemma 7 (TREE1; verified 2026-11-29, ../../reviews/two-cycles-density-below-sqrt2/tree1/REVIEW.md; I also re-checked its proof, §6). Used only in Σ*.
  - Lemma S, Corollary C, Σ*, LL, LJ, JJ: new, one author, not refereed.
  - Theorem V's Cases 2/2′/3 and Case 1 at θ = c = 1.0773 > 1: inherited from BASE §4.1–4.2 (refereed at θ = 1.04; only
    the numerical conditions are re-checked here, as TREE1 did at 1.0475).
  - Prop. F at the new c: identity re-checked; the per-m uniformity is BASE's.
  - All of BASE's cited inputs (SUBEXP Lemma 3 internals, Estermann, the Ψ bound, ELEM Prop. 3.1), as in BASE §7.1.
- **Unproved:** nothing above 1.0773 is claimed. The double-jump case is closed (empty), not open.
- **Not used:** a mixed-modulus count q = d₁²·d₂ (unrefereed; would need a re-derivation of SUBEXP Lemma 3 for
  q ≠ d²). It is not needed here: III(a)'s open piece is empty by Lemma S, and the ceiling c* = 1/2 + 1/√3 comes from STR/LJ,
  not from a missing modulus. Whether it helps past c* (the LJ cell at ρ ≈ w₁, δ ≈ z₀) was not examined.
- **Where to look first:** Lemma S step 3 (uses B² ≥ A³ exactly); Corollary C (n_{≤P−1} | t); Σ* Step 1
  (the inequality chain for d′·e^{ε₁S} ≤ Q); LJ (T4)/(T5) for X = b; JJ's final inequality.

## 12. Files

- `TREE2.md`: this file.
- `certify_tree2.py` → `certify_tree2.out`: exact certificate (all bands, all inequalities, binding check,
  and an informational location of two reference profiles). Run: `nice -n 19 python3 -I -B certify_tree2.py > certify_tree2.out` (exit 0).

## Review (2026-11-29): VERIFIED, with one disclosed caveat
Independent referee (../../reviews/two-cycles-density-below-sqrt2/tree2/REVIEW.md; own exact check indep_check.py; brute-force searches for Lemma S: 18,817 integer
instances + 5,195 abstract, zero violations; controls with B² < A³ fail). c = 10773/10000 is proved GIVEN BASE.md and its cited
inputs. Lemma S, Cor. C, JJ, Σ*, LL, LJ (both orientations), coverage, re-parametrisation, certificate: all verified. One referee only.
CAVEAT: Theorem V's Cases 1, 2, 2′, 3 and ELEM Prop. 3.1 are run at θ = 1.0773 > 1; the numerical conditions BASE states were
re-checked, but ELEM's internals (ELEMENTARY_ONE.md §3–4) were outside this referee's scope. A targeted check followed (below).
Cosmetic (C1–C5), applied 2026-11-29: "Lemma 7 under referee" is stale (it is VERIFIED); §2 Lemma 4 t-list omits z_cut; Σ* should say
r₁ = q_a; JJ should state q_X ≤ B/2; Lemma 7's unused hypothesis.

## Check of the Theorem V steps (2026-11-29): the caveat above is CLOSED
V_CHECK.md (+ v_check.py, exact at θ = 26/25, 10773/10000, control 10774/10000): the ELEM steps inherited by BASE and
TREE2 are valid at θ = 1.0773 and at 1.04. Every "θ < 1" in the re-used steps is an artefact of ELEM's statement, except Case 1's
margins (ELEMENTARY_ONE.md l. 144–145), which are ESSENTIAL and fail for θ > 1 exactly when t_b ∈ (r₁, r₂); BASE §4.2 / TREE2 row 2 use
Case 1 only outside that band, and rows 3–9 cover the band with their own counts. H cases hold for every θ ≤ 1.65 (M = 10, η = 1/10).
Not checked there: proofs of cited sub-lemmas (statements only).
