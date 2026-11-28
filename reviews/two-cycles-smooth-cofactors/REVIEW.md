# Review of the smooth-cofactor density bounds for 2-cycles (C67, C68), two passes

Date 2026-11-28. Independent review of `two-cycles/SMOOTH_COFACTORS.md`: Theorem S, N(x) ≤ x·exp(−(√(3/8)+o(1))√(log x·log₂x)) (C67), Proposition 5, and Theorem S′, N(x) ≤ x·exp(−(2/3+o(1))√(log x·log₂x)) (C68). [W] is `two-cycles/WINDOW.md`, [K] is `two-cycles/SUBEXP.md`.
Pass 1 reviewed the argument for the constant √(3/8) (a summary of the proof; the written proof was not yet available); pass 2 reviewed the written note in full (Theorem S, Proposition 5, Theorem S′).
Files here: `exponents.py`/`.out` (pass 1), `lp.py`/`lp.out` (pass 2), `game.py`/`game.out` (an independent grid model of the exponent game). Run them with numpy and scipy.

**Final verdicts: Theorem S VERIFIED (two passes). Proposition 5 VERIFIED as a statement about the gap-proposition windows. Theorem S′ VERIFIED (pass 2).** All numerics are models of the exponents, not proofs; no step of a proof depends on them.

# Pass 1 (Theorem S, argument only)

