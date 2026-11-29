# REVIEW2: second independent referee pass on BASE.md (Theorem W, c₀ = 1.04)

Independent referee report, 2026-11-28/29, on `BASE.md`. Script: `ineq_check.py` → `ineq_check.out`, written from scratch without
opening the other certificate code; exact rationals, a rigorous √51 enclosure, monotone interval bounds with bisection (1.3 s).
The view of every section was formed before the first review was read.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Overall verdict: VERIFIED WITH MINOR FIXES. Theorem W holds as stated, with c₀ = 1.04 and an o(1)

I re-derived every counting step and found no FATAL and no REPAIRABLE defect. Every finding below is COSMETIC: a wrong number on
the safe side, an inaccurate side remark, or wording. None of them changes a bound.

| § | section | verdict |
|---|---|---|
| 1.2 | set-up, size range (Lemma 1.0) | VERIFIED |
| 2.1 | Lemma 1 (near-miss, pin) | VERIFIED |
| 2.2 | Lemma 2 (spacing) | VERIFIED |
| 2.3 | Lemma 3 (from SUBEXP Lemma 3) and the choice of k | VERIFIED |
| 2.4 | Lemma 4 (Ψ on a compact λ-range) | VERIFIED (cosmetic C5) |
| 2.5 | Lemma 5 (M-sum) | VERIFIED |
| 2.6 | Lemma 6 (descent) | VERIFIED |
| 3 | parameters and inequalities | VERIFIED; independently re-certified (cosmetic C1–C3) |
| 4.1–4.2 | Step 1: Theorem V Cases 2, 2′, 3 and Case 1 at θ = c₀ | VERIFIED |
| 4.3 | Prop. F (forced supply, zero slack) | VERIFIED |
| 5.2 | IIa | VERIFIED |
| 5.3 | Σ₁, Σ₂ | VERIFIED |
| 5.4 | IIb-1 | VERIFIED |
| 5.5 | III(a); III(b), both proofs | VERIFIED (cosmetic C4) |
| 5.6 | III(c) | VERIFIED (cosmetic C6) |
| 5.7 | III(d) | VERIFIED |
| 6 | coverage, union bound | VERIFIED |
| 0, 7, 8 | claims and wording | cosmetic C7–C9 |

## Findings (all COSMETIC)

- **C1 (line 280).** The text gives "r₁ = 0.7542430…". The true root is r₁ = (26 − √51)/25 = 0.7543429; the number printed is
  r₁ − ε. The same slip recurs as "min β = 0.754243 … r₁" in row T (line 304), and the first referee has it too. Nothing depends on
  it, because the certified range [r₁ − ε, r₂] is correct.
- **C2 (lines 243, 305, 621, 687).** "θ₀ ≤ 0.878933, 1 − θ₀ ≥ 0.121" is a crude bound, max w₁/min β. The true maximum of
  θ₀ = w₁/β is (c₀ + ε₁)²/2 = 0.540904, reached at β = 1/(c₀ + ε₁), so 1 − θ₀ ≥ 0.459. The stated bound is valid but loose.
- **C3 (lines 298, 341).** Row IIb2 gives the margin of Σ₁ as "+0.000014", and line 341 lists Σ₁ as binding. By the definition of
  d_min, d_min + 1/(2w₁) − c₀ ≥ ε₁ = 10⁻⁴ pointwise; the 1.4·10⁻⁵ is a box-width artefact. Only IIa/IIb-1 (+1.21·10⁻⁵, exactly
  ε₁ − ε/(2β(β+ε))) and Prop. F (0) are tight.
- **C4 (lines 577–578).** The remark "in III(d) … a need not have k primes above any level ≥ v·e^{ε₁S}" is false. In all of III, a
  has ≥ k primes above e^{(w₂+ε₁)S} by the branch hypothesis, and v < e^{w₁S}. The real reason III(d) must count b is different:
  the pinned prime p₁ is a factor of b, so the pin saves nothing in a count of a. The proof is unaffected. Reword the remark.
- **C5 (line 220 and §2.4(b)).** "(O(1))^k factors of Lemma 4(b)": the factor is in fact e^H = O_{t₀}(1), independent of j = k.
  This is harmless.
- **C6 (line 641).** "including M = 1": M = 1 lies in no dyadic range (2^μ, 2^{μ+1}] with μ ≥ 0. Add the class M = 1 (Σ1/M = 1,
  θ = 0) explicitly. The bound is unchanged.
