# TREE7: top variables and per-member windows. Theorem G, c = 122472/100000 = 1.22472

2026-11-29. Part of the note set described in `README.md`, which states the status of each component. Labels such as "new, unrefereed" in the text record the state when it was written; the refereeing that followed is recorded in `README.md`.
Certificate: `certify_tree7.py 1.22472` → `certify_tree7_122472.out` (exact rationals, closed forms + box certificate on the
whole κ-range, ALL PASS, exit 0); `certify_tree7.py` → `certify_tree7.out` (same at c = 1.2247).
Structural tests: `brute_U7.py` → `brute_U7.out` (Lemma U input of Lemma T′ on wide windows; controls; mutation),
`tree7_sim.py` → `tree7_sim.out` (the whole tree on 19,445 abstract configurations satisfying Lemma 1 at every cutoff; control;
mutation). Stage A: `stage_a7.py` → `stage_a7.out`.

**Bottom line.**
- **Theorem G: c = 122472/100000 = 1.22472**, complete modulo the inputs of §1. Ceiling of this tree (ε₁ → 0): **√(3/2) =
  1.2247449**, set by one inequality, row J (Lemma T′): 1/(2κ) + ¾(κ − 2ε₁) ≥ c, tight at κ = √(2/3). Next: √2 (rows LL and the
  window width), then 1.65 (H members).
- **The window is gone.** The k Estermann variables of the counted member X are its **k largest primes**. Then the cofactor is
  automatically smooth at the level κ_X of the smallest variable, and every modulus below κ_X is admissible. Each member gets its
  own window W_X = [c − 1/(2κ_X), κ_X − 2ε₁] for divisors of the other member; its log-width κ + 1/(2κ) − c ≥ √2 − c > 0 for
  every κ, so no window is ever empty. Rows IIa and IIb-1 become W(b), W(a); Prop. F, the bands, z_cut, w₁, w₂, (B) and the
  "Supply" are not used.
- No mixed modulus d₁²d₂ is used.

---

## 0. Statement

Notation as BASE.md §0 and TREE2–TREE6 §0: L = log x, S = √(L log₂x), level φ means e^{φS}, saving v means x·e^{−(v+o(1))S};
X := X(x²) the Mertens bound of BASE §1.2 (written 𝐗 where it could be confused with a member).

> **Theorem G.** N(x) ≤ x·exp(−(122472/100000 + o(1))·√(log x·log log x)) as x → ∞.
> More generally the proof gives every fixed c < √(3/2), with ε₁ small and k large enough (§6).

Not explicit: k = 130,000 auxiliary variables; x₀(k) is not computed (as for Theorems W, B–F). The constant e^H of Lemma 4(b) does
not depend on j (BASE_AUDIT), and only Lemma 4(a) is used below; a larger k only pushes x₀ further out.

## 1. Inputs and status

- **BASE.md** (refereed): Lemma 1.0 (size range), §1.1 facts, Lemma 1 (with (iii), (iv), in both orientations), Lemma 2(b),
  Lemma 3 (SUBEXP Lemma 3 in BASE form, any fixed λ), Lemma 4(a) (λ = 1), SUBEXP Lemma 1 (congruence), §4.1 (Theorem V's H cases at θ = c,
  M = 10, η = 1/10; V_CHECK.md: valid for θ ≤ 1.65).
- **TREE1.md Lemma 7** (refereed), **TREE3 Corollary C′** (refereed; its proof uses only "p₀ > Z is a prime of n, n_{≤Z} | t").
- **TREE5 (one author, unrefereed): Lemma U** (§3 there; stated and proved for any 1 < A < B) and the choice of the pin factor in
  Lemma N′ (§4 there, change 2); TREE4's Lemma N proof (refereed) is the template of the bookkeeping.
