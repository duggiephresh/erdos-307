# REVIEW3: referee report on BASE.md §5.6′ (alternative proof of III(c))

Independent referee report, 2026-11-29. Scope: §5.6′ of `BASE.md` only. §§1–5.6 and the §3 table taken as given; only their
hypotheses were checked at the points of use. No compute was needed: every number used is a §3 row or exact algebra.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Overall verdict: VERIFIED (three cosmetic clarifications, none changing any bound)

§5.6′ is a correct proof that III(c) saves ≥ c₀ + 0.0764 − o(1). It uses no number outside §3, and it does not need T,
Lemma 4 with λ < 1, Lemma 5 or the θ-split. The III(d) paragraph (l. 768–771) is marked UNCHECKED and is not used. I did not
referee it either; see "Not checked".

## Independent derivation (before comparing)

Set-up of III(c) (§5.6 l. 589–606): a = u·q₁·M·a_>, and this exhausts a. Primes ≤ e^{z₀S} are in u. a has none in
(e^{z₀S}, q₁), since q₁ is the smallest. Primes in (q₁, e^{w₁S}) are in M. a has none in [e^{w₁S}, e^{(w₂+ε₁)S}] (not IIa).
Primes above that are in a_> = m₂·r₁⋯r_k. b_{≤e^{w₂S}} = v (III(c) hypothesis on b).

Fix v, and boxes U, Q, R. Count tuples (u, q₁, n = M·m₂, r):
- r: given (v, c = u q₁ M m₂), the r-tuple lies in one class mod v² (SUBEXP Lemma 1, roles exchanged), so there are
  ≤ max_C M_v(C; R) ≤ e^{o(S)}∏R·(v^{−2} + v^{−1}e^{−2.66S}) of them (Lemma 3, d = v < e^{w₁S}).
- q₁: Lemma 1(iv) at Z = e^{w₂S} (a_{≤Z} = u q₁ M, b_{≤Z} = v) puts 1/q₁ in an interval determined by (u, M, v), of length
  4XL/(Z σ(v)). Lemma 2(c) then gives ≤ 32X²LQ²e^{−w₂S} + 1 ≤ Q·e^{−(min(ρ, w₂−ρ) − o(1))S} primes.
- n: n ≤ Xx/(u q₁ ∏r) < Xx/(uQ∏R) = Y_u. n | a, so by (B) n = e·s with s e^{(β+ε)S}-smooth and e | P₁(a)P₂(a) with e's
  primes in (e^{(β+ε)S}, 2e^{10S}). Lemma 4(b) (t = β+ε, j = 3, λ = 1) gives #n ≤ Y_u e^{−(1/(2(β+ε)) − o(1))S}.
- (u, q₁, n) determines (u, q₁, M, m₂), since M = n_{≤e^{w₁S}} by the gap w₁ < w₂.
- u: Σ_{u∼U} 1/u ≤ 1. v: Σ_{v∼V}(v^{−2} + v^{−1}e^{−2.66S}) ≤ 2e^{−δS} + e^{−2.66S}.

Product: #class ≤ Xx·e^{o(S)}·e^{−(1/(2(β+ε)) + min(ρ, w₂−ρ))S}·(e^{−δS} + e^{−2.66S}). This is exactly (5.6′.1)–(5.6′.2) and l. 739.
The derivation agrees with the text step for step.

## Items

**(a) Injectivity; every summed object determined. VERIFIED.**
- l. 685: a ↦ (u, q₁, M, m₂, r) is injective, since a is their product. v is a function of the cycle, so the outer v-sum is a
  partition, not a union bound.
- l. 697–700 (T4): M's primes are < e^{w₁S} (they lie in (q₁, e^{w₁S})). m₂'s primes are > e^{w₂S} (indeed > e^{(w₂+ε₁)S}).
  w₂ − w₁ = z₀ > ε₁ by I1. So (u, q₁, n) ↦ (u, q₁, M, m₂) is well defined, and the map tuple → (u, n, q₁) is injective. This
  is exactly what the first inequality at l. 718 needs.
