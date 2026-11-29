# Referee report on an earlier draft of BASE.md (unconditional c = 1.04)

Independent adversarial referee report, 2026-11-28, on an earlier draft of the argument of `BASE.md`. Scripts: `certify_ineq.py`
(exact-rational interval certificate, 26,615 boxes, 2.6 s), `pointwise_margins.py` (200,001-point float scan, for reporting slack
only). Outputs in `.out`. "The claim" below means that draft; its repairs are incorporated in `BASE.md`.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Verdict: REPAIRABLE. After the repairs the certified constant is c₀ = 1.04 (saving 1.04 + o(1)).

No step failed outright. Three real defects, all fixable without changing the constant:

1. **Lemma 3 is used outside its own hypothesis** (IIa, IIb-1). It assumes d ≤ e^S and k = ⌈2/ε₁⌉+2, but those cases use d up to
   e^{(w₂+ε₁)S} with w₂ up to 1.3255. The all-error term of the k-fold product is ≤ q₁^{1+k/2}e^{o(S)}/d² against the main term
   ≥ d^k e^{kε₁S}/d², a ratio ≤ d²e^{−kε₁S}. That needs kε₁ > 2·log d/S, i.e. **kε₁ > 2(w₂,max+ε₁) ≈ 2.6512**. With k = 20,002 the error
   term exceeds the main term by up to e^{0.65S}. **Fix:** k = ⌈2.66/ε₁⌉ + 2 = 26,602 (any fixed k works). Nothing else changes.
2. **III(b) assumes V ≤ U without justification.** The swap u ↔ v isn't available: a has no forced supply of k primes above e^{w₂S}
   (the WLOG α₃ ≤ β₃ gives a smooth cofactor for a, not a prime supply). **Fix (checked):** keep the modulus u², pin v, and bound the
   V > U range directly. From UV ≥ e^{w₂S}/polylog and V < e^{w₁S}: V/U ≤ V²e^{−w₂S}·polylog, so 4Vδ/U ≤ e^{2(w₁−w₂)S} = e^{−2z₀S}. The
   saving is then min(w₂, 2z₀) + 1/(2(β+ε)) ≥ c₀ + 0.2273 over the whole range (certified). So III(b) holds as stated in substance.
3. **Step 1 misquotes Theorem V.** Theorem V (C75, `ELEMENTARY_ONE.md` §4) has no "tiers" and does **not** give saving ≥ 3 for H
   members at M = 10. Its Cases 2, 2′ and 3 save min(θ, M−μ−θ), min(θ, M−3θ) and min(θ, μ−3θ) with D₁ = e^{θS}. At M = 10 a saving
   of 3 would fail (M − 5θ < 0). What *is* true, and all that's needed: the same arguments run at **θ = 1.04**. The lemmas used
   ([F] Lemma F′, [S] Lemma 2, [W] Lemmas 4.1/4.2) allow any D₁ ≤ e^{(M+1)S}, and the side conditions hold: 10 − 5.2 − η ≥ 1.04 + η, and
   M − 3θ = 6.88. So "max(α₁,β₁) > 10 ⇒ saving ≥ c₀" is correct. Only the "≥ 3" is wrong.

Cosmetic: the setup "a, b ∈ (xe^{−2S}, x]" is false (a/b ≥ 1/P₁(b) can be as small as e^{−10S}). The right statement is that both
members have log = L − O(S), which is all the Ψ and Lemma 3 counts use. "d ≤ e^S" in Lemma 3 is used only for τ(d) = e^{o(S)}
**and** (silently) for the error term. See defect 1.

## 1. Theorem V tier statements
- **"Tiers 1–2: ≥ 3 if max > 10":** misquoted (defect 3). The true statement is ≥ θ for any fixed θ that keeps M − 5θ − η ≥ θ. That holds at
  θ = 1.04 with M = 10. Non-fatal.
- **Tier 3:** C75's LAT2_b = s(t_b) + min(y₂/2, (y₁+y₂−t_a)/2) (Prop. P). This equals β₂/2 + 1/(2β₃) when t_a ≤ y₁. The claim's
  condition α₃ ≤ β₂ is stronger than needed, so the quote is correct. Case 1's three margins at general θ reduce exactly to
  t/2 + 1/(2t) ≥ θ, so they are valid at θ = 1.04. The roots are c₀ ∓ √(c₀²−1) = 0.754243, 1.325657. ✓
