# TREE1: a certified prover strategy above 1.04. Theorem A (c_A = 419/400 = 1.0475)

2026-11-29. Part of the note set described in `README.md`, which states the status of each component. Labels such as "new, unrefereed" in the text record the state when it was written; the refereeing that followed is recorded in `README.md`.
Script: `certify_tree.py` → `certify_tree.out` (exact rationals, 0.5 s).

Notation for the counts (as in BASE.md): **O1** the trivial count; **O2** Theorem V's lattice count (ELEM Prop. 3.1, written LAT2);
**O3** the k-variable count of BASE Lemma 3 (count one member, modulus d² with d a squarefree divisor of the other member);
**O4** the archimedean pin of BASE Lemma 1 at one cutoff, the pinned factor being part of the counted member's small part.

**Bottom line, stated plainly.**
- **Layer A (O1–O4 and BASE Lemmas 1–6 only, as used in BASE.md): certified c_A = 419/400 = 1.0475.**
- The case tree is **BASE's own tree, re-parametrised at c = 1.0475, with one case (Σ₂) replaced by a new count Σ₂′**
  (§5).
- The gain over 1.04 is small (+0.0075). It comes from two facts:
  - (a) BASE's tree, with its parameters recomputed, is valid up to c ≈ 1.0444. Its binding inequality is I3a (Σ₂), not
    the forced supply.
  - (b) Σ₂ can be counted rather than shown empty. After that the binding inequality is I2 (emptiness of III(a)). It fails
    at c = 1.0477 (`certify_tree.out`, "binding check").

---

## 0. Statement

Notation as BASE.md §0: L = log x, S = √(L log₂x), level φ means e^{φS}, "saving v" means a bound x e^{−(v+o(1))S}.

> **Theorem A.** N(x) ≤ x·exp(−(1.0475 + o(1))·√(log x·log log x)) as x → ∞.

It is ineffective, for the same reason as Theorem W (k = 27,202 auxiliary variables, x₀(k) not computed).

## 1. Inputs and their status

All inputs are used **exactly as in BASE.md** (twice refereed), with one change: the numerical value of c₀ is replaced by
c = 419/400. Specifically:
- BASE Lemma 1.0 (size range), §1.3 labelling, Lemma 1 (including (iv), used once with a and b exchanged; Lemma 1 and its
  proof are symmetric in a, b), Lemmas 2–6;
- Prop. F (forced supply), the Theorem V cases of §4.1–4.2 at θ = c, SUBEXP Lemma 1 (congruence), Lemma 3 (Estermann above √q).
- **New here:** Lemma 7 (§5.2). It is a direct consequence of Lemma 1 (1.1), applied at one cutoff (r − 1) per
  prime r of n_{≤Z}, each within Lemma 1's hypotheses. It is proved in full below.
- **Not used:** any LAT2 mirror, Theorem W's numerical certificate (all its inequalities are re-checked here at the new c).

## 2. Parameters

- c = 419/400, ε = ε₁ = 10⁻⁴, **k = 27,202**. k must satisfy (k−2)ε₁ = 2.72 ≥ c (refereed SUBEXP Lemma 3) and
  kε₁ = 2.7202 > 2(w₂,max + ε₁) = 2.71845 (the draft version of Lemma 3, BASE §2.3). BASE's k = 26,602 fails the second for this c.
  Every "e^{−2.66S}" error term of BASE becomes e^{−2.72S}.
- r₁ < r₂ are the roots of t² − 2ct + 1. They are enclosed by rationals R1 ≤ r₁ and R2 ≥ r₂ that agree with the roots to
  10⁻¹². Numerically r₁ = 0.7356407, r₂ = 1.3593593.
