# TREE4: Σ* re-cut by counting b with the jump modulus. Theorem D1 (c = 1.0976) and Theorem D2 (c = 1.1123)

2026-11-29. Part of the note set described in `README.md`, which states the status of each component. Labels such as "new, unrefereed" in the text record the state when it was written; the refereeing that followed is recorded in `README.md`.
Certificates: `certify_tree4.py D1` → `certify_tree4_D1.out`, `certify_tree4.py D2` → `certify_tree4_D2.out` (exact rationals,
every band: 180,988 resp. 194,819 bands, all PASS, exit 0). Brute force: `brute_modulus.py` → `brute_modulus.out`.
Step A: `extremal_sigma.py` → `extremal_sigma.out`.

**Bottom line.**
- **Step A.** Σ*'s count (TREE3 §4) stops because its Step 1 needs a prime p ≤ q_a of a with p/a_{<p} ≥ e^{(d_min+ε₁)S}, while
  the divisor-free window only forces one with p/a_{<p} > e^{z₀S}. Just above the ceiling there are jumpers a whose prefix
  gaps all lie in (z₀, d_min + ε₁) (configurations E1 of type S1 and E2 of type T, §2, consistent with every Lemma 1 cutoff).
  Then Lemma 1 forces b's mass below the gap prime only up to level δ ≈ gap < d_min, b has no divisor in 𝒟_Q, and the count
  without it saves δ + 1/(2w₁) = 1.087148 < c = 1.0874 at E1.
- **Step B succeeds with (ii) + (iii):** count the **other member b** (not a), with modulus the **jump modulus**
  d = t·q (types S1, S2) or t·q′·q (type T) of a — the part of a that Lemma S′ fixes *above* the gap prime — and pin a
  divisor f of b below the gap prime (Lemma N, §3). This is TREE3 row 8b's count with a different modulus (TREE3 used
  h = a_{<q}, which for S1 contains the gap prime P instead of the jump prime q), written so that b need not be light.
  Exact combinatorial input: log d + max(0, ½log p₀ − log t) > ¾ log B (S1), > log B − ¼ log A (S2, T). Σ* no longer uses
  d_min, the divisor search of TREE3 Step 1, or a's big primes; SA and IIb2 disappear.
- **Theorem D1 (Σ* re-cut only; everything else as TREE3): c = 10976/10000 = 1.0976.** Binding: LJ2 (TREE3 row 8b,
  unchanged), margin +2.3·10⁻⁵ at β = 1.0000; fails at 1.0977. Ceiling 1/2 + √70/14 = 1.0976143.
- **Theorem D2 (also row 8b with the jump modulus): c = 11123/10000 = 1.1123.** Binding: S3 = 3w₂ − 4w₁ ≥ 0 (Lemma S′'s
  hypothesis) together with JJ (row 9), LJ1 (row 8a) and SB1 (new Σ*, type S1), all at β ≈ 1; margins +4.8·10⁻⁴ (S3),
  +2.4·10⁻⁴ (JJ), +2.5·10⁻⁴ (LJ1), +1.27·10⁻⁴ (SB1); all fail at 1.1124. Ceiling of this tree: 1/2 + √6/4 = 1.1123724,
  where B³ = A⁴ at β = 1. Passing it needs a structure lemma for B³ < A⁴ (Lemma S′ fails there; its control shows it).
- No mixed modulus d₁²d₂ anywhere (§9).

---

## 0. Statement

Notation as BASE.md §0, TREE2 §0, TREE3 §0: L = log x, S = √(L log₂x), level φ means e^{φS}, saving v means x·e^{−(v+o(1))S}.

> **Theorem D1.** N(x) ≤ x·exp(−(1.0976 + o(1))·√(log x·log log x)) as x → ∞.
> **Theorem D2.** N(x) ≤ x·exp(−(1.1123 + o(1))·√(log x·log log x)) as x → ∞.

D2 implies D1. They are stated separately because D1 changes only row 5 (Σ*), while D2 also changes row 8b. Neither is explicit:
k = 320,000 auxiliary variables, and x₀(k) is not computed (as for Theorems W, B, C).

