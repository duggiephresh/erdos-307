# Erdos307.TwoCycleWindow: a divisor in a window for every 2-cycle

`lake build Erdos307.TwoCycleWindow` builds this module with no `sorry`, no `native_decide` and no added axioms.
`#print axioms` for `theorem2`, `theorem2_sig`, `prop31`, `core` and `gap_split_mul` gives `[propext, Classical.choice, Quot.sound]` in each case.
This is the Lean part of claim C62 in `CLAIMS.md` (Theorem 2 of `two-cycles/WINDOW.md`, Lemma 2.1, Proposition 3.1).

## Definitions (Basic.lean)
- `sig n = ∑_{p ∈ n.primeFactors} 1/p : ℝ`. This is the note's σ(n). `sigS S` is the same sum over a finset S.
- `ad n = ∑_{p ∈ n.primeFactors} v_p(n) · (n / p)`. This is the arithmetic derivative, defined by its closed formula. The Leibniz rule is not proved and not needed.
- `ad_eq_mul_sig`: for squarefree n, `(ad n : ℝ) = n · sig n`. This is n′ = nσ(n).

## Main statement (Main.lean)
```lean
theorem theorem2 {a b : ℕ} (ha : Squarefree a) (hb : Squarefree b) (hab : b < a)
    (hda : ad a = b) (hdb : ad b = a) {Δ : ℕ} (hΔ : 1 ≤ Δ) (hΔa : Δ < a) :
    let K : ℝ := max 1 (Real.log a / Real.log (2 * (Δ : ℝ) ^ 2))
    (∃ d : ℕ, d ∣ a ∧ (Δ : ℝ) < d ∧ (d : ℝ) ≤ 2 * sig b * K * (Δ : ℝ) ^ 3) ∨
    (∃ d : ℕ, d ∣ b ∧ (Δ : ℝ) < d ∧ (d : ℝ) ≤ 2 * K * (Δ : ℝ) ^ 3)
```
This is exactly Theorem 2 of `two-cycles/WINDOW.md`, with K, log and the windows (Δ, 2σ(b)KΔ³] and (Δ, 2KΔ³] as stated.

`theorem2_sig` reaches the same conclusion without the derivative. Its hypotheses are: a and b squarefree, `sig a * sig b = 1`, `sig a < 1`, and `b ≤ a`. The condition b ≤ a is used only to count the primes of b against log a. `theorem2` is derived from it through `cycle_sig`, which gets σ(a)σ(b) = 1 and σ(a) < 1 < σ(b) from a′ = b, b′ = a and b < a.

## Proposition 3.1 (Core.lean)
`prop31` takes:
- a and b squarefree, with σ(a)σ(b) = 1 and σ(a) < 1;
- integers D₁, E₁ ≥ 1 with D₁ < a;
- reals Ta, Tb > 0. The note assumes Ta, Tb > 1; only > 0 is needed;
- real bounds ka ≥ #{q ∣ a : q > Ta} and kb ≥ #{q ∣ b : q > Tb};
- a real X ≥ σ(b);
- the condition (3.1): X·ka/Ta + kb/Tb ≤ 1/(D₁E₁).

Conclusion: a has a divisor in (D₁, Ta·D₁] or b has a divisor in (E₁, Tb·E₁]. Here D₂ = Ta·D₁ and E₂ = Tb·E₁, as in the note.

`core` is the denominator argument for an arbitrary disjoint split. Write primes(a) = Sa ∪ La and primes(b) = Sb ∪ Lb, with La nonempty, every prime of La above Ta and every prime of Lb above Tb. Put δ₀ = 1 − σ(Sa)σ(Sb). Then:
- 0 < δ₀;
- δ₀·s_a·s_b = N for a natural number N > 0, where s = ∏S. Explicitly, N = s_a·s_b − s_a′·s_b′;
- δ₀ < σ(b)·|La|/Ta + |Lb|/Tb.

## Lemma 2.1 (Gap.lean)
- `gap_split` (finset form). Let n be squarefree, D₁ ≥ 1, T·D₁ ≤ D₂, and suppose n has no divisor in (D₁, D₂]. Then there is a threshold c such that:
  - the product of the primes of n below c is ≤ D₁;
  - every prime of n that is ≥ c is > T;
  - that large set is nonempty when n > D₁.
- `gap_split_mul` is the note's number form: n = s·A, s ≤ D₁, every prime of A is > T, and A > 1 when n > D₁.

## Simplifications and what is not formalized
- **Squarefreeness is a hypothesis.** Lemma 1.1 of `WINDOW.md` (Ufnarovski–Åhlander, Theorems 4 and 5: a 2-cycle has squarefree members) is not formalized. Nor is gcd(a, b) = 1, which Theorem 2 does not use.
- **The arithmetic derivative is defined by its closed formula**, not by the Leibniz axioms. `theorem2_sig` avoids it entirely.
- **Lemmas 1.2 and 1.3 of `WINDOW.md` (the local congruence) are not formalized.** Theorem 2 does not use them; they feed only the counting in §§4–5.
- §§4–7 of `WINDOW.md` (Corollary 1, Theorem E) are not formalized.

## Files
| File | Content |
|---|---|
| Basic.lean | `sig`, `sigS`, `ad`, `ad_eq_mul_sig`, integrality `prod_mul_sigS`, `sigS_le_card_div` / `sigS_lt_card_div` |
| Gap.lean | `NoDivIn`, `gap_split`, `gap_split_mul` (Lemma 2.1) |
| Core.lean | `core`, `prop31` (Proposition 3.1) |
| Main.lean | `cycle_sig`, `card_large_primes_le` (#primes > T ≤ log n / log T), `theorem2_sig`, `theorem2` |
