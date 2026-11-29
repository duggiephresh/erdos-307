# TREE7 referee report (adversarial, independent)

Independent adversarial referee report, 2026-11-29, on `TREE7.md` (with `certify_tree7.py` and both outputs), on the base of
`BASE.md` §§0–2, 4.1, TREE5 §§3–4, TREE6 §3, TREE3 §4, Lemma 7, `V_CHECK.md` and SUBEXP Lemmas 1–3.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Overall verdict

**c = 1.22472 proved (given BASE and its cited inputs, plus TREE5's Lemma U, which I re-derived and re-tested).**
I found no failing step. Every item below is VERIFIED. There are some cosmetic points, none affecting a bound (§9).

## 1. Count G with top variables: VERIFIED

(a) **Lemma 3 with boxes of very different sizes.** I re-derived it from SUBEXP Lemma 3 (`two-cycles/SUBEXP.md`) and BASE's reduction
(BASE l.185–204).
- The small/large-q₁ split needs Y·W_q(Y) ≤ min P_i, and only min P_i enters.
- The large-q₁ factors for i ≥ 3 are P_i/Y + W_q(q), with Y = ⌊(min P)^{1/2}⌋. Each is ≤ P_i·e^{−(ε₁−o(1))S}, by (H2) for the
  first term and by (H1) applied to that same i for the second.
- The two Parseval variables give (√P₁ + P₁/d)(√P₂ + P₂/d) ≤ 5P₁P₂/d. This uses only P₁P₂ ≥ d²/4, and a large box enters
  through the P_i/d term, which is already included.
- So nothing assumes comparable boxes, and no upper bound on the P_i is needed.
- Modulus range: d < R_k ≤ 2e^{10S} in every row, so λ = 11 is fine. (2τ(d))^k = e^{O(kS/log S)} = e^{o(S)} for fixed k.
- Error term: after multiplying by #m, it is ≤ x·e^{−(1/(2κ_X) + (k−2)ε₁ − o(1))S}·Σ d^{−1}, with Σ d^{−1} ≤ 1 + 11S. So K1
  ((k−2)ε₁ = 1.29998 ≥ c) covers it even without the 1/(2κ_X) term. The pin factor is ≤ 1.
- (H1) in the form 2d·e^{ε₁S} ≤ R_k ≤ R_i is stronger than Lemma 3's P_i ≥ ½·d·e^{ε₁S}. (H2): R_k ≥ e^{S/(2c)}.

(b) **Classes and uniformity in k.** The k largest primes are well defined: X is squarefree, so its primes are distinct. κ_X is a
function of the box of r_k. Class count: (O(L))^{2k}·O(L)^5·8 = e^{O(k log L)} = e^{o(S)} for fixed k. x₀ depends on k through
this count, (2τ)^k and log y = L − O(kS). Nothing requires uniformity in k.

(c) **Few primes, or a small k-th prime.**
- A non-H member has ω ≥ (L − 2S)/(10S + 1) → ∞ primes (BASE §1.3), so "fewer than k primes" cannot happen. H members go to
  row 1.
- κ_X ≤ 1/(2c) is row T. There, #m ≤ Ψ(𝐗x/∏R, 2R_k) ≤ Ψ(·, e^{S/(2c)+log 2}) by monotonicity in the smoothness bound. Then
  Lemma 4(a) applies with t ∈ [1/(2c), 11] and λ = 1. Here log y = L − O(kS) ("O constant fixed" holds for fixed k), and
  #r ≤ 2^k∏R. So the saving is ≥ c − o(1), with no lower limit on κ_X. Re-derived; correct.

(d) **Cofactor saving.**
- Every prime of f·m is < r_k ≤ 2R_k.
- m ≤ 𝐗x/(F∏R), and log of this is L + O(kS), because ∏R ≤ X ≤ 𝐗x, R_i ≤ 2e^{10S} and F ≤ e^{11S}.
- Lemma 4(a) at t = log(2R_k)/S ∈ [1/(2c), 10 + o(1)] ⊂ [1/(2c), 11] (compact, positive) gives 1/(2κ_X) − o(1), uniformly.
- Pin step: Lemma 1(iv) with σ(Y_{≤Z}) ≥ 1/(2𝐗), using (iii) and Z > 8𝐗L, then Lemma 2(b). The interval depends only on
  (d_{≤Z}, m_{≤Z}). X_{≤Z} = f·m_{≤Z} holds because every r_i > R_k ≥ Z. Correct.
- The congruence is SUBEXP Lemma 1 with the counted member's cofactor fm, and d | Y with gcd(d, X) = 1. This is the right member's
  congruence.

## 2. Rows W: VERIFIED

- 𝒟 = all squarefree d ∈ [A, B]. The sum over d is a union bound (summed, not chosen), and over-counting is harmless.
- (H1): 2B·e^{ε₁S} = 2e^{(κ−ε₁)S} ≤ R_k.
- Σ_{d≥A} d^{−2} ≤ 2/A holds for every A ≥ 1. So the saving is 1/(2κ_X) + A_X − o(1) = c − o(1), an exact identity and uniform
  in κ_X, including κ_X ↓ 1/(2c), where A ↓ 1.
- The ε₁ bookkeeping is only at the top end (B_X = κ_X − 2ε₁), which is needed for (H1). Zero slack is acceptable for a
  "c + o(1)" statement, as in BASE §4.3.

## 3. Rows J (Lemma T′): VERIFIED

- **Lemma U for arbitrary 1 < A < B.** I re-read TREE5 §3's proof step by step: (★), U0–U4, and the induction for n_{<p₀} = t.
  It uses only A < B, A > 1, and the depth bound log A/log(B/A).
- **T1–T4.** T1: D₀ | Y (p₀ ∈ Π ⊂ primes of h_j, and the q's are distinct), and D₀ > B (U4). T2: p₀ < q_j ≤ D₀/p₀. T3 is U1,
  U2, U3. T4: log D₀ − ½log p₀ > ¾log D₀.
- **Own brute force** (`review_lemmaU.py` → `review_lemmaU.out`). The Lemma U construction was coded from its written text,
  multiplicatively with exact integers, and divisor-freeness was checked by enumerating every divisor. Windows reached B = A¹²
  and also very narrow ones. Result: 84,812 jumpers at depths 1–5, **0 violations of T1–T4**. The controls fail as they must:
  exponent 0.8 in T4 fails 14,084 / 876 times, and t := n_{<q_j} fails every time.
- **Notation is consistent.** Y is the jumper, Lemma U is applied to Y, d | Y, and X is counted with its own top variables. The κ
  in 1/(2κ) + ¾(κ − 2ε₁) is κ_X throughout, and the window is W_X, also defined by κ_X. κ_Y appears only as a class datum.
- **Pin.**
  - Z = Π₀ ≥ p₀/2 > B/(2A) = e^{z_X S}/2 > 8𝐗L (WIN).
  - p₀ < q_j < A < B < R_k(X).
  - Y_{≤Π₀} = t_{≤Π₀} = d_{≤Π₀}, because Y_{<p₀} = t and the other primes of d exceed p₀.
  - Cor. C′ (Z = Π₀, with roles n = Y, m = X) gives g = X_{≤Π₀} ≥ Π₀/(4𝐗L·t).
  - Lemma 7 (n = X, m = Y) gives a divisor-ratio bound 𝒦 ≤ 8𝐗L·t.
  - In all four branches of the f choice, min(φ, π₀ − φ) ≥ π₀/2 − τ/2 − o(1). The g ≤ T branch uses τ ≤ π₀ − z_X.
  - The credit is computed from class data (λ_D, φ, π₀) and bounded below by quantities of any cycle in the class. That is
    legitimate.
  - (H1): 2·2D·e^{ε₁S} < 4e^{(A_X+ε₁)S} ≤ R_k, since A_X < κ_X − 3ε₁ (WIN).
- **Bound.** AM–GM gives 1/(2κ) + ¾κ ≥ √(3/2), so the bound is √(3/2) − (3/2)ε₁ ≥ c. It is tight at κ = √(2/3) with margin
  2.418·10⁻⁵ (exact discriminant).
- **Case (i) of Lemma T is not needed.** Count G already makes the cofactor κ_X-smooth, because the variables are the top primes.
  The TREE6 case split existed only to obtain that smoothness.

## 4. Row LL and Fact L: VERIFIED

- **Fact L.** If κ_Y < B_X − log 2/S, then r_k(Y) ≤ B, so Y_{≤B} omits at most the k − 1 largest primes of Y, each < 2e^{10S}.
  Then Y_{≤B} ≥ xe^{−2S}/(2e^{10S})^{k−1} > A, which contradicts lightness. So the precise form is κ_Y ≥ B_X − log 2/S.
- **ζ bound.** Take κ_a ≤ κ_b. Then ζ = κ_a − 2ε₁. For X = a this is ≥ κ_a − 4ε₁. For X = b, Fact L gives
  κ_a ≥ κ_b − 2ε₁ − o(1). So ζ ≥ κ_X − 4ε₁ − o(1) for both members, in every ordering and however unequal the windows are.
- **LL count.**
  - Modulus d = Y_{≤Z}, summed over its box, so Y_{≤Z} = d_{≤Z} is automatic.
  - (H1): d ≤ Y_{≤e^{B_X S}} < e^{A_X S}. This holds because Y is light for W_X, and LL gives lightness for both choices of X.
  - Pin: f = X_{≤Z}, so m_{≤Z} = 1, and Z ≤ e^{B_X S} < R_k(X).
  - Lemma 1(ii) gives φ_X + φ_Y ≥ ζ − o(1).
  - Credit φ_Y + min(φ_X, ζ − φ_X) ≥ ζ. I checked both branches.
  - The saving is ≥ √2 − 4ε₁, with a true margin of 0.1895.

## 5. Coverage and row order: VERIFIED

- Rows 0, 1 and T are cycle properties. After them, both members are non-H and κ_a, κ_b > 1/(2c), so 0 < A_X < B_X.
- The trichotomy "divisor in W_X / jumper / light" is exhaustive and exclusive by definition.
- J(b) uses only "a has no divisor in W_b" (the failure of W(b)). J(a) uses the failure of W(a). LL uses "both light", which is
  what remains once W and J fail for both members.
- No row needs class data beyond the boxes and its own data. Negated rows enter only as cycle properties, not as count inputs,
  except lightness in LL, where it is used pointwise and is legitimate.
- **Row 1** takes from Theorem V only Cases 2, 2′ and 3 (BASE §4.1), at θ = c, M = 10, η = 1/10. These do not use Prop. F, the
  bands, ELEM Case 1 or Prop. 3.1. V_CHECK states they are valid for θ ≤ 1.65, and the H inequalities are rechecked exactly.
- **Row 0** is BASE Lemma 1.0: ≤ x·e^{−2S} cycles, and 2 > c.
- The a/b labelling is not specified in TREE7 (the α₃ ≤ β₃ labelling is declared unused). Every row is symmetric, so any fixed
  labelling works. This is cosmetic.

## 6. Certificate: VERIFIED

- Reran `certify_tree7.py 1.22472` and `certify_tree7.py`. Both outputs are **byte-identical** to the stored .out files, exit 0.
- The script is exact (Fractions). The box certificate is sound: 1/(2κ) is evaluated at the right end and the linear parts at the
  left end, both monotone in the correct direction.
- κ range: non-H members have κ ≤ 10 + o(1). In any case the closed forms (discriminants) hold for **every** κ > 0, so nothing
  depends on KMAX.
- **Own check** (`review_exact.py` → `review_exact.out`), as exact quadratic discriminants:
  - J: 3/2 − (c + 1.5ε₁)² = +2.418·10⁻⁵.
  - LL: 2 − (c + 4ε₁)² > 0.
  - WIN: also gives A_X < κ − 3ε₁ for all κ.
  - K1 = +0.07526, plus the H list and D.
  - The binding point is c = 1.22473, where J fails. The ceiling √(3/2) is confirmed.
  - Sample (ε₁, k) choices confirm "every fixed c < √(3/2)".

## 7. Independent attack: no break found

`review_attack.py 60000` → `review_attack.out` uses abstract exact-integer level profiles.
- **Constraints.** Lemma 1 is imposed at every binding cutoff, k_model = 3, and padding is placed at the level of r_k, the most
  adversarial choice for lightness.
- **Families:**
  - random;
  - κ_X just above 1/(2c);
  - Y's mass just outside W_X on both sides;
  - equal κ's;
  - extremely unequal κ's (0.41 vs up to 9.5);
  - X with k − 1 large primes and a tiny or ≈ 0.41 k-th prime;
  - the §8 balanced-S1 shape, perturbed.
- **Scale.** 54,378 accepted configurations: T 5,205, W 49,139, J 6, LL 28.
- **Checked on each:** the trichotomy, T1–T4, the actual J credit ≥ ¾·level(D₀) (minimum excess +15.75 units), Fact L, the ζ
  bound, and the actual LL credit ≥ ζ (minimum excess +1 unit).
- **Problems: 0.**
- A first run without padding produced "Fact L failures". These came from members with too little total mass, which real cycles
  cannot have (Fact L's proof uses log Y ≥ L − 2S). They disappear once the members carry realistic mass. This is a modelling
  artefact, not a counterexample.
- **Structural observation, consistent with PROOF §2.** Unless κ_a and κ_b agree to within 2ε₁, the member with the smaller κ has
  most of its mass below the other's B. Such a cycle is almost always caught by W, which is why J and LL are rare in the model.

## 8. Items not checked

- The proofs of the cited inputs: SUBEXP Lemma 3's internal Kloosterman/Estermann step (only the structure read), [Ψ]/CEP, Mertens,
  WINDOW/UÅ cycle facts, Theorem V's sub-lemmas (FREE F′, SMOOTH Lemma 2, WINDOW Lemmas 4.1/4.2), Lemma 4(a)'s derivation beyond its statement,
  and Lemma 1's proof beyond a read-through.
- TREE7 §2 (Stage A) and §8 (analysis, not claimed). The §9 conditional layer was excluded (it is omitted from the published note). The authors' brute_U7
  and tree7_sim outputs were not used as evidence.
- An explicit x₀.

## 9. Cosmetic points (no effect on any bound)

1. PROOF §6 table: the "margin" listed for LL and WIN (+0.500) is 2 − (c + 4ε₁)², not a saving margin. The saving margin is
   √2 − 4ε₁ − c = 0.1895.
2. Fact L should read κ_Y ≥ B_X − log 2/S, not B_X − o(1). This is harmless.
3. Lemma T′ pin, f = 1 branch: the box (F, 2F] with F = 1 does not contain 1. Read it as "no pin", which gives g = 0, the same as
   the bound used.
4. The a/b labelling is unspecified (see §5).
5. §4.1 row T: "Count G with 𝒟 = {1}…" is really the plain Ψ count. The statement is correct as written in its second sentence.