- Every factor of the tuple is accounted for: u by Σ1/u, q₁ by the pin count, n by 𝒩(Y_u), r by Lemma 3, and v by the
  v-weights. q₁ is the one variable whose range depends on another (on M through I). It is handled pointwise in n, which is
  legitimate (see (c)).
- Cosmetic: l. 721's "Σ_M #{m₂ : M·m₂ ∈ 𝒩(Y_u)} ≤ #𝒩(Y_u)" should read "Σ over pairs (M, m₂) with P⁺(M) < e^{w₁S} < e^{w₂S} <
  P⁻(m₂) and M·m₂ ∈ 𝒩(Y_u) is ≤ #𝒩(Y_u)". As written, without the restriction, it is the false inequality that T4 warns about.
  The surrounding text makes the restriction clear, so this changes no bound.

**(b) The set 𝒩(Y_u), smoothness level, top primes, λ = 1. VERIFIED.**
- (T2), l. 692–693: a ≤ Xx by Lemma 1.0. q₁ > Q and r_i > R_i (boxes (Q, 2Q], (R_i, 2R_i]). So n < Y_u, and Y_u does not
  depend on q₁ or on M.
- (T3), l. 694–696: n | a is squarefree. (B) for a (α₃ ≤ β₃ < β + ε) puts every prime of n except P₁(a), P₂(a) below
  e^{(β+ε)S}. So e = n_{>e^{(β+ε)S}} has ≤ 2 < 3 primes, each in (e^{(β+ε)S}, 2e^{10S}) ⊂ (e^{tS}, 2e^{11S}] (non-H). This is
  exactly Lemma 4(b)'s set with t = β + ε ∈ [r₁, r₂ + ε] ⊂ [0.7543, 1.3258] (compact) and j = 3. M's primes (< e^{w₁S} <
  e^{(β+ε)S} by T, or simply because they are < e^{(β+ε)S}) sit in s. Nothing is lost.
- log Y_u, l. 722–724: the upper bound is L + log X. The lower bound is L − log u − log Q − Σlog R_i ≥ L − 2w₁S −
  k(10S + log 2). This holds since u, Q < e^{w₁S} (P1) and R_i < r_i < 2e^{10S}. So log Y_u = L + O(kS). With k = 26,602 fixed,
  the O-constant (about 10k) is a fixed constant, which is all Lemma 4 asks ("the O constant fixed"). I checked that this is
  harmless inside Lemma 4's proof: u_Ψ·log u_Ψ = (L − O(kS))/(tS)·(½log₂x + O(log₃x)) = S/(2t) − O(k·log₂x) + o(S), and
  k·log₂x = o(S) for fixed k. The loss is part of the x₀(k) already declared in §0/§2.3(5). Also w = e^{tS} ≥ (log Y_u)².
  λ = 1 is genuinely the case: the M-dependence is gone from Y_u.

**(c) The pin: uniformity in (u, n, v), and q₁ → Q in Y_u. VERIFIED (one clarification).**
- The interval from Lemma 1(iv) is I(u, M, v) = [(1 − 4XL/Z)/σ(v) − σ(u) − σ(M), 1/σ(v) − σ(u) − σ(M)). It is an explicit
  function of (u, M, v), with M = n_{≤e^{w₁S}}, so it is a fixed interval for each (u, n, v). Its length 4XL/(Zσ(v)) depends
  on v alone.
