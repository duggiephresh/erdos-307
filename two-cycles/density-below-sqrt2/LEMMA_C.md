# LEMMA_C: the composite single-shift counting lemma (Lemma C)

2026-11-29. Part of the note set described in `README.md`. Used only in TREE8.md, Layer 1.
Lemma C is an instance of the classical q-analogue of van der Corput's inequality (Heath-Brown 1978; for composite moduli see
Graham–Ringrose and Irving 2015), written out here with explicit local computations for square-free d and the modulus d², and
proved in full. Refereed in two independent passes (`../../reviews/two-cycles-density-below-sqrt2/lemma-c-pass1/`, `lemma-c-pass2/`);
their corrections are applied below (the Weil–Bombieri citation [W], the constant 3√ℓ in V4 for e = 2, ℓ ∥ j, and the threshold Y₀
in Lemma C2). The constant in the classical bound [W] is quoted in its standard form and checked numerically for ℓ ≤ 211.
Numerical tests: `lemma_test.py` → `lemma_test.out` (ALL PASS; controls and a mutation fail as required).

## 0. Notation and cited inputs

S = √(L log₂x), L = log x; "level φ" means e^{φS}. For q ≥ 1 and n coprime to q, n̄ is the inverse of n mod q. τ, ω are the
divisor and prime-divisor counting functions. For squarefree d: q := d², and for h ∈ ℤ the **reduced modulus** is
q′(h) := q/gcd(h, q) (so q′ | d²).

- **[E] Estermann** (Mathematika 8 (1961), 83–86; as in SUBEXP §1): |K(u, v; m)| ≤ τ(m) m^{1/2} gcd(u, v, m)^{1/2}; used with
  gcd(u, m) = 1. For the moduli q′ | d² used here it reduces to Weil's bound for prime moduli plus an elementary evaluation modulo
  ℓ² (BASE_AUDIT.md, item 1).
- **[M2]** SUBEXP Lemma 2 (with q = d², d squarefree; constant c_E = 1): for I = (P, 2P],
  |Σ_{n∈I,(n,d)=1} e(h n̄/q)| ≤ τ(d)(P/q′ + W_q(q′)), W_q(t) := 2τ(q) t^{1/2}(1 + log t). Its single-interval form (the
  "Completion" step of SUBEXP Lemma 2, whose proof holds for any modulus) is: for an interval J containing N integers and
  gcd(a, q′) = 1,
  |Σ_{m∈J,(m,q′)=1} e(a m̄/q′)| ≤ N/q′ + τ(q′) q′^{1/2}(1 + log q′).                                  (E)
- **[W] Weil's bound for rational functions** (Bombieri, *On exponential sums in finite fields*, Amer. J. Math. 88 (1966), 71–105,
  Theorem 5; equivalently Grothendieck–Ogg–Shafarevich for the Artin–Schreier sheaf). Used only for primes ℓ ≥ 3 and only for the two
  shapes f(x) = b/(x(x+s)) + yx (s ≢ 0) and f(x) = b/x² + yx, with ℓ ∤ b. If f ∈ F_ℓ(x) is not of the form h^ℓ − h + c over F̄_ℓ,
  and f has poles P₁, …, P_m on P¹ (∞ included) of orders d_i, D = Σ d_i, then
  |Σ_{x∈P¹(F_ℓ) not a pole} e(f(x)/ℓ)| ≤ (D + m − 2)√ℓ.
  For f = b/(x(x+s)) + yx with y ≢ 0 the poles are 0, −s, ∞, each of order 1, so D = m = 3 and the bound is **4√ℓ**; for y ≡ 0 it
  is 2√ℓ, plus 1 for the excluded point ∞. For f = b/x² + yx with y ≢ 0: D = 3, m = 2, bound **3√ℓ**; for y ≡ 0, √ℓ + 1.
  (Non-degeneracy: every pole has order 1 or 2 < ℓ, while h^ℓ − h has only poles of order divisible by ℓ.)
  *Status:* the constant is quoted in its standard form and checked numerically: for every prime ℓ ≤ 211 and every (b, y) the
  first shape stays below 4√ℓ (maximum 3.354√ℓ, at ℓ = 149); a form of the bound that omits the pole at ∞ is **false** for
  this shape (a counterexample is ℓ = 149, b = 45, y = 104). The constant is not load-bearing: any bound
  C^{ω}·ℓ^{e/2} with C fixed would do.