Notation: S = √(L·log₂x), P = e^{αS}, R = e^{βS}, c = √(3/8), z₀ = e^{√(2/3)S}. For w = e^{λS} with λ in a compact subset of (0,∞) and y ∈ [x^{1/2}, x²], Ψ(y,w) = y·exp(−(1+o(1))u log u), u = log y/log w, and u log u = (1/(2λ)+o(1))S uniformly (the upper bound is Rankin's method, valid for w ≥ (log y)^{1+ε}).

## 1. The count with a smooth cofactor: VERIFIED
- b = mp, p = P⁺(b) ∈ (P, 2P], m squarefree with all primes < p ≤ 2P, so #m ≤ Ψ(x/P, 2P); [W] uses only m < x/P.
- The map cycle → (m,p) is injective. For fixed m, "a has a divisor d in the window" implies p ≡ c_d(m) (mod d²) for some d in the window, because c_d(m) depends only on (m,d) ([W] Lemma 1.3), even though a depends on p. The union over d is taken per m, as in [W] Lemma 4.1; d is a dummy variable and the cycle's actual divisor is one of the d's.
- The class count is uniform in m, so summing it over the smaller set of m is legitimate: Count 1 ≤ Ψ(x/P,2P)·P·(1/D₁ + D₂/P). Count 2 (a = kr, P⁺(k) < r ≤ 2R, k < Xx/R) is the same.

## 2. Asymmetric windows: VERIFIED
[W] Proposition 3.1 is stated with independent integers D₁, E₁ ≥ 1, D₁ < a, and arbitrary T_a, T_b > 1; its proof uses only s_a ≤ D₁ and s_b ≤ E₁ through δ₀ ≥ 1/(s_a s_b) ≥ 1/(D₁E₁). With T_a = 2XK·D₁E₁, T_b = 2K·D₁E₁, K = log(Xx)/log 2, each of a ≤ Xx and b ≤ x has at most K primes above its threshold, and (3.1) reads 1/(2D₁E₁) + 1/(2D₁E₁) ≤ 1/(D₁E₁). So a has a divisor in (D₁, 2XK·D₁²E₁] or b has one in (E₁, 2K·D₁E₁²]. X and K are polylogarithmic and cost e^{o(S)}.

## 3. Uniformity of Ψ: VERIFIED
For α ∈ [√(2/3), 10], P ≥ e^{0.81S} ≫ (log x)², u = α^{−1}√(L/log₂x)(1+O(S/L)), log u = (1/2+o(1))log₂x uniformly, so P·Ψ(x/P, 2P) ≤ x·e^{−(1/(2α)+o(1))S}; the same for R·Ψ(Xx/R, 2R). Above e^{10S} the cofactor is counted trivially, which is correct because uniformity fails as u stays bounded.

## 4. Case analysis: VERIFIED
Cases: (p ≤ z₀ or r ≤ z₀), then both above z₀ split by α, β ≤ 10 or > 10. Every cycle lies in one dyadic pair; windows may depend on the pair.
- Case 1: b (resp. a) is z₀-smooth; saving 1/(2√(2/3)) = c.
- Case 2 (α, β ∈ [√(2/3), 10]): γ_a = c − 1/(2α), γ_b = c − 1/(2β). The 1/D₁ term saves c. The D₂/P term saves α + 3/(2α) + 1/(2β) − 3c ≥ c + 1/(2β), by AM–GM α + 3/(2α) ≥ √6 = 4c. Count 2 is symmetric.
- Case 3 (β > 10, α ≤ 10): γ_b must equal c (the formula c − 1/(2β) would lose 1/(2β) on the trivial 1/E₁ term). Count 2 (trivial in k): savings c and β − γ_a − 2c ≥ 10 − 3c. Count 1: as in Case 2, with equality at α = √(3/2), where D₁ = P^{1/6}, E₁ = P^{1/2}, D₂ ≈ P^{5/6} < P.
- Mirror case (α > 10, β ≤ 10) and Case 4 (both > 10): symmetric; savings c and ≥ 10 − 3c.
- D₁ < a always, since D₁ ≤ e^{cS} < P < a; small α is Case 1; the sum over O(L²) dyadic pairs costs e^{o(S)}.

## 5. Why the bound is new: VERIFIED
[W] Lemma 4.1 and [K] counted the number of cofactors m trivially. The new point is that the window saving and the smooth-cofactor saving multiply, because the class count is per m. An independent prediction of the same shape (θ ≤ 3/4 in the normalisation c = √(θ/2)) gives c = √(3/8).

## 6. Numerics: VERIFIED (`exponents.py`, `exponents.out`)
Over a 1500×1500 grid of (α, β) ∈ [√(2/3), 10]², plus α or β ∈ {10.0001, 12, 20, 50, 200}, the chosen γ's are ≥ 0 and the minimum saving is 0.612372 = c (min/c = 1.000000); the maximum γ is c. The LP worst case over windows is 0.61239 ≈ c for cut exponents 0.8165, 0.80 and 0.78.

# Pass 2 (the written note)

## A. Theorem S: VERIFIED
Checked: the constant γ = c above level 10 (both α > 10 and β > 10); the mirror case written out (Count 1 trivial, savings c and 10 − 3c; Count 2 with smooth k, savings 1/(2β) + γ_b ≥ c and β + 3/(2β) − 3c ≥ c, including the γ_b = 0 branch); K = log(Xx)/log 2 with (3.1) holding with equality; the Ψ range (w ≥ e^{α₀S/2} ≥ (log y)², log u = (1/2+o(1))log₂x uniformly), used only for α, β ≤ 10 with log y = L + O(S); the AM–GM step; the γ = 0 branch (there α ≈ √(2/3) and 1/(2α) + α ≥ √2); D₁ < a; the union over ≤ 3L² pairs.

**Erratum (cosmetic, applied).** The lower end of the level ranges was written √(2/3) − 1 and 1/(2θ) − 1, which can be negative while Lemma 0 needs α₀ > 0. The levels that occur are ≥ √(2/3) − log 2/S, so the ranges read [√(2/3) − 0.1, 10] and [1/(2θ) − 0.1, 4].

## B. Proposition 5: VERIFIED as a statement about the gap-proposition windows
Lower bound: Section 3 gives feasible γ's with every term ≥ c. Upper bound: as α → ∞ the inner value is at most max over γ_a of min(γ_a, 1/(2β) + (β − γ_a)/3) = 3/(8β) + β/4, equal to c at β = √(3/2). `lp.py` gives inf over β of F(∞, β) = 0.6123724 = c. On a bounded grid with α, β ≤ 6 the minimum is 0.633, at (1.22, 6), so the infimum is attained only as α → ∞. The statement concerns windows from Proposition 3.1 of [W]; it is not a bound for the problem.

## C. Theorem S′ (c = 2/3): VERIFIED
**Does Lemma 3 of [K] apply to the k largest primes?** Yes. Lemma 1 of [K] holds for any k distinct primes of b with m = b/∏p_i, and the class C_d(m) depends only on (m,d). Lemma 3 of [K] counts integer tuples in arbitrary dyadic boxes; distinctness and ordering are not needed and the count is an upper bound. Using the largest primes (rather than primes in a fixed range) gives P⁺(m) < q_k ≤ 2P_k, hence #m ≤ Ψ(x/∏P_j, 2P_k).

**Does it apply with Y = ⌊P_k^{1/2}⌋?** Yes. The hypothesis is Y·W_q(Y) ≤ min P_i = P_k, and Y·W_q(Y) ≤ 2c_E·3^{ω(d)}·P_k^{3/4}(1 + log P_k) with 3^{ω(d)} = e^{o(S)}; since P_k ≥ e^{S/(2θ)}/2 this is ≤ P_k.

**Error terms.** Each extra variable costs at most 2P_k^{−1/2} + d·e^{o(S)}/P_k ≤ e^{−η₁S} (using η₁ ≤ 1/(8θ) and P_k ≥ D₂e^{2ηS}); (P₁^{−1/2} + 1/d)(P₂^{−1/2} + 1/d) ≤ 2/P_k + 2/d²; summing over d gives e^{o(S)}(1/D₁ + e^{−(k−2)η₁S}e^{−2ηS}) ≤ e^{o(S)}(1/D₁ + e^{−(k−1)η₁S}), since η₁ ≤ 2η.

**Ψ for M cofactors:** log y = L + O(kS) and the level lies in a compact range [1/(2θ) − 0.1, 4].

**Case table: complete.** S members: [K] Lemma 4 with Mertens (log 8θ) and Lemma 0 at level 1/(2θ). L/L, L/M, M/L, M/M each use Count 1 or Count 2; L members are counted with a trivial cofactor and Z = e^{4S}, so D₂/P ≤ e^{(3θ−4)S}; a > √x > D₁.

**Optimisation.** With δ = θ − 1/(2λ) the window margin is λ − 2δ − ε ≥ λ + 1/λ − 3θ ≥ 2 − 3θ = 3η > 2η (using ε ≤ θ); with δ = 0 it is ≥ 1/(2θ) − θ ≥ 3η, because 1/(2θ) + 2θ ≥ 2. The saving is min(1/(2λ) + δ, (k−1)η₁) ≥ θ. This holds for every θ < 2/3. The last paragraph of Section 4 of the note (the value 2/3 for these counts) is again a statement about gap-proposition windows.

## Verdicts
| Part | Verdict |
|---|---|
| Count with a smooth cofactor; asymmetric windows; Ψ uniformity; case analysis (pass 1) | VERIFIED |
| Theorem S, all items (pass 2) | VERIFIED (cosmetic erratum on the lower ends of the level ranges, applied) |
| Proposition 5 | VERIFIED as a statement about gap-proposition windows |
| Theorem S′, c = 2/3 | VERIFIED (Lemma 3 of [K] applies to the k largest primes with Y = ⌊P_k^{1/2}⌋; case table complete; the rule is optimal for θ < 2/3) |