- **TREE6 (one author, unrefereed):** the inequality (T4) of §3 there, re-proved in one line in §4.4 below.
- **New here, unrefereed:** the top-variable count (Count G, §3), the rows W, J (Lemma T′), LL and the coverage (§4–5).
- **Not used:** bands, Prop. F, Supply, (B), the labelling α₃ ≤ β₃, ELEM Case 1 / Prop. 3.1, Lemma 4(b), Lemma 5, Lemma 6,
  Lemma S/S′, Σ*, TREE5 rows 5–9, Lemma T case (i), the mixed-modulus count (modulus d₁²d₂), model-game options, any composite q-van der Corput lemma.

## 2. Stage A: TREE6 at β = 1 just above (1 + √2)/2 (`stage_a7.out`)

Band of β = 1, ε₁ = 10⁻⁵:

| c | z_cut | w₂ | w₁ | z₀ | F | IIa | ord, I1, IIIb | T2, T3 |
|---|---|---|---|---|---|---|---|---|
| 1.21 | 0.704225 | 0.704205 | 0.710010 | −0.005805 | 0 | +8·10⁻⁶ | **−0.0058 (fail)** | +0.036, +0.040 |
| 1.22472 | 0.689922 | 0.689902 | 0.724730 | −0.034828 | 0 | +8·10⁻⁶ | **−0.0348 (fail)** | +2.4·10⁻⁵, +0.025 |

The failing set of bands (z₀ ≤ 3ε₁) is β ∈ [0.9206, 1.0862] at c = 1.21 and [0.8165, 1.2247] at c = 1.22472.
- **Undefined because A > B** (not short): ord and I1; rows 4 and 6 (IIa, IIb-1) are defined but vacuous (empty window); rows 5,
  7–9 ("jumper", "light", Lemma U's window, Lemma T's D₀ > B) have no meaning; Prop. F (identity, 0) and IIa (by definition) hold.
- **Genuinely short:** only counts whose variables sit at z_cut: row 7 (LL, K + w₂) and Lemma T case (i) (K + ℓ, ℓ ≥ w₂). Both
  save K + w₂ + 2ε₁ = 1.204223 at c = 1.21 (1.189919 at c = 1.22472). The shortfall is the variable placement: a modulus must sit
  below the variables, and the variables of b are only known above z_cut < w₁.