- Lemma C is used in place of SUBEXP/BASE Lemma 3 only in TREE8's Layer 1 (TREE8.md §7); everywhere else Lemma 3 is used as before.

## 1. Lemma C1 (explicit, pointwise)

**Lemma C1.** Let d be squarefree, q₁ | d, q′ | d², a ∈ ℤ with gcd(a, q′) = 1, and J an interval containing N ≥ 1 integers. Put
g₁ := gcd(q₁, q′), r′ := q′/g₁ and T := Σ_{m∈J, (m,q′)=1} e(a m̄/q′). Then:

- **(R)** r′ ≤ d²/q₁.
- **(E)** |T| ≤ N/q′ + τ(q′) q′^{1/2}(1 + log q′).
- **(V)** If N ≥ g₁, then  |T|² ≤ 4g₁N + 8·E·N·(N r′^{−1/2} + (2 + log r′) r′^{1/2}),  with E := τ(g₁) τ(r′) 4^{ω(r′)}.

*Proof of (R).* q₁ is squarefree. For a prime ℓ | q₁ with ℓ ∤ q′ we have v_ℓ(d²/q′) = 2, so q′ ≤ d²/∏_{ℓ|q₁, ℓ∤q′} ℓ² =
d² g₁²/q₁² (as q₁/g₁ = ∏_{ℓ|q₁, ℓ∤q′} ℓ). Hence r′ = q′/g₁ ≤ d² g₁/q₁² ≤ d²/q₁. □

*Proof of (E).* This is (E) of §0 (SUBEXP Lemma 2, completion step, with [E] at gcd(a, t, q′) = 1). □

*Proof of (V).* Write F(m) := e(a m̄/q′)·1[(m, q′) = 1] for m ∈ J and F(m) := 0 otherwise.

**V1 (van der Corput with step g₁).** Let H := ⌊N/g₁⌋ ≥ 1. Every m ∈ J is u + hg₁ for exactly H pairs (u, h) with
0 ≤ h < H, and u ranges over a set of at most N + (H − 1)g₁ integers. So Σ_m F(m) = H^{−1} Σ_u Σ_{h<H} F(u + hg₁), and by
Cauchy–Schwarz
  |Σ F|² ≤ ((N + (H−1)g₁)/H²) Σ_{|j|<H} (H − |j|) Σ_m F(m + jg₁) conj F(m) ≤ ((N + Hg₁)/H)·(N + 2Σ_{1≤j<H} |C_j|),
where C_j := Σ_m F(m + jg₁) conj F(m). Since N ≥ g₁, N/H ≤ 2g₁, so (N + Hg₁)/H ≤ 3g₁ ≤ 4g₁, and
  |T|² ≤ 4g₁N + 8g₁ Σ_{1≤j<H} |C_j|.                                                                      (V1)

**V2 (the shift removes g₁ from the denominator).** For m, m + jg₁ ∈ J both coprime to q′,
  a(overline{m + jg₁} − m̄) ≡ a(m − (m + jg₁))·overline{m(m + jg₁)} = −a j g₁·overline{m(m+jg₁)}  (mod q′),
and since g₁ | q′, e(−a j g₁ ū/q′) = e(−a j ū/r′) where ū is now the inverse of u = m(m + jg₁) mod r′. So
  C_j = Σ_{m ∈ J_j, (m(m+jg₁), q′) = 1} e(−a j·overline{m(m + jg₁)}/r′),  J_j := {m : m, m + jg₁ ∈ J}.
(`lemma_test.out` [2]: 2,512 random cases, 0 failures.)

