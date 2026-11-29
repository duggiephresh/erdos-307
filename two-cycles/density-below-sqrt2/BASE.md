# BASE: Theorem W, 2-cycles of the arithmetic derivative number ≤ x·exp(−(1.04 + o(1))·√(log x·log log x))

Status: REFEREED in this form. Second referee (2026-11-29, `../../reviews/two-cycles-density-below-sqrt2/base-pass2/REVIEW.md`):
verified with minor fixes, all applied (see the closing section). §5.6′ refereed separately (`base-pass3/REVIEW.md`). An earlier draft
of the argument (with constant 1.04) was refereed first (`base-pass1/REVIEW.md`, verdict REPAIRABLE); its three repairs are
incorporated here. Three points of a follow-up note on that draft are checked and adopted below: the θ-split in III(c)/(d) (§5.6),
the III(b) swap (§5.5, as the alternative proof), and Inequality 4 written algebraically (§3); its other claims are not used.
Helper scripts: `certify_ineq.py` (the first referee's exact certificate, re-run with its code unchanged) → `certify_ineq.out`;
`check_extra.py` → `check_extra.out` (exact checks of the side conditions this write-up adds).

---

## 0. Statement

Notation. L = log x, log₂ = log log (never base 2), log₃ = log log log, **S = √(L·log₂x)**. N(x) = #{a ≤ x : a″ = a ≠ a′}, with ′ the
arithmetic derivative. For squarefree n, σ(n) = Σ_{ℓ|n} 1/ℓ, so n′ = n·σ(n) and σ(n) = n′/n. P⁺(n) is the largest prime factor,
ω(n) the number of prime factors, τ the divisor function, Ψ(y,w) = #{n ≤ y : P⁺(n) ≤ w}. A bound x·e^{−(v+o(1))S} is called a
**saving v**. For a cutoff Z and squarefree n: n_{≤Z} is the product of the primes of n that are ≤ Z, and n_{>Z} = n/n_{≤Z}.

> **Theorem W.** With c₀ = 1.04,
> N(x) ≤ x·exp(−(c₀ + o(1))·√(log x·log₂x))  as x → ∞.
> That is: for every η > 0 there is x₀(η) with N(x) ≤ x·exp(−(1.04 − η)S) for x ≥ x₀(η).

- The constant is **exactly** 1.04, with an o(1). It is not "every c < 1.04". One case, the forced-supply count (§4.3), saves exactly
  c₀ + o(1), and every other case saves strictly more. The o(1) absorbs factors e^{o(S)}, and Theorem W allows exactly that.
- **Asymptotic only.** The proof uses k = 26,602 auxiliary prime variables (§2.3), so k-dependent factors (2τ(d))^k, (2L)^k, e^H
  (Lemma 4(b), independent of k) appear. These are e^{o(S)} only for x ≥ x₀(k). What this proof needs is (2τ(d))^k = e^{o(S)}, i.e. k ≪ log S, so x₀ must be large in k
  (about doubly exponential); this is what the argument requires, not a proven lower bound on x₀. No x₀ is computed. Every
  input is effective, but **as written the result is not explicit (every input is effective; no x₀ is computed)**, like C72/C73 and Theorem V.
- The shape √(log x·log₂x) is unchanged. Only the constant passes 1, against Theorem V's every-θ < 1 (C75).

Section map:
- §1: set-up and the inputs cited.
- §2: the lemmas.
- §3: parameters and inequalities, with the certificate.
- §4: Step 1, i.e. Theorem V at θ = c₀, the bands and the forced supply.
- §5: Step 2, every case.
- §6: coverage and the union bound.
- §7: inputs, status and novelty.
- §8: what this is and is not.

---

## 1. Set-up

### 1.1 Facts about 2-cycles (WINDOW Lemma 1.1, refereed; from Ufnarovski–Åhlander Thms 4–5)
If n″ = n ≠ n′, then {n, n′} is a 2-cycle {a, b} with the following properties:
- a and b are squarefree, and gcd(a, b) = 1;
- σ(a)·σ(b) = 1;
- a = b′ = b·σ(b) and b = a′ = a·σ(a);
- exactly the smaller member has σ > 1;
- neither member is prime.

### 1.2 The size range: what is true and what is needed
Let 𝒞(x) be the set of cycles {b < a} with b ≤ x. Then N(x) ≤ 2#𝒞(x) (WINDOW §4).

Put X := X(x²) = Σ_{i≤k(x²)} 1/p_i, where k(y) = max{j : p₁⋯p_j ≤ y}. Then σ(n) ≤ X for every squarefree n ≤ x², and X ≪ log₃x by
Mertens (WINDOW §6.1 and its errata). Also ω(n) ≤ log n/log 2 ≤ 2L for n ≤ x².

**Lemma 1.0 (size range).** For x large:
#𝒞(x) ≤ x·e^{−2S} + #𝒞*(x), where 𝒞*(x) = {cycles in 𝒞(x) : b > x·e^{−2S}}.
Every cycle in 𝒞*(x) has **both** members in (x·e^{−2S}, X·x]. Hence
(S1) log n ∈ [L − 2S, L + log X] for both members n, i.e. log n = L + O(S);
(S2) σ(n) ≤ X = e^{o(S)} and ω(n) ≤ 2L for both members.

*Proof.* At most x·e^{−2S} cycles have b ≤ x·e^{−2S}, because the cycle is determined by b. Otherwise b ∈ (xe^{−2S}, x] and
a = b·σ(b) ∈ (b, X·b], since σ(b) ∈ (1, X]. □

*Corrections to earlier statements.*
- The draft's set-up "a, b ∈ (xe^{−2S}, x]" is false only by the factor X on the larger member.
- The referee's remark that the ratio of the members "can be as small as e^{−10S}" is also not right. The ratio of the members is
  exactly σ(smaller) ∈ (1, X], because σ(a)σ(b) = 1. That gives the lower bound 1/σ(a) ≥ 1/X, not 1/P₁.
- Neither error matters. Everything below uses only (S1) and (S2).

Since 2 > c₀, the discarded part is negligible. From now on, all cycles are in 𝒞*(x).

### 1.3 Labelling
Each member n has primes P₁(n) > P₂(n) > P₃(n) > … with levels log P_i(n)/S. A member is **H** if P₁(n) ≥ e^{10S}, and **non-H**
otherwise. A non-H member has ω(n) ≥ (L − 2S)/(10S + 1) → ∞ by (S1), so it has at least 3 primes.

When both members are non-H, the member with the larger (≥) third-prime level is called **b**, and the other **a**. Write
β_i = log P_i(b)/S and α_i = log P_i(a)/S, so **α₃ ≤ β₃**. This labelling is unrelated to which member is smaller. Every count
below is a count of one member, which determines the cycle, and that member is ≤ X·x.

### 1.4 Cited inputs (not re-proved; status in §7)
- **[UÅ/WINDOW]** WINDOW Lemmas 1.1 and 2.1, Prop. 3.1, §4 and §6.1.
- **[V]** Theorem V and its proof (ELEM §3–4 = C75), refereed VERIFIED (`../../reviews/two-cycles-elementary-one/REVIEW.md`), with its inputs:
  - FREE Lemma F/F′;
  - LATTICE Lemma A and F\*;
  - WINDOW Lemmas 4.1 and 4.2;
  - SMOOTH Lemma 2;
  - ELEM Lemma 1 and Prop. 3.1.
- **[SUBEXP]** SUBEXP Lemmas 1–4 (`../SUBEXP.md`, C61, refereed in two passes: `../../reviews/two-cycles-subexp/REVIEW.md`).
- **[E]** Estermann: |K(u,v;q)| ≤ τ(q)·q^{1/2}·gcd(u,v,q)^{1/2}. This enters only through SUBEXP Lemma 2.
- **[Ψ]** Ψ(y,w) ≤ y·exp(−(1+o(1))·u·log u), with u = log y/log w, uniformly for w ≥ (log y)^{2} as u → ∞
  (Canfield–Erdős–Pomerance; the upper bound alone is Rankin's method). SMOOTH Lemma 0 is its consequence at log y = L + O(S).
- **Mertens:** Σ_{p≤t} 1/p = log₂t + B + O(1/log t).

---

## 2. Lemmas

### 2.1 Lemma 1 (archimedean near-miss; joint lower bound for the smooth parts)

**Lemma 1.** Let {a, b} be a cycle in 𝒞*(x), and Z > 4XL. Write A₁ = σ(a_{≤Z}) and B₁ = σ(b_{≤Z}). Suppose a_{>Z} > 1 or
b_{>Z} > 1. Then:

  δ₀ := 1 − A₁B₁ satisfies  1/(a_{≤Z}·b_{≤Z}) ≤ δ₀ ≤ 4XL/Z.   (1.1)

Consequently:
(i) a_{≤Z} > 1 and b_{≤Z} > 1;
(ii) a_{≤Z}·b_{≤Z} ≥ Z/(4XL);
(iii) if Z ≥ 8XL, then A₁ ≥ 1/(2X) and B₁ ≥ 1/(2X).
(iv) **Pin.** Fix all of a_{≤Z} except one prime factor q, and fix b_{≤Z}. Then 1/q lies in an interval of length at most
4XL/(Z·B₁) ≤ 8X²L/Z. Likewise, fixing a_{≤Z}, σ(b_{≤Z}) lies in an interval of length at most 8X²L/Z.

*Proof.*
1. **The identity.** σ is additive over coprime squarefree factors, and σ(a)σ(b) = 1. Write A₂ = σ(a_{>Z}) and B₂ = σ(b_{>Z}). Then
   δ₀ = σ(a)σ(b) − A₁B₁ = A₂·σ(b) + A₁·B₂.
2. **Positivity.** If a_{>Z} > 1, the first term is > 0. If a_{>Z} = 1 and b_{>Z} > 1, then A₁ = σ(a) > 0 (as a > 1) and B₂ > 0.
   So δ₀ > 0.
3. **The denominator.** σ(s) = s′/s for squarefree s (and σ(1) = 0/1). So
   δ₀ = (a_≤b_≤ − a_≤′b_≤′)/(a_≤b_≤),
   and the numerator is a positive integer. Hence δ₀ ≥ 1/(a_≤b_≤).
4. **Upper bound.** A₂ ≤ ω(a)/Z ≤ 2L/Z and B₂ ≤ 2L/Z. Also σ(b) ≤ X and A₁ ≤ σ(a) ≤ X. So δ₀ ≤ 4XL/Z.
5. **(i).** If a_≤ = 1, then A₁ = 0 and δ₀ = 1 > 4XL/Z, a contradiction. The case b_≤ = 1 is the same.
6. **(ii)** follows from (1.1).
7. **(iii).** A₁B₁ = 1 − δ₀ ≥ 1/2 and B₁ ≤ X.
8. **(iv).** A₁B₁ ∈ [1 − 4XL/Z, 1), and A₁ is affine in 1/q with slope 1 once the rest is fixed. Divide by B₁ ≥ 1/(2X).
   The second statement is the same with the roles exchanged. □

*Edge cases.* a_≤ = 1 or b_≤ = 1 cannot occur (step 5). This is WINDOW Prop. 3.1's edge-case paragraph, at an arbitrary cutoff.

*Constants.* The draft had 3·L·log₂x/Z. The constant 4XL/Z here is sharper (X ≪ log₃x) and fully explicit.

*Relation to the literature and to earlier results.*
- Lemma 1 is WINDOW Prop. 3.1's core inequality (refereed; Lean-checked in the C62 core, a statement not re-checked by the second
  referee), stated at a free cutoff Z.
- Combining it with Lemma 2 into a count of the small parts is the new ingredient (§7.2).
- **Closest precedent** (literature statement, not re-checked by the second referee): Kobayashi–Pollack–Pomerance, *On the distribution of sociable numbers*, J. Number Theory 129 (2009). Their
  Theorem 7 uses the B-smooth parts of n and s(n) to pin a ratio along a cycle. They then count through Erdős's short-interval
  theorem (their Theorem C). They have no positive-rational denominator bound like (1.1) and no 1/(n₁n₂) spacing step.

### 2.2 Lemma 2 (injectivity and spacing of n ↦ σ(n) = n′/n on squarefree n)

**Lemma 2.**
(a) For squarefree n ≥ 2, gcd(n′, n) = 1. So σ(n) = n′/n is in lowest terms with denominator n, and n ↦ σ(n) is injective on
squarefree n ≥ 1 (σ(1) = 0, and σ(n) > 0 for n ≥ 2).
(b) For distinct squarefree n₁, n₂ ∈ [B, 2B]: |σ(n₁) − σ(n₂)| ≥ 1/(n₁n₂) ≥ 1/(4B²).
So an interval of length δ contains σ(n) for at most 4B²δ + 1 squarefree n ∈ [B, 2B].
(c) For primes q ∈ [Q, 2Q], the numbers 1/q are pairwise ≥ 1/(4Q²) apart. So an interval of length δ contains 1/q for at most
4Q²δ + 1 of them, and Σ_{q ∈ [Q,2Q], 1/q ∈ I} 1/q ≤ (4Q²|I| + 1)/Q = 4Q|I| + 1/Q.

*Proof.*
- (a) For ℓ | n: n′ = Σ_{p|n} n/p ≡ n/ℓ ≢ 0 (mod ℓ).
- (b) σ(n₁) − σ(n₂) = (n₁′n₂ − n₂′n₁)/(n₁n₂). By (a) the numerator is a nonzero integer, since the two fractions are distinct reduced
  fractions with distinct denominators. Points that are pairwise ≥ s apart in an interval of length δ number at most δ/s + 1.
- (c) is the same argument for 1/q. □

### 2.3 Lemma 3 (composite Estermann strictly above √q), and the choice of k. REPAIR (1)

**The congruence (SUBEXP Lemma 1, refereed, quoted exactly).** Let {a, b} be a 2-cycle.
- For every prime ℓ | a, σ(b) ≡ ℓ (mod ℓ²).
- Consequently: let d | a be squarefree, and write b = c·r₁⋯r_k with distinct primes r_i ∤ c. Then gcd(d, c·r₁⋯r_k) = 1 and
  Σ_i r̄_i ≡ C_d(c) (mod d²). Here C_d(c) is the CRT class with C_d(c) ≡ ℓ − σ(c) (mod ℓ²) for all ℓ | d. It depends only on (c, d).
- The same holds with a and b exchanged.

*The draft's form.* For squarefree d | a we have d/d′ ≡ ℓ (mod ℓ²) for every ℓ | d. Indeed, with d = ℓe:
d/d′ = ℓe/(e + ℓe′) ≡ ℓ (mod ℓ²). So the draft's "b′/b ≡ d/d′ (mod d²)" is SUBEXP Lemma 1. The draft's peeled form
"Σ P̄_i ≡ d/d′ − m′/m (mod d²)" is the consequence above. The first referee verified both (first review, §5).

**The count (SUBEXP Lemma 3, refereed, quoted exactly).** Let k ≥ 2, d ≥ 1 squarefree, q = d², C mod q, integers P_i ≥ 1,
I_i = (P_i, 2P_i], and
M_d(C; P) = #{(n_i) : n_i ∈ I_i, (n_i, d) = 1, Σ n̄_i ≡ C (mod q)}.
Put W_q(t) = 2τ(q)·t^{1/2}·(1 + log t). If Y ≥ 1 satisfies Y·W_q(Y) ≤ min P_i, then
M ≤ c_k(d)·(2τ(d))^k·∏P_i/d² + τ(d)^{k−2}·∏_{i≥3}(P_i/Y + W_q(q))·(√P₁ + P₁/d)(√P₂ + P₂/d),
where c_k(d) ≤ ζ(2) for k ≥ 3. The n_i need not be prime.

The proof is orthogonality, completion, Estermann [E] on the frequencies with q₁ > Y, and Parseval on two variables. Its
coprimality handling is Möbius over the part of d coprime to q₁. The main term is c_{q₁}(unit) = μ(q₁).

**Lemma 3 (the form used here).** Fix λ > 0, ε₁ ∈ (0, 1) and an integer k ≥ 3. There is η(x) = η_{k,λ,ε₁}(x) → 0 with the following
property, for all large x. For every squarefree d ≤ e^{λS}, every C mod d², and all integers P_i with

  (H1) P_i ≥ ½·d·e^{ε₁S}  and  (H2) P_i ≥ ½·e^{3ε₁S},

we have
  M_d(C; P₁, …, P_k) ≤ e^{η(x)S}·∏P_i·( d^{−2} + d^{−1}·e^{−(k−2)ε₁S} ).   (3.1)

*Proof from SUBEXP Lemma 3.* Let P = min P_i and Y = ⌊P^{1/2}⌋.
1. **Size of the arithmetic factors.** log d ≤ λS gives ω(d) ≤ 2λS/log S for large x. So τ(d), τ(d²) = 3^{ω(d)} and
   1 + log d² are all ≤ e^{O_λ(S/log S)} = e^{o(S)}.
2. **SUBEXP's condition.** Y·W_q(Y) ≤ 2τ(q)·P^{3/4}·(1 + L) ≤ P, because P^{1/4} ≥ ½e^{(3/4)ε₁S} beats 2τ(q)(1 + L) = e^{o(S)}.
3. **Main term.** ζ(2)·(2τ(d))^k·∏P_i/d² = e^{o(S)}·∏P_i/d², for fixed k.
4. **Error, variables i ≥ 3.** P_i/Y ≤ 2P_i·P^{−1/2} ≤ 4P_i·e^{−1.5ε₁S} by (H2). Also
   W_q(q) = 2τ(d²)·d·(1 + 2log d) ≤ P_i·e^{−(ε₁−o(1))S} by (H1).
   So each factor with i ≥ 3 is ≤ P_i·e^{−(ε₁−o(1))S}.
5. **Error, the two Parseval variables.**
   (√P₁ + P₁/d)(√P₂ + P₂/d) = P₁P₂·(P₁^{−1/2} + d^{−1})(P₂^{−1/2} + d^{−1}).
   Since P₁P₂ ≥ d²/4 and P_i ≥ 1, this is ≤ P₁P₂·(2/d + 2/d + 1/d²) ≤ 5·P₁P₂/d.
6. **Total error.** ≤ e^{o(S)}·∏P_i·e^{−(k−2)(ε₁−o(1))S}/d. Since k is fixed, (k−2)·o(1)·S = o(S). □

**Which inequality fixes k (repair (1), re-derived).**
1. **The modulus range.** The largest modulus is in IIa (§5.2): d ≤ e^{(w₂+ε₁)S}. Here w₂ + ε₁ ≤ w₂,max + ε₁ = r₂ − ε₁ = 1.3255571
   (`check_extra.out`). So λ = 1.3256, not the draft's 1 ("d ≤ e^S"). In (3.1), λ enters only through e^{η(x)S}.
2. **What the cases need.** Every case sums (3.1) over the modulus d (or over u or v), with weights Σ d^{−1} ≤ 1 + λS. So the error
   part of every count is ≤ x·e^{−((k−2)ε₁ − o(1))S}. That is a saving of (k−2)ε₁ even before any cofactor saving.
   **The inequality that fixes k in this write-up is therefore (k − 2)·ε₁ ≥ c₀**, i.e. k ≥ 10,402 at ε₁ = 10⁻⁴.
3. **The referee's version.** The draft's own Lemma 3 completes all k variables with Estermann and uses no Parseval. Its all-error
   term is ≤ (main term)·d²·e^{−kε₁S}, which needs **kε₁ > 2(w₂,max + ε₁) = 2.6511143**, i.e. k ≥ 26,512 exactly. The referee's
   rounded formula ⌈2.66/ε₁⌉ + 2 gives 26,602.
4. **The choice.** **We take k = 26,602.** It satisfies both inequalities: (k−2)ε₁ = 2.66 ≥ 1.04, and kε₁ = 2.6602 > 2.6511.
   So the proof stands whichever version of the lemma a reader prefers (`check_extra.out`, lines 1–3).
5. **Uniformity in k.** For fixed k, the following are all e^{o(S)}:
   - (2τ(d))^k = e^{O(kS/log S)};
   - τ(d)^{O(1)} and τ(d²)^{O(1)};
   - the draft's (log₂x)^k = e^{k·log₃x};
   - the (2L)^k dyadic boxes of the variables;
   - the factor e^H = O_{t₀}(1) of Lemma 4(b) below (independent of j = k).

   The price is x ≥ x₀(k). This is why the theorem is not explicit (§0): no x₀ is computed.

### 2.4 Lemma 4 (smooth cofactors; the uniformity range of the Ψ bound)

**Lemma 4.** Fix 0 < t₀ < t₁, λ₀ ∈ (0, 1] and an integer j ≥ 0. Uniformly for t ∈ [t₀, t₁], λ ∈ [λ₀, 1], and y with
log y = λL + O(S) (the O constant fixed):
(a) Ψ(y, e^{tS}) ≤ y·exp(−(λ/(2t) − o(1))·S).
(b) Let n ≤ y be such that n = e·s, where s is e^{tS}-smooth and e has fewer than j prime factors, all in (e^{tS}, 2e^{11S}]. The
number of such n is ≤ y·exp(−(λ/(2t) − o(1))·S).

*Proof.*
- (a) This is SMOOTH Lemma 0's proof with λ inserted. We have w = e^{tS} ≥ (log y)², and
  u = log y/log w = (λ/t)·√(L/log₂x)·(1 + O(S/L)) → ∞. Also log u = ½log₂x + O(log₃x) + O_{λ₀,t₀,t₁}(1), uniformly. So
  u·log u = (λ/(2t) + o(1))·S. Apply [Ψ].
  (SMOOTH Lemma 0 itself is the case λ = 1. **Its stated range log y = L + O(S) does not cover λ < 1.** The extension to a fixed
  compact λ-range is immediate, as shown. For λ → 0 no such bound is claimed; see §5.6.)
- (b) This is SUBEXP Lemma 4's argument. Write n = e·s. For each e we have log(y/e) = λL + O(jS), and (a) gives at most
  (y/e)·e^{−(λ/(2t)−o(1))S} values of s. The sum Σ_e 1/e over squarefree e with < j primes in (e^{tS}, 2e^{11S}] is at most
  Σ_{i<j} H^i/i!, where H = Σ_{e^{tS}<p≤2e^{11S}} 1/p = log(11/t) + o(1) by Mertens. That is ≤ e^{H} = O_{t₀}(1). □

In the applications, j ≤ k is fixed, the smoothness level t is one of β + ε, w₁, z_cut ∈ [0.37, 1.33], and λ = 1, except in
§5.6, where λ ∈ [1 − θ₀, 1] with 1 − θ₀ ≥ 0.459 (the true maximum of θ₀ = w₁/β is (c₀ + ε₁)²/2 = 0.5409, at β = 1/(c₀ + ε₁); the cruder bound θ₀ ≤ 0.878933 = max w₁/min β in `check_extra.out` is valid but loose and gives only 1 − θ₀ ≥ 0.121).

### 2.5 Lemma 5 (the M-sum)

**Lemma 5.** Fix 0 < z < w. For an integer μ ≥ 0 put θ = μ·log 2/L. Then, uniformly in μ ≤ 3L,

  Σ{ 1/M : M squarefree, all primes of M in (e^{zS}, e^{wS}], M ∈ (2^μ, 2^{μ+1}] } ≤ exp(−(θ/(2w) − o(1))·S).

*Proof.*
1. **Many primes.** Such an M has ω(M) ≥ j₀ := ⌈μ·log 2/(wS)⌉ = ⌈θL/(wS)⌉.
2. **The prime sum.** Put H = Σ_{e^{zS}<p≤e^{wS}} 1/p = log(w/z) + o(1) ≤ H₀ := |log(w/z)| + 1.
3. **Expansion.** Expanding over the primes of M gives Σ 1/M ≤ Σ_{j≥j₀} H₀^j/j!.
4. **Small j₀.** If j₀ < 2H₀, the sum is ≤ e^{H₀} = O(1). In that case θ ≤ 2H₀·w·S/L, so θS/(2w) ≤ H₀·S²/L = H₀·log₂x = o(S).
5. **Large j₀.** If j₀ ≥ 2H₀, the tail is ≤ 2H₀^{j₀}/j₀! ≤ 2·exp(−j₀·log(j₀/(eH₀))). Here
   log j₀ ≥ log θ + log(L/S) − log w = log θ + ½log₂x − ½log₃x − log w.
   So j₀·log(j₀/(eH₀)) ≥ j₀·½log₂x − j₀·(|log θ| + O(log₃x)). Now:
   - j₀·½log₂x ≥ θL·log₂x/(2wS) = θS/(2w);
   - j₀·|log θ| ≤ (L/(wS) + 1)·sup_{θ≤3} θ|log θ| + … = O(S/log₂x) = o(S);
   - j₀·log₃x = O(S·log₃x/log₂x) = o(S). □

### 2.6 Lemma 6 (descent: a divisor-free window bounds the small part)

**Lemma 6.** Let n be squarefree and 1 ≤ A < B, and suppose n has no divisor in [A, B).
(i) If s | n and every prime of s is ≤ B/A, then s < A.
(ii) If moreover q | n is a prime with q < A and q ∤ s, then s·q < A.

*Proof.* Statement (i) is (ii) with q = 1. Suppose s·q ≥ A. Remove the primes of s one at a time:
t₀ = sq > t₁ > … > t_m = q < A. Let i be the first index with t_i < A. Then t_{i−1} ≥ A and t_{i−1} = t_i·p < A·(B/A) = B, so
t_{i−1} ∈ [A, B) is a divisor of n. Contradiction. □

This is WINDOW Lemma 2.1 in the form the cases need. It is the referee's "greedy" and "descent" (first review, §6).

---

## 3. Parameters and the inequalities

Constants: c₀ = 1.04 = 26/25, ε = 10⁻⁴ (band width), ε₁ = 10⁻⁴, k = 26,602.
r₁ < r₂ are the roots of t² − 2c₀t + 1 = 0, i.e. of t/2 + 1/(2t) = c₀: r₁ = (26 − √51)/25 = 0.7543429… (the value 0.7542430 is r₁ − ε), r₂ = 1.3256570….
β is the lower end of a band [β, β + ε). It ranges over [r₁ − ε, r₂].
- z_cut = min(β, 1/(2c₀ − β)). This equals 1/(2c₀ − β) on [r₁, r₂], since 1/(2c₀ − t) = t at both roots.
- w₂ = z_cut − 2ε₁.
- w₁ = c₀ − 1/(2β) + ε₁.
- z₀ = w₂ − w₁.
- d_min = max(ε₁, c₀ − 1/(2w₁) + ε₁).

**The inequalities used** (each referenced where it is used):

| # | inequality | used in | certified min margin |
|---|---|---|---|
| I1 | z₀ > ε₁ (window W_b non-empty; Lemma 6 ratios) | §5 | +0.360641 |
| I2 | **3w₂ − 5w₁ ≥ 0.0764** (= z₀ − 2(w₁ − z₀) − 0.0764 ≥ 0) | III(a), III(c), III(d) | ≥ 0 (+1.2e−5 pointwise) |
| I3a | z₀ − 2d_min ≥ 0.0363 | Σ₂ (§5.3) | ≥ 0 |
| I3b | z₀ − (w₁ − z₀) − d_min ≥ 0.0941 | Σ₂ | +1e−6 |
| I4 | 1/(2β) + min_{ρ∈[z₀,w₁]}[min(ρ, w₂−ρ) + max(0, 2ρ−w₁)] − c₀ ≥ 0.0765 | III(c), III(d) | ≥ 0 |
| IIa | w₁ + 1/(2(β+ε)) − c₀ ≥ 0 | IIa, IIb-1 | ≥ 0 (+1.2e−5 pointwise) |
| IIb2 | d_min + 1/(2w₁) − c₀ ≥ 0 | Σ₁ | +0.000014 (box-width artefact; pointwise ≥ ε₁ = 10⁻⁴ by the definition of d_min) |
| IIIb | w₂ + 1/(2(β+ε)) − c₀ ≥ 0 | III(b), V ≤ U | +0.360773 |
| IIIb′ | min(w₂, 2z₀) + 1/(2(β+ε)) − c₀ ≥ 0 | III(b), V > U | **+0.227360** |
| F | β/2 + 1/(2z_cut) − c₀ ≥ 0 | forced supply §4.3 | **= 0 exactly** on [r₁, r₂]; see below |
| K1 | (k − 2)ε₁ ≥ c₀ | all Lemma 3 error terms | 2.66 ≥ 1.04 |
| K2 | kε₁ > 2(w₂,max + ε₁) | only if the draft's Lemma 3 is used | 2.6602 > 2.6511 |
| T | w₁ < β (so θ₀ = w₁/β < 1) | III(c), III(d) | max w₁ = 0.662929 < min β = 0.754243 (= r₁ − ε, not r₁) |
| E | ε/(2β²) < ε₁ | conversions 1/(2β) ↔ 1/(2(β+ε)) | 8.79e−5 < 1e−4 |

**Certificate (exact rationals; not a floating-point grid).**
- The first referee's `certify_ineq.py` was re-run once, with its code unchanged:
  `nice -n 19 python3 -I -B certify_ineq.py > certify_ineq.out` (2.7 s).
- The output is **byte-identical** to the referee's original output (`base-pass1/certify_ineq.out`). Its key lines are
  `range beta in [0.7542429, 1.3256571]` and `boxes 26615`, plus the per-inequality lines tabulated above, e.g.
  `IIIb-fallback min(w2,2z0)+1/(2(b+eps))-c0  min margin +0.227360  ...  OK`.
- The script bounds each side on β-boxes by monotone endpoint values. Each of w₁, w₂, z_cut, d_min is monotone in β. It bisects
  until every inequality is certified ≥ 0. Its inner minimum over ρ in I4 is taken at the breakpoints of a piecewise-linear function
  on a superset ρ-range.
- **Its three "FAIL" lines are not failures of anything used here:**
  1. `zcut_is_1/(2c0-b)` fails only on the first band β ∈ [r₁ − ε, r₁). There z_cut = β by the definition (the min), and the code
     uses the min throughout.
  2. `forced …` computes lo/2 + (2c₀ − hi)/2 − c₀ = −(hi − lo)/2 on a box. That is a box-width artefact; the pointwise value is the
     identity β/2 + (2c₀ − β)/2 = c₀ (checked exactly in `check_extra.out`).
  3. `Lemma3 needs d<=e^S` records defect 1, which is repaired in §2.3.
- `check_extra.py` (exact rationals, same root enclosures) verifies K1, K2, T, E, the forced-supply identity, the first band
  (β/2 + 1/(2β) − c₀ = +3.79e−5 at β = r₁ − ε), and γ > 0 in §4.3.

**I4 is algebraic and equals I2 (adopted from the follow-up note after checking).**
1. Put f(ρ) = min(ρ, w₂ − ρ) + max(0, 2ρ − w₁) on [z₀, w₁].
2. I2 gives 3z₀ ≥ 2w₁ + 0.0764, so z₀ > w₁/2. Hence 2ρ − w₁ > 0 on the whole interval, and
   f(ρ) = min(3ρ − w₁, w₂ + ρ − w₁).
3. Both expressions increase with ρ, so the minimum is at ρ = z₀: f(z₀) = min(3z₀ − w₁, 2z₀).
4. The interval is non-empty only when z₀ ≤ w₁. Then 3z₀ − w₁ ≤ 2z₀, so min f = 3z₀ − w₁ = 3w₂ − 4w₁.
5. Using 1/(2β) = c₀ − w₁ + ε₁ (the definition of w₁), I4 becomes
   1/(2β) + 3w₂ − 4w₁ − c₀ = 3w₂ − 5w₁ + ε₁ ≥ 0.0765, i.e. 3w₂ − 5w₁ ≥ 0.0764 + (10⁻⁴ − ε₁).

**So I4 is I2**: "3w₂ ≥ 5w₁ with margin 0.0764". This is why the certificate reports the minima of I2 and I4 in the same box,
β ≈ 0.99404. In the proof the term is 1/(2(β + ε)), not 1/(2β). By E the difference is < ε₁, far inside the margin. The certificate
is kept as an independent check of the algebra.

**Real slack.** The margins 0.0764, 0.0363, 0.0941 and 0.0765 are only needed as "> ε₁ + o(1)". What binds is:
- the forced supply (exactly 0);
- IIa and IIb-1 (≈ 1.2·10⁻⁵, from ε₁ > ε/(2β²));
(Σ₁ is not binding: its margin is ≥ ε₁ = 10⁻⁴ pointwise by the definition of d_min; the 1.4·10⁻⁵ in row IIb2 is a box-width artefact.)

---

## 4. Step 1: reduction to non-H bands with a forced prime supply. REPAIR (3)

C75 = Theorem V (ELEM §4) has **no tiers**. Its proof has Case 1 (both non-H; Prop. 3.1 = LAT2, or the trivial count T3),
**Case 2** (smaller member H, larger non-H), **Case 2′** (the mirror) and **Case 3** (both H). It also has the game of §5 (the
"Proposition P" value computation). The draft's "Tiers 1–2 give saving ≥ 3" is false as stated: at M = 10 a saving of 3 would need
M − 5·3 ≥ 3. What is true, and all that is needed, is the following.

### 4.1 Cases 2, 2′, 3 at θ = c₀ (H members)
Run ELEM §4 verbatim with θ = c₀ = 1.04, M = 10, and a fixed η = 1/10 (ELEM's η = (1 − θ)/4 is only a convenient choice for θ < 1).
The lemmas used allow any window start D₁ ≤ e^{(M+1)S} = e^{11S}. These are FREE Lemma F′, SMOOTH Lemma 2 and WINDOW Lemmas 4.1/4.2; the
first referee checked this (first review, defect 3). Here D₁ = E₁ = ⌈e^{c₀S}⌉ and D₂, E₂ ≤ e^{3c₀S+o(S)} ≤ e^{11S}.

Let μ be the third-prime level of the non-H member.
- **Case 2(i), μ ≤ M − 2θ − η = 7.82.** F′ window and WINDOW Lemma 4.1 give min(θ, M − μ − θ). Since M − μ − θ ≥ θ + η, the saving
  is ≥ c₀.
- **Case 2(ii), μ > 7.82.** Count 1 saves min(θ, M − 3θ − o(1)), and M − 3θ = 6.88. Count 2 saves min(θ, μ − 3θ − o(1)), and
  μ − 3θ > M − 5θ − η = 4.7 ≥ θ. Saving ≥ c₀ − o(1).
- **Case 2′** is the mirror.
- **Case 3** saves min(θ, M − 3θ) = c₀.

So every class with an H member saves ≥ c₀ − o(1). From now on both members are non-H: all primes are < 2e^{10S}, and both
members have ≥ 3 primes.

### 4.2 Case 1 at θ = c₀ (both non-H), and the bands
Let t_b and t_a be the dyadic levels of P₃(b) and P₃(a). By §1.3, t_a ≤ t_b + o(1). Let y₁ ≥ y₂ ≥ t_b be the levels of
P₁(b), P₂(b), P₃(b).

If t_b ≤ 1/(2c₀), or s(t_b) := 1/(2t_b) ≥ c₀, the trivial count T3 (b determines the cycle; Lemma 0) saves ≥ c₀.

Otherwise, ELEM Prop. 3.1 applies with D₁ = ⌈e^{γS}⌉ and γ = c₀ − s(t_b) ∈ (0, 11]. It needs only **t_a ≤ y₁ (α₃ ≤ β₁)**, which
holds since α₃ ≤ β₃ ≤ β₁. Its three exponents are:
- s(t_b) + γ = c₀;
- s(t_b) + y₂/2 ≥ t_b/2 + 1/(2t_b);
- 2s(t_b) + y₁ + y₂ − t_a − c₀ ≥ t_b + 1/t_b − c₀, using y₁ + y₂ − t_a ≥ t_b.

All three are ≥ c₀ iff **t_b/2 + 1/(2t_b) ≥ c₀, i.e. t_b ∉ (r₁, r₂)**. This matches the referee: Case 1's margins reduce exactly
to t/2 + 1/(2t) ≥ θ.

Since β₃ − t_b ∈ [0, log 2/S), the cycles with β₃ ∉ (r₁, r₂) save ≥ c₀ − o(1).

**Bands.** The rest have β₃ ∈ (r₁, r₂). Cover this interval by the bands [β, β + ε) with β = r₁ − ε + jε, j = 0, 1, …, ⌈(r₂ − r₁)/ε⌉.
There are 5,716 bands, a constant number. (The first band j = 0, [r₁ − ε, r₁), lies outside the open interval (r₁, r₂), so Case 1
already covers it; it is vacuous here and does no harm.) Fix the band of β₃. Then:

  (B) every prime of b other than P₁(b), P₂(b) is < e^{(β+ε)S}, and every prime of a other than P₁(a), P₂(a) is < e^{(β+ε)S}
  (since α₃ ≤ β₃).

### 4.3 The forced supply (the variant of Prop. 3.1 with a z_cut-smooth cofactor). Zero slack, exactly

**Proposition F.** In a band, the class of cycles in which b has fewer than k primes above e^{z_cut·S} saves
  β/2 + 1/(2z_cut) − o(1) ≥ c₀ − o(1).

*Proof.*
1. **Per-m count.** ELEM Prop. 3.1 counts b = m·p₁p₂ (p₁, p₂ the top two primes, P₁ ≥ P₂ dyadic boxes) as #{m} × (a lattice count
   per m). The per-m count is uniform in m (ELEM §3 proof; first review (iv)). Explicitly it is
   2τ*·(D₂ + 4√2·P₁P₂^{1/2}(1 + log D₂) + 2P₁P₂/D₁), with D₂ = 2R₃D₁ and R₃ = P₃(a)'s box.
   So we may restrict m to any set and multiply by its size.
2. **The restricted set of m.** In this class, m = b/(p₁p₂) satisfies m ≤ X·x/(P₁P₂) =: W and P⁺(m) ≤ 2P₃, and m has fewer than
   k primes in (e^{z_cut S}, 2P₃]. Here z_cut ≤ β ≤ β₃, and p₁, p₂ > e^{z_cut S}.
3. **Its size.** Lemma 4(b) with t = z_cut, λ = 1 and j = k gives #m ≤ W·e^{−(1/(2z_cut) − o(1))S}. This replaces ELEM's
   Ψ(W, 2P₃) ≤ W·e^{−(1/(2t_b)−o(1))S}. Note log W = L + O(S).
4. **The saving.** With D₁ = ⌈e^{γS}⌉ and τ* = e^{o(S)}, the class saves
   s_F = 1/(2z_cut) + min( γ, y₂/2, y₁ + y₂ − γ − t_a ) − o(1).
5. **The choice of γ.** Take γ = c₀ − 1/(2z_cut).
   - **Inside [r₁, r₂]:** z_cut = 1/(2c₀ − β), so γ = β/2 ∈ (0, 11]. The three terms are:
     - 1/(2z_cut) + γ = c₀ **(equality, by construction)**;
     - 1/(2z_cut) + y₂/2 ≥ (2c₀ − β)/2 + β/2 = c₀. This uses y₂ ≥ t_b ≥ β − o(1). **Equality holds exactly when y₂ = β**, i.e.
       P₂(b) and P₃(b) are both at the band's lower level β ("single-level b at level β");
     - 1/(2z_cut) + y₁ + y₂ − γ − t_a = 1/z_cut − c₀ + (y₁ + y₂ − t_a) ≥ (2c₀ − β) − c₀ + β = c₀, using y₁ + y₂ − t_a ≥ y₂ ≥ β.
       Equality holds when t_a = y₁ = y₂ = β.
   - **First band, β ∈ [r₁ − ε, r₁):** z_cut = β and γ = c₀ − 1/(2β) > 0 (0.377 at β = r₁ − ε; `check_extra.out`). The terms are
     c₀, β/2 + 1/(2β) ≥ c₀ (as t/2 + 1/(2t) is decreasing on (0, 1) and equals c₀ at r₁; +3.79e−5 at β = r₁ − ε), and
     1/β − c₀ + β ≥ c₀.
6. **Conclusion.** So s_F ≥ c₀ − o(1). □

**Where equality occurs, and why the bound still holds.** On [r₁, r₂] the minimum in step 4 equals c₀ **exactly**. The window term
is c₀ by the choice of γ. The P₂^{1/2} term is c₀ at y₂ = β, by the identity 1/(2z_cut) = c₀ − β/2, i.e. z_cut = 1/(2c₀ − β).
There is **no positive slack**. The bound is
x·e^{−c₀S}·e^{o(S)}, where e^{o(S)} collects τ* (the divisor bound at moduli ≤ e^{O(S)}), 1 + log D₂, ceilings, X, the
factor e^H = O(1) of Lemma 4(b) (independent of k), the o(1) of Lemma 4(a), and the e^{o(S)} classes. **That is exactly a saving "c₀ + o(1)"**, which is what
Theorem W asserts, so zero slack is not a defect. It does mean c₀ cannot be raised by this proof without changing z_cut. This is the
statement "= 1.04" in §0 and not "every c < something larger".

**The supply.** From now on, in each band:

  (Supply) b has at least k primes above e^{z_cut·S}.

These primes are > e^{z_cut S} = e^{(w₂+2ε₁)S}.

---

## 5. Step 2: the cases

### 5.1 The case tree
Fix a band with (B) and (Supply). Put
- W_a = [e^{w₁S}, e^{(w₂+ε₁)S}] (window for divisors of a; ratio e^{(z₀+ε₁)S}), and
- W_b = [e^{w₁S}, e^{w₂S}] (window for b; ratio e^{z₀S}).

Write u = a_{≤e^{z₀S}} and v = b_{≤e^{z₀S}}, except in Σ, where v is redefined. The cases are tested in this order:

1. **IIa:** a has a divisor in W_a.
2. **Σ** (the draft's IIb-2 argument, extended): not IIa, and a has fewer than k primes above e^{(w₂+ε₁)S}.
3. **IIb-1:** not IIa; a has ≥ k primes above e^{(w₂+ε₁)S}; b has a divisor in W_b.
4. **III:** not IIa; a has ≥ k primes above e^{(w₂+ε₁)S}; b has no divisor in W_b.

In III, neither member has a prime in its window. Such a prime would itself be a window divisor. So each member either has a
prime in (e^{z₀S}, e^{w₁S}) or has no prime in (e^{z₀S}, e^{w₂S}]. This gives four subcases:
- **III(a):** both members have a prime in (e^{z₀S}, e^{w₁S}).
- **III(b):** neither has.
- **III(c):** a has one and b has not.
- **III(d):** b has one and a has not.

The tree is exhaustive and exclusive by construction (§6).

*Difference from the draft.* The draft splits on the b-window first (IIb) and on a's supply inside IIb. It handles III(c) with
"< k big primes" by "this is IIb-2". Here Σ collects every "not IIa, a has < k big primes" cycle at once. The Σ argument (§5.3)
never uses b's window. So III(c) always has a's supply, and III(a), (b), (d) are unaffected.

### 5.2 Case IIa (a has a divisor d ∈ W_a)
**Count b.**
- **Variables.** r₁ < … < r_k are the k smallest primes of b above e^{z_cut S} (Supply), with dyadic boxes R_i. So
  R_i ≥ ½e^{z_cut S} = ½e^{(w₂+2ε₁)S} ≥ ½·d·e^{ε₁S} (H1), and R_i ≥ ½e^{0.75S} (H2).
- **Cofactor.** c = b/(r₁⋯r_k) ≤ Xx/∏R_i. Every prime of c is ≤ e^{z_cut S}, or is a prime of b above r_k. By (B) all of these are
  < e^{(β+ε)S} except possibly P₁(b) and P₂(b). So c = e·s with e | P₁(b)P₂(b) and s e^{(β+ε)S}-smooth. Lemma 4(b) (t = β + ε,
  λ = 1, j = 3) gives #c ≤ (Xx/∏R)·e^{−(1/(2(β+ε)) − o(1))S}.
- **Congruence.** For d | a squarefree, Σ r̄_i ≡ C_d(c) (mod d²) (SUBEXP Lemma 1). The map b ↦ (c, r) is injective.
- **Union bound over d.** Since d ↦ C_d(c) depends only on (c, d),
  #IIa-class ≤ Σ_c Σ_{d∈W_a, μ²(d)=1} M_d(C_d(c); R).
- **Applying Lemma 3** (λ = w₂ + ε₁ ≤ 1.3256):
  ≤ #c·e^{o(S)}·∏R·( Σ_{d≥e^{w₁S}} d^{−2} + Σ_{d≤e^{λS}} d^{−1}e^{−(k−2)ε₁S} ) ≤ x·e^{o(S)}·e^{−S/(2(β+ε))}·(e^{−w₁S} + e^{−2.66S}).

**Saving: w₁ + 1/(2(β+ε)) ≥ c₀** (IIa; strictly, by ε₁ − ε/(2β²) > 0).

### 5.3 Case Σ (not IIa; a has < k primes above e^{(w₂+ε₁)S}). This is the draft's IIb-2, including the greedy steps

**Structure of a.**
1. a has no divisor in W_a. In particular it has no prime in [e^{w₁S}, e^{(w₂+ε₁)S}].
2. So a = u·(mid)·(big), where:
   - u = a_{≤e^{z₀S}};
   - mid = the primes of a in (e^{z₀S}, e^{w₁S});
   - big = fewer than k primes in (e^{(w₂+ε₁)S}, 2e^{10S}).
3. **Greedy, u < e^{w₁S}.** u's primes are ≤ e^{z₀S} ≤ the ratio of W_a. Apply Lemma 6(i).
4. **Many mid primes.** By (S1), log(mid) ≥ L − 2S − w₁S − k(10S + 1) = L − O(kS). Each mid prime is ≤ e^{w₁S}, so
   **ω(mid) ≥ (L − O(kS))/(w₁S) → ∞**. In particular there are ≥ k mid primes, and at least one exists.
5. **u < e^{(w₁−z₀)S}.** Take any mid prime q < e^{w₁S}. Lemma 6(ii) with W_a gives u·q < e^{w₁S}, and q > e^{z₀S}.

Now put **v := b_{≤e^{(z₀−ε₁)S}}** and split.

**Σ₁: v has a divisor d′ ∈ [e^{d_min S}, e^{(z₀−ε₁)S}].** Count a.
- **Variables:** the k smallest mid primes of a, with boxes R_i ≥ ½e^{z₀S} ≥ ½·d′·e^{ε₁S} (H1, H2).
- **Cofactor:** c = a/∏r_i. Its primes are ≤ e^{w₁S}, except the < k big primes. Lemma 4(b) (t = w₁, λ = 1, j = k) gives
  #c ≤ (Xx/∏R)·e^{−(1/(2w₁) − o(1))S}.
- **Modulus:** d′ | b is squarefree, and Σ r̄_i ≡ C_{d′}(c) (mod d′²) (SUBEXP Lemma 1, with roles exchanged).
- **Lemma 3** with λ = z₀, summed over d′ ≥ e^{d_min S}, gives x·e^{o(S)}·e^{−S/(2w₁)}·(e^{−d_min S} + e^{−2.66S}).

**Saving d_min + 1/(2w₁) ≥ c₀** (IIb2; d_min ≥ c₀ − 1/(2w₁) + ε₁ by definition).

**Σ₂: v has no divisor in [A, B) with A = e^{d_min S} and B = e^{(z₀−ε₁)S}.**
1. v's primes are ≤ B. A prime of v in [A, B) would be a divisor in the window, so every prime of v is < A.
2. I3a gives 2d_min ≤ z₀ − ε₁, so A ≤ B/A. Lemma 6(i) then gives v < A = e^{d_min S}.
3. Hence uv < e^{(w₁−z₀+d_min)S} ≤ e^{(z₀−0.0941)S}, by I3b.
4. **Lemma 1** at Z = e^{(z₀−ε₁)S}: a has primes above Z, a_{≤Z} | u, and b_{≤Z} = v. So uv ≥ a_{≤Z}·b_{≤Z} ≥ Z/(4XL) = e^{(z₀−ε₁)S−o(S)}.
5. Since 0.0941 > ε₁, this contradicts step 3 for x large.

**Σ₂ is empty.**

### 5.4 Case IIb-1 (not IIa; a has ≥ k primes above e^{(w₂+ε₁)S}; b has a divisor d ∈ W_b)
This is "Lemma 3 symmetrically". **Count a** (≤ Xx).
- **Variables:** the k smallest primes of a above e^{(w₂+ε₁)S}, with R_i ≥ ½e^{(w₂+ε₁)S} ≥ ½·d·e^{ε₁S} (H1, H2).
- **Cofactor:** by (B) it is e·s, with e | P₁(a)P₂(a) and s e^{(β+ε)S}-smooth. Lemma 4(b) gives #c ≤ (Xx/∏R)·e^{−(1/(2(β+ε))−o(1))S}.
- **Modulus** d | b with d ≥ e^{w₁S}, and λ = w₂.

**Saving w₁ + 1/(2(β+ε)) ≥ c₀** (IIa).

### 5.5 Case III. For all of III: a has no divisor in W_a, b has no divisor in W_b, and a has ≥ k primes above e^{(w₂+ε₁)S}

**III(a). Empty.**
1. Let q_a be a prime of a in (e^{z₀S}, e^{w₁S}). Lemma 6(ii) with W_a (ratio ≥ e^{z₀S}) gives u < e^{(w₁−z₀)S}.
2. The same with W_b (ratio exactly e^{z₀S}) gives v < e^{(w₁−z₀)S}.
3. So uv < e^{2(w₁−z₀)S} ≤ e^{(z₀−0.0764)S}, by I2 (2(w₁ − z₀) = z₀ − (3w₂ − 5w₁)).
4. Lemma 1 at Z = e^{z₀S} (a_{≤Z} = u, b_{≤Z} = v, a_{>Z} > 1) gives uv ≥ e^{z₀S}/(4XL). Contradiction.

**III(b): neither member has a prime in (e^{z₀S}, e^{w₂S}]. REPAIR (2), and the reconciliation.**

*Structure.*
- **Small parts.** u's primes are ≤ e^{z₀S}, so Lemma 6(i) with W_a gives u < e^{w₁S}. Likewise v < e^{w₁S} (W_b).
- **Large parts.** a = u·a_> and b = v·b_>, where every prime of a_> and of b_> is > e^{w₂S}.
- **Lemma 1** at Z = e^{w₂S} (a_{≤Z} = u, b_{≤Z} = v, a_{>Z} > 1) gives:
  - u, v ≥ 2;
  - uv ≥ Z/(4XL);
  - the pin: given u, σ(v) lies in an interval J(u) with |J(u)| ≤ 8X²L·e^{−w₂S}.

*Proof (the one given in full; the referee's fix).* **Count b, with modulus u², pinning v.**
1. **Data.** Fix dyadic U, V with u ∈ (U, 2U] and v ∈ (V, 2V].
2. **Variables.** The k smallest primes of b above e^{z_cut S} (Supply), with
   R_i ≥ ½e^{z_cut S} > ½e^{w₂S} = ½e^{(w₁+z₀)S} > ½·u·e^{z₀S} ≥ ½·u·e^{ε₁S}.
3. **Cofactor.** b = v·m·r₁⋯r_k, where m's primes are > e^{w₂S} and, by (B), < e^{(β+ε)S} except possibly P₁(b), P₂(b).
   Lemma 4(b) gives #m ≤ (Xx/(v∏R))·e^{−(1/(2(β+ε))−o(1))S}.
4. **Congruence.** Σ r̄_i ≡ C_u(vm) (mod u²), since u | a is squarefree.
5. **Lemma 3** (λ = w₁), with Lemma 2(b) for v:
   #class ≤ Σ_{u∼U} Σ_{v∼V, σ(v)∈J(u)} Σ_m M_u(C_u(vm); R)
     ≤ Xx·e^{o(S)}·e^{−S/(2(β+ε))}·Σ_{u∼U}(u^{−2} + u^{−1}e^{−2.66S})·(4V²|J| + 1)/V
     ≤ x·e^{o(S)}·e^{−S/(2(β+ε))}·[ (4V|J| + 1/V)/U + e^{−2.66S} ].
6. **The bracket.**
   - From uv ≥ Z/(4XL), u ≤ 2U and v ≤ 2V: UV ≥ Z/(16XL). So 1/(UV) ≤ e^{−(w₂−o(1))S}.
   - **If V ≤ U:** V|J|/U ≤ |J| ≤ e^{−(w₂−o(1))S}.
   - **If V > U:** V/U = V²/(UV) ≤ V²·16XL/Z ≤ e^{(2w₁−w₂+o(1))S}, since V < e^{w₁S}. So V|J|/U ≤ e^{(2w₁−2w₂+o(1))S} = e^{−(2z₀−o(1))S}.

**Saving ≥ min(w₂, 2z₀) + 1/(2(β+ε)) ≥ c₀ + 0.2273** (IIIb′ certified; in the range V ≤ U, w₂ + 1/(2(β+ε)) ≥ c₀ + 0.3607, IIIb).
This is the referee's number, verified: the certificate line reads +0.227360.

*Reconciliation of the two views on "V ≤ U by symmetry".*
- **The draft** wrote "Σ 1/(u²v) ≪ 4Vδ/U + 1/(UV) … using V ≤ U", with no argument for V ≤ U.
- **The first referee** said the swap u ↔ v "isn't available: a has no forced supply of k primes above e^{w₂S} (the WLOG
  α₃ ≤ β₃ gives a smooth cofactor for a, not a prime supply)". The referee bounded V > U directly instead.
- **A later reading and the follow-up note** said the symmetry holds "because a has at least k primes above
  e^{w₂S} ≥ v·e^{z₀S}".

**Decision: the later reading is right in case III(b) specifically. The referee's reason is true in general but not in III(b).**
- **a's supply comes from III(b)'s hypothesis, not from the WLOG.** In III(b), a has no prime in (e^{z₀S}, e^{w₂S}]. It also has no
  prime in [e^{w₁S}, e^{(w₂+ε₁)S}] (not IIa). So a = u·a_> with u < e^{w₁S}, and every prime of a_> is > e^{(w₂+ε₁)S}.
  By (S1), log a_> ≥ L − 2S − w₁S. Every prime of a is < 2e^{10S} (non-H, §4.1). So
  ω(a_>) ≥ (L − 3S)/(10S + 1) → ∞ > k.
  (Using (B) as well, all but two of these primes are < e^{(β+ε)S}, which gives the sharper ω(a_>) ≥ (1 − o(1))·L/((β+ε)S), as the
  follow-up note states.)
  Each such prime is > e^{w₂S} = e^{(w₁+z₀)S} > v·e^{z₀S}. This is the step asserted there without proof. It needs exactly three
  things: the gap hypothesis of III(b), the size range (S1), and the non-H reduction.
- **The cofactor after peeling is smooth at the level needed.** Take as variables the k smallest primes of a_>. The cofactor is
  u·(the rest of a_>). By (B), which is where the WLOG α₃ ≤ β₃ enters, its primes are < e^{(β+ε)S} except possibly P₁(a), P₂(a).
  This is Lemma 4(b) with j = 3, saving 1/(2(β+ε)). The follow-up note's "always peel Q₁, Q₂" is the same bookkeeping (Q₁, Q₂ go into e).
- **So the swapped count is valid.** Use modulus v², variables from a, and pin σ(u) given v (Lemma 1(iv)). It gives
  x·e^{o(S)}·e^{−S/(2(β+ε))}·(4U|J| + 1/U)/V. In the range U ≤ V this is ≤ e^{−(w₂ + 1/(2(β+ε)) − o(1))S}. Using it for V > U gives
  III(b) with saving w₂ + 1/(2(β+ε)) ≥ c₀ + 0.3607 throughout.
- **Why III(d) is written with b's supply.** (Corrected by the second referee: an earlier remark here, that in III(d) a need not
  have k primes above any level ≥ v·e^{ε₁S}, was false; in all of III, a has ≥ k primes above e^{(w₂+ε₁)S} by the branch
  hypothesis, and v < e^{w₁S}.) The real reason is that in III(d) the pinned prime p₁ is a factor of b, so the pin saves nothing in a
  count of a. III(d) therefore counts b, with modulus u² and b's forced supply (§5.7), not as "III(c) mirrored".
- **Both proofs of III(b) are correct.** The direct one (above) is given in full because it uses nothing beyond the hypotheses
  already in play. The swap is a valid alternative with a larger margin.

### 5.6 Case III(c): a has a prime in (e^{z₀S}, e^{w₁S}); b has none in (e^{z₀S}, e^{w₂S}]

**Notation.**
- q₁ is the smallest prime of a in (e^{z₀S}, e^{w₁S}).
- M is the product of the other primes of a in (q₁, e^{w₁S}).
- a_> is the product of the primes of a above e^{w₂S}. These are > e^{(w₂+ε₁)S}, since a has none in W_a; there are ≥ k of them,
  by the branch.

So a = u·q₁·M·a_>, and b = v·b_> with b_>'s primes > e^{w₂S}.

**The three pinned quantities** (u ∈ (U,2U], v ∈ (V,2V], q₁ ∈ (Q,2Q], with levels γ, δ, ρ ∈ (z₀, w₁); M ∈ (2^μ, 2^{μ+1}] with
θ = μ·log 2/L ∈ [0, 1 + o(1)]):
- **(P1) Descent.** Lemma 6(ii) with W_a and q = q₁ gives u·q₁ < e^{w₁S}, so γ + ρ ≤ w₁. Lemma 6(i) with W_b gives v < e^{w₁S}.
- **(P2) Lemma 1 at the cutoff Z = q₁ − 1.** a_{≤Z} = u, because q₁ is a's smallest prime above e^{z₀S}. b_{≤Z} = v, because b has
  no prime in (e^{z₀S}, e^{w₂S}] ⊇ (e^{z₀S}, q₁). And a_{>Z} > 1. So uv ≥ (q₁ − 1)/(4XL), i.e. γ + δ ≥ ρ − o(1). With (P1):
  **δ ≥ max(0, 2ρ − w₁) − o(1).** Also v ≥ 2.
- **(P3) Lemma 1 at the second cutoff Z = e^{w₂S}.** a_{≤Z} = u·q₁·M, since a has no prime in [e^{w₁S}, e^{w₂S}]. b_{≤Z} = v, and
  a_{>Z} = a_> > 1. By Lemma 1(iv), **given (u, M, v), 1/q₁ lies in an interval I(u, M, v) of length ≤ 8X²L·e^{−w₂S}.** By
  Lemma 2(c):
  Σ_{q₁∈(Q,2Q], 1/q₁∈I} 1/q₁ ≤ 4Q|I| + 1/Q ≤ e^{−(min(ρ, w₂−ρ) − o(1))S}.

**Count a** (≤ Xx).
- **Variables.** r₁ < … < r_k are the k smallest primes of a_>, with R_i ≥ ½e^{(w₂+ε₁)S} > ½·v·e^{z₀S} (H1, H2).
- **Cofactor.** m₂ = a_>/∏r_i. Its primes are > e^{w₂S}, and by (B) they are < e^{(β+ε)S} except possibly P₁(a), P₂(a).
- **Modulus.** v² (v | b squarefree), with Σ r̄_i ≡ C_v(u q₁ M m₂) (mod v²).
- **Injectivity.** a ↦ (u, q₁, M, m₂, r) is injective. The union over v is legitimate: v is determined by the cycle, and we sum over
  all squarefree v ∈ (V, 2V]. The pin uses (u, M, v), the congruence uses (v, cofactor), and the r_i are counted by Lemma 3. No
  freedom is used twice (first review, §5). Dropping the constraint q₁ < P⁻(M) only over-counts.

So:

  #class ≤ Σ_{v∼V} Σ_{u∼U} Σ_{M∼2^μ} Σ_{q₁ pinned} #{m₂ ≤ y} · max_C M_v(C; R),   y = Xx/(u q₁ M ∏R).

Here log y = (1 − θ)L + O(kS).

**The m₂-count and the θ-split (a tail gap of the draft, checked and fixed).**
- **The gap.** As θ → 1, y becomes small: log y = (1 − θ)L + O(kS). Then SMOOTH Lemma 0 (log y = L + O(S)) does not apply, and no
  Ψ bound of the form y·e^{−((1−θ)/(2t)−o(1))S} uniform up to θ = 1 is available from the cited lemmas. The draft's
  "combined with Ψ this gives ≥ 1/(2(β+ε))" silently used such a bound. This is a genuine gap in the draft as written. It is
  repaired by splitting at **θ₀ := w₁/β** (< 1 by T; true max θ₀ = (c₀ + ε₁)²/2 = 0.5409; the crude bound max w₁/min β gives θ₀ ≤ 0.878933).
- **θ < θ₀.** λ := 1 − θ ∈ [1 − θ₀, 1] ⊂ [0.459, 1], a fixed compact range (the crude bound θ₀ ≤ 0.878933 would give [0.121, 1], also valid). Lemma 4(b) (t = β + ε, j = 3) gives
  #m₂ ≤ y·e^{−((1−θ)/(2(β+ε)) − o(1))S}.
- **θ ≥ θ₀.** Use the trivial bound #m₂ ≤ y.

Insert Lemma 3 (λ = w₁): max_C M_v ≤ e^{o(S)}·∏R·(v^{−2} + v^{−1}e^{−2.66S}). The ∏R cancels. Sum in the order q₁, then M
(Lemma 5 with z = z₀, w = w₁), then u, then v:
- Σ_{q₁ pinned} 1/q₁ ≤ e^{−(min(ρ, w₂−ρ)−o(1))S}, by (P3);
- Σ_M 1/M ≤ e^{−(θ/(2w₁) − o(1))S}, by Lemma 5, uniformly in θ (this is the M-sum: ω(M) ≥ θL/(w₁S), with Stirling and Mertens);
- Σ_{u∼U} 1/u ≤ 1;
- Σ_{v∼V}(v^{−2} + v^{−1}e^{−2.66S}) ≤ 2e^{−δS} + e^{−2.66S}.

Hence the class saves

  s ≥ min(δ, 2.66) + min(ρ, w₂ − ρ) + E(θ) − o(1),
  with E(θ) = θ/(2w₁) + (1 − θ)/(2(β+ε)) for θ < θ₀, and E(θ) = θ/(2w₁) for θ ≥ θ₀.

**Both halves give E(θ) ≥ 1/(2(β+ε)), with exact inequalities.**
- θ < θ₀: E(θ) − 1/(2(β+ε)) = θ·(1/(2w₁) − 1/(2(β+ε))) ≥ 0, since w₁ < β < β + ε (T).
- θ ≥ θ₀: E(θ) ≥ θ₀/(2w₁) = 1/(2β) > 1/(2(β+ε)).
- The class M = 1 (Σ 1/M = 1, θ = 0) is not in any dyadic range (2^μ, 2^{μ+1}] with μ ≥ 0; it is counted explicitly beside the
  dyadic ranges, and its bound is the same (it lies in the first half, with Lemma 5's factor 1).
- Small θ (θ ≤ 1/log₂x, including the M = 1 class) lies in the first half. There Lemma 4(b) applies with λ ≈ 1, and Lemma 5's bound is
  e^{o(S)}. No separate argument is needed.

**The total.** With δ ≥ max(0, 2ρ − w₁) − o(1) from (P2), and 2.66 ≥ w₁ ≥ 2ρ − w₁:

  s ≥ 1/(2(β+ε)) + min_{ρ∈(z₀,w₁)} [min(ρ, w₂ − ρ) + max(0, 2ρ − w₁)] − o(1) = 1/(2(β+ε)) + 3w₂ − 4w₁ − o(1)   (§3)
    ≥ c₀ + (3w₂ − 5w₁) + ε₁ − ε/(2β²) − o(1) ≥ c₀ + 0.0764 − o(1)   (I2, E).

**III(c) saves ≥ c₀ + 0.0764.** The certificate's I4 line gives the same bound independently.

*Uniformity.* The parameters (γ, δ, ρ, θ) range over a set of e^{o(S)} dyadic values. Every o(1) above is uniform:
- Lemma 4 on compact (t, λ) ranges;
- Lemma 5 for μ ≤ 3L;
- Lemma 3 for d ≤ e^{1.3256S};
- Lemma 1 explicit.

The inequality was checked for all real parameter values in the admissible set (exactly in ρ, and certified in β).

### 5.6′ Alternative proof of III(c) by uniqueness of the smooth split (added 2026-11-29; refereed once: VERIFIED, ../../reviews/two-cycles-density-below-sqrt2/base-pass3/REVIEW.md, three wording fixes applied)

**Status.** §5.6 above is the verified proof of III(c) and is unchanged. This subsection is a second proof. The idea, and the two
conditions it needs, come from a referee's check of a related model computation. The text below was
refereed once on 2026-11-29 (../../reviews/two-cycles-density-below-sqrt2/base-pass3/REVIEW.md: verified; the III(d) remark at the end was not refereed). It uses §5.6's notation, its hypotheses and its pins (P1)–(P3) unchanged. It does **not** use inequality T,
Lemma 4 with λ < 1, Lemma 5, the θ-split, the dyadic box of M, or a separate M = 1 class.

**What is fixed.** The class data of §6: the band, the case III(c), the dyadic boxes u ∈ (U, 2U], v ∈ (V, 2V], q₁ ∈ (Q, 2Q] (levels
γ, δ, ρ, with ρ ∈ (z₀ − log 2/S, w₁), to cover boxes that straddle e^{z₀S}; this costs o(1), the same convention as §5.6), and the boxes R₁, …, R_k of the variables r₁ < … < r_k (the k smallest primes of a_>, as in §5.6). M is
**not** given a box, so μ is not a class parameter here. Put

  Y_u := Xx/(u·Q·∏R_i),
  𝒩(y) := {n ≤ y squarefree : n = e·s, s e^{(β+ε)S}-smooth, e with < 3 prime factors, all in (e^{(β+ε)S}, 2e^{11S}]}.

𝒩(y) is the set counted by Lemma 4(b) with t = β + ε and j = 3.

**What is summed.** The outer sum is over squarefree v ∈ (V, 2V]. For fixed v, let 𝒯(v) be the set of tuples (u, q₁, M, m₂) that
arise from cycles of the class with b_{≤e^{z₀S}} = v, where a = u·q₁·M·m₂·r₁⋯r_k as in §5.6 (so a_> = m₂·r₁⋯r_k).

*Step 0: the count as a sum over tuples.* The map a ↦ (u, q₁, M, m₂, r) is injective (§5.6, "Injectivity"). Fix v and a tuple in
𝒯(v). The r-tuple then satisfies Σ r̄_i ≡ C_v(u q₁ M m₂) (mod v²) (SUBEXP Lemma 1, v | b squarefree), with r_i ∈ (R_i, 2R_i] and
(r_i, v) = 1 (since gcd(a, b) = 1). So at most max_C M_v(C; R) r-tuples complete it, and

  #class ≤ Σ_{v∼V} #𝒯(v)·max_C M_v(C; R).   (5.6′.1)

*Step 1: properties of a tuple.* Let (u, q₁, M, m₂) ∈ 𝒯(v), and put n := M·m₂.
- (T1) u ∈ (U, 2U] is squarefree, and q₁ ∈ (Q, 2Q] is prime.
- (T2) n ≤ Y_u. Indeed a ≤ Xx (Lemma 1.0), so n = a/(u q₁ ∏r_i) < Xx/(u·Q·∏R_i), as q₁ > Q and r_i > R_i.
- (T3) n ∈ 𝒩(Y_u). Put s = n_{≤e^{(β+ε)S}} and e = n/s. Since n | a, (B) says every prime of n other than P₁(a), P₂(a) is
  < e^{(β+ε)S}. So e's primes are among P₁(a), P₂(a): there are < 3 of them, each > e^{(β+ε)S} and < 2e^{10S} (non-H, §4.1).
  This is the Lemma 4(b) count with up to two top primes, as the referee required, not plain Ψ: m₂ may contain P₁(a), P₂(a).
- (T4) **The split is unique.** Every prime of M is < e^{w₁S}, because M's primes lie in (q₁, e^{w₁S}). Every prime of m₂ is
  > e^{w₂S}, because m₂ | a_>. Also w₁ < w₂, since w₂ − w₁ = z₀ > ε₁ (I1). Hence, for **every** cutoff Z ∈ [e^{w₁S}, e^{w₂S}],
    M = n_{≤Z} and m₂ = n_{>Z}.
  In particular M = n_{≤e^{w₁S}}, and (u, q₁, n) determines (u, q₁, M, m₂). The two smoothness parameters are therefore: M is
  e^{w₁S}-smooth (with all primes > e^{z₀S}), and m₂ has all primes > e^{w₂S} (and, by (B), all but at most two < e^{(β+ε)S}).
  The gap between them is what makes the split unique. Without the condition P⁻(m₂) > P⁺(M), the inequality Σ_M Ψ(Y/M, w) ≤ Ψ(Y, w)
  is false (by that check).
- (T5) **The pin.** By (P3), 1/q₁ ∈ I(u, M, v) = I(u, n_{≤e^{w₁S}}, v), with |I| ≤ 8X²L·e^{−w₂S}. This length bound does not
  depend on (u, M, v): it is Lemma 1(iv), which divides by B₁ = σ(v) ≥ 1/(2X) (Lemma 1(iii) at Z = e^{w₂S} ≥ 8XL).
  Since σ(v) depends only on v, and every v with 𝒯(v) ≠ ∅ is b_{≤e^{w₂S}} for some cycle of the class, the length bound holds for
  every (u, M), arising or not, once v has 𝒯(v) ≠ ∅; for v with 𝒯(v) = ∅ the summand in (5.6′.1) is 0.

*Step 2 (the referee's condition (ii)): bound q₁ through its box, uniformly, before summing over M.* By (T5) and Lemma 2(c), for
**every** (u, n, v) the number of primes q ∈ (Q, 2Q] with 1/q ∈ I(u, n_{≤e^{w₁S}}, v) is at most

  4Q²·8X²L·e^{−w₂S} + 1 = Q·(32X²L·Q·e^{−w₂S} + 1/Q) ≤ Q·e^{−(min(ρ, w₂−ρ) − o(1))S}.

This is (P3)'s computation multiplied by Q. Q is at level ρ, and X²L = e^{o(S)}. The bound is uniform in (u, n, v), and in
particular in M. The factor #m₂ is not bounded per q₁ here. (T2) has already replaced q₁ by its box end Q in Y_u, so the
dependence of q₁ on M plays no role in the next step.

*Step 3 (the referee's condition (i)): sum over M by injectivity.* By (T1)–(T5),

  #𝒯(v) ≤ Σ_{u∼U} Σ_{n∈𝒩(Y_u)} #{q ∈ (Q, 2Q] prime : 1/q ∈ I(u, n_{≤e^{w₁S}}, v)}
       ≤ Q·e^{−(min(ρ, w₂−ρ) − o(1))S}·Σ_{u∼U} #𝒩(Y_u).

The sum over M has been absorbed into n. By (T4), Σ_M #{m₂ : M·m₂ ∈ 𝒩(Y_u), P⁺(M) < e^{w₁S} < e^{w₂S} < P⁻(m₂)} ≤ #𝒩(Y_u) (the size conditions on the primes are
essential: without them the inequality is false, as (T4) warns). This is the "one full-length count".
Now apply Lemma 4(b) with t = β + ε ∈ [0.7543, 1.3258], **λ = 1** and j = 3. The hypothesis log Y_u = L + O(S) holds with a fixed
O-constant (k is fixed): log Y_u ≤ L + log X, and log Y_u ≥ L − log u − log Q − Σ log R_i ≥ L − 2w₁S − k(10S + 1) − O(1). (If
Y_u < 1, then 𝒩(Y_u) is empty.) So, uniformly in u,

  #𝒩(Y_u) ≤ Y_u·e^{−(1/(2(β+ε)) − o(1))S}.

With Σ_{u∼U} 1/u ≤ 1:

  #𝒯(v) ≤ (Xx/∏R_i)·e^{−(1/(2(β+ε)) + min(ρ, w₂−ρ) − o(1))S},  uniformly in v.   (5.6′.2)

Only λ = 1 occurs, so Lemma 4 is used inside SMOOTH Lemma 0's own range, and the λ-extension of §2.4 is not needed here.

*Step 4: Lemma 3 and the v-sum.* Lemma 3 applies exactly as in §5.6 "Count a". The modulus is d = v < e^{w₁S} (P1), so λ = w₁. (H1)
holds as R_i ≥ ½e^{(w₂+ε₁)S} > ½·v·e^{z₀S} ≥ ½·v·e^{ε₁S}, and so does (H2). It gives
max_C M_v(C; R) ≤ e^{o(S)}·∏R_i·(v^{−2} + v^{−1}e^{−2.66S}), using (k − 2)ε₁ = 2.66 (K1). Insert this and (5.6′.2) into (5.6′.1).
The ∏R_i cancels. Use Σ_{v∼V}(v^{−2} + v^{−1}e^{−2.66S}) ≤ 2e^{−δS} + e^{−2.66S} (as in §5.6) and X = e^{o(S)}:

  #class ≤ x·e^{o(S)}·e^{−(1/(2(β+ε)) + min(ρ, w₂−ρ))S}·(e^{−δS} + e^{−2.66S}).

**The saving.**

  s ≥ min(δ, 2.66) + min(ρ, w₂ − ρ) + 1/(2(β+ε)) − o(1).

This is §5.6's bound with E(θ) replaced by 1/(2(β+ε)). The cofactor saving 1/(2(β+ε)) holds uniformly: it does not depend on M
or θ.

**The same final inequality as §5.6.** §5.6's "The total" uses only E(θ) ≥ 1/(2(β+ε)), so it applies verbatim:
1. (P2) gives δ ≥ max(0, 2ρ − w₁) − o(1). Since 2.66 ≥ w₁ ≥ 2ρ − w₁, min(δ, 2.66) ≥ max(0, 2ρ − w₁) − o(1).
2. min_{ρ∈(z₀,w₁)} [min(ρ, w₂ − ρ) + max(0, 2ρ − w₁)] = 3w₂ − 4w₁. This is §3, "I4 is algebraic and equals I2", items 1–4. It uses
   I2 for z₀ > w₁/2.
3. 1/(2(β+ε)) ≥ 1/(2β) − ε/(2β²), and 1/(2β) = c₀ − w₁ + ε₁ (the definition of w₁). So the saving is
   ≥ c₀ + (3w₂ − 5w₁) + ε₁ − ε/(2β²) − o(1) ≥ c₀ + 0.0764 − o(1), by §3 rows **I2** (3w₂ − 5w₁ ≥ 0.0764) and **E**
   (ε/(2β²) < ε₁). Row I4 certifies the same bound independently.

**III(c) saves ≥ c₀ + 0.0764 − o(1)**, the same bound as §5.6 and the III(c) row of §6. No number outside §3 is used.

*Uniformity.* The class parameters (U, V, Q, R₁, …, R_k and the band) take e^{o(S)} values, one parameter (μ) fewer than in §5.6.
Every o(1) above is uniform:
- Lemma 4(b) for t in a compact range and λ = 1;
- Lemma 3 for d ≤ e^{w₁S};
- Lemmas 1 and 2, which are explicit;
- the pin count of Step 2, uniform in (u, n, v) by (T5).

*Inputs used:* (B), (P1)–(P3), I1, I2, E, K1, Lemma 1(iii)–(iv), Lemma 2(c), Lemma 3, Lemma 4(b) at λ = 1, SUBEXP Lemma 1. **Not
used:** T, Lemma 4 with λ < 1, Lemma 5.

*III(d).* The same argument appears to serve III(d) (§5.7): count b, split n = M_b·m₂ at e^{w₁S} (M_b's primes are < e^{w₁S}, and
m₂'s are > e^{w₂S}), bound p₁ through its box by the pin (P3′), which is uniform in (v, M_b, u), use Y_v = Xx/(v·P·∏R_i) and
Σ_{v∼V} 1/v ≤ 1, then sum the modulus u² last with (P2′). **UNCHECKED:** this has not been written out or refereed, and §5.7, with
its θ-split, remains the proof of III(d).

### 5.7 Case III(d), written directly: b has a prime in (e^{z₀S}, e^{w₁S}); a has none in (e^{z₀S}, e^{w₁S})

It is not literally the mirror of III(c). The modulus comes from a. The variables come from **b's forced supply**, not from a. The
second cutoff has a_{≤Z} = u rather than u·q₁·M.

**Structure.**
- a has no prime in (e^{z₀S}, e^{w₁S}) and none in W_a. So a has **no prime in (e^{z₀S}, e^{(w₂+ε₁)S}]**.
- u = a_{≤e^{z₀S}}, and u < e^{w₁S} by Lemma 6(i) (W_a).
- p₁ is the smallest prime of b in (e^{z₀S}, e^{w₁S}). M_b is the product of the other primes of b in (p₁, e^{w₁S}). b_> is the
  product of the primes of b above e^{w₂S} (b has none in W_b).
- So b = v·p₁·M_b·b_>. Levels: v ∈ (V,2V] at level δ, u at level γ, p₁ at level ρ ∈ (z₀, w₁), M_b ∈ (2^μ, 2^{μ+1}] at θ.

**The pins.**
- **(P1′)** Lemma 6(ii) with W_b (ratio e^{z₀S}) and q = p₁ gives v·p₁ < e^{w₁S}, so δ + ρ ≤ w₁.
- **(P2′)** Lemma 1 at Z = p₁ − 1: b_{≤Z} = v, and a_{≤Z} = u because a has no prime in (e^{z₀S}, p₁). So uv ≥ (p₁ − 1)/(4XL),
  γ + δ ≥ ρ − o(1), and so **γ ≥ max(0, 2ρ − w₁) − o(1)**. Also u ≥ 2.
- **(P3′)** Lemma 1 at Z = e^{w₂S}: b_{≤Z} = v·p₁·M_b, and **a_{≤Z} = u** (a has no prime in (e^{z₀S}, e^{w₂S}]). a_{>Z} > 1, since
  a > e^{w₂S}·u. By Lemma 1(iv), given (v, M_b, u), 1/p₁ lies in an interval of length ≤ 4XL/(Z·σ(u)) ≤ 8X²L·e^{−w₂S}. So
  Σ_{p₁ pinned} 1/p₁ ≤ e^{−(min(ρ, w₂−ρ)−o(1))S}.

**Count b** (≤ Xx).
- **Variables.** The k smallest primes of b above e^{z_cut S} (Supply; **no "< k" branch is needed**). Their boxes satisfy
  R_i ≥ ½e^{(w₂+2ε₁)S} > ½·u·e^{z₀S} (H1, H2), as u < e^{w₁S} and w₂ = w₁ + z₀. They are disjoint from p₁ and M_b, which are
  < e^{w₁S} < e^{z_cut S}.
- **Cofactor.** m₂ = b_>/∏r_i. Its primes are > e^{w₂S} and, by (B), < e^{(β+ε)S} except possibly P₁(b), P₂(b).
- **Modulus.** u² (u | a squarefree), with Σ r̄_i ≡ C_u(v p₁ M_b m₂) (mod u²) (SUBEXP Lemma 1).
- **The sum.**
  #class ≤ Σ_{u∼U} Σ_{v∼V} Σ_{M_b} Σ_{p₁ pinned} #{m₂ ≤ Xx/(v p₁ M_b ∏R)}·max_C M_u(C; R).
- **The m₂-count, with the same θ-split at θ₀ = w₁/β.** For θ < θ₀ use Lemma 4(b) with λ = 1 − θ ∈ [0.459, 1]; for θ ≥ θ₀ use the
  trivial bound.
- **The other sums.** Lemma 5 for Σ 1/M_b (primes of b in (e^{z₀S}, e^{w₁S})); Σ_{v∼V} 1/v ≤ 1;
  Σ_{u∼U}(u^{−2} + u^{−1}e^{−2.66S}) ≤ 2e^{−γS} + e^{−2.66S}.

So the class saves

  s ≥ min(γ, 2.66) + min(ρ, w₂ − ρ) + E(θ) − o(1) ≥ 1/(2(β+ε)) + 3w₂ − 4w₁ − o(1) ≥ c₀ + 0.0764 − o(1),

by (P2′), E(θ) ≥ 1/(2(β+ε)) (both halves, as in §5.6), §3 and I2. **III(d) saves ≥ c₀ + 0.0764.** The first referee's direct
check (first review, §6) reached the same conclusion.

---

## 6. Coverage and the union bound

**Classes.** A class is the following data, each determined by the cycle:
1. Lemma 1.0's split (discarded, or in 𝒞*);
2. the H/non-H descriptors and the dyadic boxes of the top three primes of both members (ELEM §4): ≤ (L/log 2 + 2)^6 values;
3. the band index: 5,716 values;
4. the case label: ≤ 12 values;
5. the dyadic boxes R₁, …, R_k of the variables: ≤ (2L)^k;
6. the dyadic boxes of U, V, Q (or P), and μ (≤ 3L values);
7. which of P₁, P₂ go into the cofactor's e: 4 values.

The total is ≤ e^{O(k·log₂x)} = **e^{o(S)}** for fixed k.

**Each cycle falls in exactly one case:**

| condition (tested in order) | case | bound / saving | where |
|---|---|---|---|
| b ≤ x·e^{−2S} (labelled as in WINDOW) | discard | ≤ x·e^{−2S} | §1.2 |
| some member H, i.e. P₁ ≥ e^{10S} | Th. V Cases 2, 2′, 3 at θ = c₀ | ≥ c₀ | §4.1 |
| both non-H, β₃ ∉ (r₁, r₂) (or T3) | Th. V Case 1 at θ = c₀ | ≥ c₀ | §4.2 |
| band, b has < k primes > e^{z_cut S} | Prop. F (forced supply) | **= c₀** (zero slack) | §4.3 |
| band + Supply, a has a divisor in W_a | IIa | w₁ + 1/(2(β+ε)) ≥ c₀ | §5.2 |
| … not IIa, a has < k primes > e^{(w₂+ε₁)S}; v has a divisor in [e^{d_min S}, e^{(z₀−ε₁)S}) | Σ₁ | d_min + 1/(2w₁) ≥ c₀ | §5.3 |
| … same, no such divisor | Σ₂ | **empty** (Lemma 1) | §5.3 |
| … a has ≥ k such primes, b has a divisor in W_b | IIb-1 | w₁ + 1/(2(β+ε)) ≥ c₀ | §5.4 |
| … b has none; both have a prime in (e^{z₀S}, e^{w₁S}) | III(a) | **empty** (Lemma 1) | §5.5 |
| … neither has a prime in (e^{z₀S}, e^{w₂S}] | III(b) | ≥ c₀ + 0.2273 | §5.5 |
| … only a has one | III(c) | ≥ c₀ + 0.0764 | §5.6 |
| … only b has one | III(d) | ≥ c₀ + 0.0764 | §5.7 |

Within III, "has a prime in (e^{z₀S}, e^{w₁S})" is equivalent to "has a prime in (e^{z₀S}, e^{w₂S}]", since a prime in W_a or W_b
would be a window divisor. So the four subcases are exactly the four combinations. Each test is a yes/no question about the cycle,
so the rows are exclusive and exhaustive.

**Union bound.** Each class is bounded by counting one member, which determines the cycle (§1.1). So
#𝒞*(x) ≤ Σ_classes x·e^{−(c₀ − o(1))S} ≤ e^{o(S)}·x·e^{−(c₀−o(1))S}, uniformly over the classes. Every e^{o(S)} factor is uniform
over the classes (§2.3 item 5, §5.6 "Uniformity"). With Lemma 1.0 and N(x) ≤ 2#𝒞(x), this gives
N(x) ≤ x·e^{−(c₀+o(1))S}. **Theorem W follows.** ∎

---

## 7. Inputs, status, and what is new

### 7.1 Inputs

| input | used for | status |
|---|---|---|
| WINDOW Lemma 1.1 (UÅ Thms 4–5), §4, §6.1 (X, N ≤ 2#𝒞) | cycle structure, size range | refereed (`../../reviews/two-cycles-window/`) |
| WINDOW Prop. 3.1 core; Lemma 2.1 | Lemma 1; Lemma 6 | refereed (+ Lean-checked core, C62) |
| Theorem V = C75 (ELEM §3–4): Prop. 3.1 (with ELEM Lemma 1), Cases 1, 2, 2′, 3, T3 | Step 1 and Prop. F | refereed VERIFIED (`../../reviews/two-cycles-elementary-one/`) |
| FREE Lemma F/F′; LATTICE Lemma A, F\*; WINDOW Lemmas 4.1/4.2; SMOOTH Lemma 2 | inside Theorem V | refereed |
| SUBEXP Lemma 1 (k-prime congruence mod d²) | every Lemma-3 count | refereed (`../../reviews/two-cycles-subexp/`, two passes) |
| SUBEXP Lemmas 2–3 (completion + Estermann + Parseval) | Lemma 3 | refereed |
| SUBEXP Lemma 4 (S-type count) | Lemma 4(b) | refereed |
| SMOOTH Lemma 0 ([Ψ] at log y = L + O(S)) | Lemma 4(a), λ = 1 | refereed (`../../reviews/two-cycles-smooth-cofactors/`) |
| Estermann [E], Weil | via SUBEXP Lemma 2 | classical, cited (Iwaniec–Kowalski Cor. 11.12; checked numerically for q ≤ 300 in SUBEXP) |
| [Ψ] CEP / Rankin; Mertens | Lemma 4, Lemma 5 | classical, cited |
| Lemma 1 (free cutoff), Lemma 2, Lemma 3 (form (3.1)), Lemma 4 (λ-range), Lemma 5, Lemma 6 | here | elementary consequences, proved here, **checked by the second referee (2026-11-29), one referee only** |
| Prop. F (forced supply) | Step 1 | new here (a modification of Prop. 3.1); checked by the first referee in outline |

**Exponential sums.** None at or below √q. Estermann is used only through SUBEXP Lemma 3, whose variables satisfy P_i ≥ d·e^{ε₁S}
(above √(d²) = d). No SK², F2, F3 or sub-√q sum enters.

### 7.2 What is new
- **The joint archimedean count of the small parts.** Lemma 1 (the near-miss 1 − σ(a_{≤Z})σ(b_{≤Z}) ∈ [1/(a_≤b_≤), 4XL/Z] at
  free cutoffs) is used together with Lemma 2 (σ is injective and 1/(4B²)-spaced on squarefree n ∈ [B, 2B]). In combination they
  give:
  - (i) the joint lower bound a_{≤Z}·b_{≤Z} ≥ Z/polylog at every cutoff, which empties III(a) and Σ₂ and forces δ ≥ 2ρ − w₁;
  - (ii) pins of σ(v) or 1/q₁ to intervals of length polylog·e^{−w₂S}, counted by spacing.

  Combined with Estermann strictly above √q on a forced supply of k primes, this is what lets the count escape Theorem V's game.
  That game sees only the top three levels of each member, and the earlier caps concern bounds uniform in the smooth cofactor; this
  count is not uniform in it (first review, §8).
- **Literature** (all literature and Lean statements in this section and §2.1 are **not re-checked by the second referee**).
  This was **not found in the sources searched**.
  - **Closest precedent:** Kobayashi–Pollack–Pomerance, *On the distribution of sociable numbers*, J. Number Theory 129 (2009). It
    pins ratios using the B-smooth parts of n and s(n) (their Theorem 7) and counts through Erdős's short-interval theorem (their
    Theorem C). It has no positive-rational denominator bound and no 1/(n₁n₂) spacing step.
  - **Nearest counting devices for the analogous amicable problem:**
    - Pomerance, *On amicable numbers* (2015): a positivity identity plus a congruence modulo σ(D). It pins a prime, not a ratio
      to a short interval.
    - Pollack, arXiv 2610.05661: a residue-class count modulo σ(D), with no archimedean step.
  - **Not reached:** the Crelle originals (Pomerance 1977 and 1981; the 2015 paper was read as their successor, so they are
    represented secondhand); Erdős's proof of Theorem C, so whether that proof uses spacing is unverified; the Cohen/Iannucci and
    Hare JIS papers beyond snippets; an arXiv listing for the last six months (not obtained).
- **Internal.** Lemma 1 = C62's key step. Lemma 3 = SUBEXP Lemma 3 / C61 [K] Lemma 3. Theorem V = C75. The combination appears in
  no C1–C76 (first review, §9).

---

## 8. What this is and is not

**It is:**
- An unconditional proof, modulo the cited refereed results of this repository and classical inputs, that the constant c = 1 of Theorem V (C75)
  is not the truth for 2-cycles: c₀ = 1.04.
- The first bound here with c > 1 (TREE1–TREE8 raise the constant further).

**It is not:**
- **Not a change of shape.** The exponent is still √(log x·log log x). Pollack's amicable-number method (arXiv 2610.05661) gets past
  the smooth barrier with exp(−(½ + o(1))·log x·log₃x/log₂x). Nothing here approaches that.
- **Not explicit.** (Every input is effective; no x₀ is computed.) The proof uses k = 26,602 variables, needs x₀(k) large enough in k
  for (2τ(d))^k = e^{o(S)} (what this proof needs, not a proven lower bound), and no x₀ is computed. At any
  realistic x, the effective bounds remain those of C63.
- **Not using sub-√q exponential sums.** Every Kloosterman input is strictly above √q (variables ≥ d·e^{ε₁S} at modulus d²). The
  rest is elementary: archimedean (Lemmas 1, 2), combinatorial (Lemmas 5, 6), or the Ψ bound.
- **Not optimised.** The binding cases are:
  - the forced supply (exactly c₀, fixed by the choice z_cut = 1/(2c₀ − β));
  - IIa/IIb-1 and Σ₁ (margins ~10⁻⁵).

  Parameterising with the k-th largest primes instead is the route of TREE7–TREE8.
- **Refereed in this form** (second referee, 2026-11-29: verified with minor fixes; cited inputs and literature not re-checked).

---

## Second referee (2026-11-29)

Report: ../../reviews/two-cycles-density-below-sqrt2/base-pass2/REVIEW.md.

- **Verdict:** verified with minor fixes. No fatal and no repairable defect; Theorem W holds as stated with c₀ = 1.04 and an o(1).
- **Independent certificate:** `base-pass2/ineq_check.py` (output `ineq_check.out`), written from scratch, exact rationals.
- **Cosmetic findings C1–C9, all applied in this file:**
  - C1: r₁ = (26 − √51)/25 = 0.7543429; 0.7542430 is r₁ − ε (§3).
  - C2: true max θ₀ = (c₀ + ε₁)²/2 = 0.5409, so 1 − θ₀ ≥ 0.459 (the cruder 0.121 kept, labelled crude) (§2.4, §5.6, §5.7, §9).
  - C3: Σ₁ margin is ≥ ε₁ = 10⁻⁴ by the definition of d_min; the 1.4·10⁻⁵ is a box-width artefact (§3).
  - C4: the false remark about III(d) replaced by the real reason, that the pinned prime p₁ is a factor of b (§5.5).
  - C5: the Lemma 4(b) factor is e^H, independent of k (§0, §2.3, §4.3).
  - C6: the M = 1 class added explicitly beside the dyadic ranges (§5.6).
  - C7: "ineffective" replaced by "not explicit (every input is effective; no x₀ is computed)"; the x₀ remark reworded as what the
    proof needs (§0, §2.3, §8).
  - C8: literature and Lean statements marked "not re-checked by the second referee" (§2.1, §7.2).
  - C9: the first band [r₁ − ε, r₁) noted as vacuous, since Case 1 covers it (§4.2).
- **Referee could not check:**
  - the cited inputs, taken as given: SUBEXP Lemma 3 internals (large-q₁ branch), Estermann, the Ψ bound, LATTICE Lemma F\*, ELEM Lemma 1
    (only that their hypotheses are met was checked);
  - the literature and novelty comparisons, and the Lean check of C62.