- **Forced supply β/2 + 1/(2z_cut):** C75 doesn't state this; it is a modification of Prop. P. The cofactor m = b/(P₁P₂) has < k−2
  primes in (e^{z_cut S}, e^{(β+ε)S}], so #m ≤ Σ_{m_ℓ} Ψ(W/m_ℓ, e^{z_cut S}) ≤ W e^{−S/(2z_cut)}·O(1)^k. Prop. P's lattice count is per m
  and unchanged. Window: Lemma F* with t_a ≤ t_b. The γ choice is feasible (γ = c₀ − 1/(2z_cut) ≤ β/2 ≤ y₂/2), and the third term is
  ≥ 1/z_cut + β − c₀ ≥ c₀ because 1/z_cut ≥ 2c₀ − β. Inside the range, z_cut = 1/(2c₀−β), so the saving is **exactly c₀** (zero slack,
  o(1) only). Below r₁ (band start), z_cut = β and the saving is β/2 + 1/(2β) ≥ c₀. ✓ It should be written out, but it is sound.

## 2. Lemma 1 (archimedean near-miss)
The algebra is correct. 1 − A₁B₁ = A₂B + A₁B₂ > 0 whenever a_{>Z} > 1 or b_{>Z} > 1 (if A₁B₁ = 0 it equals 1). The upper bound is
2(log₂x+O(1))·L/Z + L²/Z² ≤ 3L log₂x/Z for Z ≥ L. The denominator divides a≤b≤. This is **the same lemma as C62's key step**
(1 − σ(s_a)σ(s_b) ∈ (1/(s_a s_b))ℤ₊, bounded by the cycle equation; Lean-checked `core`), stated at an arbitrary cutoff Z. For the
pins: A₁B₁ ∈ [1−δ, 1) with B₁ ≤ log₂x + O(1) forces A₁ ≥ 1/(2log₂x). So pinning one factor given the other costs only polylog. ✓

## 3. Lemma 2
- **Injectivity:** the largest prime in the symmetric difference appears in exactly one denominator. ✓
- **Spacing:** n₁′n₂ − n₂′n₁ is a nonzero integer over n₁n₂ ≤ 4B². ✓
- **For primes q₁:** the spacing of 1/q is ≥ 1/(4Q²). ✓

## 4. Lemma 3 (composite Estermann above √q)
- **Orthogonality:** for h with q₁ = d²/gcd(h,d²) there are φ(q₁) residues.
- **Coprimality:** (n,d) = 1 but n̄ only needs (n,q₁) = 1. Möbius over the primes d₀ of d not dividing q₁ gives n = en₁, a sum of
  length R/e with frequency h′ē, which is a unit. ✓
- **Estermann and completion:** |K(m,n;q)| ≤ τ(q)q^{1/2}(m,n,q)^{1/2}, and gcd(h′,r,q₁) = 1. So the error is ≪ q₁^{1/2}τ(q₁)log q₁ per e,
  and τ(d)³ is generous (τ(d²) = 3^{ω(d)} ≤ τ(d)^{1.585}).
- **Main term:** (R/(eq₁))·c_{q₁}(unit), and c_{q₁}(unit) = μ(q₁), so |·| ≤ 1. ✓
- **Cross terms:** for an error set T, the ratio to ∏R_i is ≤ q₁^{1−k+|T|}·(q₁^{1/2}/d)^{|T|}·e^{−ε₁|T|S}·e^{o(S)}.
  - For 1 ≤ |T| ≤ k−1 this is ≤ e^{−(ε₁−o(1))S}, for every q₁ | d². ✓
  - For T = ∅ and q₁ > 1: Σ q₁^{1−k} ≪ 1. ✓
  - **For T = all, the ratio is ≤ d²e^{−kε₁S}, which needs d ≤ e^{kε₁S/2}** (defect 1).
- **Uniformity in k:** k is a fixed constant (20,002, or 26,602 after the fix). (log₂x)^k = e^{k log₃x}, S^k dyadic boxes, k!, (O(1))^k prime
  sums and e^{k·o(S)} divisor factors are all e^{o(S)} for fixed k. The result is valid for x ≥ x₀(k): wholly ineffective, as in
  C72/C73. That is acceptable for a statement with o(1). No hole.
- This is in substance C61's refereed [K] Lemma 3 (`SUBEXP.md` §Lemma 3). Its condition Y·W_q(Y) ≤ min P_i leads to the same
  requirement (k−2)ε₁ ≳ 2 log d/S.

