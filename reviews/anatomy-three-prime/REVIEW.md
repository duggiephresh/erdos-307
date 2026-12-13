# Referee report on the three-same-side-primes bound (NOTE-4 §3.1, claim C104), 2026-12-12

Independent referee report on the theorem of `../../anatomy/NOTE-4.md` §3.1 as first drafted (a proof sketch). The
repairs it asks for are applied in the note. The report is kept as written, apart from paths and a few phrases. The
referee used only their own code; the scripts and outputs are kept here (`tp_derive.py`, `tp_max.py`, `tp_max2.py`,
`tp_bound.py`, `tp_gain.py`, each with its `.out`; Python 3 with sympy; about 3 CPU-minutes in all; rerun for this
release with identical results apart from timings). Labels: PROVED / COMPUTED / HEURISTIC.

## Verdict: ACCEPT WITH FIXES

- **The theorem is true as stated.** The ordered triples are at most d^{1+o(1)}, uniformly in the core. The bound is in
  fact explicit: N ≤ d · ∏_{ℓ^e ∥ d} (e + 5).
- **The sketch is right for ℓ > 3.** Two places need repair:
  - The lifting lemma needs a ℤ_ℓ-factorisation argument (Hensel alone does not give it).
  - "ℓ = 2, 3 handled separately" is a real gap. At ℓ = 3 with 3 | S, W has a TRIPLE root mod 3, so the "only double
    roots" mechanism fails there. At ℓ = 2, a = S is a root mod 4 and the quadratic cannot be completed to a square.
    Both cases are repaired below, and the statement is unchanged.
- **The (e + 1) factor is sharp.** For ℓ ≡ 1 mod 3 the true maximum grows linearly in e (COMPUTED closed form). For
  ℓ ≡ 2 mod 3 it is bounded (the −3 residue law).
- **The maxima stated in the draft are confirmed:** 5: 6, 7: 9, 25: 40, 27: 54, 49: 70, 125: 225.
- **The corollary is correct but elementary** (a union bound). Its hypothesis is anti-concentration on the exact-gap
  slice (NOTE-4 §8, AC), which is not proved. It does give one rigorous by-product: a sharp cap on purely local
  (residue, ramification, steering) gains.

## 1. Derivation of the conditions (PROVED, sympy + exhaustive check; tp_derive.out)

**Core and gap.** The core has D = MN − AB. Append p to P and q to Q: D′ = Dpq − ANp − MBq − MN.

**The closed state.** In a closed state A′B′ = M′N′, with gcd(A′, M′) = 1 and gcd(B′, N′) = 1 (disjoint primes). This
forces A′ = N′ and B′ = M′, that is, Ap + M = Nq and Bq + N = Mp. Hence pD = N² + MB.

**What the 1+1 close requires.** A state closes iff D | N² + MB and p = (N² + MB)/D and q = (Ap + M)/N are both prime.
The integrality of q is automatic: (Ap + M)D = N(AN + M²) and gcd(D, N) = 1, since any q | N has D ≡ −AB, a unit mod q.

**The child state.** Append u, v, w to P and keep Q. Then M′ = Muvw and A′ = Auvw + M(vw + uw + uv). Write a = 1/u,
b = 1/v, c = 1/w, s = A/M, t = B/N, h = M/N. Exactly:

- D_child = M′N (1 − (s + a + b + c) t)
- N² + M′B = N² (1 + h t uvw)

With gcd(MN, d) = 1:

- **If t is a unit mod d:** [d | D_child and d | N² + M′B] ⇔ [a + b + c ≡ S := t⁻¹ − s and abc ≡ T := −ht].
- **If ℓ | t for some ℓ | d:** D_child ≡ M′N is nonzero mod ℓ, so there are no solutions.

Exhaustive check: 948,528 (core, d, u, v, w) cases from 12 random prime cores (primes < 60) and d ∈ {5, 7, 8, 9, 11, 13, 25, 27, 35, 49},
0 mismatches.

So the "closing" in the theorem is the CHILD's one-step 1+1 close: three appended primes, then the forced pair (p, q),
five added primes in all.

