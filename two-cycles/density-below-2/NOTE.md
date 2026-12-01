# Density of 2-cycles of the arithmetic derivative: every constant below 2

Date 2026-11-30. Claim C80. Status: REFEREED (see §5). The set counted, {n : n″ = n ≠ n′}, is conjecturally empty (it is the
set of members of prime solutions of Erdős #307), so this is an upper bound for a set believed to be empty. It does not decide
#307.

## Theorem

**Theorem 2.** Let N(x) = #{n ≤ x : n″ = n ≠ n′}, where ′ is the arithmetic derivative. For every fixed c < 2,

  N(x) ≤ x·exp(−(c + o(1))·√(log x·log₂x))   as x → ∞.

**Asymptotic only.** No x₀ is computed. The proof uses k ≍ (log x)^{c′} auxiliary prime variables (c′ < 1/2, §0), and its
thresholds need log(δ log N) to be large compared with K², where K = 6Λ + 4 is about 350 at c = 1.9 (so the constant K₀ of §0 is
about 2^{374}). For realistic x the effective bounds of C63 remain the relevant ones.

For c ≤ √2 the theorem is C77; the proof below is self-contained apart from the inputs listed, and is written for c ∈ (1, 2).

## What is new, and what is classical

- **Lemma Q (§2)** is a q-van der Corput count for k-tuples n_i with Σ n̄_i ≡ C (mod d²), uniform in the residue C, for squarefree
  d whose primes are all ≤ N^{1−δ}, with a saving N^{−η(δ)} per variable, η(δ) = εδ/2^{K+8}, **uniform as δ → 0** (down to
  δ = (log N)^{−1+ε}) and as k → ∞ (up to k ≤ N^{1/8}). The ingredients are classical: the q-analogue of van der Corput's
  inequality (Heath-Brown 1978; Graham–Ringrose; Irving 2015), Postnikov's affine structure of inverses modulo ℓ², Rankin's
  method, and the Weil bound for rational functions in Bombieri's form (below). What may be new is only the bookkeeping that keeps
  every constant uniform as δ → 0 (§2.3(i), (iv) and (vi)).
- **The case tree (§1).** The shells of top primes have width δ = (log x)^{−c′}, which shrinks with x, and each member carries
  k ≍ 1/δ top primes. Counting integers whose primes all lie in a narrow band is classical (Friedlander's Ψ(x; z, y)); the shell
  count of §1 is a routine Rankin bound of that kind, not a new result. The two-count credit of the thin row is the idea of row
  LL of C77 (`../density-below-sqrt2/TREE7.md` §4.4).
- No novelty is claimed beyond the uniform-in-δ bookkeeping of Lemma Q and its application to 2-cycles; this combination was not
  found in the sources searched (generic searches only; MathSciNet was not queried; Friedlander's paper was not read).

## Relation to C77: why this goes past √2, and why it stops at 2

C77 records a remark (not a theorem): "the case organisation of this proof is capped at √2". That remark is about C77's
organisation only, which uses windows of fixed width ε₁. **Here the shell width δ shrinks with x, so k ≍ 1/δ top primes are used**,
and the shell count saves (1/2 + c′)/κ instead of 1/(2κ); with the two-count credit κ this gives (1/2 + c′)/κ + κ ≥ √(2 + 4c′).

**It stops at 2 because c′ < 1/2.** Three requirements all fail at c′ = 1/2: the number of classes (2L)^{2k} = e^{O(L^{c′} log L)}
must be e^{o(S)}; the variables must satisfy kMS = o(L); and Lemma Q needs δ log N ≥ (log N)^ε. With c′ → 1/2 the thin row gives at
most (1 − o(1))/κ + κ ≥ 2. Going further would need moduli whose primes are within a factor N^{O(1/S)} of the variables.

## Inputs

Names for earlier results of this repository: WINDOW = `../WINDOW.md` (C62–C63), SUBEXP = `../SUBEXP.md` (C61), SMOOTH =
`../SMOOTH_COFACTORS.md` (C67–C68), FREE = `../FREE_WINDOWS.md` (C69–C70), ELEM = `../ELEMENTARY_ONE.md` (C75, Theorem V), BASE =
`../density-below-sqrt2/BASE.md` (C77), LEMMA_C = `../density-below-sqrt2/LEMMA_C.md` (C77), V_CHECK =
`../density-below-sqrt2/V_CHECK.md` (C77).

- **[Cyc]** (WINDOW Lemma 1.1, from Ufnarovski–Åhlander, Theorems 4 and 5): the members of a 2-cycle are squarefree and coprime,
  and σ(a)σ(b) = 1. (WINDOW §4 and §6.1): N(x) ≤ 2#𝒞(x), and for {a, b} ∈ 𝒞(x), σ(b) ≤ X₀ := X(x) ≪ log₃x and a = bσ(b) ≤ X₀x.
- **[Cong]** (SUBEXP Lemma 1): for every prime ℓ | X, σ(Y) ≡ ℓ (mod ℓ²), where {X, Y} = {a, b}. Hence, if d | X is squarefree,
  σ̄(Y) ≡ λ_d (mod d²), where σ̄ is the sum of the inverses mod d² of the primes of Y and λ_d is the class with λ_d ≡ ℓ (mod ℓ²) for
  every ℓ | d (CRT).
- **[Sp]** (BASE Lemma 2(b)): for every interval I, #{f ∈ (F, 2F] squarefree : σ(f) ∈ I} ≤ 4F²|I| + 1.
- **[F]** (FREE Lemma F): if n is squarefree, T ≥ 2, n = n₁n₂ with P⁺(n₂) ≤ T, and 1 ≤ D < n₂, then n has a divisor in (D, TD], and
  (by the proof) it divides n₂.
- **[Ψ]** (cited in SMOOTH §1; de Bruijn 1966, Canfield–Erdős–Pomerance 1983; the upper bound alone is Rankin's method):
  Ψ(y, w) ≤ y·exp(−(1 + o(1))u log u), u = log y/log w, uniformly for w ≥ (log y)² as u → ∞. Ψ is non-decreasing in w.
- **[V-H]** The H cases (Cases 2, 2′, 3) of the proof of Theorem V (ELEM §4) at θ = c with M = 6c + 2; see row H below, where the
  margins are checked.
- **[WB]** Weil's bound for rational functions in Bombieri's form: Bombieri, *On exponential sums in finite fields*, Amer. J. Math.
  88 (1966), 71–105, **Theorem 5**, in the P¹ case. If f ∈ F_ℓ(x) is not of the form h^ℓ − h + const over F̄_ℓ, and f has m poles
  on P¹ (∞ included) with total order D, then |Σ e(f(x)/ℓ)| ≤ (D + m − 2)√ℓ, the sum over the x ∈ F_ℓ that are not poles; if ∞
  is not a pole, the point ∞ adds a term of modulus 1. **The primary text was not consulted:** the statement was checked against a
  verbatim quotation of Theorem 5 (arXiv:2511.08788, §2.2, Theorem 2.5; `../../reviews/two-cycles-density-below-2/source-check/`).
  It is the form used in LEMMA_C [W], where it is also checked numerically for ℓ ≤ 211. It is used only in §2.3(v), for type-1
  primes.
- Classical: Mertens' theorem, Rankin's method, the divisor bound, Ramanujan sums, completion of incomplete sums.

## Notation

- L = log x and S = √(L log₂x). Since log₂x = log L, S² = L log L exactly.
- Level t means e^{tS}; "saving v" means a bound x·e^{−(v + o(1))S}.
- σ(n) = Σ_{p|n} 1/p, so n′ = nσ(n) for squarefree n. X_{≤T} is the product of the primes of X that are ≤ T, and X_{>T} = X/X_{≤T}.
- 𝒞(x) is the set of 2-cycles {a, b} with b < a and b ≤ x; then a ≤ X₀x with X₀ = e^{o(S)}.
- "Large N" and "large x" always mean beyond a threshold that depends only on the fixed parameters of §0.

## 0. Parameters (fixed before x)

Fix c ∈ (1, 2). Then fix, in this order:
- c′ ∈ (0, 1/2) with √(2 + 4c′) > c;
- ε := (1 − 2c′)/2;
- M := 6c + 2;
- λ := c;
- Λ := 2c(c + M);
- K := 6Λ + 4 (K need not be an integer; it is used only as an upper bound);
- K₀ := 2^{K+9}·c(2λ + 2M + c)/ε.

Two quantities depend on x: δ := L^{−c′} and k := ⌈K₀/δ⌉.

Facts used throughout:
- (P1) k = O(L^{c′}). So (2L)^{2k} = e^{O(L^{c′} log L)} = e^{o(S)}, and kMS = O(L^{1/2+c′}(log L)^{1/2}) = o(L). Both need c′ < 1/2.
- (P2) For N ≥ e^{S/(2c)}: δ log N ≥ S^{1−2c′+o(1)}/(2c) ≥ (log N)^ε, since log N ≤ 2MS. So Lemma Q applies. Also k ≤ N^{1/8} and
  δ ≤ 1/4.
- (P3) Cutting log x down by O(kMS + λS) changes u log u, in every application of [Ψ] below, by a relative error
  O((kM/κ) log u) = O(L^{c′} log L) = o(S).

## 1. The case tree

**Row 0.** Discard b ≤ √x. There are at most √x such cycles.

A member n is **H** if the dyadic box P₁ ∋ P⁺(n) (P₁ < P⁺(n) ≤ 2P₁) has P₁ ≥ e^{MS}; otherwise it is non-H, and every prime of n
is < 2e^{MS}.

**Row H (some member is H).** The H cases of the proof of Theorem V (ELEM §4, Cases 2, 2′, 3) at θ = c, with M = 6c + 2 and a fixed
η ∈ (0, 1], save at least c. *Check of the margins.* The lemmas these cases use (FREE Lemma F′, which allows any window start
D ≤ e^{(M+1)S}; WINDOW Lemmas 4.1/4.2; SMOOTH Lemma 2, which has no hypothesis on θ) have no restriction on θ, and V_CHECK §"Step by
step" shows that every θ < 1 in these steps is an artefact of how ELEM is stated. With μ the level of the third prime of the non-H
member:
- Case 2(i), μ ≤ M − 2c − η: the window start e^{cS} ≤ e^{(M+1)S}, and the saving is min(c, M − μ − c) ≥ min(c, c + η) = c.
- Case 2(ii), μ > M − 2c − η: the windows of SMOOTH Lemma 2 are ≤ e^{3cS + o(S)} ≤ e^{(M+1)S} since 3c ≤ 6c + 3. Count 1 saves
  min(c, M − 3c) = c, since M − 3c = 3c + 2. Count 2 saves min(c, μ − 3c) = c, since μ − 3c > M − 5c − η = c + 2 − η ≥ c + η.
- Case 2′ is the mirror of Case 2; Case 3 (both H) saves min(c, M − 3c) = c.

Every margin is linear in c with slack, so the cases hold for every c. (V_CHECK checks the same steps at M = 10, where they hold
for θ ≤ 1.65; taking M = 6c + 2 removes that limit.)

From here on both members are non-H: every prime is < 2e^{MS}. Each member is > √x, so ω ≥ L/(2(MS + 1)) > k for large x.

**Class data.** For each member Y: the dyadic boxes R₁(Y) ≥ … ≥ R_k(Y) of its k largest primes r₁ > … > r_k. There are
≤ (2L)^{2k} = e^{o(S)} choices (P1). Put κ_Y := log R_k(Y)/S, which lies in (0, M + o(1)].

**Row T (κ_Y ≤ 1/(2c) for some member Y).** Write Y = r₁⋯r_{k−1}m′ with r_i ∈ (R_i, 2R_i]. Then m′ ≤ X₀x/∏_{i<k}R_i =: y_T and
P⁺(m′) ≤ 2R_k ≤ 2e^{S/(2c)}. So the class has at most

  ∏_{i<k}(2R_i)·Ψ(y_T, 2e^{S/(2c)}) ≤ 2^k X₀x·(Ψ(y_T, 2e^{S/(2c)})/y_T)

members Y; the first step uses that Ψ is non-decreasing in its second argument, and in the second ∏_{i<k}R_i cancels. By [Ψ] with
w = 2e^{S/(2c)} and log y_T = L − O(kMS) = L(1 − o(1)): u = log y_T/log w, and
u log u = (L(1 − o(1))/(S/(2c)))·(½ log L − O(log log L)) = (c − o(1))S, using L log L = S². Since 2^k X₀ = e^{o(S)}, **row T saves
c − o(1).** Y determines the cycle.

From here on κ_a and κ_b lie in [1/(2c), M + o(1)]. Put T_Y := R_k(Y)^{1−δ}.

**Row N(Y) (X_{≤T_Y} > e^{λS}, where X is the other member). Count Y.**
- [F] with n = X, n₂ = X_{≤T_Y}, T = T_Y, D = e^{λS} gives a squarefree d | X_{≤T_Y} in (D, T_Y D].
- Write Y = r₁⋯r_k m. Then P⁺(m) < 2R_k, m ≤ X₀x/∏R_i, and gcd(m, d) = 1 because the members are coprime.
- [Cong] gives Σ_i r̄_i ≡ C_d(m) := λ_d − σ̄(m) (mod d²).
- So #class ≤ Σ_d Σ_m M_d(C_d(m)), where d runs over the squarefree integers in (D, T_Y D] with P⁺(d) ≤ T_Y, and M_d(C) counts
  **integer** tuples n_i ∈ (R_i, 2R_i], coprime to d, with Σ n̄_i ≡ C (mod d²). This majorises the prime tuples.
- **Lemma Q** applies with N = R_k(Y) = min_i R_i: every prime of d is ≤ N^{1−δ}; d ≤ T_Y D ≤ N·e^{λS} ≤ N^{1+2cλ} ≤ N^Λ, since
  N ≥ e^{S/(2c)} and Λ = 2c² + 2cM ≥ 1 + 2c²; δ and k are as in (P2). It gives
  M_d(C) ≤ 2τ(d²)∏R_i·d^{−2} + ∏R_i·e^{−(2λ+2M+c)S}.
- Sum over d: Σ_{d>D} τ(d²)d^{−2} ≤ e^{o(S)}/D, and #d ≤ T_Y D ≤ e^{(λ+M+1)S}. By [Ψ] and (P3), #m ≤ (X₀x/∏R_i)·e^{−(1/(2κ_Y) − o(1))S}.
  So

    #class ≤ e^{o(S)}·x·e^{−S/(2κ_Y)}·(e^{−λS} + e^{−(λ+M−1+c)S}).

  **This saves 1/(2κ_Y) + λ ≥ c.**

**Row Thin (neither N(a) nor N(b)): X_{≤T_Y} ≤ e^{λS} and Y_{≤T_X} ≤ e^{λS}.**

*Shell structure.*
- Suppose κ_X < (1 − δ)κ_Y − (log 4)/S. Then 2R_k(X) ≤ T_Y, so every prime of X except r₁, …, r_{k−1} is ≤ T_Y. Hence
  X_{≤T_Y} ≥ √x·e^{−k(MS+1)} > e^{λS}, a contradiction.
- So κ_X ≥ (1 − δ)κ_Y − O(1/S), and symmetrically.
- Let Z := min(T_X, T_Y), of level ζ. Then ζ ≥ (1 − 3δ)κ for κ ∈ {κ_X, κ_Y}, since 1/S = o(δ).
- For either member, X = f·g·r₁⋯r_k, where f = X_{≤Z} ≤ e^{λS} and every prime of g lies in (Z, 2R_k(X)].
- log(2R_k(X))/log Z ≤ 1 + 3δ. So by Mertens, Σ_{Z<p≤2R_k(X)} 1/p ≤ log(1 + 3δ) + O(1/S²) ≤ 4δ.

*Shell count (a routine Rankin bound).* Let G ≥ x^{1/3}, Q := 2R_k(X) and u := log G/log Q. Take σ₀ = 1 − w/log Q with
e^w = u/(4δ); for large x, w ≤ (log Q)/4. Each shell prime has p^{−σ₀} = p^{−1}p^{w/log Q} ≤ e^w/p. So

  #{g ≤ G : every prime of g in (Z, Q]} ≤ G^{σ₀}∏_shell(1 − p^{−σ₀})^{−1} ≤ G·e^{−wu}·exp(4δe^w(1 + o(1)))
                                        = G·exp(−u log(u/(4δ)) + u(1 + o(1))).

With log G = L(1 − o(1)) (by (P1) and λS = o(L)) and log Q = κ_X S + O(1):
- u log u = (1/(2κ_X) − o(1))S;
- u log(1/(4δ)) = (L/(κ_X S))(c′ log L − O(1))(1 − o(1)) = (c′/κ_X − o(1))S;
- u = o(S).

**Shell saving: (1/2 + c′)/κ_X − o(1).**

*Near-miss.* Put a_≤ := a_{≤Z}, a_> := a/a_≤, and likewise for b. Some prime of a or b exceeds Z, so
δ₀ := 1 − σ(a_≤)σ(b_≤) > 0. Also δ₀ = σ(a_>)σ(b) + σ(a_≤)σ(b_>) ≤ (X₀ω(a) + ω(b))/Z ≤ 4X₀L/Z. The denominator of δ₀ divides a_≤b_≤,
so δ₀ ≥ 1/(a_≤b_≤). Hence λ_a + λ_b ≥ ζ − o(1), where λ_X := log(X_{≤Z})/S.

*Pin.*
- σ(Y) ≥ 1/X₀ for both members (σ(a) = 1/σ(b) ≥ 1/X₀ and σ(b) > 1).
- σ(X_{≤Z}) = 1/σ(Y) − σ(X_{>Z}), with 0 < σ(X_{>Z}) ≤ ω(X_{>Z})/Z ≤ L/Z, and σ(Y) = σ(d) + σ(Y_{>Z}) with 0 ≤ σ(Y_{>Z}) ≤ L/Z,
  where d := Y_{≤Z}. So σ(d) ≥ 1/(2X₀).
- Therefore σ(X_{≤Z}) lies in an interval I(d) that depends only on d, of length ≤ (4X₀² + 2)L/Z.

*Count of X in row Thin.*
- Add to the class data the dyadic boxes F of f = X_{≤Z} and D of d = Y_{≤Z}. This costs a factor O(L)².
- d divides Y, is squarefree and coprime to X, has P⁺(d) ≤ Z ≤ R_k(X)^{1−δ}, and d ≤ e^{λS} ≤ N^{2cλ} ≤ N^Λ with N = R_k(X).
- The map X ↦ (f, g, r) is injective. The f-condition depends only on d, the g-condition on nothing, and the r-condition on
  (d, fg), uniformly in the residue (Lemma Q, through [Cong] with the roles of the members exchanged). So, with [Sp],

    #class ≤ Σ_{d∼D} #{f ∼ F : σ(f) ∈ I(d)}·#g·max_C M_d(C)
           ≤ e^{o(S)}∏R·(D^{−1} + D·e^{−(2λ+2M+c)S})·(4F²|I| + 1)·(X₀x/(F∏R))·e^{−((1/2+c′)/κ_X − o(1))S}.

- With 4F²|I| + 1 ≤ e^{o(S)}(F·e^{−ζS} + 1), and #f ≤ F, the saving of the a-count is
  (1/2 + c′)/κ_a + λ_b + max(0, min(λ_a, ζ − λ_a)) − o(1). The b-count is the same with a and b exchanged.

**Credit lemma.** If λ_a + λ_b ≥ ζ, then the larger of the two credits λ_o + max(0, min(λ_s, ζ − λ_s)) is at least ζ. (Here s is
the member counted and o the other one.)

*Proof.* Count the member with the smaller λ; which one that is, is class data. Call it s.
- If λ_s ≤ ζ/2, the credit is λ_o + λ_s ≥ ζ.
- Otherwise λ_o ≥ λ_s > ζ/2. If λ_s ≤ ζ, the credit is λ_o + ζ − λ_s ≥ ζ.
- If λ_s > ζ, the credit is λ_o ≥ λ_s > ζ. □

(`checks.out` [1]: 0 violations in 200,000 exact cases; the control that always counts the same member fails.) With the
near-miss (λ_a + λ_b ≥ ζ − o(1)) the credit is ≥ ζ − o(1). Since κ_a, κ_b and ζ agree up to factors (1 ± 3δ), **row Thin saves**

  (1/2 + c′)/κ + κ − o(1) ≥ √(2 + 4c′) − o(1) > c   (AM–GM), uniformly in κ.

**Coverage and union bound.**
- Every cycle with b > √x lies in row H, T, N(a), N(b) or Thin.
- Every row condition is a yes/no property of the cycle together with its class data.
- There are e^{o(S)} classes, and each is bounded by counting a single member, which determines the cycle.
- Since N(x) ≤ 2#𝒞(x), this proves Theorem 2. ∎

## 2. Lemma Q

**Lemma Q.** Fix Λ ≥ 1 and ε ∈ (0, 1), and let K := 6Λ + 4 and η(δ) := εδ/2^{K+8}. There is N₀ = N₀(Λ, ε) such that the following
holds for every N ≥ N₀ and every δ ∈ [(log N)^{−1+ε}, 1/4]. Assume:
- d is squarefree, d ≤ N^Λ, and every prime of d is ≤ N^{1−δ};
- k is an integer with 1 ≤ k ≤ N^{1/8};
- I₁, …, I_k are intervals of integers of lengths N_i ≥ N, with N = min_i N_i;
- C is a residue mod d².

Let M_d(C) := #{(n_i) : n_i ∈ I_i, (n_i, d) = 1, Σ_i n̄_i ≡ C (mod d²)}. Then

  M_d(C) ≤ 2τ(d²)∏N_i/d² + ∏N_i·N^{−kη(δ)}.

In the application (§1), N = R_k ≥ e^{S/(2c)} and k ≥ K₀/δ, so N^{−kη} ≤ e^{−(K₀ε/2^{K+8})(S/(2c))} = e^{−(2λ+2M+c)S}, and
2τ(d²) = e^{o(S)}.

### 2.1 Orthogonality
- M_d(C) = d^{−2}Σ_{h mod d²} e(−hC/d²)∏_i S_i(h), where S_i(h) := Σ_{n∈I_i, (n,d)=1} e(hn̄/d²).
- For each h put q′ := d²/gcd(h, d²) and write h = (d²/q′)h′ with (h′, q′) = 1. Then q′ is cube-free and divides d², and each q′
  arises from φ(q′) values of h.
- A prime ℓ | q′ is **type 2** if ℓ² | q′ and **type 1** if ℓ ∥ q′. D := rad(q′) is the product of the active primes.

### 2.2 Small reduced moduli: q′ ≤ N^{δ/2}
**Count per class.** For a unit a mod q′, Möbius over e | d/D gives

  #{n ∈ I_i : n ≡ a (q′), (n, d) = 1} = N_i·dens′/q′ + O(τ(d)),   dens′ := ∏_{ℓ|d, ℓ∤q′}(1 − 1/ℓ).

**The sum.** Hence S_i(h) = N_i·dens′·c_{q′}(h′)/q′ + O(φ(q′)τ(d)), where the Ramanujan sum c_{q′}(h′) is μ(q′) for squarefree q′
and 0 otherwise. Put dens := φ(d)/d, which equals dens′·φ(q′)/q′ for squarefree q′. Then, for large N,

  |S_i(h)| ≤ N_i·dens·(1[q′ squarefree]/φ(q′) + N^{−1/2}).

This uses φ(q′)τ(d) ≤ N^{δ/2+o(1)} and dens ≥ 1/(3 log log N).

**Contribution.** These h contribute at most

  d^{−2}∏(N_i·dens)·Σ_{q′|d²} φ(q′)(1/φ(q′) + N^{−1/2})^k ≤ d^{−2}∏N_i·τ(d²)(1 + N^{−1/4})^k ≤ 2τ(d²)∏N_i/d².

- The first step uses φ(q′)(1/φ(q′) + t)^k ≤ (1 + tφ(q′))^k with tφ(q′) ≤ N^{−1/2+δ/2} ≤ N^{−1/4}.
- The second uses k ≤ N^{1/8}, so (1 + N^{−1/4})^k ≤ e^{N^{−1/8}} ≤ 2.

### 2.3 Large reduced moduli: q′ > N^{δ/2}

**Claim.** Let J be an interval of N₀ integers with N ≤ N₀ < 2N, and suppose q′ > N^{δ/2}. Then, for large N,

  |Σ_{n∈J, (n,d)=1} e(hn̄/d²)| ≤ N₀·N^{−η(δ)}.

**Splitting.** Split I_i into consecutive pieces of lengths in [N, 2N) and apply the Claim to each. The pieces have total length
N_i, so |S_i(h)| ≤ N_i·N^{−η}. N stays fixed throughout, so every threshold below is in terms of the same N.

Since q′ ≤ rad(q′)², D = rad(q′) ≥ N^{δ/4}. Write a := h′, a unit mod q′.

**Two Rankin tails.** Put y := (log N)², β := b/log log N and b := ¼ log(δ log N).
- Since δ log N ≥ (log N)^ε, b ≥ (ε/4) log log N, and β ≤ 1/4.
- ω(d) ≤ log d/log 2 ≤ 2Λ log N, and the first 2Λ log N primes are ≤ y for large N.
- ℓ^{β−1} decreases in ℓ. So for any A ≥ 1: Σ_{ℓ|d} Aℓ^{β−1} ≤ A·y^β·Σ_{p≤y} 1/p ≤ A·e^{2b}·2 log log log N.
- For G₀ := N^{δ/16} and A ∈ {1, 2^K}, Rankin gives

    R_A := Σ_{e|d, e>G₀} A^{ω(e)}/e ≤ G₀^{−β}∏_{ℓ|d}(1 + Aℓ^{β−1})
         ≤ exp(−(ε/64)δ log N + 2A(δ log N)^{1/2} log log log N) ≤ N^{−εδ/128}            (T)

  for large N. The last step uses (δ log N)^{1/2} ≥ (log N)^{ε/2}, which beats 256·2^K(log log log N)/ε.
- Also E_A := Σ_{e|d} A^{ω(e)}/e = ∏_{ℓ|d}(1 + A/ℓ) ≤ exp(A(log log y + 1)) ≤ (log N)^A, for A ≤ 2^K and large N.

**(i) Inactive primes.** Let d_in := d/D. Möbius over e | d_in, writing n = em, gives

  Σ = Σ_{e|d_in} μ(e)T_e,   T_e := Σ_{m∈J_e, (m,D)=1} e(aēm̄/q′),   J_e := {m : em ∈ J}.

- For e > G₀ use |T_e| ≤ N₀/e + 1. By (T) with A = 1 these terms total ≤ N₀N^{−εδ/128} + τ(d), and τ(d) ≤ N^{o(1)}.
- For e ≤ G₀ let N′ := |J_e|. Then N^{1−δ/16}/2 ≤ N′ ≤ 2N.

**(ii) Blocks.** Every active prime is ≤ N^{1−δ}. Choose the final block B*:
- **(A)** if some active prime ℓ* lies in [N^{δ/4}, N^{1−δ}], put B* := ℓ*;
- **(B)** otherwise every active prime is < N^{δ/4}; multiply them greedily until the product B* reaches [N^{δ/4}, N^{δ/2}). This is
  possible because D ≥ N^{δ/4}.

Group the remaining active primes into annihilated blocks B₁, …, B_r, each ≤ N^{1−δ}:
- each prime ≥ N^{(1−δ)/2} is a block by itself;
- smaller primes are accumulated until the product is ≥ N^{(1−δ)/2}.

Every block except possibly one is ≥ N^{(1−δ)/2}, so r ≤ 2Λ/(1 − δ) + 1 ≤ 3Λ + 1. A block containing a type-2 prime gets two steps,
any other block one. That makes K′ ≤ 2r ≤ K steps in all. Step i uses block B_(i) with range H_(i) := ⌊N^{1−δ/2}/B_(i)⌋ ≥ N^{δ/2}/2.
Put h₀ := min_i H_(i) ≥ N^{δ/2}/2. The part of q′ at B* is q* := ∏_{ℓ|B*} ℓ^{e_ℓ}.

**(iii) Van der Corput steps.**

*Single step.* Let F be supported on an interval of length ≤ N′, with |F| ≤ 1, and let B, H ≥ 2 be integers with HB ≤ N′. Then

  |Σ_m F(m)|² ≤ 2N′²/H + (4N′/H)·Σ_{1≤t<H}|U_t|,   U_t := Σ_m F(m + tB)·conj(F(m)).                (VdC)

*Proof.*
1. Σ_m F(m) = H^{−1}Σ_m Σ_{0≤j<H} F(m + jB).
2. The inner sum vanishes unless m lies in an interval of length ≤ N′ + HB ≤ 2N′.
3. Cauchy–Schwarz gives ≤ (2N′/H²)Σ_m |Σ_j F(m + jB)|².
4. Expanding, this equals (2N′/H²)Σ_{|t|<H}(H − |t|)U_t.
5. U₀ ≤ N′ and U_{−t} = conj(U_t), so the total is ≤ (2N′/H)(N′ + 2Σ_{1≤t<H}|U_t|). □

Normalised, with x := |ΣF|/N′ and y(t) := |U_t|/N′: x² ≤ 2/H + 4·E_{1≤t<H} y(t).

*Iteration.* Put F^{(0)} := F_e, the summand of T_e (with the indicator 1[(m, D) = 1]), and
F^{(i)}(m) := F^{(i−1)}(m + t_iB_(i))·conj(F^{(i−1)}(m)), with t_i uniform on [1, H_(i)).
- Every F^{(i)} is supported on an interval of length ≤ N′, has modulus ≤ 1, and H_(i)B_(i) ≤ N^{1−δ/2} ≤ N′.
- Put x_i(t₁, …, t_i) := |Σ_m F^{(i)}(m)|/N′ ≤ 1 and b_i := (E x_i^{p_i})^{1/p_i}, where p_i := 2^{K′−i}.
- By (VdC), Jensen and (u + v)^p ≤ 2^{p−1}(u^p + v^p):

    b_{i−1}^{2p_i} = E(x_{i−1}²)^{p_i} ≤ E(2/H_(i) + 4E_{t_i}x_i)^{p_i} ≤ 2^{p_i−1}(2^{p_i}h₀^{−p_i} + 4^{p_i}b_i^{p_i})
                   ≤ 8^{p_i}·max(h₀^{−1}, b_i)^{p_i}.

  So b_{i−1} ≤ 4·max(h₀^{−1}, b_i)^{1/2}.
- Since h₀^{−1} ≤ 4h₀^{−1/2}, induction (the constants C_{j+1} = 4C_j^{1/2}, C₀ = 1, increase to the fixed point 16) gives

    |T_e|/N′ = b₀ ≤ 16·max(h₀^{−1}, E_t x_{K′})^{2^{−K′}} ≤ 16·max(2N^{−δ/2}, E_t x_{K′})^{2^{−K′}}.            (H)

*Postnikov.* For ℓ | B_(i) with ℓ² | q′: (m + tB)(m̄ − tBm̄²) = 1 − t²B²m̄² ≡ 1 (mod ℓ²). So the ℓ-component e(a_ℓ m̄/ℓ²) changes
by a function of m mod ℓ, and a second step whose shift is ≡ 0 mod ℓ kills it. A type-1 component is periodic mod ℓ, so one step
kills it. Steps commute, so interleaving the blocks is harmless. Hence

  F^{(K′)}(m) = W_t(m)ψ_t(m),   W_t(m) := ∏_ε 1[(m + τ_ε, D_ann) = 1],
  ψ_t(m) := ∏_ε 1[(m + τ_ε, B*) = 1]·e(±Φ_t(m)/q*),   Φ_t(m) := Σ_{ε∈{0,1}^{K′}} (−1)^{|ε|} a*·(m + τ_ε)‾.

Here D_ann := D/B*, τ_ε := Σ_i ε_i s_i with s_i := t_iB_(i), the bar denotes the inverse mod q*, and a* is a unit mod q* (via
CRT).

**(iv) Coprimality and completion.**
- At each prime ℓ | D_ann, W_t excludes the set Bad_ℓ = {−τ_ε mod ℓ}, which has ≤ 2^K elements.
- Möbius gives W_t(m) = Σ_{e′|D_ann} μ(e′)Σ_{β∈Bad(e′)} 1[m ≡ β (mod e′)], where |Bad(e′)| ≤ (2^K)^{ω(e′)}.
- **Terms with e′ > G′ := N^{δ/16}.** Bound them trivially by #{m : m ≡ β (e′)} ≤ N′/e′ + 1. By (T) with A = 2^K they total
  ≤ N′N^{−εδ/128} + (1 + 2^K)^{ω(d)}. Since ω(d) ≤ 2Λ log N/log log N for every d ≤ N^Λ and large N,
  (1 + 2^K)^{ω(d)} ≤ N^{2Λ(K+1)/log log N} ≤ N′N^{−1/2}.
- **Terms with e′ ≤ G′.** Put m = β + e′j, with j in an interval of length ≤ N′/e′ + 1. ψ_t(β + e′j) is periodic in j mod q*, and
  (e′, q*) = 1. Completion, with Σ_{0<|y|≤q*/2} 1/(2‖y/q*‖) ≤ q*(1 + log q*) and 1 + log q* ≤ 3 log N, gives

    |Σ_j| ≤ max_y|Kc(y)|·((N′/e′ + 1)/q* + 3 log N) ≤ max_y|Kc(y)|·(N′/(e′q*) + 4 log N),
    Kc(y) := Σ_{z mod q*} ψ_t(z)e(yz/q*).

  The substitution z = β + e′x is a bijection mod q*, so the maximum does not depend on β or e′.
- **Summing over e′ ≤ G′ and β** (the "+1" terms carry the factor G′):

    Σ_{e′≤G′, β} ≤ Kmax(t)·[(N′/q*)E_{2^K} + 4 log N·G′E_{2^K}] ≤ (log N)^{2^K}·Kmax(t)·(N′/q* + 4G′ log N).

  The second term uses Σ_{e′≤G′}(2^K)^{ω(e′)} ≤ G′E_{2^K}.
- Hence

    x_{K′}(t) ≤ N^{−εδ/128} + N^{−1/2} + (log N)^{2^K}·Kmax(t)·(1/q* + 4G′ log N/N′).                    (C)

**(v) Complete sums.** By CRT, Kc(y) = ∏_{ℓ|B*} Kc_ℓ(y_ℓ) with y_ℓ = y·(unit), where

  Kc_ℓ(y_ℓ) := Σ_{z mod ℓ^{e_ℓ}, z+τ_ε≢0 (ℓ) for all ε} e((a_ℓΦ_ℓ(z) + y_ℓz)/ℓ^{e_ℓ}),   Φ_ℓ(z) := Σ_ε (−1)^{|ε|}(z + τ_ε)‾.

**a_ℓ is a unit mod ℓ.** a = h′ is a unit mod q′ because (h′, q′) = 1 for the reduced modulus; in (i) it is multiplied by ē with
e | d_in, which is coprime to q′; conjugation (the sign ±) and the CRT step multiply it by units. A prime ℓ | h′ does not divide q′
at all (it is inactive) and is handled by the Möbius step (i) or by §2.2.

Call t **non-degenerate at ℓ** if no nonempty E ⊆ {1, …, K′} has ℓ | Σ_{i∈E} s_i. Then τ_ε ≡ 0 (mod ℓ) only for ε = 0.
- **Type 2.** Write z = u + ℓw.
  - Off the poles, (u + ℓw + τ)‾ ≡ (u + τ)‾ − ℓw·(u + τ)‾² (mod ℓ²).
  - Summing over w gives Kc_ℓ = ℓ·Σ_u 1[a_ℓΦ′_ℓ(u) + y_ℓ ≡ 0 (mod ℓ)]·e(…), where Φ′_ℓ(u) := −Σ_ε (−1)^{|ε|}(u + τ_ε)‾².
  - P(u) := ∏_ε(u + τ_ε)²·(a_ℓΦ′_ℓ(u) + y_ℓ) is a polynomial of degree ≤ 2^{K′+1}, and P(0) = −a_ℓ∏_{ε≠0}τ_ε², which is nonzero
    mod ℓ (non-degeneracy, and a_ℓ a unit).
  - So **|Kc_ℓ| ≤ 2^{K+1}ℓ = 2^{K+1}(ℓ^{e_ℓ})^{1/2}**.
- **Type 1 ([WB]).**
  - f(z) = a_ℓΦ_ℓ(z) + y_ℓz has ≤ 2^{K′} simple finite poles, all F_ℓ-rational, plus a simple pole at ∞ when y_ℓ ≢ 0; so
    (D + m − 2) ≤ 2^{K′+1}.
  - It has a simple pole with residue ±a_ℓ ≢ 0 at z = 0, so it is not of the form g^ℓ − g + const (poles of g^ℓ − g have orders
    divisible by ℓ ≥ 2).
  - Corrections: when y_ℓ ≡ 0, ∞ is not a pole and the bound gains +1; where signed collisions τ_ε ≡ τ_ε′ cancel a pole, that point
    is still excluded from the sum, which costs at most 2^{K′}. So |Kc_ℓ| ≤ 2^{K′+1}√ℓ + 2^{K′} + 1 ≤ **2^{K+2}ℓ^{1/2}**.
  - When this exceeds ℓ, the trivial bound ℓ is smaller and still valid.
- **Degenerate ℓ:** |Kc_ℓ| ≤ ℓ^{e_ℓ} = (ℓ^{e_ℓ})^{1/2}·ℓ^{e_ℓ/2}.
- **Hence** Kmax(t) ≤ (2^{K+2})^{ω(B*)}·q*^{1/2}·Π(t), where Π(t) := ∏_{ℓ|B*, degenerate} ℓ^{e_ℓ/2} ≤ ∏_{ℓ deg} ℓ. The bound is
  uniform in y, so taking the maximum over y before E_t is harmless.

**(vi) Degenerate shifts.**
- **Case (A), B* = ℓ* ∈ [N^{δ/4}, N^{1−δ}].**
  - Fix a nonempty E and some i ∈ E. Conditional on the other t_j, t_i is uniform on H_(i) − 1 ≥ N^{δ/2}/4 values, and B_(i) is a
    unit mod ℓ*. So Pr(ℓ* | Σ_E s_j) ≤ 1/ℓ* + 4N^{−δ/2}.
  - Summing over E: Pr(degenerate) ≤ 2^K(N^{−δ/4} + 4N^{−δ/2}) ≤ 2^{K+1}N^{−δ/4}. For degenerate t use x_{K′} ≤ 1.
  - For non-degenerate t, (C) with q* ∈ {ℓ*, ℓ*²}, q*^{−1/2} ≤ N^{−δ/8} and G′q*^{1/2} log N/N′ ≤ 2 log N·N^{−7δ/8} (using
    q*^{1/2} ≤ ℓ* ≤ N^{1−δ}) gives x_{K′} ≤ 2N^{−εδ/128} + (log N)^{2^K+1}·2^{K+5}·N^{−δ/8}.
  - So E_t x_{K′} ≤ 3N^{−εδ/128} for large N, since (log N)^{2^K+2}·2^{K+6} ≤ N^{δ/16} and ε/128 < 1/16.
- **Case (B), B* < N^{δ/2} composite.**
  - For squarefree g | B*: by CRT, Pr_t(t degenerate at every ℓ | g) ≤ (2^K)^{ω(g)}·5^K/g.
  - To see this, fix an assignment ℓ ↦ E_ℓ; there are at most (2^K)^{ω(g)} of them. The event depends only on t mod g. Each
    condition is a nonzero linear form mod ℓ (its coefficients B_(i) are units), so it cuts out a fraction 1/ℓ of (ℤ/ℓ)^{K′}; by CRT
    the total fraction is 1/g.
  - t_i uniform on [1, H_(i)) puts mass at most 1/g + 1/(H_(i) − 1) ≤ 5/g on each class mod g, since g ≤ B* < N^{δ/2} and
    H_(i) − 1 ≥ N^{δ/2}/4.
  - So E_t Π(t) ≤ Σ_{g|B*} g·Pr(…) ≤ 5^K(1 + 2^K)^{ω(B*)}.
  - B* ≥ N^{δ/4}, so log log B* ≥ log(δ log N/4) ≥ (ε/2) log log N, and therefore
    ω(B*) ≤ 2 log B*/log log B* ≤ 2δ log N/(ε log log N). So (2^{K+2}(1 + 2^K))^{ω(B*)} ≤ N^{(4K+6)δ/(ε log log N)} ≤ N^{δ/64}.
  - With q* ∈ [N^{δ/4}, N^δ), (C) gives E_t x_{K′} ≤ 2N^{−εδ/128} + (log N)^{2^K+1}·5^K·2N^{δ/64}(N^{−δ/8} + N^{−1/2+δ})
    ≤ 3N^{−εδ/128}.
- **No annihilated blocks (K′ = 0).** There are no shifts, so Π = 1, and both cases still hold.

**(vii) Assembly.**
- By (H) and (vi), |T_e|/N′ ≤ 16·max(2N^{−δ/2}, 3N^{−εδ/128})^{2^{−K}} ≤ 48N^{−εδ/(128·2^K)}.
- Summing over e ≤ G₀ with weight N′ ≤ N₀/e + 1, and using Σ_{e|d} 1/e ≤ E₁ ≤ log N:

    |Σ| ≤ 48N^{−εδ/2^{K+7}}(N₀ log N + G₀) + N₀N^{−εδ/128} + N^{o(1)} ≤ N₀N^{−εδ/2^{K+8}} = N₀N^{−η}

  for large N, because (log N)² ≤ N^{εδ/2^{K+8}}, which holds since δ log N ≥ (log N)^ε. This proves the Claim.

### 2.4 Conclusion of Lemma Q
- The h with q′ > N^{δ/2} contribute ≤ d^{−2}·#h·max_h∏_i|S_i(h)| ≤ ∏N_i·N^{−kη}, since d^{−2}·#h ≤ 1 (no C^k loss).
- §2.2 bounds the rest.
- In the application, kη log N ≥ (K₀/δ)(εδ/2^{K+8})(S/(2c)) = (2λ + 2M + c)S. ∎

**Constants.** Every constant is explicit: C_K = 16; Rankin tails N^{−εδ/128}; degeneracy 2^{K+1}N^{−δ/4} and 5^K(1 + 2^K)^ω;
saving per variable η = εδ/2^{K+8}. Every "large N" threshold depends only on (Λ, ε); none depends on δ (except through
δ log N ≥ (log N)^ε) or on k (except through k ≤ N^{1/8}, used in §2.2).

## 3. Checks

- **Quantifiers.** §0 fixes every constant before x; N₀ depends only on (Λ, ε); in the application N ≥ e^{S/(2c)}.
- **Repeated primes, d coprime to the tuple.** There are no repeated variables (the tuple consists of distinct primes, majorised by
  integers coprime to d), and d | X is coprime to Y.
- **Random model.** The Rankin shell count G·exp(−u log(u/(4δ)) + u) matches the density ≈ (eδ/u)^u of integers ≤ G all of whose
  primes lie in a shell of harmonic weight ≍ δ. The inputs specific to 2-cycles ([Cong], the near-miss, the pin) are consequences
  of σ(a)σ(b) = 1; without them there is no credit ζ.
- **Scripts.** `checks.py` → `checks.out` (exact rationals, about 1 s): [1] the Credit lemma, 0 violations in 200,000 exact cases,
  and the control with a single fixed count fails (173,527 violations); [2] min_κ (1/2 + c′)/κ + κ = 2√(1/2 + c′) for
  c′ ∈ {1/4, 2/5, 49/100}; [3] the control with near-miss credit κ/2 in place of κ reaches only √(2(1/2 + c′)) < 2. The referees'
  toy checks of Lemma Q (VdC, the Hölder constant, the complete sums of type 1 and 2 with forced pole collisions, the case-(B)
  degeneracy probability, Postnikov's cancellation, the constants K₀ and the row-N inequality) are in the review folder. **None
  of these shows anything about δ → 0, k → ∞ or the S-scale**; those rest on the analytic arguments above.

## 4. Credits and prior art

- The q-analogue of van der Corput (Heath-Brown 1978) and its use for smooth or powerful moduli (Graham–Ringrose; Irving 2015;
  Wu–Xi); Postnikov's affine structure of inverses mod ℓ². Lemma C of C77 is a single-shift instance of the same method; Lemma Q
  iterates it with a number of steps bounded in terms of Λ, uniformly in δ.
- Weil's bound in Bombieri's form ([WB]; Theorem 5 of the 1966 paper, read only as a verbatim quotation).
- Integers whose primes lie in a band: Friedlander's Ψ(x; z, y) (J. B. Friedlander, Proc. London Math. Soc. (3) 33 (1976); Theorem 1;
  statement from secondary sources, the paper was not read); see also the survey of Hildebrand and Tenenbaum (J. Théor. Nombres
  Bordeaux 5 (1993)). The shell count here is a routine Rankin bound of this kind.
- The idea of letting the window width tend to 0 slowly, with a q-van der Corput count uniform in the width, had been noted as worth
  trying before this proof; the expectation then was √2, with near-miss credit κ/2 (`checks.out` [3]). The two-count credit ζ ≈ κ
  that reaches 2 is row LL of C77.
- **What may be new:** only the bookkeeping that stays uniform as δ → 0 in Lemma Q (§2.3(i), (iv), (vi)) and its application to
  2-cycles of the arithmetic derivative. This was not found in the sources searched; no wider novelty check was made.
- **Comparison.** As for C75 and C77: the shape √(log x·log₂x) is unchanged; Pollack's 2026 amicable bound (a different problem) is
  far stronger.

## 5. Status

- **Review history.** Two independent referees reviewed the first version of this proof (`../../reviews/two-cycles-density-below-2/`,
  `referee-a/` and `referee-b/`). Both found it REPAIRABLE with no fatal error: Referee A verified the tree and the thin row and
  asked for repairs to Lemma Q (items Q1–Q4); Referee B verified the core of Lemma Q and the thin row and found items E1–E6. The
  repairs were applied, and a final independent referee (`final/`) reviewed the second version, re-derived §2.3(iii)–(vii) with
  the explicit constants, and found it **VERIFIED**, given the cited inputs, with three wording errata (W1–W3). The Weil–Bombieri
  citation was source-checked (`source-check/`) against a verbatim quotation of Bombieri's Theorem 5; the primary text was not read.
- **Corrections applied in this note** (among them): N = min N_i fixed throughout Lemma Q, with each interval split into pieces of
  length in [N, 2N) (E1); k ≤ N^{1/8} in the hypotheses (E2); the van der Corput step (VdC), whose first form was false as written
  (Q1 = E3); the "+1" completion terms summed over e′ ≤ G′ (E4); one exponent η = εδ/2^{K+8} throughout, K₀ depending on ε, and
  the CRT near-uniformity factor 5^K (Q2 = E5); row T with Ψ(X₀x/∏_{i<k}R_i, ·) (E6); the Hölder chain with C_K = 16 written out
  (Q3); the citation of Bombieri's Theorem 5 with the pole data (Q4); O(1/S) in the shell structure; 4X₀L/Z in the near-miss and
  (4X₀² + 2)L/Z in the pin; d ≤ N^{1+2cλ} ≤ N^Λ in row N (W1); ω(d) ≤ 2Λ log N/log log N in §2.3(iv) (W2); a_ℓ a unit, the +1 for
  y_ℓ ≡ 0 and the cancelled poles in §2.3(v) (W3).
- **Cited, not re-checked by the referees:** [WB] (primary text not read); the H cases of Theorem V with M = 6c + 2 (row H; the
  margins are checked in §1 above, and V_CHECK checks the same steps at M = 10); the other inputs are refereed results of this
  repository (C61, C62, C67, C69, C75, C77) or classical.
- No human mathematician has checked any of this; see `ACKNOWLEDGMENTS.md`.

## 6. Files

- `NOTE.md` (this file).
- `checks.py` → `checks.out` (exact rationals, about 1 s). Run from this folder: `python3 -I -B checks.py > checks.out`.
- Reviews: `../../reviews/two-cycles-density-below-2/` — `referee-a/` (`REVIEW.md`, `checks.py` → `checks.out`, needs numpy and
  sympy, about 20 s), `referee-b/` (`REVIEW.md`, `test_lemma_q.py` → `test_lemma_q.out`, stdlib, under 1 s), `final/`
  (`REVIEW.md`, `checks_v2.py` → `checks_v2.out`, stdlib, about 3 s), `source-check/SOURCE_WB.md`. Each script runs from its own
  folder with `python3 -I -B <script>.py > <script>.out`.