- **Bands:** β_j = R1 − ε + jε for j = 0,…,6238. There are 6,239 bands; they cover [R1 − ε, R2) ⊇ (r₁, r₂).
- **In band β:**
  - z_cut = min(β, 1/(2c − β)), w₂ = z_cut − 2ε₁, w₁ = c − 1/(2β) + ε₁, z₀ = w₂ − w₁;
  - d_min = max(ε₁, c − 1/(2w₁) + ε₁);
  - ζ := z₀ − ε₁ (new name for BASE's Σ cutoff exponent).
- **Ranges:**
  - largest modulus exponent λ = w₂,max + ε₁ = 1.35922;
  - θ₀ = w₁/β ≤ 0.54873, so Lemma 4's λ-range in III(c)/(d) is [0.451, 1];
  - Lemma 4 smoothness levels t ∈ [0.3678, 1.3595].

## 3. The case tree: cells, options, parameters

A cell is a tuple (top-level case; band j; case label; dyadic boxes of all specified primes and factors). Rows are tested in
order. "BASE §x" means: the count written there, verbatim, with c₀ replaced by c and 2.66 by 2.72.

| # | condition (in order) | option / count | saving | where |
|---|---|---|---|---|
| 0 | b ≤ x e^{−2S} | discard | 2 | BASE §1.2 |
| 1 | a member is H (P₁ ≥ e^{10S}) | Theorem V Cases 2, 2′, 3 at θ = c, M = 10, η = 1/10 | ≥ c | BASE §4.1 (numbers: 7.805, 6.8575, 4.6625 ≥ c) |
| 2 | both non-H, β₃ ∉ (r₁, r₂) | T3 or ELEM Prop. 3.1 (O2) | ≥ c | BASE §4.2 |
| 3 | band j; b has < k primes above e^{z_cut S} | Prop. F (O2 with Ψ-restricted cofactor) | β/2 + 1/(2z_cut) ≥ c | BASE §4.3 |
| 4 | band j + Supply; a has a divisor in W_a = [e^{w₁S}, e^{(w₂+ε₁)S}] | O3: count b, modulus d \| a | w₁ + 1/(2(β+ε)) ≥ c | BASE §5.2 |
| 5 | not 4; a has < k primes > e^{(w₂+ε₁)S}; v := b_{≤e^{ζS}} has a divisor in [e^{d_min S}, e^{ζS}) | O3: count a (mid primes), modulus d′ \| v | d_min + 1/(2w₁) ≥ c | BASE §5.3 Σ₁ |
| 6 | as 5 but no such divisor, and v ≤ e^{ζS} | **O4: count a, modulus v, pin f = a_{≤e^{ζS}}** | ≥ 1/(2w₁) + min(ζ, 2(ζ − (w₁ − z₀)), 2.72) ≥ c | **§5 below (new, Σ₂′(i))** |
| 7 | as 5 but no such divisor, and v > e^{ζS} | **empty** (Lemma 7 + S2) | n/a | **§5 below (new, Σ₂′(ii))** |
| 8 | not 4; a has ≥ k primes > e^{(w₂+ε₁)S}; b has a divisor in W_b = [e^{w₁S}, e^{w₂S}] | O3: count a, modulus d \| b | w₁ + 1/(2(β+ε)) ≥ c | BASE §5.4 |
| 9 | … III(a) | **empty** (Lemma 1, I2) | n/a | BASE §5.5 |
| 10 | … III(b) | O4: count b, modulus u², pin σ(v) | min(w₂, 2z₀) + 1/(2(β+ε)) ≥ c | BASE §5.5 |
| 11 | … III(c) | O4: count a, modulus v², pin 1/q₁ | 1/(2(β+ε)) + 3w₂ − 4w₁ ≥ c | BASE §5.6 |
| 12 | … III(d) | O4: count b, modulus u², pin 1/p₁ | same | BASE §5.7 |

Rows 6 and 7 replace BASE's "Σ₂ empty", which needs I3a (z₀ − 2d_min ≥ ε₁). I3a fails for c > 1.0444 (min −0.004 at
c = 1.045, β ≈ 1.194). Everything else is BASE's tree.

## 4. The inequalities, and the certificate

`certify_tree.py` evaluates every parameter **exactly** (Fractions) at every one of the 6,239 band endpoints β_j. These are
the only values the proof uses: the band's lower end, plus β_j + ε where BASE writes β + ε. It checks each inequality in
every band. Output (`certify_tree.out`):