- l. 704–705 justify σ(v) ≥ 1/(2X) by Lemma 1(iii) at Z = e^{w₂S} ≥ 8XL. That is a statement about a cycle. It transfers to
  every (u, n) in the sum because σ(v) depends only on v, and every v with 𝒯(v) ≠ ∅ occurs in a cycle of the class with
  b_{≤e^{w₂S}} = v. For v with 𝒯(v) = ∅ there is nothing to count.
  *Clarification (optional), append to (T5) at l. 705:* "Since σ(v) depends only on v, and every v with 𝒯(v) ≠ ∅ is
  b_{≤e^{w₂S}} for some cycle of the class, the length bound holds for every (u, M), arising or not, once v has 𝒯(v) ≠ ∅;
  for v with 𝒯(v) = ∅ the summand in (5.6′.1) is 0."
- l. 710: 4Q²·8X²Le^{−w₂S} + 1 = Q(32X²LQe^{−w₂S} + 1/Q) is correct. With Q ≤ e^{ρS}: ≤ Q(e^{(ρ−w₂)S+o(S)} + e^{−ρS}).
- The direction is right: q₁ > Q makes Y_u an upper bound for n. That enlarges the n-set and is only an over-count. The
  coupling "q₁ depends on M" is absorbed because the q-count is bounded for each n separately, and the n-range no longer
  involves q₁.
- Boundary boxes (Q < e^{z₀S} < 2Q, so ρ = z₀ − O(1/S)) change min(ρ, w₂ − ρ) by o(1). §5.6 has the same convention.

**(d) Lemma 3 with modulus v². VERIFIED.**
- d = v is squarefree (v | b), v ≥ 2 (Lemma 1(i), P2), and v < e^{w₁S} by Lemma 6(i) with W_b (P1). So λ = w₁ ≤ 0.663 (or
  uniformly λ = 1.3256).
- (H1): r_i > e^{(w₂+ε₁)S}, so R_i ≥ r_i/2 > ½e^{(w₂+ε₁)S}. Also v·e^{z₀S} < e^{(w₁+z₀)S} = e^{w₂S}, so R_i > ½·v·e^{ε₁S}.
  (H2): R_i > ½e^{0.75S} ≥ ½e^{3ε₁S}. k = 26,602 ≥ 3.
- Coprimality: (r_i, v) = 1, since gcd(a, b) = 1. The r_i are distinct primes not dividing c = u q₁ M m₂ (they are taken
  out of a_>).
- The class C_v(c) is fixed by (v, u, q₁, M, m₂), all of which are held fixed in Step 0, and the text takes max_C anyway.
- No circularity: the pin on q₁ (Lemma 1 at Z = e^{w₂S}) involves only a_{≤Z} = u q₁ M and b_{≤Z} = v. The r_i are all
  > e^{(w₂+ε₁)S} > Z and do not enter it. The congruence constrains only r given the rest. The order is: r last (Lemma 3,
  uniform in C), then q₁ given (u, n, v), then n given u, then u, then v.
- (r₁ < … < r_k is dropped; Lemma 3 counts unordered tuples, which only over-counts.)

**(e) No saving counted twice; no free variable. VERIFIED.**
- The three savings come from three different variables: the pin min(ρ, w₂−ρ) from the q₁-count against its trivial Q, the
  cofactor 1/(2(β+ε)) from the n-count against its trivial Y_u, and min(δ, 2.66) from the r-count against ∏R/v (i.e. from
  the modulus).
- The congruence class's dependence on q₁, M, m₂ is not exploited (max over C). The pin's dependence on M is not exploited
  either (only its length is used).
- Every variable is counted: u (Σ1/u ≤ 1, no saving claimed), v, q₁, n (⊇ M, m₂), r. μ is dropped as a parameter, so there is
  no hidden M-sum.
- The bookkeeping check: Σ_v Σ_u Q e^{−pin}·Y_u e^{−cof}·∏R(v^{−2} + …) = Xx·e^{−pin−cof}·(Σ_u 1/u)·Σ_v(v^{−2} + …).
  Q and ∏R cancel exactly.