- **The configurations.** (1) TREE5 §11's LL configuration (bodies at level 1, chains of level z_cut/2, mid/Supply primes at
  z_cut): κ_a = κ_b = 1, W_a = W_b = [0.71, 0.99998]; a's mid prime times a's largest chain prime has level 0.913936 ∈ W_b, so it
  falls in row W(b): count b with its top variables (level 1) and that divisor of a as modulus, saving c (1.413936 with the
  divisor's box as class datum). (2) A model-game profile X1 (unequal bodies 0.5708/0.7873): a's body prime times a's
  tail prime t₀ has level 0.60333 ∈ W_b = [0.58961, 0.78725]: row W(b), saving c. More generally, unequal top levels κ_a < κ_b − 2ε₁
  make a_{≤B_b} contain all but k − 1 primes of a, so a is never light for W_b and the cycle lands in W(b) or J(b). (3) TREE6's Stage A
  configuration was built at c = 1.1326 with z₀ > 0; it is a jumper configuration and falls in rows W/J.
- **What survives as the extremal shape of the new tree** is the balanced S1 jumper of Lemma T′ (§8): it is the one place where the
  new tree saves only √(3/2).

## 3. Top variables and Count G

**Definition.** For a non-H member X of a cycle in 𝒞*(x) let r₁ > r₂ > … > r_k be its **k largest primes** (X has ω(X) → ∞
primes, BASE §1.3) and R₁, …, R_k their dyadic boxes (r_i ∈ (R_i, 2R_i]). Put **κ_X := log R_k/S** (a class datum). Then
r_i > R_k = e^{κ_X S} for all i, and every other prime of X is < r_k ≤ 2R_k. Since X is non-H, κ_X ≤ 10 + o(1) (indeed κ ≤ 10, so the range bound 11 used below is loose).

**Count G.** Fix a class: the member X (Y the other), its boxes R₁..R_k, and a set 𝒟 of squarefree integers with
(H1) 2d·e^{ε₁S} ≤ R_k for d ∈ 𝒟. Optionally fix a pin: a cutoff Z = e^{ζS} with 8𝐗L < Z ≤ R_k and a dyadic box F (level φ).
Suppose every cycle of the class has some d ∈ 𝒟 with d | Y and, if there is a pin, Y_{≤Z} = d_{≤Z} and a factor f | X_{≤Z},
f ∈ (F, 2F]. Then

  #class ≤ x·e^{o(S)}·e^{−S/(2κ_X)}·P·( Σ_{d∈𝒟} d^{−2} + e^{−(k−2)ε₁S}·Σ_{d∈𝒟} d^{−1} ),

with P = 1 without pin and P ≤ e^{−(min(φ, ζ−φ) − o(1))S} with pin. The o(1) is uniform over classes with κ_X ∈ [1/(2c), 11].

*Proof.*
- *Fixed:* the class data. *Summed:* d ∈ 𝒟; f (with pin; f := 1 otherwise); m := X/(f·r₁⋯r_k); the tuple (r_i) through the
  congruence.
- *Map:* X ↦ (f, m, r₁, …, r_k) is injective (X = f·m·∏r_i); X determines the cycle (BASE §1.1).
- *Cofactor:* every prime of f·m is a prime of X other than its k largest, so P⁺(m) < r_k ≤ 2R_k; and m ≤ 𝐗x/(F·∏R_i)
  (X ≤ 𝐗x by Lemma 1.0, f > F, r_i > R_i). log(𝐗x/(F∏R_i)) = L + O(kS) provided F ≤ e^{11S} (required of the pin box; it is not assumed that F ≤ Z) and since R_i ≤ 2e^{10S}. Lemma 4(a)
  (t = log(2R_k)/S = κ_X + o(1) ∈ [1/(2c), 11], λ = 1): #m ≤ (𝐗x/(F∏R))·e^{−(1/(2κ_X) − o(1))S}.
- *Modulus:* d | Y squarefree, (d, X) = 1 (gcd(a, b) = 1). SUBEXP Lemma 1 (roles as needed): Σ r̄_i ≡ C_d(fm) (mod d²), (r_i, d) = 1.
- *Pin* (if any): Z > 8𝐗L and r₁ > Z is a prime above Z, so Lemma 1 applies at Z. X_{≤Z} = f·m_{≤Z} (all r_i > R_k ≥ Z). Fixing
  Y_{≤Z} = d_{≤Z} and m_{≤Z}, Lemma 1(iv) puts σ(f) in an interval I(d, m) of length ≤ 8𝐗²L/Z (σ(Y_{≤Z}) ≥ 1/(2𝐗) by (iii)).
  Lemma 2(b): #{f ∈ (F, 2F] squarefree : σ(f) ∈ I} ≤ 4F²|I| + 1.
- *Union bound:* #class ≤ Σ_{d∈𝒟} Σ_m Σ_{f: σ(f)∈I(d,m)} M_d(C_d(fm); R). (Over-counting, e.g. a cycle with several admissible d or
  f, is harmless.)
- *Lemma 3* (λ = 11; (H1); (H2): R_k ≥ e^{S/(2c)} ≥ ½e^{3ε₁S}): M_d ≤ e^{o(S)}∏R_i(d^{−2} + d^{−1}e^{−(k−2)ε₁S}), uniformly in
  the class C. No upper bound on the R_i is needed (BASE §2.3, SUBEXP Lemma 3: only min P_i enters).
- *Sum:* for fixed d, Σ_m Σ_f 1 ≤ (𝐗x/(F∏R))e^{−(1/(2κ_X)−o(1))S}·(4F²|I| + 1) = (𝐗x/∏R)·e^{−(1/(2κ_X)−o(1))S}·(4F|I| + 1/F),
  and 4F|I| + 1/F ≤ e^{o(S)}(e^{(φ−ζ)S} + e^{−φS}) = e^{−(min(φ, ζ−φ)−o(1))S}. Multiply by the Lemma 3 bound; ∏R cancels. □