| name | inequality | used in | min margin (band β) |
|---|---|---|---|
| F | β/2 + 1/(2z_cut) − c ≥ 0 | row 3 | **0 exactly** (identity on [r₁, r₂], as in BASE) |
| Fg | 0 < c − 1/(2z_cut) ≤ 11 | row 3 (γ) | +0.3677 |
| I1 | z₀ − 3ε₁ > 0 | all windows; (H2) | +0.3429 |
| **I2** | **3w₂ − 5w₁ > 0** | **row 9 (III(a) empty)** | **+0.0011258 (β = 0.99974). The structural binding cell** |
| I2c | 3w₂ − 5w₁ + ε₁ − ε/(2β²) ≥ 0 | rows 11, 12 | +0.0011758 |
| IIa | w₁ + 1/(2(β+ε)) − c ≥ 0 | rows 4, 8 | +7.6·10⁻⁶ (by definition of w₁; E) |
| IIb2 | d_min + 1/(2w₁) − c ≥ 0 | row 5 | +10⁻⁴ (by definition of d_min) |
| **S1** | **1/(2w₁) + min(ζ, 2(ζ − (w₁ − z₀))) − c ≥ 0** | **row 6 (new)** | +0.2073 |
| **S2** | **2z₀ − w₁ − d_min − ε₁ > 0** | **row 7 (new); also gives w₁ − z₀ < ζ** | +0.0236 |
| IIIb, IIIb′ | w₂ + 1/(2(β+ε)) − c ≥ 0; min(w₂, 2z₀) + 1/(2(β+ε)) − c ≥ 0 | row 10 | +0.3433, +0.1810 |
| T | β − w₁ > 0 | rows 11, 12 (θ-split) | +0.3677 |

The script also checks:
- band-independent: K1, K2, λ, θ₀max, E, the H-step numbers, the T3 threshold;
- I2 fails for c = 10477/10000 at β = 1 (3w₂ − 5w₁ = −0.000874), so this tree cannot give 1.0477;

**Why exact pointwise checks suffice (no interval bisection).** The tree's parameters in band j are defined from the single
rational β_j, as in BASE §3. Each count in BASE §5 uses only these parameters and the band bounds β_j ≤ β₃ < β_j + ε.
So the proof needs each inequality exactly at the finitely many β_j. The checks are exact rational comparisons, and nothing
is sampled. The only real-number objects are r₁, r₂, and they enter only through the covering statement
[β₀, β_J + ε) ⊇ (r₁, r₂), which is checked with the rational enclosures.

**Strict inequalities and the o(1).** I1, I2, S2 and T are needed with a uniform positive gap, because they are compared
against o(1) terms coming from Lemma 1 (log(4XL)/S) and from dyadic rounding. There are finitely many bands and each margin
is a positive rational, so the minimum margin (≥ 0.0011) is a fixed positive gap. The non-strict ones enter a saving
s ≥ c − o(1), which is what Theorem A allows (as in BASE §4.3).

## 5. The new case Σ₂′ (rows 6–7), written in full

Setting (BASE §5.3, Σ):
- we are in band β, with (B) and (Supply);
- not IIa, so a has no divisor in W_a;
- a has fewer than k primes above e^{(w₂+ε₁)S}.

From BASE §5.3 steps 1–5 (unchanged, valid at this c): a = u·mid·big, where
- u = a_{≤e^{z₀S}} < e^{(w₁−z₀)S};
- mid is the product of a's primes in (e^{z₀S}, e^{w₁S}); there are at least k of them;
- big is the product of fewer than k primes in (e^{(w₂+ε₁)S}, 2e^{10S}).

Put Z := e^{ζS} with ζ = z₀ − ε₁, f := a_{≤Z} (so f | u and γ′ := log f/S < w₁ − z₀), and v := b_{≤Z} with δ := log v/S.
Row 5 (Σ₁) is BASE's. Rows 6 and 7 cover the cycles where v has no divisor in [e^{d_min S}, Z).

### 5.1 Row 6: δ ≤ ζ. Count a with modulus v and the whole of a_{≤Z} pinned (an O4 count, f ⊆ X_{≤Z})

