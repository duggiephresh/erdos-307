# TREE3: Theorem C, c_C = 10873/10000 = 1.0873 (ceiling of this tree ≈ 1.08733, set by SA in Σ*)

2026-11-29. Part of the note set described in `README.md`, which states the status of each component. Labels such as "new, unrefereed" in the text record the state when it was written; the refereeing that followed is recorded in `README.md`.
Certificate: `certify_tree3.py` → `certify_tree3.out` (exact rationals, all 170,751 bands, all PASS, exit 0, 16 s).
Brute force: `brute_lemmaS3.py` / `brute_lemmaS3b.py` (Lemma S′), `brute_chain.py` (Lemma 7′), `check_counts.py` (sanity
of the two LJ minimisations; not part of the certificate).

**Bottom line.**
- **Step A succeeds.** LJ as cut in TREE2 is *identically* STR (LJ − STR = ε₁ − ε/(2β(β+ε)) > 0 in every band), and its
  extremal configuration (§2) has the jumper's whole small part in two primes P ≈ B/A, q ≈ A. A **second pin** (on P, at
  the cutoff just below q) gains min(ρ − π, π) = w₁/2 there. Over the whole Lemma-S region the two-pin count saves
  ≥ 1/(2(β+ε)) + 3w₂/2 − w₁, i.e. LJ's margin at β = 1 goes from 0.0002 to 0.14 at c = 1.0773.