**V3 (coprimality).** Let g₁* := ∏_{ℓ | g₁, ℓ ∤ r′} ℓ. Then rad(q′) = rad(r′)·g₁*, and for ℓ | g₁*, m + jg₁ ≡ m (mod ℓ), so the
condition at ℓ is ℓ ∤ m. Möbius over e′ | (m, g₁*) and m = e′m′ (e′ | g₁, so e′m′ + jg₁ = e′(m′ + s) with s := jg₁/e′, and e′
is a unit mod r′):
  C_j = Σ_{e′|g₁*} μ(e′) Σ_{m′ ∈ J′_{j,e′}, (m′(m′+s), r′) = 1} e(b·overline{m′(m′ + s)}/r′),   b := −a j ē′²  (mod r′),
with J′_{j,e′} an interval of at most N/e′ + 1 integers. For a prime ℓ | r′: ℓ ∤ a, ℓ ∤ e′, so **ℓ | b ⟺ ℓ | j**.

**V4 (completion and local sums).** φ(x) := e(b·overline{x(x+s)}/r′)·1[(x(x+s), r′) = 1] has period r′. For an interval J′ of
N′ integers, expanding 1[m ≡ x] in additive characters,
  |Σ_{m∈J′} φ(m)| ≤ (N′/r′ + 1 + log r′)·max_y |K(y)|,   K(y) := Σ_{x mod r′} φ(x) e(yx/r′)
(the y = 0 term is N′|K(0)|/r′; for y ≢ 0, |Σ_{m∈J′} e(−ym/r′)| ≤ 1/(2‖y/r′‖) and Σ_{y≠0} 1/(2‖y/r′‖) ≤ r′(1 + log r′)).
By the CRT, K(y) = ∏_{ℓ^e ∥ r′} K_ℓ with K_ℓ := Σ_{x mod ℓ^e, (x(x+s), ℓ)=1} e((b_ℓ overline{x(x+s)} + y_ℓ x)/ℓ^e), where
b_ℓ = b·c_ℓ, y_ℓ = y·c_ℓ for a unit c_ℓ mod ℓ^e; e ∈ {1, 2} because r′ | d². **Claim:** |K_ℓ| ≤ 4 ℓ^{e/2} gcd(j, ℓ^e)^{1/2}.
- ℓ = 2: trivially |K_ℓ| ≤ 2^e ≤ 4·2^{e/2}.
- e = 1, ℓ ∤ j (so ℓ ∤ b_ℓ): f = b_ℓ/(x(x+s)) + y_ℓ x if ℓ ∤ s, or f = b_ℓ/x² + y_ℓ x if ℓ | s; [W] gives |K_ℓ| ≤ 4√ℓ.
- e = 1, ℓ | j: b_ℓ ≡ 0, so |K_ℓ| ≤ ℓ = ℓ^{1/2} gcd(j, ℓ)^{1/2}.
- e = 2. Then ℓ² | r′, so ℓ ∤ g₁ (g₁ is squarefree and g₁r′ | d²) and ℓ ∤ e′; hence v_ℓ(s) = v_ℓ(j) = v_ℓ(b_ℓ).
  For rational functions with unit denominators, F(u + ℓv) ≡ F(u) + ℓv F′(u) (mod ℓ²) (each factor 1/(u + t) equals
  ū − tū² + t²·(ℓ-integral)). Hence, writing x = u + ℓv,
  K_ℓ = ℓ·Σ_{u mod ℓ, u(u+s)≢0, F′(u)≡0 (ℓ)} e(F(u)/ℓ²),  F(x) = b_ℓ overline{x(x+s)} + y_ℓ x.
  * ℓ ∤ j: F′(u) ≡ 0 ⟺ y_ℓ u²(u + s)² ≡ b_ℓ(2u + s) (mod ℓ), a non-zero polynomial congruence of degree ≤ 4 (for y_ℓ ≡ 0 it is
    b_ℓ(2u + s) ≡ 0 with ℓ ∤ b_ℓ, ℓ ∤ s, ℓ ≥ 3: one root). So |K_ℓ| ≤ 4ℓ.
  * ℓ ∥ j: b_ℓ = ℓb′ and s ≡ 0 (mod ℓ), so b_ℓ overline{x(x+s)}/ℓ² ≡ b′ū²/ℓ depends only on u; the sum over v vanishes unless
    ℓ | y_ℓ, and then K_ℓ = ℓ Σ_{u≢0} e((b′ū² + y′u)/ℓ) with ℓ ∤ b′, so |K_ℓ| ≤ ℓ(3√ℓ) ≤ 4ℓ·ℓ^{1/2} by [W].
  * ℓ² | j: |K_ℓ| ≤ ℓ² = ℓ·gcd(j, ℓ²)^{1/2}.