So a class of Count G saves 1/(2κ_X) + min(λ_𝒟 + g, (k − 2)ε₁) − o(1), where e^{−λ_𝒟 S} bounds Σ_{d∈𝒟} d^{−2} (λ_𝒟 = level of
the box for 𝒟 = a dyadic box, or the lower end for 𝒟 = all squarefree d in a window: Σ_{d≥A} d^{−2} ≤ 2/A), g = min(φ, ζ − φ) or 0,
and Σ_{d∈𝒟} d^{−1} ≤ 1 + 11S = e^{o(S)}.

**Windows.** For κ_X > 1/(2c) put A_X := c − 1/(2κ_X) > 0, B_X := κ_X − 2ε₁, A := e^{A_X S}, B := e^{B_X S}, and
W_X := [A, B] (for divisors of Y). Its log-width is z_X := B_X − A_X = κ_X + 1/(2κ_X) − c − 2ε₁ ≥ √2 − c − 2ε₁ > ε₁ (WIN).
Y is **light for W_X** if Y_{≤B} < A, a **jumper for W_X** if Y has no divisor in W_X and Y_{≤B} ≥ A.

**Fact L (light forces a high top).** If Y_{≤B} < A then κ_Y ≥ B_X − log 2/S. *Proof.* Otherwise r_k(Y) ≤ 2R_k(Y) ≤ B, so Y_{≤B} contains
every prime of Y except at most k − 1, and Y_{≤B} ≥ Y/(2e^{10S})^{k−1} ≥ x e^{−(2+10k)S}/2^k > A (Lemma 1.0, non-H). □

## 4. The case tree

Rows are yes/no properties tested in order; "count X" means a class of Count G with that X.

| # | condition | count | saving | where |
|---|---|---|---|---|
| 0 | b ≤ x e^{−2S} | discard | 2 | BASE §1.2 |
| 1 | a member is H | Theorem V Cases 2, 2′, 3 at θ = c | ≥ c (c ≤ 1.65) | BASE §4.1, V_CHECK |
| T | some member X has κ_X ≤ 1/(2c) | trivial count of X | 1/(2κ_X) ≥ c | §4.1 |
| W(b) | a has a divisor in W_b | count b, 𝒟 = W_b | 1/(2κ_b) + A_b = c | §4.2 |
| W(a) | b has a divisor in W_a | count a, 𝒟 = W_a | c | §4.2 |
| J(b) | a is a jumper for W_b | **Lemma T′**, count b | 1/(2κ_b) + ¾B_b | §4.3 |
| J(a) | b is a jumper for W_a | Lemma T′, count a | 1/(2κ_a) + ¾B_a | §4.3 |
| LL | a light for W_b and b light for W_a | count the member with the smaller part, pin | 1/(2κ_X) + κ_X − 4ε₁ | §4.4 |

### 4.1 Row T
Count G with 𝒟 = {1} replaced by "no modulus": X ↦ (m, r), #m ≤ Ψ(𝐗x/∏R, 2R_k), #r ≤ ∏(R_i + 1). By monotonicity in the smoothness
bound, Lemma 4(a) at t = 1/(2c) + o(1) (if κ_X < 1/(2c)) or t = κ_X + o(1): #class ≤ x e^{−(min(c, 1/(2κ_X)) − o(1))S}. Saving ≥ c.
Below, κ_a, κ_b > 1/(2c), so A_a, A_b > 0 and both windows are defined.

### 4.2 Rows W(X)
𝒟 := all squarefree d ∈ W_X. (H1): 2B·e^{ε₁S} = 2e^{(κ_X−ε₁)S} ≤ R_k for x large. Every cycle of the row has a divisor of Y in 𝒟.
Σ_{d≥A} d^{−2} ≤ 2/A. Count G: **saving 1/(2κ_X) + A_X − o(1) = c − o(1)** (and (k − 2)ε₁ ≥ c, K1). This is BASE's IIa (§5.2)
with the variables moved to the top of b and w₁ replaced by A_X ≤ w₁; W(a) is IIb-1 (§5.4) in the same way.