- **C7 (lines 30, 222, 801).** "As written the result is ineffective" misuses the term. Every input is effective, and x₀(k) is
  computable in principle but not computed. Say "not explicit / no x₀ computed". The claim that "x₀ is at least doubly
  exponential in k" (line 29) describes what this proof needs ((2τ(d))^k = e^{o(S)} needs k ≪ log S), not a proven lower bound.
  Phrase it that way.
- **C8 (§7.2, §2.1).** The literature statements (Kobayashi–Pollack–Pomerance Thm 7/Thm C, Pomerance 2015, Pollack 2610.05661) and
  "Lean-checked in the C62 core" were not checked in this pass (no web). The novelty wording is suitably hedged ("not found in the
  sources searched"), and I see no overclaim beyond C7.
- **C9 (line 385).** Band j = 0, [r₁ − ε, r₁), lies outside the open interval (r₁, r₂), so Case 1 already handles it. It is
  vacuous; it does no harm.

## Section notes (what I re-derived)

**§1.2.** N ≤ 2#𝒞 holds, since any n ≤ x lies in a cycle whose smaller member is ≤ x. The discarded b ≤ xe^{−2S} count at most
xe^{−2S}. Otherwise a = bσ(b) ∈ (b, Xb]. Both members are ≤ Xx ≤ x², so σ ≤ X(x²) ≪ log₃x and ω ≤ 2L. The corrections at lines
72–74 are right: the ratio of the members is σ(smaller) ∈ (1, X].

**§2.1 Lemma 1.** The identity δ₀ = A₂σ(b) + A₁B₂ holds, positivity holds, and the numerator a≤b≤ − a≤′b≤′ is a positive integer.
The upper bound is 2XL/Z + 2XL/Z. (i)–(iv) follow, with B₁ ≥ 1/(2X) from A₁B₁ ≥ ½ and A₁ ≤ X; the pin length is 4XL/(ZB₁).

**§2.3 Lemma 3.** Checked against SUBEXP Lemma 3 as quoted (`two-cycles/SUBEXP.md`, Lemma 3). The steps hold:
- Y = ⌊P^{1/2}⌋ satisfies Y·W_q(Y) ≤ P, by (H2).
- P_i/Y ≤ 2√2·P_i·e^{−1.5ε₁S}.
- W_q(q) = 2τ(d²)·d·(1 + 2log d) ≤ P_i·e^{−(ε₁−o(1))S}, by (H1).
- The two Parseval factors are ≤ 5P₁P₂/d, since P₁P₂ ≥ d²/4.

This gives (3.1). λ enters only through τ(d), τ(d²) = e^{O_λ(S/log S)}, so λ = 1.3256 is fine. Every (H1) gap is ≥ ε₁ exactly
(table at the end of `ineq_check.out`). Coprimality comes from gcd(a, b) = 1 in every application. The class C is C_d(cofactor),
which by SUBEXP Lemma 1 depends only on (cofactor, d). I re-derived SUBEXP Lemma 1 from a ≡ ℓb (mod ℓ²) and b′ = a.

The applications, each checked for (H1) and (H2), coprimality, and the class being fixed by the data:

| case | modulus | variables |
|---|---|---|
| IIa | d \| a, d ∈ W_a | b's supply above e^{z_cut S} |
| Σ₁ | d′ \| v \| b | k smallest mid primes of a |
| IIb-1 | d \| b, d ∈ W_b | a's primes above e^{(w₂+ε₁)S} |
| III(b) direct | u² | b's supply |
| III(b) swap | v² | a_> |
| III(c) | v² | a_> |
| III(d) | u² | b's supply |

k = 26,602 satisfies K1 ((k−2)ε₁ = 2.66 ≥ c₀) and K2 (kε₁ = 2.6602 > 2λ = 2.6511). The k-dependent factors (2τ)^k, (2L)^k and
(log₂x)^k are e^{o(S)} for fixed k.

**§2.4–2.6.**
- Lemma 4(a): u·log u = (λ/(2t) + o(1))S, uniformly on compact (t, λ) sets.
- Lemma 4(b) is SUBEXP Lemma 4's argument; log(y/e) = λL + O(jS).
- Lemma 5: the tail Σ_{j≥j₀} H₀^j/j! together with j₀|log θ| + j₀·log₃x = O(S·log₃x/log₂x) = o(S) gives the bound uniformly for
  μ ≤ 3L, and the small-j₀ case is o(S).
- Lemma 6: the descent ends at q < A, steps are ≤ B/A, and the first crossing lies in [A, B).

**§3.** My own certificate (`ineq_check.out`) proves the following over all β ∈ [r₁ − ε, r₂], with what the proof actually needs
(strict positivity) and separately with the document's stated margins:
- I1, I2 (3w₂ − 5w₁ ≥ 0.0764, pointwise minimum 0.076412 near β ≈ 0.993), I3a (≥ 0.0363), I3b (≥ 0.0941) and IIIb′ (≥ 0.2273).
- The III(c)/(d) exponent. I computed it directly from the piecewise-linear minimum over ρ ∈ [z₀, w₁], without the I4 = I2
  algebra: it is ≥ c₀ + 0.0764.
- The algebraic checks: IIa (ε₁ − ε/(2β(β+ε)) ≥ 1.21·10⁻⁵), the F identity, E, T, K1 and K2.
- z₀ < w₁ throughout (minimum gap 3.2·10⁻⁴ at the ends), so III(a), (c) and (d) are not vacuous, and the I4 = I2 reduction
  (lines 325–334) is right.

The three FAIL lines of the old certificate are irrelevant, as stated: the first band has z_cut = β; "forced" is a box-width
artefact of an exact identity; and d ≤ e^S is replaced by λ = 1.3256.

**§4.1–4.2.** The FREE Lemma F′, SMOOTH Lemma 2 and WINDOW Lemmas 4.1/4.2 windows allow any D₁ ≤ e^{11S}; I checked SMOOTH Lemma 2's statement
and FREE Lemma F′. With θ = 1.04 and M = 10:
- Case 2(i) saves min(θ, M − μ − θ) ≥ θ + η.
- Case 2(ii): Count 1 saves min(θ, 6.88), and Count 2 has μ − 3θ > 4.7 ≥ θ.
- Case 3 saves min(θ, 6.88).

In Case 1, ELEM Prop. 3.1 with γ = c₀ − s(t_b) has three exponents that are ≥ c₀ iff t_b/2 + 1/(2t_b) ≥ c₀, using
y₁ + y₂ − t_a ≥ t_b. T3 handles t_b ≤ 1/(2c₀). The remaining β₃ ∈ (r₁, r₂) are exactly the bands. (B) follows from α₃ ≤ β₃.

**§4.3 Prop. F.** In ELEM Prop. 3.1's proof, for each m the union over all d ∈ (D₁, D₂] (with d | a\* supplied by F\*) of the
Lemma 1 counts is bounded by 2τ\*(D₂ + 4√2·P₁P₂^{1/2}(1 + log D₂) + 2P₁P₂/D₁). This does not depend on m (ELEM lines 94–100, ELEM
REVIEW (iv)), so the m-set can be restricted. In this class, m ≤ W has P⁺(m) ≤ 2P₃ and fewer than k primes in
(e^{z_cut S}, 2P₃]. Lemma 4(b) with t = z_cut, λ = 1 and j = k gives #m ≤ W·e^{−(1/(2z_cut) − o(1))S}.

With γ = β/2 and 1/(2z_cut) = c₀ − β/2, the exponents are:
- window: c₀ exactly;
- P₂^{1/2} term: (2c₀ − β)/2 + y₂/2 ≥ c₀ − o(1), since y₂ ≥ t_b ≥ β − log2/S;
- window top: 1/z_cut − c₀ + y₁ + y₂ − t_a ≥ c₀ − o(1).

All the losses are e^{o(S)} and uniform: τ\* at moduli e^{O(S)}, 1 + log D₂, X, e^H, the Lemma 4 o(1) on a finite set of
z_cut values, and the e^{o(S)} classes. So the bound is x·e^{−c₀S+o(S)}, which is exactly what Theorem W asserts. Zero slack is
legitimate.

**§5.2–5.4.**
- IIa: the cofactor is e·s with e | P₁(b)P₂(b), and the union over d ∈ W_a gives w₁ + 1/(2(β+ε)) > c₀.
- Σ: u < e^{w₁S}. ω(mid) → ∞ from log mid ≥ L − O(kS). Then u < e^{(w₁−z₀)S}.
- Σ₁: the variables are mid primes ≥ ½e^{z₀S}, and the cofactor is w₁-smooth apart from < k big primes, which gives
  d_min + 1/(2w₁) ≥ c₀ + ε₁.
- Σ₂: v's primes are < A ≤ B/A by I3a, so v < A. Lemma 1 at e^{(z₀−ε₁)S} (a≤ | u, b≤ = v, a_> > 1) contradicts I3b. Σ₂ is empty.
- IIb-1 is symmetric.

**§5.5.**
- III(a): uv < e^{2(w₁−z₀)S} contradicts Lemma 1 at e^{z₀S} by I2. III(a) is empty.
- III(b), direct proof: the parametrisation is b = v·m·r₁⋯r_k. The sum runs over u (a union bound; u is a function of the cycle),
  with σ(v) ∈ J(u) by Lemma 2(b), m counted by Lemma 4, and r counted by Lemma 3 mod u². No freedom is used twice. The two V/U
  ranges give min(w₂, 2z₀) + 1/(2(β+ε)).
- III(b), swap: valid. a_>'s ≥ k primes above e^{(w₂+ε₁)S} are given by the III branch hypothesis, and they are > v·e^{ε₁S}. The
  cofactor u·(rest of a_>) is (β+ε)-smooth apart from P₁(a), P₂(a), by (B). The pin is on σ(u) given v. On U ≤ V this gives
  w₂ + 1/(2(β+ε)).

**§5.6 III(c), full parametrisation.** a = u·q₁·M·m₂·r₁⋯r_k, with v = b_{≤e^{z₀S}} as an external union variable. The pieces:
- At Z = q₁ − 1: a≤ = u (q₁ is a's smallest prime above e^{z₀S}) and b≤ = v (b has no prime in (e^{z₀S}, e^{w₂S}] ⊃ (e^{z₀S}, q₁)).
- At Z = e^{w₂S}: a≤ = u·q₁·M (no prime of a in W_a ⊃ [e^{w₁S}, e^{w₂S}]) and b≤ = v. The pin is on 1/q₁ given (u, M, v), length
  ≤ 8X²L·e^{−w₂S}. Lemma 2(c) gives Σ1/q₁ ≤ e^{−min(ρ, w₂−ρ)S+o(S)}.
- Lemma 5 for M, with primes in (e^{z₀S}, e^{w₁S}).
- m₂ by Lemma 4(b) at λ = 1 − θ ∈ [0.459, 1] when θ < θ₀, and trivially when θ ≥ θ₀.
- r by Lemma 3 mod v², with class C_v(u·q₁·M·m₂).
- Σ_v v^{−2} ≤ e^{−δS}, and Σ_u 1/u ≤ 1 (no saving from u).

Each freedom is used once: u is free, q₁ pinned, M summed, m₂ smooth, r congruent, and v a union. Dropping q₁ < P⁻(M) only
over-counts. Descent gives γ + ρ ≤ w₁ and the first cutoff gives γ + δ ≥ ρ, so δ ≥ 2ρ − w₁. E(θ) ≥ 1/(2(β+ε)) on both sides of
θ₀ = w₁/β, because w₁ < β. Total: ≥ c₀ + (3w₂ − 5w₁) + ε₁ − ε/(2β²) ≥ c₀ + 0.0764, re-certified.

**§5.7 III(d), proved in its own right.** b = v·p₁·M_b·m₂·r₁⋯r_k, with u as the union variable. The pieces:
- At Z = p₁ − 1: b≤ = v and a≤ = u (a has no prime in (e^{z₀S}, e^{(w₂+ε₁)S}]).
- At e^{w₂S}: a≤ = u and b≤ = v·p₁·M_b. The pin is on 1/p₁ given (v, M_b, u).
- The variables are b's supply above e^{z_cut S} > u·e^{ε₁S}, disjoint from p₁ and M_b.
- Modulus u², class C_u(v·p₁·M_b·m₂).
- Σ_u u^{−2} ≤ e^{−γS}, with γ ≥ 2ρ − w₁, and the same θ-split.

Same total. VERIFIED.

**§6.** Within III, "a prime in (e^{z₀S}, e^{w₁S})" is equivalent to "a prime in (e^{z₀S}, e^{w₂S}]", because of the windows; so
the four subcases are exhaustive. The tree H / Case 1 / F / IIa / Σ₁ / Σ₂ / IIb-1 / III(a–d) is exhaustive. There are e^{o(S)}
classes, each bounded uniformly by x·e^{−(c₀−o(1))S}, and N ≤ 2#𝒞 gives Theorem W.

## Not checked
- The cited refereed inputs were taken as given (SUBEXP Lemma 3's large-q₁ branch, Estermann, [Ψ], LATTICE Lemma F\*, ELEM Lemma 1); I only
  checked that their hypotheses are met.
- The literature and novelty comparisons, and the Lean check of C62.
