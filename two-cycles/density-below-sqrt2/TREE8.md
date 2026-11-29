# TREE8: count the jumper. Theorem H0 (c = 1.2909) and Theorem H1 (c = 1.41420)

2026-11-29. Part of the note set described in `README.md`, which states the status of each component. Labels such as "new, unrefereed" in the text record the state when it was written; the refereeing that followed is recorded in `README.md`.
Certificates: `certify_tree8.py 0` → `certify_L0.out` (Layer 0, c = 129099/100000, ALL PASS, exit 0);
`certify_tree8.py 1` → `certify_L1.out` (Layer 1, c = 141420/100000, ALL PASS, exit 0). Exact rationals throughout.
Structural tests: `brute_tree8.py` → `brute_tree8.out`; whole-tree simulation `tree8_sim.py 50000` → `tree8_sim.out`;
lemma tests `lemma_test.py` → `lemma_test.out` (for LEMMA_C.md).

**Bottom line.**
- **Layer 0 (refereed tools only: BASE Lemma 3 = SUBEXP Lemma 3, Count G, Lemma T′, Lemma U, Lemmas 1, 2, 4, 7):
  c = 12909/10000 = 1.2909** (the certificate `certify_L0.out` certifies 1.29099 without slack for the o(1)'s; the statement
  keeps slack, see §9). Ceiling of this tree (ε₁ → 0): **√(5/3) = 1.2909944**, attained by three inequalities at once,
  all at κ = √(3/5): J2 (jumpers of depth ≥ 2, Lemma T′ alone), JL-S1-B and JL-S1-Aii (S1 jumpers: the better of Lemma T′ and the
  new count CJ). Next: JL-M2 (> 1.30), JJ ((√2 + √(3/2))/2 = 1.3195), LL (√2).
- **Layer 1 (adds LEMMA_C.md Lemma C, the composite single-shift count): c = 141420/100000 = 1.41420.** Ceiling **√2**, where row J,
  row LL and WIN coincide (κ = 1/√2): the case organisation of this proof is capped at √2, since rows J, LL and the window
  condition WIN all reduce to (c + 4ε₁)² ≤ 2 (§8).
- **WIN is not an independent requirement**: it is implied by LL's inequality (§8).

---

## 0. Statements

Notation as TREE7 §0 and BASE §0: L = log x, S = √(L log₂x), level φ means e^{φS}, saving v means x·e^{−(v+o(1))S};
𝐗 := X(x²) the Mertens bound (BASE §1.2). For a non-H member X: r₁ > … > r_k its k largest primes, R_i their dyadic boxes,
κ_X := log R_k/S; A_X := c − 1/(2κ_X), B_X := κ_X − 2ε₁, W_X := [e^{A_X S}, e^{B_X S}] (divisors of the other member);
z_X := B_X − A_X = κ_X + 1/(2κ_X) − c − 2ε₁.

> **Theorem H0.** N(x) ≤ x·exp(−(12909/10000 + o(1))·√(log x·log log x)). The proof uses only refereed lemmas (§1) and the new
> counts of §§3–6; more generally it gives every fixed c < √(5/3) with ε₁ small and k large.
>
> **Theorem H1.** N(x) ≤ x·exp(−(141420/100000 + o(1))·√(log x·log log x)), with LEMMA_C.md Lemma C as an additional input;
> more generally every fixed c < √2.

Not explicit: k = 1,300,000 (H0), k = 4,500,000 (H1), ε₁ = 10⁻⁶; x₀(k) not computed (as for Theorems W, B–G).

## 1. Inputs and status

