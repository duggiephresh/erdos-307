# The reciprocity sum rule as a reusable tool, with corollaries (2026-11-28)

Status: LEAN for the theorems marked Lean (build completes; all 16 theorems checked on 2026-11-28, and the four T6
theorems added on 2026-11-30, depend only on propext / Classical.choice / Quot.sound; no sorry, no native_decide);
the items marked paper, numerics or COMPUTED are not Lean.

Notation: S a finite set of odd positive integers, N = ΠS, T = ΣS, m = |S|, a = #{x ≡ 3 mod 4},
b = #{x ≡ 3, 5 mod 8}, s = (−1)^a.

## Theorems (Lean unless marked)
- **T1 reciprocity sum rule** (`recip_sum_rule`): S pairwise coprime with Π_{y≠x} y ≡ c_x (mod x) for arbitrary c_x:
  (−1)^{a(a−1)/2} = Π_x (c_x / x). Special cases `recip_one` (c ≡ 1 ⇒ a ≡ 0, 1 mod 4), `recip_neg_one` (c ≡ −1 ⇒
  a ≡ 0, 3), `recip_sq`. Paper only: mixed signs; constant c gives (c/N).
- **T2 general mod-8 law** (`card_mod8_general`): Σ N/x = vN + c ⇒ m ≡ v + (c − 1)N + 2a + s (mod 8). No coprimality.
- **T3 value theorems**: `value_card_pos`: Σ N/x = vN + 1 ⇒ m ≡ v + 1 (mod 8). `value_card_neg`: Σ N/x + 1 = vN ⇒
  m ≡ v − 1 (mod 8) (Znám is v = 1). Rational forms `giugaSequence_odd_card`, `znam_value_odd_card`.
- **T4 prime corollaries** (definitions local, standard): `odd_giugaNumber_card`: an odd Giuga number n has
  Σ_{p|n} 1/p − 1/n = v ∈ ℕ and ω(n) ≡ v + 1 (mod 8). `odd_ppn_card`: an odd primary pseudoperfect number has
  ω(n) ≡ 0 (mod 8). Squarefreeness proved in both cases.
- **T5 all-odd coprime Erdős #307** (`erdos307_all_odd_laws`, `_card_mod8`, `_mod16`): with a over P ∪ Q:
  (i) a ≡ 0, 1 (mod 4); (ii) Σ_P x ≡ Σ_Q x ≡ M(P)M(Q) (mod 16); (iii) |P| ≡ 2a_P + s + 4b_Q and
  |Q| ≡ 2a_Q + s + 4b_P (mod 8). So |P|, |Q| are odd and |P| + 2a_P ≡ |Q| + 2a_Q ≡ (−1)^a (mod 4). No table in
  (|P|, |Q|) mod 8 alone. No small all-odd example can exist (mass needs |P| + |Q| ≥ 1412).
- **T6, 2 ∈ P (all seven items are Lean since 2026-11-30; claim C82)**: P = {2} ∪ P′, counts on U′ = P′ ∪ Q,
  cnt1 = #{x ≡ 1 mod 4}, s′ = (−1)^{a′}. P and Q are disjoint and all elements of P ∪ Q are pairwise coprime.
  There is no parity assumption on |P|.

| Item | Law | Uses | Lean (`lean/Erdos307/TwoInP.lean`) |
|---|---|---|---|
| 1 | \|Q\| even | 2-adic | `t6_coprime_pure_2adic` |
| 2 | (−1)^{a′(a′−1)/2} = (−1)^{b′} | quadratic reciprocity | `two_mem_reciprocity` (parity form) |
| 3 | M(Q) ≡ M(P′)(1 + 2T(P′)) (mod 16) | 2-adic | `t6_coprime_pure_2adic` |
| 4 | \|P′\| ≡ a′ (mod 2) | 2-adic | `t6_coprime_pure_2adic` |
| 5 | T(Q) ≡ 2s′ + 8(b′ + b_Q) (mod 16) | 2-adic | `t6_coprime_pure_2adic` |
| 6 | Σ_{P′} x ≡ −a′ (mod 4) | both | `t6_coprime_all` |
| 7 | cnt1(U′) ≡ 2 (mod 4) | both | `two_mem_reciprocity` |

`t6_coprime_all` and `t6_prime_all` prove all seven items, for pairwise coprime integers and for primes. All names are
in `Erdos307.TwoInP`. Item 2 uses T1 (`K1.recip_sum_rule'`).

## T6: numerics and pruning (COMPUTED, not Lean)
`check_t6.py` (output `check_t6.out`) uses random samples of odd primes < 500, not solutions.
- **Implications.** Of 200,000 trials, 1,534 pairs satisfy the two forcing identities mod 16. Of those, 744 also satisfy
  item 2, and none of the 744 fails any item. The other 790 pairs all fail items 2, 6 and 7, and none fails items 1, 3,
  4 or 5. The script also checks the Jacobi-product formula directly on the first 200 of the 1,534 pairs.
- **No new exclusions.** C57's Theorem B′ already gives max(P ∪ Q) ≥ 577.
- **Taken alone, item 7 prunes about 75% of supports.** It holds for 4,912 of 20,000 random supports with 59–69 odd
  primes (24.56%). They were not filtered by mass or by the Legendre conditions. C57's Theorem B′ search over the
  primes ≤ 571 already uses item 7 as its mod-4 rule, so this is not an extra saving there. Item 2 is the product of the Legendre
  conditions in C56's system, so it adds no pruning there.
- **Splits.** This uses one random support of each size that passes items 2 and 7. All seven items hold for 3.07% of
  40,000 random splits at |U′| = 60, and for 3.16% at |U′| = 59 (about 1/32).

## Relation to earlier results
Earlier formalisations (in a working development that is not published; an earlier version of this report wrongly
placed them in unit-fraction-solutions) already contain: the pair product and the ε = ±1 rules, the mod 4 Giuga / Znám
laws, the all-odd Erdős law on the union, and the c-law (T6 (2), (7)). T6 (1) was known there for primes. For coprime
integers, T6 (1), (3), (5), (6) were known under the hypothesis `Odd P.card` only. The mod 8 law was known for ε = +1
and Znám.
New here: T1 for arbitrary residues; T2; T3 for ε = −1 and general v; T4 in number language; T5 (ii), (iii) (per-side
laws mod 8 and 16). **In T6, item 4 is entirely new, and items 5 and 6 are new for even |P|** (including the compact
form Σ_{P′} ≡ −a′ (mod 4)). Items 1 and 3 are now also stated for coprime integers without `Odd P.card`; the argument
is the same. "New" here means compared with those formalisations.
Literature novelty of T4 and T6 was not checked.

## One-liners (no Lean)
Znám with any right-hand side v: odd ⇒ m ≡ v − 1 (mod 8), a ≡ 0, 3. Brenton–Joo Π_{j≠i} ≡ 1 systems: m ≡ v + 1,
a ≡ 0, 1. Fixed residue c: (−1)^{a(a−1)/2} = (c/N). Weighted x_i | kΠ ± 1: (±k/N). Classical Sylvester / Curtiss
sets contain 2 (rule silent).

Numerics: check.py: 0 failures (26-term odd Giuga a = 16; 24-term odd Znám a = 12; 6,154 + 10,453 random pairs with
the hypotheses imposed mod 16). Files: lean/K1/{Basic,Corollaries,Mod16}.lean, Axioms.lean, check.py, check_out.txt.
T6: lean/Erdos307/TwoInP.lean, check_t6.py, check_t6.out.
