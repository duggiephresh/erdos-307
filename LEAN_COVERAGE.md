# Lean coverage

Every claim with status LEAN in `CLAIMS.md`, mapped to the declaration that carries it. "What is checked" is the
Lean statement: read it before relying on the prose. All axiom prints below were produced by `scripts/axioms.sh`
on 2026-11-28 (Lean `v4.36.0`, Mathlib `v4.36.0`); the full output is `scripts/axioms_output.txt`.

**Trust boundary.** Every declaration listed depends only on `propext`, `Classical.choice`, `Quot.sound`: no
`sorryAx`, no `native_decide` / `ofReduceBool`. `#print axioms` cannot see vacuous hypotheses; for the existence
claim (C1) the statement is an existential with no hypotheses, and for the others the hypotheses are the ones
written in the claim.

## This repository (`lean/`)

Build: `cd lean && lake exe cache get && lake build`, then `lake env lean Axioms.lean`. The `Nearmiss` and `CloseCert` libraries (added 2026-12-12) need the PrimeCert package (b-mehta/PrimeCert@d84a15c, pinned in `lakefile.toml` and `lake-manifest.json`).

| Claim | Declaration | File |
|---|---|---|
| C2 | `Erdos307.forcing`, `Erdos307.disjoint_of_solution` | `lean/Erdos307/Forcing.lean` (vendored from unit-fraction-solutions@29ba6dd, unchanged) |
| C4 | `Erdos307.no_unbounded_family_coprime307` | `lean/Erdos307/Antichain.lean` (statement and proof copied verbatim from the working development) |
| C38 | `Erdos307.K1.recip_sum_rule`, `recip_sum_rule'`, `recip_one`, `recip_neg_one`, `recip_sq` | `lean/K1/Basic.lean` |
| C39 | `Erdos307.K1.card_mod8_general`, `value_card_pos`, `value_card_neg`, `giugaSequence_odd_card`, `znam_value_odd_card` | `lean/K1/Corollaries.lean` |
| C40 | `Erdos307.K1.erdos307_all_odd_laws`, `erdos307_all_odd_card_mod8`, `erdos307_all_odd_mod16` | `lean/K1/Corollaries.lean`, `lean/K1/Mod16.lean` |
| C41 | `Erdos307.K1.odd_giugaNumber_card`, `giugaNumber_eq`, `odd_ppn_card` | `lean/K1/Corollaries.lean` |
| C56 (cardinality bound only) | `Erdos307.MinSize.allOdd_card_ge_1414` | `lean/Erdos307/MinSize/` (`Main.lean`; see `README.md` there). Not in Lean: the product bound 10^2523.9. |
| C62 (squarefreeness as a hypothesis) | `Erdos307.TwoCycleWindow.theorem2`, `theorem2_sig`, `prop31`, `core`, `gap_split_mul` | `lean/Erdos307/TwoCycleWindow/` (`Main.lean`; see `README.md` there). Not in Lean: squarefreeness of 2-cycle members (Ufnarovski–Åhlander Theorems 4, 5), the local congruences, the counting of `two-cycles/WINDOW.md` §§4–7 and Theorem E. The derivative is defined by its closed formula; `theorem2_sig` does not use it. |
| C78 (a) | `Erdos307.PrimeReciprocalGraph.turan_chromatic_mass`, `turan_chromatic_mass'`, `chromatic_mass_le`, `prime_reciprocal_sum_ge_two` | `lean/Erdos307/PrimeReciprocalGraph.lean` (added 2026-11-29; axioms printed then: `propext`, `Classical.choice`, `Quot.sound`; `scripts/axioms_output.txt` predates it). |
| C81 (divisibility and non-vanishing only) | `Erdos307.two_solutions`, `sq_dvd_det`, `sq_inter_dvd` (also `det_ne_zero`, `sq_lt_max`) | `lean/Erdos307/TwoSolutions.lean` (added 2026-11-30; axioms printed then for the first three: `propext`, `Classical.choice`, `Quot.sound`; `scripts/axioms_output.txt` predates it). Not in Lean: the size bounds with X in Lemmas S and S2, Theorems A, R, R2, R3 and R4, Proposition K (the asymptotic Kabatiansky–Levenshtein bound), Lemma C of the support-count note, and the numerical constants. `two_solutions` has its own size bound, (gcd(a, a′)·gcd(b, b′))² < max(a′b, ab′). The counts do not use it. |
| C82 (the seven laws; not the pruning) | `Erdos307.TwoInP.t6_prime_all`, `t6_coprime_all`, `t6_coprime_pure_2adic`, `two_mem_reciprocity` | `lean/Erdos307/TwoInP.lean` (added 2026-11-30; uses `K1.recip_sum_rule'`; axioms printed then: `propext`, `Classical.choice`, `Quot.sound`; `scripts/axioms_output.txt` predates it). |
| C96 (elementary core only) | `Nearmiss.lemmaC_det_identity`, `partnerMap_dd2`, `lemmaC_i`, `lemmaC_ii`; `tauStar_quadratic`, `tauStar_smaller_root`, `tau_limit_point`, `five_sixteenths_sub_tauStar`; `ri_stepA`, `ri_stepB`, `ri_tau`; `cycle_exists_below`, `GapLadderInputs.tower`, `gap_above_tauStar` | `lean/Nearmiss/` (`L1_LemmaC.lean`, `L2_TauStar.lean`, `L3_Cycle.lean`, `L5_Wrapper.lean`, definitions in `StepModel.lean`; added 2026-12-12; axioms printed then for every name listed: `propext`, `Classical.choice`, `Quot.sound`, by `lake env lean Axioms.lean` and `scripts/axioms.sh`; `scripts/axioms_output.txt` predates it). Lemma C's curvature bounds and partner bound are hypotheses; the analytic inputs (RH, Lemma A, Proposition C2, Caro–Wei, the ratio argument of NOTE-2 §7) are the fields of the structure `GapLadderInputs`, so `gap_above_tauStar` is conditional on them. The statements are over ℝ with rational literals. |
| C97 (the pairing) | `Nearmiss.lock_sum_corrected`, `lock_pair_eq_corrected`, `capT_admissible` | `lean/Nearmiss/L4_Lock.lean` (added 2026-12-12; axioms printed then for every name listed: `propext`, `Classical.choice`, `Quot.sound`, by `lake env lean Axioms.lean` and `scripts/axioms.sh`; `scripts/axioms_output.txt` predates it). Proved once for any cap with c(x) ≤ (13x + 1)/8, equality only at x = 1/3; `capT` is the note's c. The file also keeps the original cap of the reviewed draft (`capL`, `*_original`). Not in Lean: the equality case of the full sum, the class statement of `gap-ladder/NOTE-3.md` §7.1 and the bookkeeping of §7.3. |
| C98 | `CloseCert.half_solution` (with `CloseCert.isSolution_of_check`) | `lean/CloseCert/Half.lean`, `Basic.lean`, `Tactic.lean` (added 2026-12-12; uses PrimeCert d84a15c; the identity is checked by `decide +kernel`, no native code; axioms printed then for every name listed: `propext`, `Classical.choice`, `Quot.sound`, by `lake env lean Axioms.lean` and `scripts/axioms.sh`; `scripts/axioms_output.txt` predates it). |

