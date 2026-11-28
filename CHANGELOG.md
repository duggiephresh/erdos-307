# Changelog

Versions follow `VERSION`. Every change of a claim's status is listed here with its date.

## Unreleased (2026-11-28)

- `CLAIMS.md`: added C42–C51 (derivative frame): Theorem U (upper density, bracket [0.2968, 0.4282]), partial results and a heuristic
  for prime values of n′ (prior art: Ufnarovski–Åhlander, Conjecture 9 and Theorem 10), the 2-adic lemma, the triple-density
  heuristic, the falsity of the naive collision hypothesis, a conditional reduction from a dyadic collision bound, Theorem R, and a
  conditional sketch. C36 gained a note on the equivalence with liminf ≥ c.
- New evidence: `derivative-density/push/`, `derivative-density/collision/`; new reviews: `reviews/derivative-density-push/`,
  `reviews/derivative-density-collision/`.

- `CLAIMS.md`: added C52 (REFEREED): the members of 2-cycles of the arithmetic derivative, equivalently of prime solutions of #307, have
  density zero, #{n ≤ x : n″ = n, n′ ≠ n} ≪ x·log₄x/(log₂x)^{1/2}, by a per-pattern sieve plus Kolmogorov–Rogozin. The set is
  conjecturally empty; #307 is not decided.
- New evidence: `two-cycles/`; new review: `reviews/two-cycles/`.
- `CLAIMS.md`: added C53 (REFEREED): #{n ≤ x : n″ = n, n′ ≠ n} ≪ x·(log₂x)²/log x, improving C52 (which gained the note "improved by C53");
  the model step is the Erdős–Kátai argument in model form. Added C54 (REFEREED): at most (log₃x + C)·x^{2−α−β} 2-cycles with largest
  primes above x^α and x^β. Added C55 (REFEREED, elementary): at most 2^{π(y)}·exp(−y^{e^{−2}−o(1)}) prime solutions with all primes ≤ y.
  The set of cycle members is conjecturally empty; #307 is not decided.
- New evidence: `two-cycles/SHARPER.md`, `two-cycles/FIXED_SIZE.md`, `model_conc.py`, `keylemma_fine.py`; new review: `reviews/two-cycles-sharper/`.
- `CLAIMS.md`: added C58 (REFEREED): #{n ≤ x : n″ = n ≠ n′} ≪ x·(log₃x)²(log₂x)⁹/log²x, unconditional. Added C59 (REFEREED after a one-line fix now incorporated in Lemma D2):
  ≪ x·(log₃x)²(log₂x)¹⁴/log³x. C53 gained the note "improved by C58, C59". Added C60 (REFEREED, a limitation of a class of methods, not a statement about cycles):
  ≥ x^{2−α−β−μ−o(1)} admissible frames, which exceeds x on the diagonal t < 1/3. The set of cycle members is conjecturally empty; #307 is not decided.
- New evidence: `two-cycles/LOG_POWERS.md`, `two-cycles/BARRIER.md`, `theta.c`, `theta_table.py`, `nearmiss_count.py`; new reviews: `reviews/two-cycles-logpowers/`, `reviews/two-cycles-barrier/`.
- `CLAIMS.md`: added C56 (REFEREED, computer-assisted): if 2 ∉ P∪Q then |P∪Q| ≥ 1414 and ∏P, ∏Q > 10^2523.9 (Legendre conditions as one GF(2) system over the support, with a re-verified certificate at level 1412).
  Added C57 (REFEREED, exhaustive search): max(P∪Q) ≥ 503. #307 is not decided.
- New evidence: `min-size/`; new review: `reviews/min-size/`.
- `lean/Erdos307/MinSize/`: Lean proof of the cardinality bound of C56, `Erdos307.MinSize.allOdd_card_ge_1414` (if 2 ∉ P∪Q then |P∪Q| ≥ 1414); axioms propext, Classical.choice, Quot.sound. C56 status becomes LEAN (cardinality bound); the product bound stays REFEREED.

## 0.1.0 (2026-11-28)

First structured release, replacing the earlier "notes" README.

- Repository renamed from `erdos-307-notes` to `erdos-307`; title "Erdős #307".
- `CLAIMS.md`: one row per claim (C1–C41) with a fixed status scale (LEAN, EXACT, REFEREED, PROOF-UNREFEREED,
  HEURISTIC, CONJECTURE), evidence path, referee report and credit.
- `LEAN_COVERAGE.md` and `scripts/axioms.sh` (output in `scripts/axioms_output.txt`).
- `lean/`: the reciprocity rule (namespace `K1`) and all-odd coprime #307 laws (C38–C41), and the coprime-variant antichain
  theorem `no_unbounded_family_coprime307` (C4), extracted from the working development so it builds on Mathlib
  alone. `Forcing.lean` vendored from unit-fraction-solutions@29ba6dd.
- `reproduce/`: commands, expected outputs and `run_cheap.sh` for the EXACT claims.
- `reviews/`: the review of each refereed claim (including those that found errors), with an index.
- New evidence folders: `analytic/` (C9–C13), `derivative-density/` (C14, C30–C36), `number-rings/k3-o19/`
  (C20, C23–C25), `reciprocity/` (C38–C41). `docs/TOOLS.md` and `docs/CONJECTURES.md` collect the methods and the
  conjecture statements.
- Scripts take their data and interpreter paths as parameters (`reciprocity/check.py` takes `UFS`;
  `number-rings/gaussian/runall.sh` takes `PYTHON`).
- The structured-prime-set and near-miss data (`explore307/`) are kept as data but are not listed as claims: only a
  summary of the run survives and it was not re-run for this release.

Status record (2026-11-26 to 2026-11-28), including corrections:
- C37 (odd-length theorems) was first described as new. **Correction 2026-11-28:** the prime-factor case is Hughes
  (PALOMAR-2026-11-26-000006, Prop. 14) and Mavrotheris (Zenodo 22085830); ours is the extension to composite
  terms.
- C16, C17: refereed 2026-11-28; the 2+2 factorisation holds only for κ = −1, and the rigidity corollary is the
  weaker "products of leading forms" form. C18: the ℤ[i] family needs Hypothesis H, not a Dickson-type hypothesis.
- C4 (ring T3): the review found it not new; the Lean statement is stronger.
- C25: the earlier conjecture "every class-number-one O_d has a solution" was narrowed to O₋₁₉ after the
  O₋₁₉ diagnosis (C24).
- C12 (Theorem M): refereed 2026-11-28 with four corrections, applied.
- C30: refereed 2026-11-28 (wording fixes). C32, C33, C35: refereed 2026-11-28. C34: the review found a gap
  (sketch); it stays PROOF-UNREFEREED. C36: the constant is 0.4282495, not 0.4282502 as first written.