## 5. The congruence and the peeling
Write a = de, so b = a′ = d′e + de′. Then a/b ≡ de/(d′e) ≡ d/d′ (mod d²), using gcd(d′,d) = gcd(e,d) = gcd(b,d) = 1 (d squarefree).
b′/b = Σ_{p|b} 1/p, so Σ P̄_i ≡ d/d′ − m′/m (mod d²). ✓

The count is over b (cycles are determined by either member), with b counted once per tuple. A union bound over d | a is legitimate,
because the congruence is *implied* by d | a, so #{b : ∃d} ≤ Σ_d #{b : congruence mod d²}. Σ_{d ≥ e^{w₁S}} d^{−2} ≪ e^{−w₁S} is the right
weight, since each d contributes main term ∏R_i/d² and R_i > d means there is no "+1". In III(c) the modulus v is part of b, while the
count is over a = u·q₁·M·a_>. These are disjoint factors of a. v is union-bounded (Σ_v 1/v²), the pin restricts q₁ given (u, M, v),
and Lemma 3 counts a_>'s k primes given everything else. **No freedom is used twice.**

## 6. The cases
- **Exhaustive:** IIa / IIb / III, then IIb-1/IIb-2, then III(a)–(d) by "has a prime in (e^{z₀S}, e^{w₁S})". A prime in [e^{w₁S}, e^{w₂S}]
  would itself be a window divisor. ✓
- **Greedy u < e^{w₁S}:** the primes are ≤ e^{z₀S}, which equals the window ratio. ✓
- **u < e^{(w₁−z₀)S} when a has a prime q ∈ (e^{z₀S}, e^{w₁S}):** descend from uq ≥ e^{w₁S} by removing u's primes. Steps are ≤ e^{z₀S},
  and the descent ends at q < e^{w₁S}, so it hits the window. ✓ The same argument gives uq₁ < e^{w₁S}, which III(c) needs.
- **IIb-2, "≫ L/S primes in (e^{z₀S}, e^{w₁S})":** a = u·(mid primes)·(< k primes, each ≤ 2e^{10S}), log a ≥ L/2 − O(S), and u < e^{w₁S}.
  So the mid part has log ≥ L/2 − O(kS), and ≥ (L/2 − O(kS))/(w₁S) primes. ✓
- **IIb-2, v-greedy:** a window divisor of v would include any prime of v in [e^{d_min S}, e^{(z₀−ε₁)S}], so v's primes are < e^{d_min S}.
  Steps < e^{d_min S} then land in the window because 2d_min ≤ z₀ − ε₁ (inequality 3a). ✓
- **IIb-2, Lemma 1 at Z = e^{(z₀−ε₁)S}:** a≤ | u. ✓
- **III(a):** Lemma 1 at e^{z₀S} with a≤ = u, b≤ = v. ✓
- **III(b):** a_{>Z} > 1 holds. Pin v′/v given u = a_{≤e^{w₂S}} (no primes of a in (e^{z₀S}, e^{w₂S}]). b supplies ≥ k primes above
  e^{z_cut S} > e^{w₂S} ≥ u·e^{z₀S}. Lemma 2 gives ≤ 4V²δ + 1 values of v. The V ≤ U assumption is defect 2 (fixed).
- **III(c):** Lemma 1 at q₁ − 1 has a≤ = u and b≤ = v (b has no primes in (e^{z₀S}, e^{w₂S}]), so γ + δ ≥ ρ; with γ + ρ ≤ w₁ this gives
  δ ≥ 2ρ − w₁. The pin at e^{w₂S} constrains A₁ = u′/u + 1/q₁ + M′/M given (u, M, v), so 1/q₁ lies in an interval of polylog·e^{−w₂S}, and
  Σ1/q₁ ≤ 4Qδ + 1/Q. The M-sum: ω(M) ≥ θL/(w₁S) with primes in (e^{z₀S}, e^{w₁S}], so Σ1/M ≤ (log(w₁/z₀)+o(1))^ω/ω! = e^{−(θ/(2w₁)+o(1))S}.
  The rest of a_> is (β+ε)-smooth of size x^{1−θ}, which saves (1−θ)/(2(β+ε)). Together this is ≥ 1/(2(β+ε)) because w₁ < β.
  Uniformity in θ comes from Rankin. ✓ (Plausible and standard, but it should be written out.)
- **III(d):** "symmetric" is not literal. Checked directly: the modulus is u², the variables are k primes of b_> (forced supply, each
  > e^{w₂S} ≥ u·e^{ε₁S}), Lemma 1 at p₁ − 1 has b≤ = v and a≤ = u, the pin is on 1/p₁ given (v, M, u), and the M-sum and Ψ use b's
  primes. The saving is the same, and there is no "< k" branch. ✓

