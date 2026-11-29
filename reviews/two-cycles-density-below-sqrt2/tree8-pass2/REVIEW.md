# REVIEW_MAIN_TREE: adversarial referee report on TREE8.md (Theorems H0, H1)

Second independent referee report, 2026-11-29, on `TREE8.md` (with `certify_tree8.py` and its outputs), on the base of TREE7, TREE5
§3 and BASE §2. The first report was not consulted. Lemma C is taken as a hypothesis; only that each use matches its exact
statement was checked.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Verdicts

- **Layer 0 (Theorem H0, c = 1.29099, refereed tools only): VERIFIED.** I found no mathematical error. Two wording
  fixes are below (both cosmetic).
- **Layer 1 (Theorem H1, c = 1.41420, conditional on Lemma C): VERIFIED (conditional).** Every hypothesis of Lemma C holds
  where the lemma is used, with the 3ε₁ margin. Three further attack points are answered in §3.

## Scripts and re-runs

| file | what | result |
|---|---|---|
| `rerun/certify_L0.out`, `rerun/certify_L1.out`, `rerun/brute_tree8.out`, `rerun/tree8_sim.out` | the author's scripts, each re-run once (nice 19) | byte-identical to the author's outputs; exit 0 |
| `ref_cert.py` → `ref_cert_L0.out` | **my own exact certificate**, Layer 0 | ALL PASS (26 s) |
| `ref_cert.py 1` → `ref_cert_L1.out` | my own exact certificate, Layer 1 | ALL PASS |
| `ref_adv.py 11 600000` → `ref_adv.out` | my adversarial level model (Lemma 1 at every cutoff) | 0 violations of the facts used |


**How my certificate differs from the author's.** I do not use the S1 branch split B / Aii / Ai. Both JL-S1 and JL-M2 are
certified on the full set of variables (κ, μ, ρ, π, τ). Only the constraints the proof derives are imposed: Fact L, Fact N,
the Fact N′ disjunction, (U1)–(U4), (M2), τ ≥ 0, each relaxed by 10⁻⁹. The two counts are used exactly as stated, with
T′ = K + ρ + π/2 + τ/2. For S1, CJ = 1/(2μ) + min(2ρ, ζ) − τ. For M2, CJ = 1/(2μ) + max(G₁, G₂), with G₂ only where
ρ ≤ ζ − 10⁻⁹.