The commit is the one that contains this file (the K1 and antichain sources were added in the first commit of
version 0.1.0).

## Other repositories

| Claim | Declaration | Repository @ commit | File |
|---|---|---|---|
| C1 | `Erdos307.coprime_one_notMem_solved` | [unit-fraction-solutions@29ba6dd](https://github.com/duggiephresh/unit-fraction-solutions/tree/29ba6dd3a62d41e2be8b26329a8117e5c8bee79d) | `lean/Erdos307/CoprimeSolution.lean` |
| C1 | `UnitFractions.erdos307_coprime_one_notMem` (Palomar package; PALOMAR-2026-11-26-000045) | [palomar-unit-fractions@d8766ce](https://github.com/duggiephresh/palomar-unit-fractions/tree/d8766ce13e8b233be387eb63e61b6c209f6f2cf5) | `Challenge.lean`, `Solution.lean` |
| C37 | `Erdos307.OddLength.odd_giuga_value_card_mod_eight`, `odd_znam_card_mod_eight`, `odd_giuga_card_ne_14_22`, `odd_znam_card_ne_12_20` | [unit-fraction-solutions@29ba6dd](https://github.com/duggiephresh/unit-fraction-solutions/tree/29ba6dd3a62d41e2be8b26329a8117e5c8bee79d) | `lean/Erdos307/OddLength.lean` |
| C37 | `OddLength.odd_giuga_card_mod_eight`, `odd_znam_card_mod_eight`, `odd_giuga_card_ne_14_22`, `odd_znam_card_ne_12_20` (Palomar package) | [palomar-odd-length@a7a4bec](https://github.com/duggiephresh/palomar-odd-length/tree/a7a4bec0924c120a54da1fe7c419ebaa39e09caf) | `Challenge.lean`, `Solution.lean` |
| C38 (c ≡ ±1 cases) | `Erdos307.Reciprocity.znam_type`, `giuga_type` | [unit-fraction-solutions@29ba6dd](https://github.com/duggiephresh/unit-fraction-solutions/tree/29ba6dd3a62d41e2be8b26329a8117e5c8bee79d) | `lean/Erdos307/Reciprocity.lean` |
| C2, C3 (Bonfioli's) | `rigidity_coprime`, `solution_structure`, `erdos307_barrier_closed`, `erdos307_sixty` | [ElVec1o/erdos307@36c3b79](https://github.com/ElVec1o/erdos307/tree/36c3b7979a77e003fcf47016e41f2f7133495415) | `lean/Erdos307/Rigidity.lean`, `Closed.lean`, `Sixty.lean` (his axiom report: `lake env lean Check.lean` there; not re-run by us) |
| related (not a #307 claim) | `AsoTuran.conjecture_4_1`, `conjecture_4_1_connected` (PALOMAR-2026-11-28-000044; the two-zone prover tool) | [aso-turan-lean@3d9b73d](https://github.com/duggiephresh/aso-turan-lean/tree/3d9b73d7f516da83a4017b3619ea27e18b4c0398) | `Challenge.lean`, `Solution.lean` |

## Coverage audit

**17 of 129 claims** in `CLAIMS.md` have a Lean component: 14 anchored in this repository's `lean/`, 5 held in
other repositories (C2 and C38 have both). An anchor names a claim; it does not mean the whole claim is formalised:
the anchor line and the tables above say which part is. Re-run:

    python3 scripts/coverage.py

Each Lean file that carries a claim has, right after its imports, a line

    -- Claims: C82 (the seven laws; see CLAIMS.md and LEAN_COVERAGE.md)

The script reads those lines and the "Other repositories" table, lists every claim with a Lean component, and
exits with status 1 if a `CLAIMS.md` row that mentions LEAN has neither an anchor nor an external row, or if an
anchor names a claim that does not exist. For C2 and C4 the anchor is in `lean/Erdos307.lean`, so the vendored
files stay byte-identical to their sources.

### What is not formalised, and what blocks it

| Claims | Formalised | Blocked on |
|---|---|---|
| C56 | the cardinality bound 1414 | the product bound 10^2523.9 is not stated in Lean |
| C62 | Theorem 2, with squarefreeness as a hypothesis | squarefreeness of 2-cycle members (Ufnarovski–Åhlander), the local congruences and the counting of `two-cycles/WINDOW.md` §§4–7 |
| C81 | the divisibility and non-vanishing statements | the counting theorems: the linear-programming bound of Proposition K and the size estimates |
| C82 | the seven laws | the pruning measurements (COMPUTED) |
| C96, C97 (near-misses) | C96: Lemma C's algebra, τ*, the rational cycle and a wrapper with the analytic inputs as hypotheses; C97: the pairing inequality | RH and the analytic lemmas (Lemma A, the Fourier part of Proposition C2, Corollary C1's counting, Caro–Wei); for C97 the class statement and the logarithmic bookkeeping |
| C91–C93 (near-misses) | none | RH, the Saffari–Vaughan mean square, the large sieve and Kusmin–Landau; Mathlib has no prime number theorem in short intervals |
| C83, C86–C88 (square moduli, small multipliers) | none | Merikoski's Type I/II estimates, stationary phase modulo p², the sieve decomposition; the sieve counts are numerical integrals |
| analytic density and counting theorems (for example C30–C36, C52–C54, C61, C80) | none | sieve theorems (Selberg, Halberstam–Richert), Siegel–Walfisz, Weil–Bombieri; none is in Mathlib |

"Mathlib does not carry it" is a statement about the library, not about difficulty: a step listed here may turn
out not to need the named theorem once it is written in the right form.

## View in Lean

- Coprime #307 solution: [CoprimeSolution.lean](https://github.com/duggiephresh/unit-fraction-solutions/blob/29ba6dd3a62d41e2be8b26329a8117e5c8bee79d/lean/Erdos307/CoprimeSolution.lean)
- Odd-length theorems: [OddLength.lean](https://github.com/duggiephresh/unit-fraction-solutions/blob/29ba6dd3a62d41e2be8b26329a8117e5c8bee79d/lean/Erdos307/OddLength.lean), [palomar-odd-length Challenge.lean](https://github.com/duggiephresh/palomar-odd-length/blob/a7a4bec0924c120a54da1fe7c419ebaa39e09caf/Challenge.lean)
- Reciprocity rule and all-odd laws: [`lean/K1/`](lean/K1/)
- Antichain theorem: [`lean/Erdos307/Antichain.lean`](lean/Erdos307/Antichain.lean)

## Axiom output (2026-11-28)

Every line of `scripts/axioms_output.txt` reads `depends on axioms: [propext, Classical.choice, Quot.sound]`:
28 declarations across 5 projects (this repository, unit-fraction-solutions, palomar-unit-fractions,
palomar-odd-length, aso-turan-lean). The builds were up to date, so `lake build` replayed cached artefacts rather
than recompiling from scratch; a clean rebuild of this repository's `lean/` takes about 45 s once Mathlib's cache
is present.

## Not in Lean

Everything with status REFEREED, PROOF-UNREFEREED, HEURISTIC or CONJECTURE. In particular C3 is Bonfioli's Lean,
not ours. The pruning measurements in C82 (COMPUTED) and the counting theorems of C81 are not in Lean.