**What is fixed (the class).** The class fixes the dyadic boxes V, F and R₁, …, R_k with v ∈ (V, 2V] and f ∈ (F, 2F]. There
are (2L)^{k+2} = e^{o(S)} classes.

**Variables.** r₁ < … < r_k are the k smallest mid primes of a. Their boxes satisfy R_i ≥ ½e^{z₀S} = ½e^{(ζ+ε₁)S} ≥ ½·v·e^{ε₁S},
using v ≤ Z; this is (H1). Also R_i ≥ ½e^{3ε₁S} by I1; this is (H2). Every r_i > e^{z₀S} > Z, so the cutoff lies strictly
below every variable.

**Cofactor.** c′ := a/(f·∏r_i). Its primes are all > Z. They are:
- the primes of u in (Z, e^{z₀S}];
- the remaining mid primes, all < e^{w₁S};
- fewer than k big primes, all in (e^{w₁S}, 2e^{11S}].

So c′ ≤ Xx/(F∏R), and Lemma 4(b) (t = w₁ ∈ [0.3678, 1.3595], λ = 1, j = k) gives
  #c′ ≤ (Xx/(F∏R))·e^{−(1/(2w₁) − o(1))S}.
Here log(Xx/(F∏R)) = L + O(kS), which is the range of Lemma 4.

**Injectivity.** a ↦ (f, c′, r₁, …, r_k) is injective. f is determined by a, and r is determined by a and the class.

**Congruence.** v | b is squarefree, and the r_i are distinct primes not dividing f c′. SUBEXP Lemma 1 (roles exchanged) gives
Σ r̄_i ≡ C_v(f c′) (mod v²). This class depends only on (v, f c′).

**Pin.** We apply Lemma 1 at Z:
- Z ≥ 8XL;
- a_{>Z} > 1, because a has mid primes;
- a_{≤Z} = f and b_{≤Z} = v.

By (iv) with a and b exchanged (A₁B₁ ∈ [1 − 4XL/Z, 1) and B₁ ≥ 1/(2X)), **given v, σ(f) lies in an interval I(v) with
|I(v)| ≤ 8X²L/Z.** By Lemma 2(b), applied to distinct squarefree f ∈ (F, 2F], the number of such f is at most
min(F, 4F²|I(v)| + 1).

**Sum.** Each cycle of the class is counted at least once:
  #class ≤ Σ_{v∼V, v≤Z} Σ_{f∼F, σ(f)∈I(v)} Σ_{c′} max_C M_v(C; R₁, …, R_k).
- Lemma 3 (d = v ≤ e^{ζS}, λ = 1.3593) gives max_C M_v ≤ e^{o(S)}∏R·(v^{−2} + v^{−1}e^{−2.72S}).
- Σ_{v∼V}(v^{−2} + v^{−1}e^{−2.72S}) ≤ V^{−1} + e^{−2.72S}.

Hence
  #class ≤ e^{o(S)}·x·e^{−S/(2w₁)}·min(1, 4F|I| + F^{−1})·(V^{−1} + e^{−2.72S}),
with min(1, 4F|I| + F^{−1}) ≤ e^{−(max(0, min(γ′, ζ − γ′)) − o(1))S}.

**Saving.** The saving is
  s ≥ 1/(2w₁) + min( δ + max(0, min(γ′, ζ − γ′)), 2.72 ) − o(1).

Lemma 1 (1.1) at Z gives f·v ≥ Z/(4XL), so γ′ + δ ≥ ζ − o(1). Also γ′ < w₁ − z₀ < ζ, where the second inequality is S2.
- If γ′ ≤ ζ/2: δ + γ′ ≥ ζ − o(1).
- If ζ/2 < γ′ < ζ: δ + ζ − γ′ ≥ 2(ζ − γ′) − o(1) > 2(ζ − (w₁ − z₀)) − o(1).

So s ≥ 1/(2w₁) + min(ζ, 2(ζ − (w₁ − z₀)), 2.72) − o(1) ≥ c − o(1), by S1 (margin +0.207) and 2.72 > c.