**Free bonus (PROVED).** If d | D_child, then gcd(d, M′N) = 1 automatically: a prime of P′ or Q dividing D_child would
have to divide B or A, which disjointness forbids.

**Caveat.** "d | numerator" is the local condition only when d is a divisor of D_child. The actual close needs
D_child | numerator with d = D_child, which is decided by the triple itself (see §4).

## 2. Clean statement and proof

**Theorem (PROVED).** Let d ≥ 1, S ∈ ℤ/d and T ∈ (ℤ/d)^×. Define

N_d(S, T) = #{(a, b, c) ∈ ((ℤ/d)^×)³ : a + b + c ≡ S, abc ≡ T}.

Then N_d is multiplicative in d (CRT), and for a prime power ℓ^e:

- **ℓ > 3:** N ≤ ℓ^e [ (2 − 2/ℓ)(1 + ⌊e/2⌋) + 2/ℓ ] ≤ (e + 2) ℓ^e
- **ℓ = 3:** N ≤ ((4e + 14)/3) · 3^e
- **ℓ = 2:** N ≤ (e + 2) · 2^e

Hence N_d(S, T) ≤ d ∏_{ℓ^e ∥ d} (e + 5) = d^{1 + O(1/log log d)}, uniformly in S, T, and hence uniformly in the core.

**Proof for ℓ > 3.**

*Reduction to a count over a.* For each unit a, b runs over roots of X² − (S − a)X + T/a, and c = S − a − b. The roots
b and c are automatically units. Put y = 2b − (S − a). Then

y² ≡ Δ(a) = W(a)/a, with W(a) = a(a − S)² − 4T, which is monic, and disc W = 16 T (S³ − 27T).

*Counting y.* #{y : y² ≡ Δ mod ℓ^e} ≤ 2 ℓ^{⌊min(v, e)/2⌋}, where v = v_ℓ(W(a)). It is zero if v < e and v is odd.

*Strata.* Let n_j = #{a mod ℓ^e : v(W(a)) ≥ j} = ℓ^{e−j} R(j), where R(j) = #{a mod ℓ^j : ℓ^j | W(a)}. Abel summation
over valuation strata gives

N ≤ 2 [ φ(ℓ^e) + Σ_{k=1}^{⌊e/2⌋} n_{2k} (ℓ^k − ℓ^{k−1}) ].

*Multiple roots of W mod ℓ.* W′ = (a − S)(3a − S), so a multiple root mod ℓ is a = S or a = S/3.
- a = S is impossible: W(S) = −4T, a unit.
- At a = S/3 with S a unit, W″ = −2S ≠ 0, so the root is exactly double.
- If ℓ | S, then S/3 ≡ S, which is the previous case.

So W mod ℓ is either squarefree or (a − S/3)²(a − 4S/3). The two factors are distinct because S ≠ 0.

*Lifting lemma (the step that needed repair).* Hensel gives W = (a − β) g(a) over ℤ_ℓ, with g monic quadratic and
g ≡ (a − α₀)² mod ℓ. On a ≡ α₀ we have v(W(a)) = v(a − α₁) + v(a − α₂), where α₁ and α₂ are the roots of g in an
extension of degree ≤ 2. Three cases:
- Split, with δ = v(α₁ − α₂): count ≤ ℓ^{⌊j/2⌋} if j ≤ 2δ, and ≤ 2ℓ^δ ≤ 2ℓ^{⌊(j−1)/2⌋} if j > 2δ.
- Unramified or ramified conjugate roots: v(a − α₁) = v(a − α₂), and the set is a ℤ_ℓ-ball, so count ≤ ℓ^{⌊j/2⌋}.

Adding at most 1 for the simple root β:
- R(2k) ≤ ℓ^k + 1
- R(2k + 1) ≤ 2ℓ^k + 1

These bounds are checked exhaustively and are attained (tp_bound.out: ℓ = 5, j ≤ 4; ℓ = 7, 11, j ≤ 3; ℓ = 13, 17,
j ≤ 2).

*Conclusion.* Substituting, each k contributes ≤ 2 ℓ^e (1 − 1/ℓ)(1 + ℓ^{−k}). This gives the stated bound. ∎

**ℓ = 3 (repaired).**