### 4.3 Rows J(X): Lemma T′
**Setting.** Not W(b), W(a); Y is a jumper for W_X (so 1 < A < B, Y has no divisor in [A, B], Y_{≤B} ≥ A). Lemma U (TREE5 §3,
any 1 < A < B) gives j, t, p₀, q₁, …, q_j and d := t·q₁⋯q_j. Put D₀ := p₀·q₁⋯q_j, τ := log t/S, ℓ := log D₀/S.

**Combinatorial input** (Lemma U; brute force §7):
- (T1) D₀ | Y, D₀ > B. [U3: p₀ is a prime of h_j, distinct from the q_i; U4.]
- (T2) p₀² < D₀. [U3: p₀ < q_j.]
- (T3) d | Y, d < A, Y_{<p₀} = t, every prime of d/t exceeds p₀; p₀ > B/A. [U1, U2, U3.]
- (T4) log(d/t) + ½log p₀ > ¾log D₀. [log(d/t) = log D₀ − log p₀ and log p₀ < ½log D₀ by (T2).]

**Class.** Fixed: the row, X's boxes R₁..R_k (hence κ_X, A, B), the box of r_k(Y) (row decisions), dyadic boxes D ∋ d,
Π₀ with p₀ ∈ (Π₀, 2Π₀], F (pin box). Count G with 𝒟 := squarefree d ∈ (D, 2D], Z := Π₀, the pin factor f below.
- (H1): d < A, and A_X ≤ B_X − z_X < κ_X − 3ε₁ (WIN), so 2·2D·e^{ε₁S} ≤ 4A e^{ε₁S} ≤ R_k for x large.
- Pin hypotheses: Z = Π₀ ≥ p₀/2 > B/(2A) = e^{z_X S}/2 > 8𝐗L (WIN); Z < p₀ < A < R_k. For every Z′ ∈ [Π₀, p₀),
  Y_{≤Z′} = t_{≤Z′} = d_{≤Z′} (T3), so Y_{≤Z} = d_{≤Z}.
- *Choice of f* (TREE5 Lemma N′ change 2, verbatim): g := X_{≤Π₀}. Corollary C′ at Z = Π₀ (p₀ > Π₀ is a prime of Y and
  Y_{≤Π₀} | t): g ≥ Π₀/(4𝐗L·t). Lemma 7 (n = X, m = Y, cutoff Π₀): consecutive divisors of g have ratio ≤ 𝒦 := 8𝐗L·Y_{≤Π₀} ≤ 8𝐗L·t.
  With T := Π₀^{1/2}: if g ≤ T take f := g (then min(φ, π₀ − φ) = φ ≥ π₀ − τ − o(1) ≥ π₀/2 − τ/2 − o(1), as τ < π₀ + o(1));
  if T < g ≤ T𝒦^{1/2} take f := g; if g > T𝒦^{1/2} and T𝒦^{−1/2} ≥ 1 take a divisor f of g in [T𝒦^{−1/2}, T𝒦^{1/2}] (Lemma 7);
  if T𝒦^{−1/2} < 1 take f := 1 (then π₀ ≤ τ + o(1) and the bound below is trivial; with F = 1 the box (F, 2F] does not contain 1, so read this as "no pin": g = 0, P = 1). In all cases the cycle's class has
  min(φ, π₀ − φ) ≥ π₀/2 − τ/2 − o(1).
- *Saving of a nonempty class* (take any cycle in it): λ_D + min(φ, π₀ − φ) ≥ τ + log(d/t)/S + π₀/2 − τ/2 − o(1)
  ≥ log(d/t)/S + ½log p₀/S − o(1) > ¾ℓ − o(1) > ¾B_X − o(1) (T4, T1). With K1:

  **saving ≥ 1/(2κ_X) + ¾(κ_X − 2ε₁) − o(1) ≥ √(3/2) − (3/2)ε₁ − o(1) ≥ c − o(1)** (AM–GM; certificate row J).