- **Refereed (used as in TREE7):** BASE.md Lemma 1.0, §1.1, Lemma 1 ((ii)–(iv), both orientations), Lemma 2(b), Lemma 3,
  Lemma 4(a), SUBEXP Lemma 1, §4.1 (H cases, valid for θ ≤ 1.65); TREE1.md Lemma 7; TREE3 Corollary C′; TREE5 Lemma U and the
  Lemma N′ pin choice; TREE6 (T4); TREE7 Count G (with the referee's correction: pinned factor F ≤ e^{11S}), Lemma T′, rows T,
  W, LL, Fact L in the precise form κ_Y ≥ B_X − log 2/S; Lemma 1(iv) for a pinned factor that is not a prime (Remark P below).
- **New here, one author (Layer 0):** Count G2 (two pins, §3; TREE3 row 8a is the refereed precedent with two prime pins),
  Facts N, N′ (§2), inequalities (J2), (M2) from Lemma U (§2), Lemma CJ (§4), the rows JL/JJ and the JJ bound (§5; TREE5 row 9 is
  the precedent), the certificate.
- **New here, one author (Layer 1):** LEMMA_C.md Lemma C (inputs: Estermann [E] as in SUBEXP, the Weil–Bombieri bound for rational
  functions [W] in the corrected form of LEMMA_C.md §0, checked numerically), proved in LEMMA_C.md, and its use in row J (§7).
- **Not used:** bands, Prop. F, Supply, Lemma 4(b), Lemmas 5, 6, Lemma S/S′, mixed moduli d₁²d₂, model-game options.

*Remark P (BASE Lemma 1(iv) for a pinned factor).* Let Z > 8𝐗L and let f be a factor of X_{≤Z} or of Y_{≤Z}. By (1.1) and
Lemma 1(iii), σ(X_{≤Z})·σ(Y_{≤Z}) ∈ [1 − 4𝐗L/Z, 1) and σ(X_{≤Z}), σ(Y_{≤Z}) ≥ 1/(2𝐗). Fix everything in X_{≤Z} and in Y_{≤Z} except f.
The σ of the member containing f is affine in σ(f) with slope 1; dividing by the other member's σ ≥ 1/(2𝐗) shows that σ(f)
lies in an interval I with |I| ≤ 8𝐗²L/Z. (For a prime f this is Lemma 1(iv) in the form used for 1/q.)

## 2. Facts about rows J and LL (both layers)

Throughout, rows 0, 1, T, W(b), W(a) have failed: both members non-H, κ_a, κ_b > 1/(2c), a has no divisor in W_b and b none in
W_a. "Y jumper for W_X": Y_{≤e^{B_X S}} ≥ e^{A_X S} (and no divisor in W_X); "light": Y_{≤e^{B_X S}} < e^{A_X S}.
For a jumper Y for W_X, Lemma U (TREE5 §3, A = e^{A_X S}, B = e^{B_X S}) gives j, t, Π, p₀ = min Π, q₁ > … > q_j,
d = t·q₁⋯q_j, D₀ = p₀q₁⋯q_j. Levels: τ := log t/S, π := log p₀/S, ρ_i := log q_i/S, σ := Σρ_i = log(d/t)/S, ℓ := log D₀/S.
Its type: **S1** (j = 1, |Π| = 1), **M2** (j = 1, |Π| ≥ 2), **J2** (j ≥ 2). From Lemma U (with o(1) := O(1/S)):
(U1) τ + σ < A_X; (U2) τ < π − z_X, Y_{<p₀} = t; (U3) p₀ < q_j < … < q₁, every q_i > B/A; (U4) π + σ > B_X;
(T4) σ + π/2 > ¾ℓ > ¾B_X.

**Fact L** (TREE7, precise form). If X is light for W_Y then κ_X ≥ B_Y − log 2/S.

**q₁ below the top.** For a jumper Y for W_X, q₁ < r_k(Y). *Proof.* Otherwise Y has ≤ k − 1 primes above q₁, so
Y_{≤q₁} ≥ Y/(2e^{10S})^{k−1} ≥ x e^{−(2+10k)S}/2^k (Lemma 1.0, non-H), while Y_{≤q₁} = h₁q₁ < A² ≤ e^{2cS}. □

**Fact N.** In rows J and LL, r_k(Y) ∉ W_X; hence κ_Y < A_X or κ_Y > B_X − log 2/S. *Proof.* r_k(Y) is a divisor of Y and W(X)
failed; r_k(Y) ∈ (R_k(Y), 2R_k(Y)]. □

**Fact N′.** If Y is a jumper for W_X, then r_k(Y)·t ∉ W_X; hence κ_Y + τ < A_X or κ_Y + τ > B_X − log 2/S.
*Proof.* t's primes are < p₀ < q₁ < r_k(Y) (U2, U3, "q₁ below the top"), so r_k(Y)·t is a divisor of Y; W(X) failed. □

**(J2)** If j ≥ 2: σ + π/2 > (5/6)ℓ > (5/6)B_X − o(1). *Proof.* σ > jπ ≥ 2π (U3: every q_i > p₀) and σ + π = ℓ. If π ≤ ℓ/3 then
σ + π/2 = ℓ − π/2 ≥ (5/6)ℓ; if π > ℓ/3 then σ + π/2 > 2π + π/2 > (5/6)ℓ. (This is TREE5 Lemma U remark (b) for j ≥ 2.) □

**(M2)** If j = 1 and |Π| ≥ 2: 2π + τ < A_X. *Proof.* With P₂ the second smallest prime of Π: t·p₀·P₂ | h₁ < A (U0) and
p₀ < P₂. □

`brute_tree8.out`: (J2) on 2,317 depth-≥2 jumpers and (M2) on 398 instances (integers with primes < 600, B = A^θ, θ ∈ (1.01, 3);
exact rational levels, nested constructions): 0 violations; controls (6/7 in J2; t·p₀³ < A in M2) fail 67 / 232 times; the
mutation p₀ := max Π violates (M2) 208 times.

## 3. Count G2 (two pins)

**Count G2.** Fix a class: the counted member Y (X the other), its top boxes R₁..R_k (κ_Y := log R_k/S ∈ [1/(2c), 11]), a set 𝒟 of
squarefree integers with 2d·e^{ε₁S} ≤ R_k for d ∈ 𝒟, cutoffs 8𝐗L < Z₁ < Z₂ ≤ R_k (levels ζ₁ < ζ₂), dyadic boxes F₁, F₂
(levels φ₁, φ₂). Suppose every cycle of the class has d ∈ 𝒟 with d | X and X_{≤Z₂} = d_{≤Z₂}, and factors f₁ ∈ (F₁, 2F₁],
f₂ ∈ (F₂, 2F₂] of Y with f₁ | Y_{≤Z₁} and every prime of f₂ in (Z₁, Z₂]. Then

  #class ≤ x·e^{o(S)}·e^{−S/(2κ_Y)}·P₁P₂·(Σ_{d∈𝒟} d^{−2} + e^{−(k−2)ε₁S} Σ_{d∈𝒟} d^{−1}),   P_i ≤ e^{−(min(φ_i, ζ_i − φ_i) − o(1))S}.

Either pin may be omitted (P_i := 1). The o(1) is uniform over classes.

*Proof.* As Count G (TREE7 §3), with two pins.
- *Fixed:* the class data. *Summed:* d ∈ 𝒟; f₁, f₂; m := Y/(f₁f₂r₁⋯r_k); the tuple (r_i) through the congruence.
- *Map:* Y ↦ (f₁, f₂, m, r) is injective (Y = f₁f₂m∏r_i); Y determines the cycle.
- *Cofactor:* every prime of f₁f₂m is a prime of Y other than its k largest, so P⁺(m) < r_k ≤ 2R_k; m ≤ 𝐗x/(F₁F₂∏R_i);
  F₁F₂ ≤ e^{20S} (not needed in the stronger form F₁F₂ ≤ Z₁Z₂, which can fail when σ > ζ; it holds because f₁, f₂ < A), so log(𝐗x/(F₁F₂∏R)) = L + O(kS). Lemma 4(a) at t = κ_Y + o(1), λ = 1:
  #m ≤ (𝐗x/(F₁F₂∏R))·e^{−(1/(2κ_Y) − o(1))S}.
- *Modulus:* d | X squarefree, coprime to Y; SUBEXP Lemma 1: Σ r̄_i ≡ C_d(f₁f₂m) (mod d²).
- *Pin 1* at Z₁: all r_i > R_k ≥ Z₂ > Z₁ and f₂'s primes exceed Z₁, so Y_{≤Z₁} = f₁·m_{≤Z₁}; X_{≤Z₁} = d_{≤Z₁}; some prime
  (r₁) exceeds Z₁ > 8𝐗L. Lemma 1(iv) for the factor f₁ (Remark P, §1): σ(f₁) lies in an interval I₁(d, m) with
  |I₁| ≤ 8𝐗²L/Z₁. Lemma 2(b): #{f₁ ∼ F₁ squarefree : σ(f₁) ∈ I₁} ≤ 4F₁²|I₁| + 1.
- *Pin 2* at Z₂: Y_{≤Z₂} = f₁f₂m_{≤Z₂}, X_{≤Z₂} = d_{≤Z₂}: σ(f₂) ∈ I₂(d, m, f₁), |I₂| ≤ 8𝐗²L/Z₂, and
  #{f₂ ∼ F₂ squarefree : σ(f₂) ∈ I₂} ≤ 4F₂²|I₂| + 1.
- *Union bound:* #class ≤ Σ_{d∈𝒟} Σ_m Σ_{f₁∈I₁(d,m)} Σ_{f₂∈I₂(d,m,f₁)} M_d(C_d(f₁f₂m); R) (over-counting is harmless).
- *Lemma 3* (λ = 11, (H1) from 2d e^{ε₁S} ≤ R_k, (H2) R_k ≥ e^{S/(2c)}): M_d ≤ e^{o(S)}∏R_i(d^{−2} + d^{−1}e^{−(k−2)ε₁S}).
- *Sum:* Σ_m Σ_{f₁} Σ_{f₂} 1 ≤ (𝐗x/∏R)e^{−(1/(2κ_Y)−o(1))S}·(4F₁|I₁| + 1/F₁)(4F₂|I₂| + 1/F₂), and
  4F_i|I_i| + 1/F_i ≤ e^{o(S)}(e^{(φ_i−ζ_i)S} + e^{−φ_iS}). Multiply by the Lemma 3 bound; ∏R cancels. □

## 4. Layer 0, row JL(X): Lemma T′ and the count of the jumper (CJ)

**Setting (row JL(X)).** Y is a jumper for W_X and X is light for W_Y. Put μ := κ_Y, ζ := B_Y = μ − 2ε₁, Z := e^{ζS}.
By Fact L, **μ ≤ κ_X + 2ε₁ + o(1)**. Lemma U data of Y for W_X as in §2.

**Lemma T′** (TREE7 §4.3, verbatim): count X, modulus d = t q₁⋯q_j (box), pin a divisor of X_{≤Π₀}; saving
  **T′ := 1/(2κ_X) + σ + π/2 + τ/2 − o(1)**  (TREE7: λ_D + min(φ, π₀ − φ) ≥ τ + σ + π₀/2 − τ/2).

**Lemma CJ (count the jumper).** Every class of row JL(X) (class data: the boxes of both members' top primes; the type of Y;
boxes T ∋ t, Π₀ ∋ p₀, Q_i ∋ q_i (i ≤ j), D ∋ X_{≤Z}, F₂ ∋ q₁⋯q_j) has at most x·e^{−(μ' − o(1))S} cycles with

  μ' = 1/(2μ) + min(G, (k − 2)ε₁),   G ≥ G₁ := min(2π, ζ) − τ   (every type),

and, if 2Q₁ ≤ Z, also G ≥ G₂ := (π − τ) + min(π, ρ_j − π) + min(σ, ζ − σ) (every type), and for type S1: **G ≥ min(2ρ₁, ζ) − τ**.

*Proof.* Count G2 with counted member Y, 𝒟 := squarefree integers in (D, 2D] (D the box of X_{≤Z}), the modulus d := X_{≤Z}.
- *Modulus admissible:* X is light for W_Y, so d = X_{≤Z} < e^{A_Y S}; A_Y = B_Y − z_Y ≤ μ − 4ε₁ (WIN: z_Y ≥ 2ε₁), so
  2·2D·e^{ε₁S} ≤ 4e^{(μ−3ε₁)S} ≤ R_k(Y) for x large. Hypothesis "X_{≤Z} = d_{≤Z}": d = X_{≤Z}. Z = e^{ζS} ≤ R_k(Y), and
  Z > 8𝐗L since μ > 1/(2c).
- *Lower bound on δ := log D/S* (constraint of a non-empty class): p₀ > Π₀ is a prime of Y and Y_{≤Π₀} | t (U2); Π₀ ≥ p₀/2 >
  e^{z_X S}/2 > 4𝐗L. Corollary C′ (Lemma 1(ii)) at Π₀: X_{≤Π₀} ≥ Π₀/(4𝐗L·t). If p₀ ≤ Z then X_{≤Π₀} | X_{≤Z} and
  **δ ≥ π − τ − o(1)**. For type S1 also Lemma 1(ii) at Q₁ (Q₁ < q₁, Y_{≤Q₁} | tp₀; Q₁ ≥ q₁/2 > 4𝐗L): if Q₁ ≤ Z,
  **δ ≥ ρ₁ − π − τ − o(1)**.
- *Scheme 1 (one pin, f₂ := p₀, cutoff Z; available if 2Π₀ ≤ Z).* f₂'s prime is in (Z₁, Z] for any Z₁ < Π₀ (no pin 1).
  Gain min(π, ζ − π). Credit δ + min(π, ζ − π) ≥ (π − τ) + min(π, ζ − π) = min(2π, ζ) − τ. If 2Π₀ > Z then π ≥ ζ − o(1):
  either p₀ ≤ Z and δ ≥ π − τ ≥ ζ − τ − o(1), or p₀ > Z, Y_{≤Z} | t (U2) and Lemma 1(ii) at Z gives δ ≥ ζ − τ − o(1); in all
  cases **G ≥ min(2π, ζ) − τ − o(1)**.
- *Scheme 2 (two pins; requires 2Q₁ ≤ Z, so q₁ ≤ Z).* Pin 1: f₁ := p₀, Z₁ := Q_j (Q_j < q_j; if 2Π₀ > Q_j then
  ρ_j − π ≤ log 4/S and pin 1 is omitted, gain o(1)); f₁ | Y_{≤Q_j}. Pin 2: f₂ := q₁⋯q_j, Z₂ := Z; every q_i ∈ (Q_j, Z]
  (q_i ≥ q_j > Q_j; q_i ≤ q₁ ≤ 2Q₁ ≤ Z). Gains min(π, ρ_j − π) and min(σ, ζ − σ) (φ₂ = σ up to o(1)).
  Credit ≥ (π − τ) + min(π, ρ_j − π) + min(σ, ζ − σ) = G₂.
- *Type S1, closed form.* j = 1, σ = ρ := ρ₁, and π + ρ > B_X (U4), π < ρ.
  If 2Q₁ ≤ Z: G₂ with δ ≥ max(π − τ, ρ − π − τ): for ρ ≤ ζ/2, π ≤ ρ/2: (ρ − π − τ) + π + ρ = 2ρ − τ; ρ ≤ ζ/2, π > ρ/2:
  (π − τ) + (ρ − π) + ρ = 2ρ − τ; ρ > ζ/2: the same with ρ replaced by ζ − ρ in the last term gives ζ − τ. So G ≥ min(2ρ, ζ) − τ.
  If 2Q₁ > Z: ρ ≥ ζ − o(1) (q₁ > Q₁ > Z/2). If p₀ > Z then Y_{≤Z} | t and Lemma 1(ii) at Z gives δ ≥ ζ − τ − o(1). If p₀ ≤ Z,
  then δ ≥ π − τ − o(1) and δ ≥ ζ − π − τ − o(1) (Lemma 1(ii) at Q₁ when Q₁ ≤ Z, using ρ ≥ ζ − o(1); at Z when Q₁ > Z, where
  Y_{≤Z} | Y_{<q₁} = tp₀); scheme 1 then gives (π ≤ ζ/2) (ζ − π − τ) + π and (π > ζ/2) (π − τ) + (ζ − π) (if 2Π₀ > Z, no pin and
  δ ≥ π − τ ≥ ζ − τ − o(1)). In all cases G ≥ ζ − τ − o(1) ≥ min(2ρ, ζ) − τ − o(1).
- *Lemma 3 error and the rest:* Count G2. □

*Remark (all Lemma U types are covered).* G₁ needs only (U2) (Y_{<p₀} = t) and p₀ | Y; G₂ needs in addition that q₁⋯q_j is a
factor of Y with all primes in (Q_j, Z]. Neither uses the type. For M2 the certificate uses max over the available schemes
(G₂ when 2Q₁ ≤ Z, G₁ always). For J2 the certificate does not need CJ ((J2) suffices, §6).

**Row value.** Every class of JL(X) is bounded by both counts, so it saves **max(T′, CJ) − o(1)**, CJ := 1/(2μ) + G.

### 4.1 The three S1 branches (what the certificate checks)

Write K := 1/(2κ_X), f(m) := 1/(2m) + m (decreasing on (0, 1/√2], increasing on [1/√2, ∞), min f = √2). For S1:
T′ ≥ K + ρ + π/2 + τ/2 ≥ K + ¾B_X + τ/2 (U4, π < ρ), and **max(T′, CJ) ≥ ⅔T′ + ⅓CJ** (the τ's cancel: ⅔·τ/2 − ⅓τ = 0).
By Facts L and N, μ ∈ (1/(2c), A_X + o(1)] or μ ∈ [B_X − o(1), κ_X + 2ε₁ + o(1)].
- **B** (μ ≥ B_X − o(1)): min(2ρ, ζ) ≥ min(B_X, μ − 2ε₁) ≥ μ − 4ε₁ (2ρ > ρ + π > B_X; μ ≤ B_X + 4ε₁), so CJ ≥ f(μ) − 4ε₁ − τ ≥
  f_B − 4ε₁ − τ with f_B := f(B_X) if B_X ≥ 1/√2, else √2. Row value ≥ ⅔(K + ¾B_X) + ⅓(f_B − 4ε₁).
- **Aii** (μ ≤ A_X + o(1) and, by Fact N′, μ + τ ≥ B_X − o(1)): τ ≥ B_X − A_X − o(1) = z_X − o(1), so
  T′ ≥ K + ¾B_X + z_X/2.
- **Ai** (μ + τ ≤ A_X + o(1)): ζ < B_X < 2ρ, so CJ ≥ f(μ) − 2ε₁ − τ with 1/(2c) < μ ≤ A_X − τ + o(1); f decreasing below
  1/√2 gives CJ ≥ f(min(A_X − τ, 1/√2)) − 2ε₁ − τ − o(1). Row value ≥ max(K + ¾B_X + τ/2, f(min(A_X − τ, 1/√2)) − 2ε₁ − τ).
  (Empty if A_X − τ ≤ 1/(2c).)

### 4.2 Type M2 (j = 1, |Π| ≥ 2) and type J2

- M2: T′ ≥ K + max(¾B_X, max(ρ, B_X − π) + π/2, B_X − (A_X − τ)/4) + τ/2 (U4 and (M2): π < (A_X − τ)/2); CJ ≥ 1/(2μ) + G with
  G ≥ G₂ if ρ ≤ ζ − o(1) and G ≥ G₁ always; constraints (U1)–(U4), (M2), μ ≤ κ_X + 2ε₁, Fact N. Certified by a 5-dimensional
  exact box certificate in (κ_X, μ, ρ, π, τ) (§9).
- J2: T′ ≥ K + (5/6)B_X ((J2) and τ ≥ 0) ≥ √(5/3) − (5/3)ε₁ (AM–GM: 1/(2κ) + 5κ/6 ≥ 2√(5/12)).

## 5. Layer 0, row JJ (both members jumpers)

**Setting.** a is a jumper for W_b and b is a jumper for W_a. Both Lemma T′ counts are available: count b with a's Lemma U data
(for W_b), count a with b's data (for W_a). Let U be the member whose gap prime (from its own decomposition, w.r.t. the other's
window) is smaller, V the other (p_U ≠ p_V since gcd(a, b) = 1; U is a class datum via the boxes Π₀, together with one further label bit p_U < p_V, since the choice of which member plays U is not determined by the dyadic boxes when both gap primes lie in the same box). The class data of row JJ are therefore: the boxes of both members' top primes, both Lemma U decompositions' boxes (t, Π₀, Q_i), and the bit "p_U < p_V".

- Lemma 1(ii) at Z := p_U − 1 (Z > e^{z_V S}/2 > 4𝐗L; p_U > Z is a prime of U): U_{≤Z} = t_U (U2 for U) and
  V_{≤Z} | V_{<p_V} = t_V (Z < p_U < p_V). So **τ_U + τ_V ≥ π_U − o(1)**.
- Count V (T′ with U's data, σ_U + π_U > B_V by (U4)): 1/(2κ_V) + σ_U + π_U/2 + τ_U/2 − o(1).
  Count U (T′ with V's data, (T4)): ≥ 1/(2κ_U) + ¾B_U + τ_V/2 − o(1).
- Average: ½[1/(2κ_V) + σ_U + π_U/2] + ½[1/(2κ_U) + ¾B_U] + ¼(τ_U + τ_V) ≥ ½[1/(2κ_V) + σ_U + π_U] + ½[1/(2κ_U) + ¾B_U]
  ≥ ½(1/(2κ_V) + B_V) + ½(1/(2κ_U) + ¾B_U) − o(1). **Row value ≥ ½(√2 − 2ε₁) + ½(√(3/2) − (3/2)ε₁) = 1.31948 − (7/4)ε₁.**
(This is TREE5 row 9's averaging with the TREE7 windows.)

## 6. Layer 0: the tree, coverage, classes

| # | condition | count | row value | where |
|---|---|---|---|---|
| 0 | b ≤ x e^{−2S} | discard | 2 | BASE §1.2 |
| 1 | a member is H | Theorem V Cases 2, 2′, 3 at θ = c | ≥ c (c ≤ 1.65) | BASE §4.1 |
| T | some κ_X ≤ 1/(2c) | trivial count | ≥ c | TREE7 §4.1 |
| W(b), W(a) | a has a divisor in W_b (resp. b in W_a) | Count G | c | TREE7 §4.2 |
| JL(b) | a jumper for W_b, b light for W_a | max(T′, CJ) | S1: §4.1; M2: §4.2; J2: K + 5B/6 | §4 |
| JJ | a jumper for W_b, b jumper for W_a | max of the two T′ | ½(K_V + B_V) + ½(K_U + ¾B_U) | §5 |
| JL(a) | a light for W_b, b jumper for W_a | max(T′, CJ) (roles exchanged) | as JL(b) | §4 |
| LL | a light for W_b, b light for W_a | TREE7 §4.4 | 1/(2κ_X) + κ_X − 4ε₁ | TREE7 §4.4 |

**Coverage.** After W(b), W(a) fail, a has no divisor in W_b, so a is a jumper or light for W_b (a_{≤B_b} ≥ A_b or not); the same for
b and W_a. The four combinations are exactly JL(b), JJ, JL(a), LL. Every row condition is a yes/no property of the cycle (the windows
are functions of the boxes of r_k(a), r_k(b)). Inside JL(X), the type (S1, M2, J2) of Y is a function of (Y, A_X, B_X) (Lemma U is
deterministic); the branches B/Aii/Ai of §4.1 are a case split of the analysis only (both counts bound every class).
**Classes:** ≤ (2L)^{2k} boxes of top primes; O(L) boxes for each of D, Π₀, T, F, F₂, the box of X_{≤Z}, and Q₁..Q_j with
j ≤ A_X/z_X + 1 ≤ c/(√2 − c − 2ε₁) + 1 (U3: each q_i > B/A, q₁⋯q_j < A); row labels; the H descriptors: e^{o(S)} in all for fixed k.
**Union bound:** each class is bounded by counting one member, which determines the cycle, with saving ≥ c − o(1) uniformly
(certificate, §9); #𝒞*(x) ≤ e^{o(S)}·x·e^{−(c−o(1))S}; with Lemma 1.0 and N ≤ 2#𝒞: **Theorem H0.**

## 7. Layer 1: row J with Lemma C

**Row J(X)** (Y a jumper for W_X; no JL/JJ split needed). In a class with boxes D′ ∋ D₀ (level ℓ) and Π₀ ∋ p₀ (level π):

- **J^vdC** (if κ_X ≤ 2 and ℓ − π/2 ≤ κ_X − 4ε₁): Count G with counted member X, 𝒟 := {squarefree d ∈ (D′, 2D′] whose least prime
  lies in (Π₀, 2Π₀]}, modulus D₀ ∈ 𝒟 (D₀ | Y by (T1); its least prime is p₀ by (U3)), no pin, and **Lemma C instead of Lemma 3**,
  with q₁(d) := the least prime of d and λ = 3.
  * (C1): for d ∈ 𝒟, q₁ ≤ 2Π₀ and d q₁^{−1/2} ≤ 2D′Π₀^{−1/2}; levels max(π, ℓ − π/2) + 3ε₁ + o(1) ≤ κ_X, because
    ℓ − π/2 ≤ κ_X − 4ε₁ (branch condition) and π < A_X = B_X − z_X ≤ κ_X − 4ε₁ (p₀ < A; WIN: z_X ≥ 2ε₁). So
    R_i ≥ max(q₁, d q₁^{−1/2})e^{3ε₁S} for all i. (C2): R_k ≥ e^{S/(2c)} ≥ e^{8ε₁S}. d ≤ 2D′ ≤ e^{3S} (ℓ < 3κ_X/2 ≤ 3).
  * Count: #class ≤ Σ_{d∈𝒟} Σ_m M_d(C_d(m); R) ≤ (𝐗x/∏R)e^{−(1/(2κ_X)−o(1))S}·Σ_{d∈𝒟} e^{o(S)}∏R(d^{−2} + e^{−kε₁S})
    ≤ x e^{o(S)} e^{−S/(2κ_X)}(2/D′ + 2D′e^{−kε₁S}). Saving min(1/(2κ_X) + ℓ, 1/(2κ_X) + kε₁ − ℓ) − o(1);
    ℓ ≥ B_X − o(1) (D₀ > B, D₀ ≤ 2D′) and the condition needed is kε₁ ≥ c + ℓ − K (ℓ = level of the moduli summed, K = the cofactor saving), and kε₁ − ℓ ≥ kε₁ − 3 ≥ c (K1c: kε₁ ≥ c + 3 suffices, as ℓ ≤ 3 and K > 0). **Saving ≥ 1/(2κ_X) + κ_X − 2ε₁ − o(1).**
- **Otherwise, κ_X ≤ 2:** ℓ − π/2 > κ_X − 4ε₁, and Lemma T′'s credit is ≥ σ + π/2 + τ/2 ≥ σ + π/2 ≥ ℓ − π/2 − o(1)
  (σ = log(D₀/p₀)/S ≥ ℓ − π − log 4/S): **saving ≥ 1/(2κ_X) + κ_X − 4ε₁ − o(1).**
- **κ_X > 2:** Lemma T′: 1/(2κ_X) + ¾(κ_X − 2ε₁) ≥ 1/4 + 3/2 − (3/2)ε₁ > c.
So row J saves **≥ 1/(2κ_X) + κ_X − 4ε₁ − o(1) ≥ √2 − 4ε₁ − o(1)** (κ_X ≤ 2) and ≥ 1.75 − (3/2)ε₁ (κ_X > 2).

**Layer 1 tree:** rows 0, 1, T, W(b), W(a), J(b), J(a), LL as TREE7 §4 (coverage, classes and union bound TREE7 §5), with row J
as above. Certificate §9: **Theorem H1.**

## 8. What binds at √2: LL and WIN

- **LL** (TREE7 §4.4): saving 1/(2κ_X) + ζ with ζ = min(B_a, B_b) ≥ κ_X − 4ε₁ − o(1); minimum √2 − 4ε₁ at κ = 1/√2.
- **WIN** (z_X ≥ 2ε₁ for all κ, i.e. (c + 4ε₁)² < 2) is used for: (H1) of Lemma T′ and of CJ (A_X < κ_X − 3ε₁), Π₀ > 8𝐗L,
  (C1) of J^vdC, (H1) of LL. **It is implied by LL's inequality (c + 4ε₁)² ≤ 2**, so it never binds on its own: z_X ≥ 2ε₁ ⇔
  c + 4ε₁ ≤ min_κ(κ + 1/(2κ)) = √2.
- So in Layer 1 the rows J, LL and the window condition all reduce to (c + 4ε₁)² ≤ 2: the case organisation of this proof is
  capped at √2. Whether some other organisation of the counts can pass √2 is not addressed here.

## 9. Certificates (exact rationals)

*Slack.* The case conditions of the proof carry o(1) slack. With that slack the Layer 0 margins are extremely thin (as small as
about 5·10⁻¹¹ on one S1 branch, with all five variables). Accordingly Theorem H0 is stated as c ≤ 12909/10000 = 1.2909. The
certificate `certify_L0.out` below is unchanged: it certifies c = 129099/100000 = 1.29099 without slack, and the ceiling √(5/3)
is unchanged.

**Layer 0** (`certify_L0.out`, c = 129099/100000, ε₁ = 10⁻⁶, k = 1,300,000; square roots only through rational lower bounds r,
r² ≤ radicand checked exactly; every box certificate covers the whole range κ ∈ (1/(2c), 11], feasibility constraints relaxed by
10⁻⁸ to absorb the o(1)'s):

| name | inequality | used in | margin |
|---|---|---|---|
| **J2** | √(5/3) − (5/3)ε₁ ≥ c | JL with Y of depth ≥ 2 | **+2.8·10⁻⁶** |
| **JL-S1-B** | ⅔(K + ¾B_X) + ⅓(f_B − 4ε₁) ≥ c, all κ | §4.1 B | 1,754 boxes, PASS (closed form: ≥ √(5/3) − 3ε₁, margin +1.4·10⁻⁶) |
| **JL-S1-Aii** | K + ¾B_X + z_X/2 ≥ c, all κ with A_X > 1/(2c) | §4.1 Aii | 2,192 boxes, PASS (closed form (3/(4κ)) + 5κ/4 ≥ 3c/2 + (5/2)ε₁, margin ≈ 4·10⁻⁶) |
| JL-S1-Ai | max(K + ¾B_X + τ/2, f(min(A_X − τ, 1/√2)) − 2ε₁ − τ) ≥ c, all (κ, τ) | §4.1 Ai | 101 + 8 empty boxes, PASS (true min ≈ 1.297) |
| JL-M2 | max(T′, CJ) ≥ c on the M2 region | §4.2 | 7,523 + 5,489 infeasible boxes, PASS (also PASS at c = 1.30) |
| JJ | (√2 + √(3/2))/2 − (7/4)ε₁ ≥ c | §5 | +0.0285 |
| LL, WIN | (c + 4ε₁)² ≤ 2 (< 2) | LL; (H1)s, Π₀ > 8𝐗L | +0.333 |
| K1 | (k − 2)ε₁ ≥ c | every Lemma 3 error term | +0.0090 |
| D, H, H′, H″, H3, L4 | as TREE7 | rows 0, 1, Lemma 4(a) | +0.709, +0.359, … |
| W, T | identities | rows W, T | 0 |

**Binding check:** at c + 10⁻⁵ = 1.29100: J2 −7.2·10⁻⁶, JL-S1-B −8.0·10⁻⁶, JL-S1-Aii −1.1·10⁻⁵ (all at κ = 0.7746); the
certificate fails at c = 1.2910. **Ceiling (ε₁ → 0): √(5/3) = 1.2909944**, from J2, JL-S1-B and JL-S1-Aii together, at
κ = √(3/5) = 0.77460. Next: JL-M2 (> 1.30), JJ 1.3195, LL √2.

**Layer 1** (`certify_L1.out`, c = 141420/100000, ε₁ = 10⁻⁶, k = 4,500,000):

| name | inequality | used in | margin |
|---|---|---|---|
| **J1** | 1/(2κ) + κ − 4ε₁ ≥ c (κ ≤ 2) ⟸ (c + 4ε₁)² ≤ 2 | row J (§7) | **+2.7·10⁻⁵** (in c²) |
| J1′ | 1/4 + ¾(2 − 2ε₁) ≥ c (κ ≥ 2; T′ increasing) | row J, κ > 2 | +0.336 |
| **LL**, **WIN** | (c + 4ε₁)² ≤ 2 (< 2) | LL; (H1)s, Π₀ > 8𝐗L, (C1) | **+2.7·10⁻⁵** |
| K1 | (k − 2)ε₁ ≥ c | Lemma 3 errors (W, LL, T′) | +3.09 |
| K1c | kε₁ ≥ c + ℓ − K (ℓ = level of the moduli summed, K = cofactor saving); kε₁ ≥ c + 3 suffices | Lemma C error over moduli ≤ e^{3S} | +0.0858 (for c + 3) |
| D, H, … | as TREE7 | rows 0, 1 | +0.586, +0.236, … |
| box | J1, LL, WIN on (1/(2c), 11] | independent of AM–GM | 1,250 boxes, PASS |

**Binding check:** fails at c = 1.41421 ((c + 4ε₁)² − 2 = +1.2·10⁻⁶). **Ceiling: √2**, J1 = LL = WIN at κ = 1/√2.

## 10. Structural tests and simulation (exact arithmetic)

- `brute_tree8.out` — (J2), (M2) as in §2 (0 violations; controls and mutation fail).
- `tree8_sim.out` — the whole Layer-0 and Layer-1 trees on abstract configurations (levels in units of 10⁻³, bodies of 25 primes,
  k_model = 3, Lemma 1 imposed at every cutoff with tolerance 3 units, divisor questions by exact subset sums, Lemma U index-based).
  Layer 0 (c = 1.29099): 34,830 accepted configurations; rows W 28,857, JL-S1 3,037, JL-M2 1,235, JL-J2 1,572, JJ 88, LL 41; every
  configuration in exactly one row; **0 violations** of: Fact L, Facts N/N′, (T1)–(T4), (M2), (J2), the JJ inequality
  τ_U + τ_V ≥ π_U, admissibility of the CJ modulus, "actual T′ ≥ its formula", "actual CJ ≥ its formula" (tolerance: Lemma-1
  slack plus the model's unit losses at cutoffs p − 1, q − 1), the S1 combination ⅔T′ + ⅓CJ, the JJ average, the LL credit.
  Layer 1 (c = 1.41420): 35,416 configurations; rows W 19,919, J 15,363, LL 134; 0 violations of "row J value ≥ 1/(2κ) + κ − 4ε₁".
  (Row values below c in the model, e.g. J at 1.4073, come from the model's ε₁ = 0.002; the tested quantity is the proof bound.)
  **Control:** the constructed configuration X = {130, 130, body 775}, Y = {t = 1+1+2+4+8+16+32+64, P = 386, q = 387, body 773}
  satisfies Lemma 1 at every cutoff, fires no W row, lands in JL-S1 and has row value 1.29016 ≈ √(5/3) (fails c = 1.30 as it
  must). **Mutations:** the S1 formula min(2ρ, ζ) − τ applied to M2 jumpers is violated in 130 of 380 cases; CJ without −τ in 56 of
  1,246; LL counting the larger part in 27 of 29.

## 11. The Layer-0 ceiling √(5/3) (analysis, not a proof)

At κ_X = √(3/5) the three binding inequalities are equalities in the limit:
- J2: a depth-2 jumper with q₁ ≈ q₂ ≈ p₀ at level ℓ/3, ℓ ↓ B_X, t → 1, where only Lemma T′ was used (CJ for j ≥ 2 is written in
  §4 but not used by the certificate).
- JL-S1-B: Y of type S1 with μ = κ_Y ≈ κ_X, ρ = π = κ/2, τ = κ/6: T′ = CJ = 1/(2κ) + 5κ/6. The control configuration of §10 is
  of this shape and satisfies Lemma 1 at every cutoff, Facts N, N′ and all row conditions; on it the tree's value is √(5/3).
- JL-S1-Aii: μ just below A_X with τ = z_X (Fact N′ forces τ ≥ z_X there).
The evident next steps are CJ (or another count) for depth ≥ 2 and finer constraints on the S1 configuration (e.g. Fact N′ for
every divisor of t, Lemma 7 on t); they are not attempted here.

## 12. What is proved, what is not

- **Layer 0: c = 12909/10000 = 1.2909 is complete** modulo the inputs of §1 (refereed) and the new parts listed
  in §1, proved in §§2–6 (Count G2, Lemma CJ, Facts N/N′, (J2), (M2), rows JL/JJ, certificate).
- **Layer 1: c = 141420/100000 = 1.41420 is complete** modulo, in addition, LEMMA_C.md Lemma C (proved in LEMMA_C.md), whose cited
  inputs are Estermann [E] (as in SUBEXP) and the Weil–Bombieri bound for rational functions [W] (Bombieri 1966, bound (D + m − 2)√ℓ,
  corrected form in LEMMA_C.md §0, numerically checked).
- **Unproved / not claimed:** anything above √(5/3) without Lemma C; anything above √2; §11 is
  analysis.
- **Where to look first:** (1) Lemma CJ's pins: pin 2's factor q₁⋯q_j must have all primes in (Q_j, Z] (2Q₁ ≤ Z), and
  δ ≥ π − τ needs p₀ ≤ Z; (2) Fact N′ (r_k(Y)·t is a divisor of Y; needs q₁ < r_k(Y)); (3) in J^vdC, (C1) for every d in the
  box, which is why 𝒟 is restricted to least prime in (Π₀, 2Π₀]; (4) LEMMA_C.md V4's local cases and Branch V's lower bound on r′.
- **Inherited caveats:** Theorem V's H cases at θ = c (valid for θ ≤ 1.65), BASE's cited inputs (SUBEXP Lemma 3 internals,
  Estermann, the Ψ bound).

## 13. Files

- `LEMMA_C.md` (Lemma C), `TREE8.md` (this file).
- `certify_tree8.py` → `certify_L0.out` (Layer 0), `certify_L1.out` (Layer 1); exit 0, ~1 s each.
  Run: `nice -n 19 python3 -I -B certify_tree8.py 0 > certify_L0.out` (and `1`).
- `brute_tree8.py` → `brute_tree8.out` (~20 s). `tree8_sim.py 50000` → `tree8_sim.out` (~10 s).
- `lemma_test.py` → `lemma_test.out` (~3 min).