- **Step B succeeds.** Lemma S′ (§3): for B³ ≥ A⁴ every jumper is of exactly one of three types S1 (= Lemma S's shape),
  S2 (two primes above B/q), T (a nested second jump). Brute force: 0 violations on 6,333 + 1,544 integer and 2,571 abstract
  instances; the control B³ < A⁴ fails 155 / 144,608 / 577 times. Σ* no longer needs any structure lemma (§4: a density
  argument via Lemma 7′). Rows rebuilt: Σ* (row 5), LJ split 8a (S1: X-count, two pins) / 8b (S2, T: count the light
  member, modulus = the jumper's part below its jump prime, pin a divisor of the light member), JJ empty (row 9).
- **Certified: c = 10873/10000 = 1.0873**, complete modulo the inputs of §1 (BASE's, Lemma 7, V_CHECK), with no mixed
  modulus anywhere (§9).
- **Binding:** SA: z₀ − d_min − ε₁ > 0 (Σ*'s window must exceed its modulus floor), margin +0.000151 at β = 1.11607; it
  fails at c = 1.0874 (−0.00035). The new structural rows are far from binding: LJ2 +0.0725 (β = 0.9906), JJ +0.1014,
  LJ1 +0.1014 (β = 0.9775), S3 +0.2028. F, IIa, IIb2 are 0 / +4·10⁻⁶ / +10⁻⁵ by definition, as in TREE2.

---

## 0. Statement

Notation as BASE.md §0 and TREE2 §0: L = log x, S = √(L log₂x), level φ = e^{φS}, saving v = x·e^{−(v+o(1))S}.

> **Theorem C.** N(x) ≤ x·exp(−(1.0873 + o(1))·√(log x·log log x)) as x → ∞.

Not explicit (k = 310,000 auxiliary variables; x₀(k) not computed), as for Theorems W and B.

## 1. Inputs and status

- **BASE.md** (twice refereed), used exactly as TREE2 §1 uses it, with c = 10873/10000: Lemma 1.0, §1.3, Lemmas 1–4, 6,
  SUBEXP Lemma 1, Lemma 3 (Estermann strictly above √q), Lemma 4(b) at λ = 1, Prop. F, Theorem V steps (§4.1–4.2) at θ = c,
  IIa (§5.2), IIb-1 (§5.4). Lemma 1 is symmetric in (a, b).
- **TREE2.md** (refereed VERIFIED): the case tree rows 0–4, 6, 7 verbatim (with c → 1.0873, e^{−2.95S} → e^{−3.09S}),
  and the bookkeeping of row 8 (Steps 0–4, (T2)–(T5)), which 8a below modifies only by adding one pin.
- **Lemma 7** (TREE1.md §5.2, refereed), and its combinatorial core, stated separately as Lemma 7′ (§4).
- **V_CHECK.md** (θ-genericity of the inherited ELEM steps): its numerical conditions are re-checked at θ = 1.0873 in the
  certificate (ℓ₀ − 0.1 = 0.3599 > 0, s(ℓ₀ − 0.1) = 1.389 > c, M − 4c = 5.65, H cases valid for θ ≤ 1.65).
- **New here, unrefereed:** Lemma S′ (§3), Corollary C′ (§4), the new Step 1 of Σ* (§4), rows 8a, 8b, 9 (§6).
- **Not used:** Lemma S (replaced by S′), STR, the old LJ, the mixed-modulus count (modulus d₁²d₂) (no mixed modulus anywhere), Lemma 5, Lemma 4 with
  λ < 1, model-game options as black boxes.

## 2. Step A: the extremal configuration of LJ and what raises it

**LJ is STR.** With w₁ = c − 1/(2β) + ε₁: 1/(2(β+ε)) + 2z₀ − c = (2z₀ − w₁) + ε₁ − ε/(2β(β+ε)). So TREE2's two binding
inequalities are one inequality; relaxing STR alone cannot help, and raising LJ's saving is necessary.

**TREE2's LJ count** (X the jumper with Lemma S data (t, P, q); Y light, v = Y_{≤B}): saving
1/(2(β+ε)) + min(w₂ − ρ, ρ) + min(δ, 2.95), ρ = level of q, δ = level of v, with only δ ≥ z₀ (Cor. C) used.

**Extremal configuration** (at c = c*, β = 1, where w₁ = 2z₀, w₂ = 3z₀; and at c slightly above c* for the cell with the same
shape): 
- X (jumper): t = 1 (nothing of X below P), P at level z₀ (P ↓ B/A), q at level w₁ (q ↑ A), no prime of X in (q, A) (M = 1),
  X's remaining primes above B. X_{≤B} = Pq at level w₂ (just above B).
- Y (light): v = Y_{≤B} at level z₀, all of it below P, with Y_{≤Z} ≥ Z/(4XL) for every Z < P (Lemma 1 forces this, since
  X_{≤Z} = 1 there); nothing of Y in [P, B].
- Supply: both members' variables (k primes) just above B (resp. e^{z_cut S}); bodies at level β = 1.
- Saving: 1/2 + (w₂ − w₁) + z₀ = 1/2 + 2z₀ = c. **Consistency with Lemma 1:** cutoffs Z < P: Y_{≤Z} ≥ Z ✓ by construction;
  P ≤ Z < q: X_{≤Z}Y_{≤Z} = P·v at level 2z₀ ≥ level Z (tight as Z ↑ q exactly when 2z₀ = w₁, i.e. STR's boundary); q ≤ Z ≤ B:
  level w₂ + z₀ > w₂ ✓; Lemma 7 (derived from Lemma 1) adds nothing. So as far as Lemma 1 / Lemma 7 can tell it is a genuine
  class; it is also allowed by Lemma S (t = 1 < A/q, B/q < P < q).

**Attempts at that configuration (exact gains in levels):**
- (i) **Second pin on P** (Lemma 1(iv) at the cutoff Q = box of q, fixing X_{≤Q} = tP except P, and Y_{≤Q} = v_{≤Q}):
  #P ∈ (Π, 2Π] with 1/P in an interval of length ≤ 8X²L/Q is ≤ 4Π²·8X²L/Q + 1, i.e. gain min(ρ − π, π) = min(w₁ − z₀, z₀) =
  z₀ = w₁/2 = 0.2887. Saving at the extremal point: 1/2 + z₀ + w₁/2 + z₀ = c + w₁/2. **LJ is raised.** Over the whole S1 region
  the minimum is 3w₂/2 − w₁ + 1/(2(β+ε)), attained at ρ = w₂/2, π = ρ, τ = w₁ − w₂/2 (a different point), margin 0.1425 at
  c = 1.0773 (§6.1).
- (i′) Pinning σ(tP) as one factor at Q gains min(τ + π, ρ − τ − π), never more than (i); P·q as one pinned factor needs a
  cutoff above q with X_{≤cutoff} fixed, i.e. M fixed with weight 1 (cost level(M), unbounded): not useful.
- (ii) Counting the light member Y instead (modulus d = X_{<q} = tP, pin a divisor of Y below P): gain τ + π + π/2 − τ = 1.5π
  = 1.5z₀ at the extremal point: worse than (i) there, but it is what closes types S2 and T (§6.2).
- (iii) a mixed-modulus count d₁²d₂: not needed; (i) already gives slack 0.14, and §6.2 uses a square modulus.
- (iv) Lemma 1 at the further cutoff q − 1 (δ ≥ ρ − π − τ) is needed in the proof of (i) (the sub-case π ≤ ρ/2).

So A does not stop: B was carried out.

## 3. Lemma S′ (structure of a jumper for B³ ≥ A⁴)

**Lemma S′.** Let 1 < A < B with **B³ ≥ A⁴**. Let n be squarefree with no divisor in [A, B] and n_{≤B} ≥ A. Let q be the
smallest prime of n with n_{≤q} ≥ A and h := n_{<q}. Then h < A, q < A, hq > B, q > B/A, and exactly one of:
- **(S1)** h = t·P, P prime, B/q < P < q, t < A/q, every prime of t ≤ B/q. (Then q² > B.)
- **(S2)** h = t·P₁·P₂, primes B/q < P₁ < P₂ < q, t < A/q, every prime of t ≤ B/q. (Then q > B/√A, as P₁P₂ ≤ h < A.)
- **(T)** h = t·P·q′, primes with B/A < q′ < A/q, B/(qq′) < P < q′, t < A/(qq′), every prime of t ≤ B/(qq′).
  (Then q < A/q′ < A²/B.)

In every type the **gap prime** p₀ (= P, P₁, P resp.) satisfies n_{<p₀} = t, t < (A/B)·p₀, and p₀ > B/A.

*Proof.* Put A′ = A/q, B′ = B/q.
1. (S0) h < A by minimality of q; hq = n_{≤q} ≥ A is a divisor, so hq > B; q ≤ B is a divisor, so q < A; q > B/h > B/A.
2. For d | h: dq | n, so d ∉ [A′, B′]. Also h > B′.
3. Let g := h_{≤B′}, a divisor of h: g < A′ or g > B′.
4. **Case g < A′.** h = g·Π_h with Π_h the product of the m primes of h above B′; m ≥ 1 since h > B′ > g. If m ≥ 3 then
   B′³ < Π_h ≤ h < A, so q³ > B³/A ≥ A³, contradicting q < A. m = 1 is (S1), m = 2 is (S2), with t = g; these primes are < q
   (primes of h). (S1): q² > qP > B. 
5. **Case g > B′.** Let q′ be the smallest prime of g with g_{≤q′} ≥ A′, h′ := g_{<q′} < A′. Then h′q′ = g_{≤q′} is a divisor of
   h and ≥ A′, so > B′; q′ ≤ B′ is a divisor of h, so q′ < A′; q′ > B′/h′ > B′/A′ = B/A. For d | h′: dq′q | n, so
   d ∉ [A″, B″] with A″ = A/(qq′), B″ = B/(qq′); and h′ > B″. Let g′ := h′_{≤B″}.
   - g′ > B″ is impossible: as in step 5 there would be a prime q″ of g′ with B/A < q″ < A″, so (B/A)³ < qq′q″ < A, i.e.
     B³ < A⁴.
   - So g′ < A″ and h′ = g′·Π′ with Π′ the product of the m′ ≥ 1 primes of h′ above B″. m′ ≥ 2 is impossible:
     B″² < Π′ ≤ h′ < A/q gives B² < A·q·q′² < A·A·q′ < A³·A/B (q′ < A/q and q′ < A/q < A²/B), i.e. B³ < A⁴.
     So h′ = t·P with t = g′ < A″, primes of t ≤ B″, B″ < P < q′.
   - Let M′ := h/(h′q′); its primes exceed q′ > B/A, and M′ < A/B′ = Aq/B (as h < A, h′q′ > B′). If M′ > 1 then q > B²/A²;
     with q < A/q′ < A²/B this gives B³ < A⁴. So M′ = 1 and h = tPq′: (T).
6. Exclusivity: (S1), (S2) have g < A′, (T) has g > B′; (S1) vs (S2) by m.
7. Gap prime: (S1) n_{<P} = t since t's primes ≤ B/q < P; t < A/q < (A/B)P. (S2) same with P₁. (T) n_{<P} = t (t's primes
   ≤ B/(qq′) < P < q′); t < A/(qq′) < (A/B)P. p₀ > B/A: (S1), (S2) p₀ > B/q > B/A; (T) P > B/(qq′) > B/A as qq′ < A. □

Every inequality above is strict except the hypothesis, so **B³ ≥ A⁴ (non-strict) suffices**; it is S3: 3w₂ − 4w₁ ≥ 0.
For B² ≥ A³, (S2) and (T) are empty and Lemma S′ is Lemma S.

**Brute force** (`brute_lemmaS3.out`, `brute_lemmaS3b.out`; exact for integers):
| set | instances | types found | violations |
|---|---|---|---|
| integers, all subsets ≤ 6 of the first 16 primes, 400 rational (A, B) with B³ ≥ A⁴ | 1,544 | S1 | 0 |
| integers built near targeted sizes (primes ≤ 3·10⁶, A ≤ 10⁹), B³ ≥ A⁴ | 6,333 | T 6,230, S1 80, S2 23 | 0 |
| abstract sizes (clustered at a/2, b/3, b − a, a) | 2,571 | S1 1,637, T 694, S2 240 | 0 |
| **controls B³ < A⁴** (same three generators) | 1,863,082 / 15,454 / 22,362 | — | **144,608 / 155 / 577** |
E.g. n = 2·3·5·29, A = 31, B = 54.87 (B³ < A⁴) fits no type. So the test can fail and the hypothesis is used.
(Test strength: the abstract-size part is floating point and the integer part never produces S2 or T; the referee's
stronger brute force is `../../reviews/two-cycles-density-below-sqrt2/tree3-pass1/ref_lemmaS3.py`.)

## 4. Lemma 7′, Corollary C′ and the new Step 1 of Σ*

**Lemma 7′** (the combinatorial core of Lemma 7, TREE1.md §5.2 step (2), refereed). If the primes r₁ < … < r_t of a
squarefree N satisfy r_j ≤ K·r₁⋯r_{j−1} for every j (empty product 1), then consecutive divisors of N have ratio ≤ K.
(Brute force `brute_chain.out`: 20,000 instances, 0 violations; control with one prime above K·prefix: 850/850 fail.)

**Corollary C′.** Let {a, b} ∈ 𝒞*(x), n a member satisfying Lemma S′'s hypotheses (A = e^{w₁S}, B = e^{w₂S}), p₀, t as in
Lemma S′, m the other member. For every Z with p₀/2 ≤ Z < p₀ (in particular Z = p₀ − 1 and Z = Π₀, the dyadic box of p₀):
m_{≤Z} ≥ Z/(4XL·t). *Proof.* Z ≥ p₀/2 > B/(2A) > 4XL; p₀ > Z is a prime of n; n_{≤Z} | n_{<p₀} = t; Lemma 1(ii). □
In particular m_{<p₀} > e^{z₀S}/(8XL) (using t < (A/B)p₀).

**Row 5 (Σ*): not row 4; a has < k primes above Be^{ε₁S}.** BASE §5.3 steps 1–4 (unchanged) give a = u·mid·big with
ω(mid) → ∞, hence a_{≤B} > A: a has a jump prime q_a (smallest prime with a_{≤q_a} ≥ A), q_a < A, a_{≤q_a} > B (no divisor in
W_a ⊇ [A, B]). Let Q be the dyadic box of q_a, D₀ := e^{d_min S}, K₀ := 32XL·D₀·e^{ε₁S}.

*Step 1 (a divisor d′ | b with d′ ∈ 𝒟_Q := [D₀, Q·e^{−ε₁S}]).*
- *Claim:* some prime p | a with p ≤ q_a has a_{<p} ≤ p/K₀. Otherwise every prime p ≤ q_a of a has p < K₀·a_{<p}; by Lemma 7′
  (N = a_{≤q_a}, K = K₀) consecutive divisors of a_{≤q_a} have ratio ≤ K₀; as a_{≤q_a} > B ≥ K₀A (SA, x large:
  K₀A/B = 32XL·e^{−(z₀ − d_min − ε₁)S} → 0), a divisor lies in [A, K₀A] ⊆ [A, B]: contradiction with "not row 4".
- Fix such p, Z := p − 1. Since a_{<p} ≥ 1, p ≥ K₀ > 8XL, so Lemma 1 applies (p > Z is a prime of a):
  b_{≤Z} ≥ (p − 1)/(4XL·a_{<p}) ≥ (p − 1)K₀/(4XL·p) ≥ K₀/(8XL) ≥ D₀.
- Lemma 7 (n = b, m = a, cutoff Z): consecutive divisors of b_{≤Z} have ratio ≤ 8XL·a_{≤Z} = 8XL·a_{<p}. The smallest divisor
  d′ ≥ D₀ of b_{≤Z} satisfies d′ < 8XL·a_{<p}·D₀ ≤ 8XL·D₀·p/K₀ = p·e^{−ε₁S}/4 ≤ q_a e^{−ε₁S}/4 ≤ Q·e^{−ε₁S}/2.
So b has a squarefree divisor d′ ∈ 𝒟_Q. (No structure lemma is used; this replaces TREE2's use of Lemma S and Corollary C.)

*Step 2 (count a)* is TREE2 §7 Step 2 verbatim: variables r₁ < … < r_k the k smallest primes of a that are ≥ q_a (they exist:
a_{<q_a} < A contains ≤ w₁/z₀ + 1 mid primes); R_i ≥ r_i/2 ≥ Q/2 ≥ ½d′e^{ε₁S} (H1) and R_i > ½e^{z₀S} (H2, by I1); cofactor
c′ = a/∏r_i = (A-smooth)·(< k primes in (A, 2e^{11S}]), Lemma 4(b) at t = w₁, λ = 1, j = k; congruence mod d′² (SUBEXP Lemma 1,
roles exchanged); union bound over d′ ∈ 𝒟_Q (class data: band, label, Q, R₁..R_k); Lemma 3 at λ = w₁.
**Saving min(d_min, (k−2)ε₁) + 1/(2w₁) − o(1) ≥ c** (IIb2; K1: 3.09998 ≥ c). Needs SA (strict, margin +0.000151).

## 5. Parameters and the case tree

- c = 10873/10000, ε₁ = 10⁻⁵, ε = 5·10⁻⁶, **k = 310,000**: (k − 2)ε₁ = 3.09998 ≥ c (K1), kε₁ = 3.1 > 2(w₂,max + ε₁) = 3.0283
  (K2). Error terms e^{−3.09S}.
- r₁ = 0.6604261, r₂ = 1.5141739 (rational enclosures to 10⁻¹⁵); bands β_j = R1 − ε + jε, 170,751 bands.
- Per band: z_cut = min(β, 1/(2c − β)), w₂ = z_cut − 2ε₁, w₁ = c − 1/(2β) + ε₁, z₀ = w₂ − w₁, d_min = max(ε₁, c − 1/(2w₁) + ε₁);
  A := e^{w₁S}, B := e^{w₂S}. Largest modulus exponent λ = 1.5142; Lemma 4 levels t ∈ [0.3302, 1.5142].

| # | condition | count | saving | where |
|---|---|---|---|---|
| 0–4 | as TREE2 | discard; Theorem V; T3/ELEM; Prop. F; IIa | ≥ c | TREE2 §3 |
| 5 | not 4; a has < k primes > Be^{ε₁S} | **Σ*** (new Step 1) | d_min + 1/(2w₁) ≥ c | **§4** |
| 6, 7 | as TREE2 (IIb-1; LL) | | w₁ + 1/(2(β+ε)); w₂ + 1/(2(β+ε)) | TREE2 §3, §8.1 |
| 8a | case III; one light, one jumper X of **type S1** | count X, modulus v = Y_{≤B}, **pins on P (cutoff Q) and q (cutoff B)** | 1/(2(β+ε)) + 3w₂/2 − w₁ | **§6.1** |
| 8b | case III; one light Y, one jumper X of **type S2 or T** | **count Y, modulus d = X_{<q}, pin a divisor of Y_{≤Π₀}** | 1/(2(β+ε)) + 5z₀/2 | **§6.2** |
| 9 | case III; both jumpers | **empty** (Lemma S′ + Lemma 1) | — | **§6.3** |

Case III (rows 7–9) as TREE2: neither member has a divisor in [A, B]; a has ≥ k primes above Be^{ε₁S}; b has its Supply.
Light: n_{≤B} < A; jumper: n_{≤B} > B. Lemma S′ applies to every jumper (S3). Variables of either member: its k smallest
primes above Be^{ε₁S} (a) or above e^{z_cut S} (b); R_i ≥ ½·d·e^{ε₁S} for every d ≤ B (H1), R_i ≥ ½e^{3ε₁S} (H2).

## 6. Rows 8a, 8b, 9

### 6.1 Row 8a: X of type S1. Count X; modulus v = Y_{≤B}; pin P at cutoff Q and q at cutoff B

X ∈ {a, b} the jumper with (t, P, q) of type S1; M := product of X's primes in (q, A); X_{≤B} = t·P·q·M. Y light, v := Y_{≤B} < A.
- **Class (fixed):** band, label, boxes T ∋ t, Π ∋ P, Q ∋ q, V ∋ v, R₁..R_k (levels τ, π, ρ, δ). M gets no box.
- **Constraints of a nonempty class** (all o(1) from boxes): ρ ≥ w₂/2 (q² > B); π ≥ w₂ − ρ (P > B/q); π ≤ ρ; τ ≤ w₁ − ρ
  (t < A/q); δ ≥ π − τ (Corollary C′ at Z = P − 1, Y_{<P} | v); δ ≥ ρ − π − τ (Lemma 1 at Z = q − 1: X_{≤q−1} = tP,
  Y_{≤q−1} | v; q − 1 > B/A − 1 > 4XL).
- **Step 0 (tuples), Step 1 (T2)–(T5):** TREE2 §8.2 verbatim with u = tP: X ↦ (t, P, q, n = M·m₂, r) injective;
  (T4) M = n_{≤A}, m₂ = n_{>A}; congruence Σ r̄_i ≡ C_v(tPqMm₂) mod v² (SUBEXP Lemma 1). (Remark: w₁ < β holds
  throughout (margin +0.327, not in the certificate), but row 8a does not need it: band property (B) alone gives the
  smoothness of M. Second referee, ../../reviews/two-cycles-density-below-sqrt2/tree3-pass2/REVIEW.md.)
- **Pin 1 (new).** If 2Π ≤ Q: P ≤ Q < q, so X_{≤Q} = tP (t's primes ≤ B/q < P). Lemma 1(iv) at Z = Q (prime q > Q; Q > 8XL),
  fixing t and Y_{≤Q} = v_{≤Q}: 1/P ∈ I₁(t, v_{≤Q}), |I₁| ≤ 8X²L/Q (σ(v_{≤Q}) ≥ 1/(2X) by Lemma 1(iii) for every arising v;
  for non-arising (t, v) set I₁ = ∅). Lemma 2(c): Σ_{P∼Π, 1/P∈I₁} 1/P ≤ 4Π|I₁| + 1/Π ≤ e^{o(S)}·e^{−min(ρ−π, π)S}, uniformly.
  If 2Π > Q: ρ − π ≤ log 4/S, and Σ_P 1/P ≤ 1 = e^{−(min(ρ−π,π) − o(1))S}.
- **Pin 2** (TREE2 (T5), Step 2): for every (t, P, n, v), #{q ∼ Q : 1/q ∈ I(tP, n_{≤A}, v)} ≤ Q·e^{−(min(w₂−ρ, ρ) − o(1))S}.
- **Step 3.** #𝒯(v) ≤ Σ_{t∼T} Σ_{P∈pin 1} Σ_{n∈𝒩(Xx/(tPQ∏R))} #{q ∈ pin 2} ≤ (Xx/∏R)·e^{−(1/(2(β+ε)) + min(w₂−ρ,ρ) +
  min(ρ−π,π) − o(1))S}, using Lemma 4(b) (t = β + ε, λ = 1, j = 3) for #𝒩 and Σ_{t∼T} 1/t ≤ 1.
- **Step 4** (Lemma 3, λ = w₁; v-sum): factor 2e^{−δS} + e^{−3.09S}.
- **Saving:** 1/(2(β+ε)) + G − o(1), G := min(w₂ − ρ, ρ) + min(ρ − π, π) + min(δ, 3.09).
  **G ≥ w₂ − τ − o(1):** min(w₂ − ρ, ρ) ≥ w₂ − ρ − o(1). If π ≤ ρ/2: G ≥ (w₂ − ρ) + π + (ρ − π − τ). If π > ρ/2:
  G ≥ (w₂ − ρ) + (ρ − π) + (π − τ). And w₂ − τ ≥ w₂ − w₁ + ρ ≥ 3w₂/2 − w₁. (3.09 > every level involved.)
  **Saving ≥ 1/(2(β+ε)) + 3w₂/2 − w₁ − o(1) ≥ c** (LJ1, margin +0.1014). Attained (limit) at ρ = w₂/2, π = ρ, τ = w₁ − ρ.

### 6.2 Row 8b: X of type S2 or T. Count the light member Y; modulus d := X_{<q}; pin a divisor of Y_{≤Π₀}

Let p₀ be X's gap prime (P₁ for S2, P for T), t = X_{<p₀}, Π₀ its dyadic box (level ζ = π₀ − o(1)), d := X_{<q} = h
(squarefree, d < A, coprime to Y). Y = g·g₂·m·r₁⋯r_k with g := Y_{≤Π₀}, g₂ := Y's primes in (Π₀, B], r_i Y's variables,
m := the rest (primes > B; by (B) all < e^{(β+ε)S} except P₁(Y), P₂(Y); for Y = b the primes in (B, e^{z_cut S}] are in m).
- **Existence of a good divisor f | g.** Corollary C′ at Z = Π₀: g ≥ Π₀/(4XL·t). Lemma 7 (n = Y, m = X, cutoff Π₀):
  consecutive divisors of g have ratio ≤ 8XL·X_{≤Π₀} ≤ 8XL·t. Hence if g ≥ Π₀^{1/2} there is f | g with
  f ∈ [Π₀^{1/2}/(8XL t), Π₀^{1/2}]; otherwise take f = g ∈ [Π₀/(4XL t), Π₀^{1/2}). Either way f ∼ F (level φ) has
  **min(φ, ζ − φ) ≥ ζ/2 − τ − o(1)**.
- **Class (fixed):** band, label, boxes D ∋ d, Π₀, T ∋ t, F ∋ f, R₁..R_k (box T is redundant: t = X_{<p₀} is determined
  by d, harmless); each cycle is put in the class of one such f
  (over-counting over the e^{o(S)} splits g = f·g₁ is harmless).
- **Map:** Y ↦ (f, g₁, g₂, m, r) is injective (given the split). **Congruence:** Σ r̄_i ≡ C_d(f g₁ g₂ m) (mod d²) (SUBEXP Lemma 1;
  d | X squarefree). **(H1):** d < A ≤ B, so R_i ≥ ½Be^{ε₁S} ≥ ½de^{ε₁S}; (H2) as in §5.
- **Pin.** X_{≤Π₀} = d_{≤Π₀} (all primes of X below p₀ < q lie in d). Lemma 1(iv), second statement, at Z = Π₀ (prime p₀ > Π₀;
  Π₀ > 8XL), fixing X_{≤Π₀} = d_{≤Π₀} and g₁: σ(g) = σ(f) + σ(g₁) lies in an interval of length ≤ 8X²L/Π₀, so σ(f) ∈
  I(d_{≤Π₀}, g₁), |I| ≤ 8X²L/Π₀ (I := ∅ if σ(d_{≤Π₀}) < 1/(2X); no cycle has that, by Lemma 1(iii)). Lemma 2(b):
  Σ_{f∼F, σ(f)∈I} 1/f ≤ 4F|I| + 1/F ≤ e^{o(S)}e^{−min(ζ−φ, φ)S}.
- **Sum:** #class ≤ Σ_{d∼D} Σ_{g₂} Σ_{g₁} Σ_{f∈pin} Σ_m M_d(C_d(fg₁g₂m); R)
  ≤ e^{o(S)}·Xx·e^{−S/(2(β+ε))}·e^{−min(φ, ζ−φ)S}·Σ_{d∼D}(d^{−2} + d^{−1}e^{−3.09S}) (Lemma 3, λ = w₁; Lemma 4(b) t = β + ε,
  λ = 1, j = 3 for m; Σ1/g₂, Σ1/g₁ ≤ e^{o(S)}: each sum is over integers with all prime factors ≤ B, so is at most
  ∏_{p≤B}(1 + 1/p) = O(log B) = O(S) = e^{o(S)} by Mertens). The d-sum is ≤ 2/D + e^{−3.09S}(1 + w₁S).
- **Saving:** 1/(2(β+ε)) + min(λ_D + min(φ, ζ−φ), 3.09) − o(1), with λ_D = level(d) = τ + (rest of h) and
  min(φ, ζ − φ) ≥ π₀/2 − τ. So λ_D + gain ≥ (h without t) + π₀/2:
  - **S2:** π₁ + π₂ + π₁/2 ≥ 2.5π₁ ≥ 2.5(w₂ − ρ) ≥ 2.5(w₂ − w₁) (P₁ > B/q, q < A, P₂ > P₁).
  - **T:** π + ρ′ + π/2 = 1.5(π + ρ′) − 0.5ρ′ ≥ 1.5(w₂ − ρ) − 0.5(w₁ − ρ) ≥ 1.5w₂ − 0.5w₁ − (2w₁ − w₂) = 2.5z₀
    (P > B/(qq′), q′ < A/q, q < A²/B).
  **Saving ≥ 1/(2(β+ε)) + 5z₀/2 − o(1) ≥ c** (LJ2, margin +0.0725; 3.09 > c). Attained (limit) for T at P, q′ ↓ B/A, q ↑ A²/B,
  t = 1, and for S2 at q ↑ A, P₁ ≈ P₂ ↓ B/A.

(`check_counts.out`: 2·10⁵ random S1 / 2·10⁴ T / 2·10³ S2 configurations, δ at its Lemma-1 minimum: 0 violations of
G ≥ 3w₂/2 − w₁ and of λ_D + π₀/2 ≥ 5z₀/2; sample minima of G − bound: S1 +0.000003, S2 +0.001433, T +0.000000
(sampling is sparse for S2): the closed forms are sharp for S1 and T.)

### 6.3 Row 9 (JJ): empty

Both members are jumpers with gap primes p_a ≠ p_b (coprime). Let X be the member with the smaller gap prime p_X, Y the
other, Z := p_X − 1 (> B/A − 1 > 4XL; p_X > Z is a prime of X). X_{≤Z} = t_X; Y_{≤Z} | Y_{<p_Y} = t_Y. Lemma 1:
t_X·t_Y ≥ (p_X − 1)/(4XL), and t_X < (A/B)p_X, so **t_Y > B/(8XL·A)**. By Y's type:
- S1: t_Y < A/q_Y < A/B^{1/2}; contradiction iff B^{3/2} ≥ 8XL·A², i.e. 3w₂/2 − 2w₁ > 0 (**JJ**, +0.1014);
- S2: t_Y < A/q_Y < A^{3/2}/B; needs 2w₂ − 5w₁/2 > 0 (**JJ2**, +0.2304);
- T: t_Y < A/(q_Yq′_Y) < A³/B² (q_Y, q′_Y > B/A); needs 3w₂ − 4w₁ > 0 (**JJ3**, +0.2028).
All three have fixed positive margins, so the o(1) is absorbed for x large. **Row 9 is empty.** □

## 7. Inequalities and certificate

`certify_tree3.py` (exact Fractions, every band end β_j; same machinery as TREE2's refereed script, new list):

| name | inequality | used in | min margin (β) |
|---|---|---|---|
| F, Fg, Fg2, zc | as TREE2 | row 3 | 0 (identity), +0.3302, +10.24, 0 |
| I1 | z₀ − 3ε₁ > 0 | windows, (H2) | +0.2528 |
| **S3** | 3w₂ − 4w₁ ≥ 0 (B³ ≥ A⁴) | Lemma S′: rows 8, 9 | +0.2028 (0.9775) |
| JJ, JJ2, JJ3 | 3w₂/2 − 2w₁, 2w₂ − 5w₁/2, 3w₂ − 4w₁ > 0 | row 9 | +0.1014, +0.2304, +0.2028 |
| LJ1 | 1/(2(β+ε)) + 3w₂/2 − w₁ − c ≥ 0 | row 8a | +0.1014 (0.9775) |
| LJ2 | 1/(2(β+ε)) + 5z₀/2 − c ≥ 0 | row 8b | +0.0725 (0.9906) |
| **SA** | **z₀ − d_min − ε₁ > 0** | **row 5 (Step 1, H1)** | **+0.000151 (1.11607)** |
| IIa | w₁ + 1/(2(β+ε)) − c ≥ 0 | rows 4, 6 | +4.3·10⁻⁶ (definition of w₁) |
| IIb2 | d_min + 1/(2w₁) − c ≥ 0 | row 5 | +10⁻⁵ (definition of d_min) |
| IIIb | w₂ + 1/(2(β+ε)) − c ≥ 0 | row 7 | +0.2528 |

Band-independent (all OK): K1, K2, λ ≤ 2, E (5.7·10⁻⁶ < ε₁), Lemma 4 range, H steps (6.74, 4.46, 7.73, 3.26 ≤ 11), 2 > c,
T3 threshold 0.4599 < R1 − ε, first band +3.2·10⁻⁶, V_CHECK conditions. Binding check: at c = 10874/10000, SA = −3.5·10⁻⁴ at
β = 1.11607. TREE2's STR is reported for information only: −0.0595 at β = 1.0092 (not used).
Strictness: I1, JJ*, SA are compared with o(1) terms and have fixed positive minima; S3 enters exact combinatorics only.

## 8. Coverage, classes, union bound

Rows 0–9 are yes/no properties tested in order; row 8 splits by the jumper's type, which Lemma S′ makes unique; rows 7–9 are
the light/jumper combinations of case III. Classes: TREE2's list plus the boxes T, Π, Π₀, D, F (O(L) each) and the split
choice for f (≤ τ(g) = e^{o(S)}): e^{o(S)} in all. Uniformity: Lemma 4(b) on compact t-ranges at λ = 1; Lemma 3 for
d ≤ e^{1.515S} with fixed k; Lemmas 1, 2, 7, 7′, S′ explicit; both pin counts in 8a and the pin in 8b are uniform in the
fixed data. Each class is bounded by counting one member: #𝒞*(x) ≤ e^{o(S)}x·e^{−(c−o(1))S}; with Lemma 1.0 and N ≤ 2#𝒞:
**Theorem C.** ∎

## 9. Mixed-modulus layer

**Empty.** No count in TREE3 uses a modulus d₁²d₂. The value without the mixed modulus is the value:
1.0873. (At the old LJ cell a mixed re-cut is not available; it was not needed.)

## 10. Honesty: what is proved, what is not

- **Largest c with a complete proof here: 10873/10000 = 1.0873**, modulo the inputs of §1. This cut cannot pass ≈ 1.08733:
  SA fails (Σ* Step 1 needs Σ*'s window ratio B/A to exceed its modulus floor e^{d_min S}).
- **New, one author, not refereed:** Lemma S′; Corollary C′; Σ* Step 1 (density version); rows 8a, 8b, 9. Where to look
  first: Lemma S′ step 5 (the three B³ < A⁴ exclusions); 8a's constraint δ ≥ ρ − π − τ and the pin-1 edge case 2Π > Q;
  8b's existence of f and the fact that X_{≤Π₀} is determined by d; JJ's choice of the smaller gap prime.
- **Inherited caveats:** Theorem V's Cases and ELEM Prop. 3.1 at θ = c > 1 (V_CHECK: valid; numerical conditions re-checked at
  1.0873, not the cited sub-lemmas); Prop. F's per-m uniformity (BASE); all of BASE's cited inputs (SUBEXP Lemma 3 internals,
  Estermann, the Ψ bound).
- **Unproved:** nothing above 1.0873 is claimed. Possible next levers (not examined): a Σ* re-cut with a lower modulus
  floor or another pinned factor, which is what SA now measures.

## 11. Files

- `TREE3.md` (this file).
- `certify_tree3.py` → `certify_tree3.out`: exact certificate (exit 0).
  Run: `nice -n 19 python3 -I -B certify_tree3.py > certify_tree3.out`.
- `brute_lemmaS3.py` → `.out`, `brute_lemmaS3b.py` → `.out` (Lemma S′, with controls).
- `brute_chain.py` → `.out` (Lemma 7′, with control). `check_counts.py` → `.out` (sanity of §6.1–6.2 minima).

## Review (2026-11-29): VERIFIED
Independent referee (../../reviews/two-cycles-density-below-sqrt2/tree3-pass1/REVIEW.md; own exact certificate indep_cert.py; own brute force ref_lemmaS3.py: 26,838 real
squarefree instances over all three types incl. 7,919 on B³ = A⁴, plus abstract runs; zero violations; controls with B³ < A⁴ fail).
c = 10873/10000 is proved GIVEN BASE.md and its cited inputs (plus Lemma 7 and V_CHECK). Lemma S′, Cor. C′, Lemma 7′, Σ* Step 1,
rows 8a/8b, JJ (all nine type pairs), coverage, inherited rows at 1.0873, certificate: all verified. SA ceiling in
[1.0873297, 1.0873313]. A second independent pass (../../reviews/two-cycles-density-below-sqrt2/tree3-pass2/REVIEW.md, own certificate and brute force) also VERIFIED. Cosmetic C1–C6 (applied 2026-11-29). Not checked: BASE's cited inputs' internals.