Lemma T′ is TREE6's Lemma T case (ii) with two changes: the counted member's cofactor is κ_X-smooth because its variables are its
top primes (TREE6 needed the class "fewer than k primes above λ" for this), and the window is W_X instead of [e^{w₁S}, e^{w₂S}].
Case (i) is not needed.

### 4.4 Row LL
**Setting.** Not W, not J: a is light for W_b and b is light for W_a. Put ζ := min(B_a, B_b) (class datum), Z := e^{ζS}.
By Fact L, κ_a ≥ B_b − o(1) and κ_b ≥ B_a − o(1), hence **ζ ≥ κ_X − 4ε₁ − o(1)** for both X.
(The a/b labelling is immaterial: every row is symmetric in the two members, so any fixed labelling works.)
**Class.** Fixed: the boxes R_i of both members' top primes, boxes F_a ∋ a_{≤Z}, F_b ∋ b_{≤Z} (levels φ_a, φ_b). X := the member
with F_X ≤ F_Y (ties: X = a), Y the other. Count G with 𝒟 := squarefree y ∈ (F_Y, 2F_Y], d := Y_{≤Z} (so Y_{≤Z} = d_{≤Z}),
pin factor f := X_{≤Z} (φ := φ_X), cutoff Z.
- (H1): Z ≤ e^{B_X S}, so Y_{≤Z} ≤ Y_{≤e^{B_X S}} < e^{A_X S} (Y light for W_X), and A_X < κ_X − 3ε₁ (WIN).
- Pin: Z > 8𝐗L (ζ ≥ 1/(2c) − 4ε₁ − o(1)); Z ≤ e^{B_X S} < R_k(X). F ≤ e^{A_Y S}·2 ≤ e^{11S} (X light for W_Y and Z ≤ e^{B_Y S}).
- Lemma 1 at Z: X_{≤Z}·Y_{≤Z} ≥ Z/(4𝐗L), so φ_X + φ_Y ≥ ζ − o(1).
- Credit λ_𝒟 + min(φ_X, ζ − φ_X) with λ_𝒟 = φ_Y ≥ φ_X: if φ_X ≤ ζ/2 it is ≥ φ_Y + φ_X ≥ ζ − o(1); if φ_X > ζ/2 it is
  φ_Y + ζ − φ_X ≥ ζ. **Saving ≥ 1/(2κ_X) + ζ − o(1) ≥ 1/(2κ_X) + κ_X − 4ε₁ − o(1) ≥ √2 − 4ε₁ − o(1) ≥ c** (row LL).

This is TREE2's LL (§8.1) with the variables at the top and the cutoff raised from B to min(B_a, B_b).

## 5. Coverage, classes, union bound

Rows 0, 1, T, W(b), W(a), J(b), J(a), LL are tested in this order; each is a yes/no property of the cycle (the windows are
functions of the boxes of r_k(a), r_k(b), which are functions of the cycle). After W(b) and W(a) fail, a has no divisor in W_b and b
none in W_a; then a is a jumper or light for W_b, and b is a jumper or light for W_a; J(b), J(a) take the jumpers and LL the
remaining case (both light). So every cycle of 𝒞*(x) lies in exactly one row. Lemma U's decomposition is a deterministic function of
(Y, A, B). Classes: ≤ (2L)^{2k} boxes of top primes, O(L) boxes each for D, Π₀, F, F_a, F_b, 8 row labels, the H-case descriptors
of BASE §4.1: e^{o(S)} in all (fixed k). Each class is bounded by counting one member, which determines the cycle, with
saving ≥ c − o(1) uniformly; #𝒞*(x) ≤ e^{o(S)}·x·e^{−(c−o(1))S}, and with Lemma 1.0 and N ≤ 2#𝒞: **Theorem G.** ∎

## 6. Parameters, certificate

c = 122472/100000, ε₁ = 10⁻⁵, k = 130,000. (Also run at c = 12247/10000: `certify_tree7.out`.)