So |K(y)| ≤ 4^{ω(r′)} r′^{1/2} gcd(j, r′)^{1/2}. (`lemma_test.out` [1a]/[1b]: 281,231 + 109,231 local sums, max ratio
0.596 / 0.887; the bound without the constant 4 fails 98,430 / 1,012 times.)

**V5 (assembly).** From V3–V4 with N′ ≤ N/e′ + 1:
  |C_j| ≤ Σ_{e′|g₁*} (N/(e′r′) + 2 + log r′)·4^{ω(r′)} r′^{1/2} gcd(j, r′)^{1/2} ≤ τ(g₁)(N/r′ + 2 + log r′) 4^{ω(r′)} r′^{1/2} gcd(j, r′)^{1/2}.
Since Σ_{1≤j<H} gcd(j, r′)^{1/2} = Σ_{f|r′} f^{1/2}·#{j < H : gcd(j, r′) = f} ≤ Σ_{f|r′} f^{1/2} H/f ≤ τ(r′)H,
  Σ_{1≤j<H} |C_j| ≤ E·H·(N/r′ + 2 + log r′) r′^{1/2}.
Insert in (V1) and use g₁H ≤ N: |T|² ≤ 4g₁N + 8E·N·(N r′^{−1/2} + (2 + log r′) r′^{1/2}). □

*Remarks.* (i) The term N r′^{−1/2} is the completion factor N′/r′ of V4. Dropping it is false: for r′ = 1
(q′ | q₁ squarefree, g₁ = q′) every C_j is a full sum of 1's. `lemma_test.out` [4] (mutation): the inequality without this term
is violated in 18 of the 765 tested cases with r′ = 1; the correct (V) holds in all 10,080 cases (max ratio 0.015), (E) in all
(max ratio 0.969). (ii) Nothing in C1 assumes anything about the sizes of N, q₁, d; the sizes enter only in C2.

## 2. Lemma C2 (pointwise, on the S-scale)

**Lemma C2.** Fix λ > 0 and ε₁ ∈ (0, 1). There is η₁(x) = η_{λ,ε₁}(x) → 0 such that for all large x the following holds. Let
d ≤ e^{λS} be squarefree, q₁ | d, and P an integer with

  (C1)  P ≥ max(q₁, d·q₁^{−1/2})·e^{3ε₁S},      (C2)  P ≥ e^{8ε₁S}.

Let I = (P, 2P], S(h) := Σ_{n∈I, (n,d)=1} e(h n̄/d²), and let Y₀ be any real number with Y₀ ≥ ½e^{4ε₁S} (for example
Y₀ = ⌊P^{1/2}⌋, which satisfies this by (C2)). Then for every h with q′(h) > Y₀:

  |S(h)| ≤ e^{η₁(x)S}·P·e^{−ε₁S}.

*Proof.* Fix h, q′ := q′(h) > Y₀, and write h = g h′ with g = gcd(h, d²); then gcd(h′, q′) = 1 and e(h n̄/d²) = e(h′ n̄/q′) with
n̄ mod q′.
1. **Arithmetic factors.** ω(d) ≤ 2λS/log S for large x, so τ(d), τ(q′) ≤ 3^{ω(d)}, E ≤ τ(d)·3^{ω(d)}·4^{ω(d)} and
   1 + log q′ ≤ 1 + 2λS are all ≤ e^{o(S)}, uniformly in d ≤ e^{λS}.