This is an O4 count of the same shape as BASE III(b): pin the whole small part of the counted member, with modulus the
other member's small part. Only the roles and the parameters differ.

### 5.2 Row 7: δ > ζ is empty. Lemma 7 (the chain lemma)

**Lemma 7.** Let {a, b} ∈ 𝒞*(x), let Z > 0, let n ∈ {a, b} with other member m. (A hypothesis "some prime of a or b exceeds Z" is not used in the proof below; the
application in row 7 happens to satisfy it.)
Then the divisors 1 = d₀ < d₁ < … of n_{≤Z} satisfy d_{i+1} ≤ K·d_i with K := 8XL·m_{≤Z}.

*Proof.*
1. **Each prime r | n_{≤Z} satisfies r ≤ K·n_{<r}**, where n_{<r} is the product of the primes of n below r.
   - If r − 1 > 4XL, apply Lemma 1 (1.1) at the cutoff r − 1. This is allowed: r − 1 > 4XL, and r | n with r > r − 1, so a
     prime lies above the cutoff. We get a_{≤r−1}·b_{≤r−1} ≥ (r − 1)/(4XL). Here n_{≤r−1} = n_{<r} and m_{≤r−1} | m_{≤Z}.
     So r ≤ 1 + 4XL·n_{<r}·m_{≤Z} ≤ K·n_{<r}.
   - If r − 1 ≤ 4XL, then r ≤ 8XL ≤ K·n_{<r} trivially.
2. **Induction on the primes r₁ < … < r_t of n_{≤Z}.** Let D_j be the set of divisors of r₁⋯r_j. Suppose consecutive elements
   of D_{j−1} have ratio ≤ K. Then D_j = D_{j−1} ∪ r_jD_{j−1}, and by step 1, r_j ≤ K·r₁⋯r_{j−1} = K·max D_{j−1}. Let x < y be
   consecutive in D_j. We show y ≤ Kx in three cases.
   - **y ∈ D_{j−1}, y > 1.** Let x′ be the predecessor of y in D_{j−1}. Then x′ ∈ D_j and x′ < y, so x′ ≤ x. Hence
     y ≤ Kx′ ≤ Kx.
   - **y = r_j·y₀ with y₀ ∈ D_{j−1}, y₀ > 1.** Let x₀ be the predecessor of y₀ in D_{j−1}. Then r_jx₀ ∈ D_j and r_jx₀ < y, so
     r_jx₀ ≤ x. Hence y ≤ r_j·Kx₀ ≤ Kx.
   - **y = r_j.** Let x₁ be the largest element of D_{j−1} below r_j. It exists because 1 < r_j, and x₁ ≤ x.
     - If x₁ = max D_{j−1}, then y = r_j ≤ K·x₁ ≤ Kx.
     - Otherwise the successor x₂ of x₁ in D_{j−1} satisfies x₂ > r_j, because r_j ∉ D_{j−1}. So y = r_j < x₂ ≤ Kx₁ ≤ Kx. □

**Row 7 is empty.**
1. Apply Lemma 7 with n = b and Z = e^{ζS}. A prime of a lies above Z, namely a mid prime. So m_{≤Z} = a_{≤Z} = f, and
   K = 8XL·f.
2. The divisors of v run from 1 < e^{d_min S} (d_min ≥ ε₁ > 0) up to v > Z. None of them lies in [e^{d_min S}, Z).
3. So some consecutive pair has d_i < e^{d_min S} and d_{i+1} ≥ Z. Hence Z·e^{−d_min S} ≤ K = 8XL·f, and so
   γ′ ≥ ζ − d_min − o(1).
4. But γ′ < w₁ − z₀. So ζ − d_min − (w₁ − z₀) < o(1), i.e. 2z₀ − w₁ − d_min − ε₁ < o(1).
5. This contradicts S2, whose minimum is +0.0236, for x large. □

*Remark.* Lemma 7 is the multiplicative form of the classical "each element ≤ 1 + sum of the smaller ones ⇒ the subset sums
are dense". It has one o(1) in total, not one per prime, because it is applied multiplicatively. It is the main tool of the
exploration in §9 ("chain gaps").