| name | inequality | used in | margin at c = 1.22472 |
|---|---|---|---|
| **J** | (c + 3ε₁/2)² ≤ 3/2 ⟸⟹ 1/(2κ) + ¾(κ − 2ε₁) ≥ c ∀κ | rows J(a), J(b) | **+2.42·10⁻⁵** (squared-form margin 3/2 − (c + 3ε₁/2)²; in saving units +9.87·10⁻⁶; box min +2.0·10⁻⁸ at κ ≈ 0.821) |
| LL | (c + 4ε₁)² ≤ 2 | row LL | +0.500 (squared-form margin 2 − (c + 4ε₁)², not a saving margin) |
| WIN | (c + 3ε₁)² < 2 (z_X > ε₁ ∀κ) | Lemma T′ (H1), Π₀ > 8𝐗L; LL (H1) | +0.500 (squared-form margin 2 − (c + 3ε₁)², not a saving margin) |
| K1 | (k − 2)ε₁ ≥ c | all Lemma 3 error terms | +0.0753 |
| D | 2 > c | row 0 | +0.775 |
| H | (M − η)/6 ≥ c, M − 4c > 0, M − 2c − η ≥ 0, 3c ≤ 11 | row 1 (V_CHECK list) | +0.425, … |
| L4 | κ ∈ [1/(2c), 11] compact, positive | Lemma 4(a) | 1/(2c) = 0.4083 |
| W | 1/(2κ) + A_X = c | rows W | identity |
| T | 1/(2κ) ≥ c for κ ≤ 1/(2c) | row T | identity |

The per-κ inequalities are certified twice on the whole range κ ∈ (1/(2c), 11]: by the closed forms (AM–GM, exact), and by an
adaptive box certificate (on [κ₀, κ₁] each left side is bounded below using 1/(2κ₁) and the linear part at κ₀; 1,130 boxes at
c = 1.22472, all PASS). No band list exists any more. Strictness: WIN is compared with o(1) terms and has a fixed positive minimum;
J, LL, W, T enter savings ≥ c − o(1). **Binding check:** at c = 1.22473, J fails (−3.2·10⁻⁷); at c = 1.2248, J fails (−1.7·10⁻⁴);
LL and WIN stay at +0.50.
Ceiling (ε₁ → 0): **√(3/2) = 1.2247449**, from J alone, at κ = √(2/3) = 0.8165. Next: √2 = 1.4142 (LL, WIN), then 1.65 (row 1).

## 7. Structural tests (exact arithmetic)

- `brute_U7.out` (Lemma U → T1–T4 on windows wider than TREE6 tested: B = A^θ with θ ≤ 12; abstract B/A up to 25; the exact TREE7
  windows (A_X, B_X) at c = 1.2247 for κ ∈ (1/(2c), 3), including constructed nested jumpers): 46,873 + 152 + 48 + 1,519 + 1,012 +
  2,290 jumpers, **0 violations**. Controls C1 (q₁⋯q_j > B), C2 (exponent 0.8 in T4), C3 (p₀q₁ > B), C4 (D₀ < A^{3/2}) fail in every
  set (e.g. 46,873 / 23,876 / 9,319 / 3,384). **Mutation:** t := h_j (whole) violates T1–T4 on 367/367 jumpers; p₀ := max Π on 65/367.
- `tree7_sim.out` (whole tree on abstract configurations: integer levels in units of 10⁻³, bodies of 25 primes, k_model = 3, Lemma 1
  imposed at every cutoff with tolerance 3 units, divisor questions by exact subset sums, Lemma U index-based): 19,445 accepted
  configurations; every one lands in exactly one row (W 18,917, J 483, LL 45); the actual count value never falls below the row's
  proof bound beyond the tolerance (worst: J +0.0013, W +0.0002, LL −0.0030 = within the Lemma-1 tolerance); Fact L held in every LL
  case. **Control:** the constructed T′-extremal configuration (Lemma 1 at every cutoff) lands in J(b) with count value 1.22375 and
  fails c = 1.25 as it must (at c = 1.2247 the model's value is below c by 0.00095 only because the model's ε₁ is 0.002 and its unit
  0.001; the tested quantity is the proof bound). **Mutation:** counting the larger part in LL violates the LL bound in 20/21 cases.