**(f) The final inequality. VERIFIED.**
- (P2) + (P1): γ + δ ≥ ρ − o(1) and γ + ρ ≤ w₁, so δ ≥ max(0, 2ρ − w₁) − o(1). Since 2ρ − w₁ < w₁ ≤ 0.663 < 2.66,
  min(δ, 2.66) ≥ max(0, 2ρ − w₁) − o(1) (l. 749).
- min_{ρ∈[z₀,w₁]}[min(ρ, w₂−ρ) + max(0, 2ρ − w₁)] = 3z₀ − w₁ = 3w₂ − 4w₁. I re-derived this: I2 gives z₀ > w₁/2, so both
  branches increase in ρ, the minimum is at z₀, and 3z₀ − w₁ ≤ 2z₀ iff z₀ ≤ w₁. If z₀ > w₁, III(c) is vacuous (l. 750).
- 1/(2(β+ε)) = 1/(2β) − ε/(2β(β+ε)) ≥ 1/(2β) − ε/(2β²), and 1/(2β) = c₀ − w₁ + ε₁ by the definition of w₁. Total:
  c₀ + (3w₂ − 5w₁) + (ε₁ − ε/(2β²)) − o(1) ≥ c₀ + 0.0764 − o(1), using rows I2 (≥ 0.0764) and E (8.79e−5 < 1e−4) only. Both
  are certified over the whole β-range [r₁ − ε, r₂], including the first band (l. 751–754). The 2.66 comes from K1. No
  uncertified number is used.

**(g) Uniformity and the union bound. VERIFIED.**
- Class parameters: band, U, V, Q, R₁..R_k, giving ≤ 5,716·(O(L))^{k+3} = e^{O(k·log L)} = e^{o(S)} for fixed k. That is a
  coarsening of §6's classes (μ and the e-choice are merged), so the bound covers each §6 III(c) class.
- The o(1)'s are uniform:
  - Lemma 4(b): t compact, λ = 1, O-constant depending only on k;
  - Lemma 3: η_{k,λ,ε₁} with λ ≤ 1.3256 fixed, uniform in d ≤ e^{λS}, C and P_i satisfying (H1)/(H2);
  - the pin count: uniform in (u, n, v) as in (c);
  - X, L, 32 and the factor 2 in 2e^{−δS}: all e^{o(S)}.
- One more remark: the last two §6 items (μ, and which of P₁, P₂ go into e) are simply summed inside 𝒩, which is harmless.

## Repair text (all optional, cosmetic)

1. l. 705, end of (T5): add the sentence quoted under (c).
2. l. 721: replace "Σ_M #{m₂ : M·m₂ ∈ 𝒩(Y_u)} ≤ #𝒩(Y_u)" with "the map (M, m₂) ↦ M·m₂ is injective on pairs with
   P⁺(M) < e^{w₁S} and P⁻(m₂) > e^{w₂S} (T4), so the number of such pairs with M·m₂ ∈ 𝒩(Y_u) is ≤ #𝒩(Y_u)".
3. l. 673–674: "ρ ∈ (z₀, w₁)" should be "ρ ∈ (z₀ − log 2/S, w₁)" for boxes straddling e^{z₀S}. This costs o(1) by continuity
   of the bracket in ρ, the same as in §5.6.

## Not checked

- §§1–5.6, §3's certificate and the §3 margins: taken as given, per instructions. I checked only that the hypotheses of the
  cited rows and lemmas are met at the points of use in §5.6′.
- The III(d) paragraph (l. 768–771): not refereed. A quick look found no obstruction. The supply primes of b lie above
  e^{z_cut S} = e^{(w₂+2ε₁)S}, so b's primes in (e^{w₂S}, e^{z_cut S}] fall into m₂ and still respect the gap. (P3′) divides
  by σ(u), which depends only on u. But it remains UNCHECKED, as the document says.
- Whether Lemma 4's stated uniformity "(the O constant fixed)" is meant to include constants of size about 10k: I verified
  directly that its proof tolerates any fixed constant (item (b)), so this is not a gap.
- No computation was run.