2. **Coprimality to d.** Let d₂ := ∏_{ℓ|d, ℓ∤q′} ℓ. Then (n, d) = 1 ⟺ (n, q′) = 1 and (n, d₂) = 1. Möbius over e | (n, d₂),
   n = em ((e, q′) = 1, so n̄ ≡ ē m̄ mod q′): S(h) = Σ_{e|d₂} μ(e) T_e with T_e := Σ_{m∈J_e, (m,q′)=1} e(h′ē m̄/q′),
   J_e = (P/e, 2P/e] (N_e := #J_e ∈ [P/e − 1, P/e + 1]).
3. **Truncation** at G := e^{ε₁S}: Σ_{e|d₂, e>G} |T_e| ≤ Σ_{e|d₂, e>G} (P/e + 1) ≤ τ(d)(P/G + 1). For e ≤ G:
   N_e ≥ P/G − 1 ≥ ½P e^{−ε₁S}, hence by (C1) N_e ≥ ½ max(q₁, d q₁^{−1/2}) e^{2ε₁S}, and by (C2) N_e ≥ ½e^{7ε₁S}.
4. **Branch E: q′ ≤ N_e² e^{−4ε₁S}.** By (E), |T_e| ≤ N_e/q′ + e^{o(S)} q′^{1/2} ≤ N_e/Y₀ + e^{o(S)} N_e e^{−2ε₁S}, and
   Y₀ ≥ ½e^{4ε₁S} (by hypothesis on Y₀; for Y₀ = ⌊P^{1/2}⌋ this is (C2)), so |T_e| ≤ e^{o(S)} N_e e^{−2ε₁S}.
5. **Branch V: q′ > N_e² e^{−4ε₁S}.** Here g₁ ≤ q₁ ≤ 2N_e e^{−2ε₁S} ≤ N_e (x large), so (V) applies. Moreover
   r′ ≥ q′/q₁ > N_e² e^{−4ε₁S}/q₁ ≥ ½N_e e^{−2ε₁S} ≥ ¼e^{5ε₁S} ≥ e^{4ε₁S}, and r′^{1/2} ≤ d q₁^{−1/2} ≤ 2N_e e^{−2ε₁S} by (R).
   So (V) gives |T_e|² ≤ N_e²·[4g₁/N_e + 8E(r′^{−1/2} + (2 + log r′) r′^{1/2}/N_e)] ≤ e^{o(S)} N_e² e^{−2ε₁S}, i.e.
   |T_e| ≤ e^{o(S)} N_e e^{−ε₁S}.
6. **Sum.** |S(h)| ≤ Σ_{e|d₂, e≤G} e^{o(S)}(P/e + 1) e^{−ε₁S} + τ(d)(P e^{−ε₁S} + 1) ≤ e^{o(S)} P e^{−ε₁S}
   (Σ_{e|d₂} 1/e ≤ τ(d), and τ(d) ≤ e^{o(S)} ≤ P e^{−ε₁S}). All o(S) terms depend only on (λ, ε₁). □

*Where the repairs are.* (a) **Small r′** (r′ = 1, or r′ < e^{2ε₁S}): such q′ satisfy q′ = g₁r′ ≤ q₁r′ and
fall into Branch E (step 5 shows that Branch V forces r′ ≥ e^{4ε₁S}); there Estermann is applied directly. The cost of the
repair is the margin 3ε₁ in (C1) (instead of 2ε₁), not a loss in the saving: the saving per variable is ε₁.
(b) **Small reduced moduli** (gcd(h, d²) large, q′ ≤ Y): no cancellation is claimed for them; they are the main term of the
count (Lemma C, step 2). The shape2 counterexample (h = d²/2, |S(h)| = #n) is such a frequency (`lemma_test.out` [5]).

## 3. Lemma C (the k-variable count)

**Lemma C.** Fix λ > 0, ε₁ ∈ (0, 1) and an integer k ≥ 1. There is η(x) = η_{k,λ,ε₁}(x) → 0 such that for all large x: for every
squarefree d ≤ e^{λS}, every divisor q₁ | d, every C mod d², and all integers P₁, …, P_k satisfying (C1) and (C2) of Lemma C2,

  M_d(C; P₁, …, P_k) := #{(n_i) : n_i ∈ (P_i, 2P_i], (n_i, d) = 1, Σ_i n̄_i ≡ C (mod d²)} ≤ e^{η(x)S}·∏P_i·(d^{−2} + e^{−kε₁S}).

The n_i need not be prime. The bound is uniform in C and in the choice of q₁.

*Proof.* Orthogonality mod d²: M = d^{−2} Σ_{h mod d²} e(−hC/d²) ∏_i S_i(h), with S_i as in Lemma C2 for I_i = (P_i, 2P_i].
For each t | d² exactly φ(t) residues h have q′(h) = t. Let P := min P_i and Y := ⌊P^{1/2}⌋.
1. **Condition of [M2].** Y·W_{d²}(Y) ≤ 2τ(d²) P^{3/4}(1 + log P) ≤ P, since P^{1/4} ≥ e^{2ε₁S} by (C2) beats
   2τ(d²)(1 + log P) (for P ≤ e^{S²}, 1 + log P = e^{o(S)}; for larger P, (1 + log P) ≤ P^{1/8} and 2τ(d²) ≤ e^{o(S)} ≤ P^{1/8}).
2. **Small reduced moduli q′(h) ≤ Y (main term).** W(q′) ≤ W(Y) ≤ P_i/Y ≤ P_i/q′, so [M2] gives |S_i(h)| ≤ 2τ(d)P_i/q′ for every
   i, and these h contribute ≤ d^{−2} Σ_{t|d²} φ(t) ∏_i (2τ(d)P_i/t) ≤ (2τ(d))^k c_k(d) ∏P_i/d², with c_k(d) = Σ_{t|d²} t^{1−k}
   ≤ τ(d²) = e^{o(S)} (≤ ζ(2) for k ≥ 3).
3. **Large reduced moduli q′(h) > Y.** Each P_i satisfies (C1), (C2), so Lemma C2 applies to every i with the threshold
   Y₀ := Y = ⌊(min_j P_j)^{1/2}⌋ (this Y₀ is ≥ ½e^{4ε₁S} by (C2), which is all that C2 requires, though it may be smaller than
   ⌊P_i^{1/2}⌋ for the larger boxes):
   |∏_i S_i(h)| ≤ e^{kη₁(x)S} ∏P_i e^{−kε₁S}. There are at most d² such h; with the factor d^{−2}, they contribute
   ≤ e^{kη₁(x)S} ∏P_i e^{−kε₁S}.
4. (2τ(d))^k c_k(d) = e^{o(S)} for fixed k. Take η := the sum of the o(1)'s. □

*Comparison with BASE Lemma 3 (= SUBEXP Lemma 3).* q₁ = 1 gives (C1): P ≥ d e^{3ε₁S}, the Estermann rule with margin 3ε₁. The
error term is ∏P_i e^{−kε₁S} (all k variables completed, no Parseval), instead of ∏P_i d^{−1}e^{−(k−2)ε₁S}.

## 4. Dependence on the factorization, on ω(d), on the sizes and on k (explicit)

| quantity | value in Lemma C |
|---|---|
| factorization used | **one shift**: d = q₁·(d/q₁) with a single divisor q₁ (m = 2 factors, m − 1 = 1 A-step); any q₁ | d allowed |
| admissibility (levels) | max(lev q₁, lev d − ½ lev q₁) ≤ β − 3ε₁ − o(1), β := level of the smallest variable box; and β ≥ 8ε₁ |
| best q₁ | lev q₁ = ⅔ lev d: then d is admissible iff lev d ≤ (3/2)(β − 3ε₁) − o(1) |
| saving per variable | e^{−ε₁S} (exactly ε₁, independent of m, ω(d), lev q₁, lev d) |
| error term of the count | ∏P_i·e^{−kε₁S}, uniform in C, q₁ and d ≤ e^{λS} |
| losses | (2τ(d))^k c_k(d)·(τ(d)3^{ω(d)}4^{ω(d)})^{O(k)}·(1 + 2λS)^{O(k)} = e^{O(k·ω(d)) + O(k log S)} |
| ω(d) | **any**: ω(d) ≤ (2λ + o(1))S/log S holds automatically for d ≤ e^{λS}, so the losses are e^{o(S)} for fixed k. *Remark (asymptotic only):* the ω(d)-dependent losses are e^{o(S)}, but they fall below the saving only once log S ≳ 10⁷, i.e. log log x ≳ 2·10⁷ (loss/saving ≍ λ/(ε₁ log S), with ε₁ ≈ (c + 3)/k ≈ 10⁻⁶ and λ ≤ 3). The lemma is therefore asymptotic only and ineffective at feasible sizes, as is SUBEXP's version with its τ(d)^k. |
| k needed | the count is summed over a family 𝒟 of ≤ e^{(λ_𝒟+o(1))S} moduli: need **kε₁ ≥ c + ℓ − K** (ℓ = level of the moduli summed, i.e. λ_𝒟; K = the cofactor saving); in the tree, **kε₁ ≥ c + 3** suffices (K1c), since ℓ ≤ 3 and K > 0 |
| doubling of k? | none relative to the saving: the repair (a) is paid by the margin 3ε₁ in (C1). (A margin of 2ε₁ would save only ¼ε₁ after the repair, i.e. k doubled; here margin 3ε₁ saves ε₁.) |

**Moduli arising in the tree.** (1) Layer 1 uses Lemma C for exactly one family: d = D₀ = p₀q₁⋯q_j (Lemma U data of a jumper
for the window W_X), q₁ := p₀ = the least prime of D₀ (TREE8.md §7). All primes of D₀ exceed B/A = e^{z_X S} (U2, U3), so here
ω(D₀) ≤ 3κ_X/(2z_X) is bounded anyway. (2) **Chains** (the other member's small part X_{≤Z}: ω(d) → ∞ as x → ∞, many tiny
primes): Lemma C applies to them with the same saving ε₁ per variable and k fixed, because ω enters only through e^{O(kω(d))}
= e^{o(S)}; q₁ can be taken to be a divisor of d at level ⅔ lev d (Lemma 7 gives divisors of X_{≤Z} at every level up to a
gap of the level of Y_{≤Z}; the class fixes the box of q₁ and q₁(d) := the least divisor of d in that box). So **many small
prime factors do not break the single-shift lemma.** In TREE8 such moduli occur only in rows CJ and LL, where they are already
Estermann-admissible.

## 5. (omitted)

The working version discussed two further variants (a factorized m-block lemma and a double-A version). Neither is used or
proved here, and the discussion is omitted.

## 6. Numerical tests (`lemma_test.out`)

[1] local sums (exhaustive e = 1, ℓ ≤ 43; e = 2 exhaustive ℓ ≤ 7, sampled ℓ ≤ 31): no violation; control (constant 1) fails.
[2] phase identity: 0 failures in 2,512 cases. [3] (R): 21,486 triples (d ≤ 2310), 0 violations. [4] (E), (V) on 10,080
(q₁, q′, a, J) for d ∈ {30, …, 210}: no violation; mutation (no completion factor) violated at r′ = 1. [5] illustration: at
d = 17017, P = 9000 (inside (C1) with q₁ = 1001) the largest normalized |S(h)| over sampled large-q′ frequencies is 0.026;
below the threshold (P = 600) it is 0.100 (cancellation is expected numerically on both sides; the lemma is about what can be
*proved*); the small-q′ control h = q/2 gives exactly 1.000 (no saving, as stated in step 2). [6] k = 3 exact
max_C M_d(C) (cyclic convolution) against the explicit assembled bound (main term + product of the explicit C1 bounds):
no violation (the explicit bound is very lossy at these sizes: it checks the assembly, not sharpness).

## 7. Relation to the literature

- Skeleton: truncated Möbius, van der Corput with step g₁, completion mod r′, stationary phase mod ℓ². The completion factor
  N r′^{−1/2} is kept (V4, (V)); the case split is by the size of q′ (Branch E / Branch V), which places every small-r′
  frequency in the Estermann branch; the margin is 3ε₁ and the saving ε₁; the main term for small q′ is separated (Lemma C,
  step 2); all local cases (ℓ | g₁, ℓ | j, ℓ² ∥ r′, ℓ = 2) are written out.
- Literature: the q-analogue of van der Corput is Heath-Brown's (1978), iterated over coprime factors by Graham–Ringrose and
  Irving (2015); the prime-square local computation is the elementary stationary phase above.