τ is eliminated exactly. T′ has slope +½ in τ and CJ has slope −1, so on a τ-interval the minimum is
min_τ max(T′, CJ) = max(T′(τ_lo), CJ(τ_hi), ⅔T′ + ⅓CJ), and the last term does not depend on τ. This is done separately on
each Fact N′ piece. The remaining 4-D (κ, μ, ρ, π) region is covered by boxes, using valid lower bounds on every box. The
closed forms (J2, LL/WIN, Layer 1's J1) are checked by exact discriminants.

Results at c = 1.29099:

| check | result |
|---|---|
| J2 | 5/3 − (c + 5ε₁/3)² = +7.2·10⁻⁶ |
| JL-S1 | 104,474 passing + 123,131 infeasible boxes; min margin 4.9·10⁻¹¹ at κ ≈ μ ≈ 0.7751 (the binding point) |
| JL-M2 | min margin 3.2·10⁻⁷ |
| JJ | +0.0285 |
| LL / WIN | +0.333 |
| K1 | +0.009 |

At c + 10⁻⁵, J2 and JL-S1 fail; JL-M2 still passes (consistent with the author's "JL-M2 > 1.30"). So the author's three-branch
reduction is confirmed by a certificate that does not use it, and the ceiling √(5/3) is confirmed.

Layer 1: 2 − (c + 4ε₁)² = +2.705·10⁻⁵. This one discriminant gives J1, LL and WIN at once. K1c gives +0.0858; J1′ gives
+0.336. At c = 1.41421 it fails, as the author says.

## 1. Layer 0, attack by attack

**"q₁ below the top" and Facts N, N′.** These are correct. Y_{≤q₁} = h₁q₁ < A² is incompatible with Y_{≤q₁} containing all
but k − 1 primes of a non-H member. Fact N′ needs only that t's primes are < p₀ < r_k(Y).

**Count G2.** It is correct.
- The pins sit at distinct cutoffs, Z₁ = Q_j < q_j ≤ q₁ ≤ 2Q₁ ≤ Z = Z₂.
- Pin 1 uses Lemma 1(iv) with a single prime f₁ = p₀. Pin 1 is used only when 2Π₀ ≤ Q_j, so p₀ ≤ Z₁. When it is omitted,
  its gain min(π, ρ_j − π) = o(1) is lost and nothing more.
- Pin 2's interval is a function of (d, m, f₁), since σ is additive.
- The union bound sums f₂ inside f₁ inside m, so a cycle is counted at least once. Over-counting is harmless.
- Every r_i > R_k ≥ Z₂, and f₂'s primes exceed Z₁, so Y_{≤Z₁} = f₁·m_{≤Z₁} and Y_{≤Z₂} = f₁f₂m_{≤Z₂}.
- The modulus X_{≤Z} < e^{A_Y S}, with A_Y = μ − 2ε₁ − z_Y and z_Y ≥ √2 − c − 2ε₁ ≈ 0.12. So (H1) holds with a large margin.

**Lemma CJ, every Lemma U type.** It is correct.
- G₁ uses only (U2) and p₀ | Y. Both cases are handled: 2Π₀ > Z (then p₀ > Z gives δ ≥ ζ − τ via Lemma 1(ii) at Z, and
  p₀ ≤ Z gives δ ≥ π − τ ≥ ζ − τ).
- G₂ uses only that q₁⋯q_j is a factor of Y with primes in (Q_j, Z]. A negative min(σ, ζ − σ) is allowed by Count FREE's
  bound, and the certificate handles it correctly.
- I re-derived the S1 closed form G ≥ min(2ρ, ζ) − τ in all four sub-cases of 2Q₁ ≤ Z (ρ ≷ ζ/2, π ≷ ρ/2). I also checked
  the 2Q₁ > Z case: when p₀ ≤ Z and Q₁ > Z, Y_{≤Z} | tp₀. All correct.
- The lower bound δ ≥ ρ − π − τ uses Y_{≤Q₁} | h₁ = tp₀, which holds for S1 only. It is used only for S1.

**Row JL.**
- Both counts bound the same class (the common refinement of their class data has e^{o(S)} classes). So #class ≤ min ≤ N_T^{2/3}N_CJ^{1/3}.
  The combination ⅔T′ + ⅓CJ is therefore legitimate, and τ cancels exactly.
- Fact L gives μ ≤ κ_X + 2ε₁ + o(1).
- The branch cover is μ < A_X (split by Fact N′) or μ > B_X − o(1). It is complete.
- J2 bound: T′ ≥ K + (5/6)ℓ follows from σ > jπ ≥ 2π and σ + π = ℓ.
- (M2) follows from tp₀P₂ | h₁ < A.

**Row JJ.**
- The averaging is legitimate. Both Lemma T′ counts apply to every cycle with both members jumpers: each count needs only
  "the other member is a jumper" and both decompositions' boxes as class data.
- τ_U + τ_V ≥ π_U holds by Lemma 1(ii) at p_U − 1, since U_{<p_U} = t_U and V_{≤Z} | t_V because Z < p_U < p_V. Correct.

**Coverage and order.** Rows 0, 1, T, W(b), W(a), then the four light/jumper combinations. They are mutually exclusive and
exhaustive, and every condition is a yes/no property of the cycle.

**Hunting list.**
- No θ ≤ 1 assumption: Lemma U needs only 1 < A < B, which holds by WIN.
- Strict and non-strict boundaries are absorbed by relaxations of a fixed size against o(1).
- Every o(1) has the right sign. f(μ) ≥ f(B_X) − o(1) holds for μ ≥ B_X − o(1).
- No circular constants. (k − 2)ε₁ = 1.299998 ≥ c, and nothing ties ε₁ to k except K1.
- The H rows hold for θ ≤ 1.65.

**Adversarial model** (`ref_adv.out`, 600,000 trials around κ* = √(3/5) and around the role switches μ ≈ A_X, μ ≈ B_X,
μ + τ ≈ A_X/B_X, and S1/M2): 19,362 configurations reached JL.
- 0 violations of (U1)–(U4), (M2), Fact L, Fact N, Fact N′, q₁ < r_k, or the modulus being light.
- Minimum JL-S1 proof bound: 1.28936 at κ_X = 0.7746, μ = 0.7716, τ = 0.127, π ≈ ρ ≈ 0.386. This is the binding shape the
  author predicts. It sits √(5/3) − O(ε₁) below c because of the model's ε₁ = 0.002.
- Limitation: my generator did not reach J2, JJ or LL configurations (they fell into W). For those rows I rely on the
  author's `tree8_sim.out` (re-run, identical) and on the closed forms.

**Cosmetic fixes (not errors).**
1. Count FREE's proof says "F₁F₂ ≤ Z₁Z₂". This is false in scheme 2 when σ > ζ. Only F₁F₂ ≤ e^{20S} is needed, and it holds
   because f₁, f₂ < A.
2. JJ says "U is a class datum via the boxes Π₀". If p_U and p_V lie in the same dyadic box, add one label bit ("which gap
   prime is smaller") to the class data.

## 2. Layer 1: use of Lemma C (statement only)

Row J^vdC uses d = D₀ = p₀q₁⋯q_j and q₁ := p₀.
- **Shift divides the modulus.** p₀ is the least prime of D₀ (U3), so q₁ | d. The family 𝒟 is restricted to d with least
  prime in (Π₀, 2Π₀]. This makes (C1) hold for every d in 𝒟, not only for D₀.
- **(C1) for every R_i ≥ R_k.**
  - q₁ ≤ 2Π₀, and π < A_X ≤ κ − 4ε₁ by WIN, so π + 3ε₁ + o(1) ≤ κ − ε₁.
  - d·q₁^{−1/2} ≤ 2D′Π₀^{−1/2} (since q₁ > Π₀), and ℓ − π/2 ≤ κ − 4ε₁ is the branch condition on class boxes, so
    ℓ − π/2 + 3ε₁ + o(1) ≤ κ − ε₁.
  - Both have a margin of ε₁.
- **(C2).** R_k ≥ e^{S/(2c)} ≥ e^{8ε₁S}.
- **d ≤ e^{λS}, λ = 3.** ℓ < 3κ/2 ≤ 3, since κ ≤ 2 in this branch.
- **The "otherwise" branch.** It uses class-box levels, and Lemma T′'s credit σ + π/2 + τ/2 ≥ ℓ − π/2 − o(1) (σ ≥ ℓ − π − log 4/S).
- **κ > 2.** Lemma T′ gives ≥ 1.75 − (3/2)ε₁.
- **Reduction.** J, LL and WIN all reduce to (c + 4ε₁)² ≤ 2. WIN is strict, with a fixed positive margin.

## 3. Three further points

1. **The family condition.** The count is Σ_{d∈𝒟} Σ_m M_d. Here Σ_m ≤ (𝐗x/∏R)e^{−S/(2κ)}, and Lemma C gives
   M_d ≤ e^{o(S)}∏R(d^{−2} + e^{−kε₁S}).
   - So the error part is x·e^{−S/(2κ)}·|𝒟|·e^{−kε₁S} ≤ x·e^{−(K + kε₁ − ℓ)S}.
   - The condition actually needed is kε₁ ≥ c + ℓ − K, where ℓ = λ_𝒟 and K is the cofactor saving. The paper's
     kε₁ ≥ c + 3 (K1c) is stronger, since ℓ ≤ 3 and K > 0.
   - Lemma C is used in no other row. W, LL and the T′ count all use Lemma 3 with K1, which holds: (k − 2)ε₁ = 4.5 ≥ c.
2. **The 3ε₁ margin.** It appears in both level inequalities of (C1), as shown in §2. Each holds with an extra ε₁ to spare.
   (C2) holds with a large margin.
3. **Large variables (levels up to ~10, kε₁ = 4.5).** This is not a problem, and the saving survives.
   - In Count G the factor ∏R_i cancels exactly between the cofactor count (𝐗x/∏R) and Lemma C's bound (∏R). This is
     true however large the R_i are.
   - The error term is therefore never compared with ∏R. It is compared with x·e^{−(c − K)S}, which costs e^{−(kε₁ − ℓ)S}
     per family, and kε₁ − ℓ ≥ 4.5 − 3 ≥ c − K.
   - Lemma C's hypotheses (C1) and (C2) are lower bounds on P_i only. Its error term ∏P_i·e^{−kε₁S} is uniform, because
     Lemma C2 is pointwise in each variable for any P ≥ the thresholds.
   - The cofactor count stays valid: log(𝐗x/∏R) = L − O(kS), with the O-constant fixed (≈ 10k), so Lemma 4(a) at λ = 1
     applies for x ≥ x₀(k). The price is that the result is not explicit, as the paper already says.
   - So the claimed saving K + min(ℓ, kε₁ − ℓ) ≥ 1/(2κ) + κ − 2ε₁ holds when some variables are large.

## 4. Summary

I found no fatal or repairable error in either layer. Layer 0 is **VERIFIED** at c = 1.29099, with ceiling √(5/3). The binding
point is confirmed by an independent full-variable certificate. Layer 1 is **VERIFIED conditionally on Lemma C** at
c = 1.41420, with ceiling √2. Every use of Lemma C matches its statement, including the 3ε₁ margin, the e^{8ε₁S} floor,
d ≤ e^{3S}, and the family condition (which holds in the stronger form kε₁ ≥ c + 3).