## 7. Numerical inequalities: certified over the whole range
β ∈ [r₁ − ε, r₂] = [0.7542429, 1.3256571] (rational enclosures of the roots), certified in exact rationals by monotone interval bounds
with bisection. Inequality 4's inner minimum is taken at the breakpoints of a piecewise-linear function over a superset ρ-range.
All of the claim's inequalities hold.

| inequality | min slack (pointwise) |
|---|---|
| I1 z₀ > 0 | 0.3608 |
| I2 (0.0764 margin) | +1.2e−5 |
| I3a / I3b | +3.7e−5 / +4.3e−5 |
| I4 (0.0765 margin) | +1.2e−5 |
| IIa saving w₁ + 1/(2(β+ε)) − c₀ | +1.2e−5 (from ε₁ > ε/(2β²)) |
| IIb-2 saving | +1.0e−4 |
| forced supply | 0 exactly (identity) |
| III(b), and its V > U fallback | +0.3608, +0.2273 |
| Lemma 3 hypothesis d ≤ e^S | **fails, by up to 0.3256** (defect 1) |

The 0.0764/0.0363/0.0941/0.0765 margins are not needed: the proof only needs slack ε₁ + o(1). So the real slack in III and IIb-2
is ≈ 0.04–0.09. **What binds is IIa (≈ ε₁) and the forced supply (exactly 0)**, and both hold with margin ≥ 0.

## 8. Consistency with the earlier caps
No proved theorem is contradicted.
- **The known cap on "arbitrary-target bounds" (max over {C_d} ≥ D₂ − D₁)** concerns the per-modulus "+1" of one- and two-variable counts.
  Lemma 3 works with k ≫ 1 variables strictly above d, where the true density ∏R/d² has no "+1". And the floor still allows constant
  improvements; the shape √(log x·log₂x) is unchanged here.
- **"Uniform-in-m bounds capped at θ = 2"** describes bounds uniform in the smooth cofactor m with windows from a fixed source. The new
  proof is **not uniform in m**. Lemma 1 forces uv ≥ Z/polylog at every cutoff Z, and Lemma 2 pins v′/v (or 1/q₁) to a
  polylog·e^{−w₂S} interval. These archimedean constraints on the cofactor are outside the capped class.
- **A heuristic converse** reasoned at Theorem V's binding class and dismissed the escape with "a single-level member has no
  lower log-mass". Lemma 1 at a variable cutoff says exactly that the *pair* cannot both lack lower mass: a≤b≤ ≥ Z/polylog. That makes
  windows [e^{w₁S}, e^{w₂S}] with w₂ < z_cut available below the variables, which is exactly what that heuristic did not
  allow for. Theorem V's game modelled members by their top three levels only and so could not see this. So the caps and this claim
  are about different method classes, and both can be true.

## 9. Novelty
- **Internal:** Lemma 1 = C62's key step. Lemma 3 = C61's [K] Lemma 3 (both refereed). Lemma 2 is elementary. The *combination*
  (near-miss at multiple cutoffs, rational spacing pins, Estermann strictly above √q with forced prime supply) appears in no C-claim
  C1–C76 (CLAIMS.md searched for near-miss, spacing and pin).
- **External:** StackExchange API (MathOverflow and math.SE, "arithmetic derivative cycle" / "2-cycle"): nothing relevant. Web searches
  for arithmetic-derivative 2-cycle density with Kloosterman/Estermann found nothing. The arXiv API (export.arxiv.org) did not answer
  from this machine, so a last-6-months arXiv listing was **not** obtained. A web search surfaced only unrelated recent papers
  (2511.21283, 2605.21802). New as far as checked, with that gap named.

## Required write-up before promotion
1. Restate Lemma 3 with k ≥ ⌈2(w₂,max+ε₁)/ε₁⌉ + 2 (or d ≤ e^{λS} and kε₁ > 2λ).
2. Replace "using V ≤ U" in III(b) with the two-range bound (saving min(w₂, 2z₀) + 1/(2(β+ε)) when V > U).
3. Replace the Step 1 "≥ 3" with "≥ θ at θ = c₀, M = 10" and cite C75 Cases 2, 2′ and 3.
4. Write out the forced-supply variant of Prop. P, III(d), and the M-sum/Ψ combination in III(c).
5. Correct the setup size range.

A second independent pass on III(c)/(d) at full detail is recommended (it was done: `../base-pass2/`, `../base-pass3/`).