- *S a unit mod 3.* W′ ≡ −S(a − S) mod 3 and W(S) ≠ 0, so W is squarefree mod 3. Hensel gives R(j) ≤ 3 and
  N ≤ (10/3) 3^e.
- *S = 3σ.* Here W ≡ a³ − T ≡ (a − T)³ mod 3, a triple root. Exact identity (sympy):
  W(a₀ + 3x) = W(a₀) + 9x(a₀ − 3σ)(a₀ − σ) + 27x²(a₀ − 2σ) + 27x³.
  - If σ ≢ T mod 3, the x-coefficient is 9 × unit. Hensel then gives R(j) ≤ 3, and the same bound holds.
  - If σ ≡ T mod 3, then W(σ + 3x) = 4(σ³ − T) + 27x²(x − σ). Let κ = v₃(σ³ − T).
    - If κ ≤ 2, every a ≡ σ has v = κ, so N ≤ (8/3) 3^e.
    - If κ ≥ 3, W = 27 f(x), with f = x³ − σx² + K′ monic. The only possible multiple root of f mod 3 is x = 0, and it
      is exactly double (f″(0)/2 = −σ). The lemma above applies to f, with a valuation shift of 3, and gives
      N ≤ ((4e + 14)/3) 3^e.

**ℓ = 2 (repaired).** Solutions need S odd: a sum of three odd numbers.

- Put a = S + 2m, which is well defined mod 2^{e−1}. The b-equation becomes (b + m)² ≡ f(m)/a, with
  f(m) = 2m³ + Sm² − T (sympy identity).
- Mod 2, f ≡ (m + 1)², a double root. Newton polygon: f = (2m + c₀) g(m), with g monic, g ≡ (m + 1)², and
  v(2m + c₀) = 0 on ℤ₂. So the same ball argument gives R(j) ≤ 2 · 2^{⌊j/2⌋}.
- The 2-adic square-root count is ≤ 4 · 2^{⌊v/2⌋}.
- Hence N ≤ (e + 2) 2^e.

**Refinement: the −3 residue law (PROVED in sketch form; COMPUTED for ℓ ≤ 19).**

- *Where it comes from.* Near the double root α₀ = S/3, on strata v(a − α₁) = v(a − α₂) = k < δ, we have
  Δ/ℓ^{2k} ≡ (square)·(α₀ − β₀)/α₀ = −3·(square) mod ℓ.
- *ℓ ≡ 2 mod 3.* All these strata die, and N = O(ℓ^e).
- *ℓ ≡ 1 mod 3.* Each such stratum contributes ≈ 2(1 − 1/ℓ) ℓ^e, so N grows like (1 − 1/ℓ) e ℓ^e. The factor (e + 1)
  is therefore genuinely needed, and the proved leading term (1 − 1/ℓ) e ℓ^e is asymptotically sharp.

**Exact maxima (COMPUTED; closed forms fit every computed case, 0 mismatches; tp_max.out, tp_max2.out, tp_bound.out).**

| ℓ | max_{S,T} N_{ℓ^e}(S, T) | checked range |
|---|---|---|
| ℓ ≡ 1 mod 3, e ≥ 2 | ((ℓ − 1)e − 2) ℓ^{e−1} | 7²..7⁵; 13²..13⁴; 19³; 31³; 37³; 43²; 61²; 67² |
| ℓ ≡ 2 mod 3, e = 2 | 2(ℓ − 1) ℓ | 5, 11, 17, 23, 29, 71 |
| ℓ ≡ 2 mod 3, e ≥ 3 | (2ℓ − 1) ℓ^{e−1} | 5³..5⁶; 11³..11⁴; 17³; 23³; 29³ |
| ℓ = 3 | 3, 9, 54, 162, then 3^{e+1} for e ≥ 5 | e ≤ 9 |
| ℓ = 2 | 1, 4, then 3 · 2^{e−1} | e ≤ 12 |
| ℓ prime | ℓ + O(√ℓ) (a plane-cubic point count) | ℓ ≤ 113 |