## 8. The ceiling √(3/2): extremal configuration (analysis, not a proof)

Equality in row J needs κ_X = √(2/3), Y an S1 jumper for W_X with t → 1, P ≈ q ≈ B^{1/2}, and the pin gain exactly π₀/2. A
configuration of this shape satisfying Lemma 1 at every cutoff exists in the model (`tree7_sim.out`): X = b with a dense small part
of level ≈ 0.408 and top primes at 0.816; Y = a with t = 1, P = 0.407, q = 0.408, top primes at 0.814 (so that neither W row fires:
a's divisors avoid [0.612, 0.812], b's small divisors stay below A_a ≈ 0.61 and its top primes above B_a). It lands in J(b) and Lemma
T′ saves ≈ √(3/2) there. It is **not** an obstruction of the method: counting the jumper a instead (modulus b_{≤Z}, level ≈ 0.408,
pin on the single prime q at Z ↑ B_a, gain ≈ 0.408) saves ≈ 1.424 on it (`tree7_sim.out`). A row J that takes the better of Lemma
T′ and this "count the jumper" count (TREE2 LJ / TREE3 8a with top variables) is the evident next step; not written. Unequal top levels put
the cycle in W(b)/J(b) (§2).

## 9. (omitted)

A conditional layer of the working version, which assumed an unrefereed composite q-van der Corput lemma, is omitted.
Its role is taken by TREE8 Layer 1, with Lemma C proved in LEMMA_C.md.

## 10. Mixed-modulus layer

**Empty.** No count uses a modulus d₁²d₂. Certified value with the mixed modulus: 1.22472; without the mixed modulus: 1.22472.

## 11. What is proved, what is not

- **Largest c with a complete proof here: 122472/100000 = 1.22472 (Theorem G)**, modulo §1's inputs, of which Lemma U and the
  Lemma N′ pin choice (TREE5) and (T4) (TREE6) are one author, unrefereed; Count G, rows W/J/LL and the coverage are new and unrefereed.
- **Where to look first:** (1) Count G with the top primes as variables: Lemma 3 with boxes of very different sizes (only min P_i
  enters SUBEXP Lemma 3), and Lemma 4(a) for the cofactor with log y = L − O(kS); (2) Fact L (light ⇒ κ_Y ≥ B_X − o(1)) and its use for
  ζ in LL (precise form: κ_Y ≥ B_X − log 2/S, as in §3); (3) Lemma T′'s pin: X_{≤Π₀} is part of the counted member's cofactor, the variables lie above Π₀ (p₀ < A < R_k);
  (4) the row order: Lemma U is applied to Y only after "Y has no divisor in W_X" (rows W) has failed.
- **Unproved / not claimed:** anything above 1.22472; §8 is analysis.
- **Inherited caveats:** Theorem V's H cases at θ = c > 1 (V_CHECK: valid for θ ≤ 1.65; sub-lemma proofs cited by statement);
  BASE's cited inputs (SUBEXP Lemma 3 internals, Estermann, the Ψ bound). The inherited caveats about ELEM Case 1 / Prop. 3.1 and Prop. F's
  per-m uniformity no longer apply (not used).

## 12. Files

- `TREE7.md` (this file).
- `certify_tree7.py` → `certify_tree7.out` (c = 1.2247), `certify_tree7_122472.out` (c = 1.22472, Theorem G); exit 0, < 1 s.
  Run: `nice -n 19 python3 -I -B certify_tree7.py 1.22472 > certify_tree7_122472.out`.
- `brute_U7.py` → `brute_U7.out` (~90 s). `tree7_sim.py 30000` → `tree7_sim.out` (~2 s).
- `stage_a7.py` → `stage_a7.out`.