## 1. Inputs and status

- **BASE.md** (twice refereed), **TREE2.md** (refereed), **TREE1.md Lemma 7** (refereed), **V_CHECK.md**,
  **TREE3.md** (refereed VERIFIED, ../../reviews/two-cycles-density-below-sqrt2/tree3-pass1/REVIEW.md): used exactly as TREE3 §1 uses them, with c → c_D, k → 320,000,
  error terms e^{−3.09S} → e^{−3.19S}. From TREE3: Lemma S′ (§3), Lemma 7′ and Corollary C′ (§4), rows 8a, 9, the case tree
  rows 0–4, 6, 7, and (for D1 only) row 8b verbatim.
- **New here, unrefereed:** Lemma N (§3: the jump modulus, inequality (N2), and the count with Y's small part folded into the
  smooth cofactor); row 5 (Σ*) rebuilt on it (§5); for D2, row 8b rebuilt on it (§6).
- **Not used:** TREE3's Σ* Step 1 and Step 2 (so SA, IIb2, d_min, Lemma 4 at t = w₁), the mixed-modulus count (modulus d₁²d₂), Lemma 5, Lemma 4 with λ < 1,
  model-game options.

## 2. Step A: Σ*'s extremal configuration just above its ceiling

Band β = 1.116066 (the band of TREE3's minimum), c = 10874/10000. Then z_cut = 0.944525, w₁ = 0.639408, w₂ = 0.944505,
z₀ = 0.305097, d_min = 0.305437, so **d_min − z₀ = +0.000340 > 0** (SA fails). η := (d_min − z₀)/10 = 3.4·10⁻⁵.
All numbers are exact rationals in `extremal_sigma.out`.

**Why TREE3's count stops (general).** Σ*'s a is a jumper with no divisor in W_a ⊇ [A, B]. Consecutive divisors of a_{≤q_a}
straddle [A, B], so by Lemma 7′ (contrapositive) some prime p ≤ q_a has p > e^{z₀S}(1 − o(1))·a_{<p}: the window forces a
*prefix gap* g(p) := level(p) − level(a_{<p}) ≥ z₀ − o(1). TREE3 Step 1 needs g(p) ≥ d_min + ε₁ (otherwise all prefix gaps
are < d_min + ε₁, a's divisors are e^{(d_min+ε₁)S}-dense and a divisor lands in [A, K₀A] ⊆ [A, B] only if d_min + ε₁ < z₀,
which is SA). At a gap prime p with gap g, Lemma 1 (Cor. C′) forces b_{<p} only up to level g, and Lemma 7 makes b_{<p}'s divisors
dense at scale a_{<p}. If g < d_min and b has nothing else below q_a, **no divisor of b lies in 𝒟_Q = [e^{d_min S}, Qe^{−ε₁S}]**,
and the best modulus left is b_{<p} itself, at level δ ∈ [g, d_min): saving δ + 1/(2w₁) < c.

**E1 (a of type S1).** Levels: t one prime, τ = w₁ − ρ − η = 0.167083; P, π = (w₂ + ε₁)/2 = 0.472257; q, ρ = π + η = 0.472291;
six mid primes of a in (ρ, ρ + η) (they must lie there: r + τ ∉ W_a forces r < ρ + η); two big primes of a at levels 1, 1.1.
b: a dense chain (each prime ≤ the product of the smaller ones) of total level δ = π − τ = 0.305175, then Supply/body primes
at β and the top two above.
- a has no divisor in W_a; Lemma S′ type S1 with (t, P, q) (defining inequalities checked exactly); S3 holds.
- Prefix gaps of a below q: the largest is π − τ = 0.305175 at P (z₀ + 7.8·10⁻⁵), below d_min + ε₁ by 2.7·10⁻⁴: **Step 1's
  claim fails.** b has no divisor in [d_min, ρ − ε₁]: **the divisor d′ ∈ 𝒟_Q does not exist.**
- Lemma 1 at every cutoff (it suffices to test Z → each prime level from below; Cor. C′ and Lemma 7 are consequences): all
  satisfied, tightest slack −1·10⁻⁷ only at the chain's bottom (the stand-in for primes of level o(1)); tight at Z → P⁻,
  where τ + δ = π. Band conditions: b's third prime at β, a's third prime ≤ β.
- Without the divisor: modulus b_{<P}, saving δ + 1/(2w₁) = **1.087148 < 1.0874**.

**E2 (a of type T, t = 1).** P: π = z₀ + ε₁ + 3η = 0.305209 (gap = π); q′: ρ′ = π + η/2 = 0.305226; q: ρ = w₁ − ρ′ − η = 0.334148;
six mid primes in (w₂ + ε₁ − π, w₁) (forced: r·P ∉ W_a and r·q ∉ W_a); b dense up to δ = π. Same checks, all pass (type T
verified exactly; largest prefix gap 0.305209 = z₀ + 1.1·10⁻⁴ < d_min + ε₁; no divisor of b in [d_min, ρ − ε₁]; Lemma 1 at
every cutoff). Without the divisor: saving **1.087182 < 1.0874**.

**Attempts at the extremal configurations (levels; c = 1.0874 needed):**

| attempt | E1 | E2 | uniform? |
|---|---|---|---|
| TREE3 Σ* without its divisor (modulus b_{<p₀}) | 1.087148 | 1.087182 | — |
| (i) Σ* + pin σ(t) at the gap prime's box (8b's pin, on a's side) | 1.254231 | 1.087182 (t = 1: gain 0) | no |
| (i′) Σ* + pin P at Q (8a's pin 1) | 1.087182 | — | no |
| (i″) Σ* + pin P at Q′ / pin q′ at Q / both (E2) | — | 1.087199 / 1.116105 / 1.116122 | no: the two-pin gain is only ≥ ρ − π ≥ w₁/2 − d_min − ε₁, negative on part of the failing range already at c = 1.09 (−0.011) |
| (ii) count b, TREE3 8b modulus h = a_{<q}, pin f \| b_{≤Π₀} | 1.323469 | 1.211039 | no: 1/(2β) + 1.5π for S1 (= 1/(2β) + 1.5z₀ at P ≈ B/A, q ≈ A) |
| **(ii)+(iii) count b, jump modulus d = tq / tq′q, pin f \| b_{≤Π₀}** | **1.323503** | **1.239978** | **yes: ≥ 1/(2(β+ε)) + 3w₂/4 (S1), + w₂ − w₁/4 (S2, T)** |
| (iv) a mixed-modulus count d₁²d₂ | not needed | | |
| (v) re-define the Σ* threshold / d_min / z_cut | not needed: the new count uses none of them | | |

At E1 the old and new moduli nearly coincide (π ≈ ρ); the difference shows at TREE3's §2 configuration (P ≈ B/A, q ≈ A), where h
has level z₀ but tq has level w₁. Attempt (i) works at E1 but needs t to be large; E2 (t = 1, q′ ≈ P) defeats it.

## 3. Lemma N (counting the other member with the jump modulus)

**Setting.** {a, b} ∈ 𝒞*(x) in a band with Supply (rows 0–3 failed); A = e^{w₁S}, B = e^{w₂S}, B³ ≥ A⁴ (S3). X ∈ {a, b} has no
divisor in [A, B] and X_{≤B} ≥ A, so Lemma S′ applies: type S1, S2 or T, gap prime p₀ (P, P₁, P resp.), t = X_{<p₀}, jump prime
q, and q′ for type T. Y is the other member, with **variables** r₁ < … < r_k: for Y = b the k smallest primes above e^{z_cut S}
(Supply); for Y = a the k smallest primes above Be^{ε₁S} (required as a hypothesis when Y = a). Boxes R_i ≥ ½Be^{ε₁S}.
By (B), every prime of Y other than P₁(Y), P₂(Y) is < e^{(β+ε)S}.

**Jump modulus.** d := t·q (S1, S2), d := t·q′·q (T).

**(N1)** d | X is squarefree, coprime to Y, d < A, and X_{<p₀} = t | d. Hence for every Z ∈ [p₀/2, p₀): **X_{≤Z} = d_{≤Z}**.
*Proof.* S1, S2: t < A/q (Lemma S′), so tq < A; q is a prime of X not dividing t. T: t < A/(qq′), so tq′q < A. X_{<p₀} = t is in
Lemma S′ ("gap prime"). For Z < p₀ the primes of X up to Z are primes of t, and d's primes up to Z are primes of X. □

**(N2)** log d + max(0, ½ log p₀ − log t) > ¾ log B (S1), > log B − ¼ log A (S2, T).
*Proof.* The left side is ≥ log d − log t + ½ log p₀.
S1: = log q + ½ log P > log q + ½(log B − log q) = ½ log B + ½ log q > ¾ log B, using P > B/q and q² > B.
S2: = log q + ½ log P₁ > ½(log B + log q) > log B − ¼ log A, using P₁ > B/q and q > B/√A.
T: = log q + log q′ + ½ log P > (log B − log P) + ½ log P = log B − ½ log P > log B − ¼ log A, using P > B/(qq′) and
P < q′ < q, qq′ < A (so P < √A). □
Sharpness is shown only for S1 (in the limit P, q → √B, t ≤ A/q) and is not used; the control "exponent 0.8 instead of ¾" fails (below).

**Brute force** (`brute_modulus.out`; exact Fractions for integers, exact rational levels for abstract instances):

| set (B³ ≥ A⁴) | instances | types | N1 / N2 violations | min N2 margin (log A units) |
|---|---|---|---|---|
| integers, subsets ≤ 6 of the first 16 primes, 120 (A, B) | 1,544 | S1 1,544 | 0 / 0 | 0.094 |
| targeted integers (primes ≤ 3·10⁶, incl. P ≈ q ≈ √B) | 1,934 | S1 789, T 1,140, S2 5 | 0 / 0 | S1 0.00046, T 0.0078, S2 0.0082 |
| abstract exact levels (clustered at the extremal points) | 4,906 | S1 4,684, S2 129, T 93 | 0 / 0 | S1 0.00018, S2 0.0074, T 0.016 |

Controls (each fails, so the test has teeth): C1 (TREE3's h = X_{<q} in place of d, S1) fails on 1,544 / 403 / 2,304 instances;
C2 (S1 bound with exponent 0.8) fails on 0 / 752 / 1,604; C3 (B³ < A⁴) Lemma S′ typing fails on 52,081 / 44 / 134 instances.

**Lemma N.** In this setting, for the class fixed by (band, label, which member is X, type, boxes D ∋ d, Π₀ with p₀ ∈ (Π₀, 2Π₀],
F, R₁, …, R_k), the number of cycles is
  ≤ x·exp(−(1/(2(β+ε)) + min(λ_D + min(φ, π₀ − φ), (k − 2)ε₁) − o(1))·S),
λ_D, π₀, φ the levels of D, Π₀, F, uniformly over classes; and every cycle lies in a class with
  λ_D + min(φ, π₀ − φ) ≥ Λ − o(1),  Λ = 3w₂/4 (S1), Λ = w₂ − w₁/4 (S2, T).

*Proof (the count written out).*
- **Choice of f (per cycle).** Π₀ ≥ p₀/2 > B/(2A) = e^{z₀S}/2 > 8XL (I1). Corollary C′ at Z = Π₀ (p₀/2 ≤ Π₀ < p₀): Y_{≤Π₀} ≥
  Π₀/(4XL·t). Lemma 7 (n = Y, m = X, cutoff Π₀): consecutive divisors of Y_{≤Π₀} have ratio ≤ 8XL·X_{≤Π₀} ≤ 8XL·t (X_{≤Π₀} | t).
  If Y_{≤Π₀} ≥ Π₀^{1/2}, let f be the largest divisor of Y_{≤Π₀} with f ≤ Π₀^{1/2}; then f ≥ Π₀^{1/2}/(8XLt). Otherwise f :=
  Y_{≤Π₀} ∈ [Π₀/(4XLt), Π₀^{1/2}). Either way min(φ, π₀ − φ) ≥ max(0, π₀/2 − τ) − o(1), τ = log t/S, and the cycle's class is
  the one with F ∋ f. With (N2) and λ_D ≥ log d/S − o(1), π₀ ≥ log p₀/S − o(1): λ_D + min(φ, π₀ − φ) ≥ Λ − o(1).
- **Fixed:** band, label, X-role, type, D, Π₀, F, R₁..R_k (e^{o(S)} classes; d itself is *summed*).
- **Summed:** d ∼ D squarefree; m := Y/(f·r₁⋯r_k); f ∼ F; (r_i) through the congruence.
- **Map and injectivity.** Y = f·m·r₁⋯r_k; Y ↦ (f, m, r) is injective. m contains Y_{≤Π₀}/f, Y's primes in (Π₀, B] (no
  lightness of Y is needed: they are part of m, not summed separately as in TREE3 8b) and Y's primes above B other than the r_i.
  So m is e·s with s e^{(β+ε)S}-smooth and e | P₁(Y)P₂(Y); m ≤ Xx/(F·∏R_i) (Y ≤ Xx by Lemma 1.0).
- **Modulus.** d | X squarefree, coprime to Y. SUBEXP Lemma 1 (d | X, Y = (fm)·r₁⋯r_k): Σ r̄_i ≡ C_d(fm) (mod d²); (r_i, d) = 1.
- **Pin (hypotheses).** Lemma 1(iv), second statement, at Z = Π₀ (Z > 8XL; p₀ > Z is a prime of X): with X_{≤Π₀} fixed,
  σ(Y_{≤Π₀}) lies in an interval of length ≤ 8X²L/Π₀. By (N1) X_{≤Π₀} = d_{≤Π₀}, a function of d. Y_{≤Π₀} = f·m_{≤Π₀} (the r_i
  exceed Π₀). So σ(f) ∈ I(d_{≤Π₀}, m_{≤Π₀}), an interval of length ≤ 8X²L/Π₀ determined by (d, m) (set I := ∅ if
  σ(d_{≤Π₀}) < 1/(2X); no cycle has that, Lemma 1(iii)). Lemma 2(b): #{f ∼ F squarefree : σ(f) ∈ I} ≤ 4F²|I| + 1 ≤
  F·e^{−(min(π₀ − φ, φ) − o(1))S}, uniformly in (d, m).
- **(H1), (H2).** d < A < B, so R_i ≥ ½Be^{ε₁S} ≥ ½de^{ε₁S}; R_i ≥ ½e^{3ε₁S}.
- **Sum.** #class ≤ Σ_{d∼D} Σ_m Σ_{f∼F: σ(f)∈I(d_{≤Π₀}, m_{≤Π₀})} M_d(C_d(fm); R).
  Lemma 3 (λ = w₁, fixed k): M_d ≤ e^{o(S)}∏R·(d^{−2} + d^{−1}e^{−(k−2)ε₁S}), uniformly in the class C.
  Lemma 4(b) (t = β + ε, λ = 1, j = 3; log(Xx/(F∏R)) = L + O(kS) as F ≤ Π₀ < A and R_i < 2e^{10S}): #m ≤ (Xx/(F∏R))·e^{−(1/(2(β+ε)) − o(1))S}.
  So #class ≤ e^{o(S)}·Xx·e^{−S/(2(β+ε))}·e^{−min(π₀−φ, φ)S}·Σ_{d∼D}(d^{−2} + d^{−1}e^{−(k−2)ε₁S}), and
  Σ_{d∼D} d^{−2} ≤ 1/D, Σ_{d∼D} d^{−1} ≤ 1. This is the stated bound.
- **No double counting needed:** every cycle of the setting lies in at least one class (its own d, p₀, f); over-counting the
  e^{o(S)} classes is harmless. **Uniformity:** Lemma 4(b) on the compact t-range [R1 − ε, R2 + ε] at λ = 1; Lemma 3 for
  d ≤ e^{w₁S}; Lemma 1, 2, 7, S′ explicit; the pin count uniform in (d, m). □

The only differences from TREE3 row 8b (refereed): the modulus (tq or tq′q instead of h = X_{<q}; (N1) is what 8b needed of h),
and m absorbing Y_{≤Π₀}/f and Y's primes in (Π₀, B] (8b summed them separately, which needed Y light).

## 4. Step B in short

Of the options considered, (i) (transplanted pins, counting a) is not uniform (§2 table, E2), (iv) and (v) are not needed,
and **(ii) + (iii)** (count the other member; jump modulus plus a pin) raise the saving at every Σ* configuration to
≥ 1/(2(β+ε)) + 3w₂/4 (S1) and ≥ 1/(2(β+ε)) + w₂ − w₁/4 (S2, T). Since c = w₁ + 1/(2β) − ε₁ (IIa by definition of w₁), the
S1 bound is ≥ c iff essentially 3w₂ ≥ 4w₁: **Σ*'s new ceiling coincides with Lemma S′'s own hypothesis S3.**

## 5. Row 5 (Σ*) rebuilt: not row 4; a has < k primes above Be^{ε₁S}

BASE §5.3 steps 1–4 (as in TREE2/TREE3) give a_{≤B} > A, and not row 4 gives no divisor of a in W_a ⊇ [A, B]. So **X := a**
satisfies Lemma N's hypotheses (S3 holds in every band, certificate), and **Y := b** has its variables from Supply. Lemma N:
- a of type S1: saving ≥ 1/(2(β+ε)) + min(3w₂/4, 3.19998) − o(1) ≥ c (**SB1**; K1);
- a of type S2 or T: saving ≥ 1/(2(β+ε)) + min(w₂ − w₁/4, 3.19998) − o(1) ≥ c (**SB2**).
Row 5 does not use a's big primes, d_min, TREE3's Step 1 or Lemma 4 at t = w₁. (The condition "a has < k primes above Be^{ε₁S}"
is used above, in BASE §5.3 step 4, to get a_{≤B} > A, a hypothesis of Lemma S′ for X = a; beyond that it is kept only to keep
rows 6–9 as in TREE3.)

## 6. Row 8b rebuilt (Theorem D2 only)

Case III, X a jumper of type S2 or T, Y light. Y's variables: if Y = a, a's k smallest primes above Be^{ε₁S} (case III has
them); if Y = b, Supply. Lemma N applies: saving ≥ 1/(2(β+ε)) + w₂ − w₁/4 − o(1) ≥ c (**SB2**), replacing TREE3's
1/(2(β+ε)) + 5z₀/2 (LJ2). (w₂ − w₁/4 − 5z₀/2 = ¾(3w₁ − 2w₂) > 0 whenever STR fails, i.e. throughout the range that matters.)
Theorem D1 keeps TREE3's 8b verbatim, and LJ2 is its binding inequality.

## 7. Parameters, case tree, certificate

- ε₁ = 10⁻⁵, ε = 5·10⁻⁶, **k = 320,000**: (k − 2)ε₁ = 3.19998 ≥ c (K1); kε₁ = 3.2 > 2(w₂,max + ε₁) = 3.10010 (D1),
  3.19866 (D2) (K2). Error terms e^{−3.19S}.
- D1: c = 10976/10000, r₁ = 0.6451337, r₂ = 1.5500663, 180,988 bands. D2: c = 11123/10000, r₁ = 0.6252566, r₂ = 1.5993434,
  194,819 bands (β_j = R1 − ε + jε; rational root enclosures to 10⁻¹⁵).
- Per band (as TREE3): z_cut = min(β, 1/(2c − β)), w₂ = z_cut − 2ε₁, w₁ = c − 1/(2β) + ε₁, z₀ = w₂ − w₁.

| # | condition | count | saving | where |
|---|---|---|---|---|
| 0–4 | as TREE2/TREE3 | discard; Theorem V; T3/ELEM; Prop. F; IIa | ≥ c | TREE2 §3 |
| 5 | not 4; a has < k primes > Be^{ε₁S} | **Lemma N, X = a, Y = b** | 1/(2(β+ε)) + 3w₂/4 (S1), + w₂ − w₁/4 (S2, T) | **§5** |
| 6, 7 | as TREE2 (IIb-1; LL) | | w₁ + 1/(2(β+ε)); w₂ + 1/(2(β+ε)) | TREE2 |
| 8a | case III; light Y, jumper X of type S1 | TREE3 §6.1 (two pins) | 1/(2(β+ε)) + 3w₂/2 − w₁ | TREE3 |
| 8b | case III; light Y, jumper X of type S2/T | D1: TREE3 §6.2; **D2: Lemma N** | D1: 1/(2(β+ε)) + 5z₀/2; D2: 1/(2(β+ε)) + w₂ − w₁/4 | TREE3 / **§6** |
| 9 | case III; both jumpers | empty | — | TREE3 §6.3 |

**Certificate** (`certify_tree4.py`, exact Fractions at every band end; TREE3's machinery with the new list):

| name | inequality | used in | D1 min (β) | D2 min (β) |
|---|---|---|---|---|
| F, zc | as TREE2 | row 3 | 0, 0 (identities) | 0, 0 |
| Fg, Fg2 | 0 < c − 1/(2z_cut) ≤ 11 | row 3 | +0.3226, +10.22 | +0.3126, +10.20 |
| I1 | z₀ − 3ε₁ > 0 | windows, (H2), Π₀ > 8XL | +0.2299 | +0.1976 |
| **S3** | 3w₂ − 4w₁ ≥ 0 | Lemma S′: rows 5, 8, 9 | +0.1189 (0.9867) | **+0.000480 (0.99994)** |
| JJ, JJ2, JJ3 | 3w₂/2 − 2w₁, 2w₂ − 5w₁/2, 3w₂ − 4w₁ > 0 | row 9 | +0.0594, +0.1770, +0.1189 | **+0.000240**, +0.1016, +0.000480 |
| LJ1 | 1/(2(β+ε)) + 3w₂/2 − w₁ − c ≥ 0 | row 8a | +0.0594 | **+0.000247** |
| LJ2 | 1/(2(β+ε)) + 5z₀/2 − c ≥ 0 | row 8b (D1) | **+0.0000226 (0.99998)** | not used |
| **SB1** | 1/(2(β+ε)) + 3w₂/4 − c ≥ 0 | row 5, S1 | +0.0297 (0.9867) | **+0.000127 (0.99993)** |
| **SB2** | 1/(2(β+ε)) + w₂ − w₁/4 − c ≥ 0 | row 5, S2/T (D2: also 8b) | +0.0885 | +0.0508 |
| IIa | w₁ + 1/(2(β+ε)) − c ≥ 0 | rows 4, 6 | +4.0·10⁻⁶ (definition) | +3.6·10⁻⁶ |
| IIIb | w₂ + 1/(2(β+ε)) − c ≥ 0 | row 7 | +0.2299 | +0.1977 |

Band-independent, at the new c (all OK in both layers): K1, K2 (above); Lemma 3 modulus range λ = w₂,max + ε₁ = 1.5501 /
1.5993 ≤ 2; Lemma 4 levels {β + ε, z_cut} ⊂ [R1 − ε, R2 + ε] = [0.645, 1.550] / [0.625, 1.599] (λ = 1, j ≤ k fixed); E:
ε/(2β²) = 6.0·10⁻⁶ / 6.4·10⁻⁶ < ε₁; V_CHECK: ℓ₀ − 0.1 = 0.3555 / 0.3495 > 0, s(ℓ₀ − 0.1) = 1.4063 / 1.4305 > c, M − 4c = 5.61 /
5.55 > 0, H cases valid for c ≤ 1.65; H steps M − 3c = 6.71 / 6.66, M − 5c − η = 4.41 / 4.34 ≥ c, M − 2c − η ≥ 0, 3c ≤ 11; 2 > c;
T3 threshold 1/(2c) = 0.4555 / 0.4495 < R1 − ε; first band β₀/2 + 1/(2β₀) − c = +3.5·10⁻⁶ / +3.9·10⁻⁶.
**Binding checks** (every band at c + 10⁻⁴): D1 at 1.0977: LJ2 = −6.8·10⁻⁴ (β = 1.00008), nothing else fails.
D2 at 1.1124: S3 = JJ3 = −3.2·10⁻⁴, JJ = −1.6·10⁻⁴, LJ1 = −1.5·10⁻⁴, SB1 = −7.3·10⁻⁵ (all at β = 1.00002).
Strictness: I1 and JJ* are compared with o(1) terms and have fixed positive minima (finitely many bands); S3 enters exact
combinatorics only (Lemma S′, (N2)); SB1, SB2, LJ1, LJ2, IIa, IIIb, F enter savings ≥ c − o(1).

## 8. Coverage, classes, union bound

Rows 0–9 are yes/no properties tested in order; row 5 splits by a's Lemma S′ type and row 8 by the jumper's type (unique by
Lemma S′); rows 7–9 are the light/jumper combinations of case III, as in TREE3. Classes: TREE3's list, plus for Lemma N the
X-role, the type, boxes D, Π₀, F (O(L) each) and the per-cycle choice of f: e^{o(S)} in all. Each class is bounded by counting one
member (which determines the cycle); #𝒞*(x) ≤ e^{o(S)}·x·e^{−(c−o(1))S}; with Lemma 1.0 and N ≤ 2#𝒞: **Theorems D1, D2.** ∎

## 9. Mixed-modulus layer

**Empty.** No count uses a modulus d₁²d₂. The values without it are the values: 1.0976 (D1), 1.1123 (D2).

## 10. Honesty: what is proved, what is not

- **Largest c with a complete proof here: 11123/10000 = 1.1123 (Theorem D2)**, modulo the inputs of §1. If row 8b's change is
  set aside (only Σ* re-cut): **10976/10000 = 1.0976 (Theorem D1)**.
- **Ceilings.** D1: LJ2 at β = 1, (2c − 1)² = 10/7, c = 1/2 + √70/14 = 1.0976143. D2: S3 at β = 1, (2c − 1)² = 3/2,
  c = 1/2 + √6/4 = 1.1123724. Above it Lemma S′ fails (more jumper types exist: its control), JJ fails, and the jump-modulus
  bound for S1 (3w₂/4) drops below w₁; going further needs a structure lemma for B³ < A⁴ and a new JJ argument.
- **New, one author, not refereed:** (N1), (N2) and Lemma N; row 5 on Lemma N; row 8b on Lemma N (D2). Where to look first:
  (N1) "X_{≤Π₀} = d_{≤Π₀}" (it is what makes the pin's interval a function of d); the folding of Y_{≤Π₀}/f and Y's primes in
  (Π₀, B] into m (Lemma 4(b) then needs only F < A, and the pin count is uniform in m); that Lemma N never needs Y light;
  (N2) for type T (uses P < q′ < q and qq′ < A).
- **Inherited caveats (unchanged from TREE3):** Theorem V's Cases and ELEM Prop. 3.1 at θ = c > 1 (V_CHECK: valid; its numerical
  conditions are re-checked at 1.0976 and 1.1123 in the certificate, not ELEM's cited sub-lemmas); Prop. F's per-m uniformity
  (BASE); all of BASE's cited inputs (SUBEXP Lemma 3 internals, Estermann, the Ψ bound). Lemma S′, rows 8a, 9 (TREE3, one
  referee).
- **Not claimed:** anything above 1.1123.

## 11. Files

- `TREE4.md` (this file).
- `certify_tree4.py` → `certify_tree4_D1.out`, `certify_tree4_D2.out` (exact certificates, exit 0, ~2–3 min each).
  Run: `nice -n 19 python3 -I -B certify_tree4.py D1 > certify_tree4_D1.out` (and `D2`).
- `brute_modulus.py` → `brute_modulus.out` ((N1), (N2) for all three types, with controls C1–C3; ~2.5 min).
- `extremal_sigma.py` → `extremal_sigma.out` (Step A: E1, E2, Lemma 1 at every cutoff, savings of each attempt).