- The draft's values are all confirmed: 5: 6, 7: 9, 25: 40, 27: 54, 49: 70 (= (12 − 2)·7), 125: 225 (= 9·25).
- Every d ≤ 125 was enumerated over all S and T. Multiplicativity max_d = ∏ max_{ℓ^e} holds for all d ≤ 125, with
  direct checks at 135, 175 (= 40·9 = 360), 225 and 245.
- For ℓ > 3, the ratio of the true maximum to the proved bound is between 0.27 and 0.74 on every computed case.

## 3. Issues

| # | Severity | Issue | Status |
|---|---|---|---|
| 1 | Moderate (gap) | ℓ = 3, 3 \| S: W has a triple root mod 3, so the "exactly double" step is false there; "handled separately" gives no argument | Fixed (§2); the bound survives, true max 3·3^e |
| 2 | Moderate (gap) | ℓ = 2: W(S) = −4T ≡ 0 mod 4 and the quadratic cannot be completed to a square; no argument given | Fixed via a = S + 2m and a Newton polygon |
| 3 | Minor | "#{a mod ℓ^j : ℓ^j \| W} ≪ ℓ^{⌊j/2⌋}" needs the ℤ_ℓ factorisation (the double root need not lift); the constant is ℓ^{⌊j/2⌋} + 1 or 2ℓ^{⌊(j−1)/2⌋} + 1 | Fixed |
| 4 | Minor | "a = S/3: W″ = −2S ≠ 0" silently needs S a unit; the ℓ \| S case is the a = S case | Noted |
| 5 | Remark | The (e + 1) factor is sharp for ℓ ≡ 1 mod 3, and O(1) for ℓ ≡ 2 mod 3 (−3 law). "d^{1+o(1)}" hides ∏(e + 5) | Quantified |
| 6 | Interpretive (major for use) | The corollary's hypothesis is unproved in the relevant regime (§4) | — |

## 4. The corollary and its hypothesis

**The corollary is PROVED but elementary.**

- P(integral mod d | d | D_child) ≤ N_d(S, T) · max_triple P(triple | d | D_child).
- The first factor is ≤ d^{1+o(1)}.
- So max mass ≤ d^{−2+o(1)} gives P ≤ d^{−1+o(1)}.

The support of the conditioning event has size #{a + b + c ≡ S} ≈ φ(d)³/d ≍ d², so the hypothesis says "conditional
min-entropy ≥ (2 − o(1)) log d".

**Plausibility (HEURISTIC).**

- *When it holds.* For appended primes drawn from boxes [X, 2X] with X large compared to d, and d fixed or small
  (d ≤ (log X)^A unconditionally by Siegel–Walfisz, d ≤ X^{1/2−ε} on GRH): prime triples are then equidistributed on
  the unit classes, and conditioning on the linear class keeps the mass near d^{−2}.
- *When it fails: small boxes.* If the box gives fewer than ~d² surviving triples, some survivor carries mass
  ≫ d^{−2}, and the bound degrades to N_d / #survivors, which can be ≥ 1.
- *When it fails: exact-gap conditioning.* The relevant modulus is d = D_child itself. Conditioning on D_child = d
  exactly is a codimension-1 integer condition on (u, v, w), where the variables are not small compared to d. No
  equidistribution theorem covers this slice.
- *When it fails: steered cores.* If a search selects (u, v, w), anti-concentration is a property of the search, not
  of primes.

**What the theorem adds (PROVED).** It caps every purely local mechanism (residue steering, ramification, choice of
(S, T), core bias). Relative to the uniform baseline, P(integral) can be raised by at most G(d) = max N_d(S, T) · d/φ(d)².
Per prime power:
  - ℓ prime: G ≈ 1 + O(ℓ^{−1/2}), for example 1.875 (ℓ = 5), 1.75 (ℓ = 7), 1.19 (ℓ = 113)
  - ℓ^e with ℓ ≡ 1 mod 3: ≈ e
  - ℓ^e with ℓ ≡ 2 mod 3: ≈ 2
  - 3^e: 6.75
- **Size of the cap.** Over the primorial to 113, the product is ≈ 10⁴ on d ≈ 10⁴⁶, i.e. d^{0.09} (tp_gain.out). Real
  but subexponential: ramification buys O(e) per prime power, never a power of d.