## 6. Coverage, discretisation and the union bound

- **Coverage.** This is BASE §6's table with Σ₂ replaced by rows 6 and 7. Rows 6 and 7 split "no divisor in
  [e^{d_min S}, Z)" by v ≤ Z versus v > Z, so the rows are exclusive and exhaustive.
- **Discretisation.** The only real parameter rounded is β₃. It is rounded down to its band. The loss (β versus β + ε) is
  absorbed by E (ε/(2β²) = 9.24·10⁻⁵ < ε₁). This is BASE's own discretisation, checked here at the new c. Every other
  continuous quantity is handled by dyadic boxes, each costing log 2/S = o(1), and the number of boxes is e^{o(S)}. So no
  further discretisation lemma is needed.
- **Number of classes.** The classes are:
  - (L/log 2 + 2)^6 descriptors;
  - 6,239 bands;
  - at most 13 case labels;
  - (2L)^k boxes of the variables;
  - the boxes of U, V, F, Q and μ (O(L) each);
  - 4 choices of which top primes go into e.

  In all, e^{O(k log₂x)} = e^{o(S)} for fixed k.
- **Uniformity.** Every e^{o(S)} is uniform over classes, for these reasons:
  - Lemma 4 is applied on compact t- and λ-ranges (§2);
  - Lemma 3 on d ≤ e^{1.3593S};
  - Lemma 5 for μ ≤ 3L (BASE III(c)/(d));
  - Lemmas 1, 2 and 7 are explicit.
- **Conclusion.** #𝒞*(x) ≤ e^{o(S)}·x·e^{−(c−o(1))S}, and Theorem A follows as in BASE §6. ∎

(Sections 7–9 of the working version, which located a model-game profile in the tree, discussed an unused pin variant and
recorded unsuccessful explorations, are omitted. None of them is used in the proof.)

## 10. Gaps and caveats (complete list)

- **Not proved:** any constant above 1.0475 by this tree (TREE2–TREE8 go further).
- **Outside BASE's literal statements:**
  - Lemma 1(iv) is used with a and b exchanged (row 6). Lemma 1 and its proof are symmetric in (a, b), so this is a
    relabelling, not an extension.
  - Lemma 7 is new. It is proved in §5.2 from Lemma 1 (1.1), at cutoffs r − 1 > 4XL only.
- **Inherited:**
  - Theorem W's own dependencies (BASE §7.1), and its ineffectivity.
  - The forced supply (row 3) saves exactly c + o(1), with zero slack, as in BASE.
  - The three "FAIL" lines of the original referee certificate are irrelevant here. That certificate is not used; every
    inequality is re-checked pointwise.
- **Not re-derived:** BASE §5.6–5.7's θ-split. Its side conditions (T, θ₀max = 0.549, the
  λ-range [0.451, 1]) are re-checked here, and the value inequality I2c is certified too.
- **Largest c for which everything is complete:** 419/400 = 1.0475.

## 11. Files

- `TREE1.md`: this file.
- `certify_tree.py`: generates the 6,239 band cells and checks every inequality exactly. Also does the binding check and
  locates a reference profile (informational only).
- `certify_tree.out`: its output (all PASS).

## Review (2026-11-29): VERIFIED
Independent referee (../../reviews/two-cycles-density-below-sqrt2/tree1/REVIEW.md; own exact check ref_check.py; the script re-run byte-identical): c = 419/400
= 1.0475 is proved, on the same footing as BASE's 1.04 (rests on BASE.md and its cited inputs, not re-checked). Lemma 7,
Σ₂′ (rows 6–7), the re-parametrisation (k = 27,202 needed: K2 fails at 26,602), certificate, coverage: all verified. One referee only.
Cosmetic, applied 2026-11-29: Lemma 7's hypothesis "some prime exceeds Z" is unused; row 6 table entry (l. 70) lacks the 2.72 term
that the text (l. 180) has; l. 35 "boundedly many cutoffs per prime" should read "one cutoff per prime"; l. 311 undersells the
III(c)/(d) check (I2c is certified too). Not checked: the omitted §§7–9.
