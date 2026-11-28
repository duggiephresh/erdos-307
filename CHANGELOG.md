# Changelog

Versions follow `VERSION`. Every change of a claim's status is listed here with its date.

## 0.1.0 (2026-11-28)

First structured release, replacing the earlier "notes" README.

- Repository renamed from `erdos-307-notes` to `erdos-307`; title "Erdős #307".
- `CLAIMS.md`: one row per claim (C1–C41) with a fixed status scale (LEAN, EXACT, REFEREED, PROOF-UNREFEREED,
  HEURISTIC, CONJECTURE), evidence path, referee report and credit.
- `LEAN_COVERAGE.md` and `scripts/axioms.sh` (output in `scripts/axioms_output.txt`).
- `lean/`: the K1 reciprocity rule and all-odd coprime #307 laws (C38–C41), and the coprime-variant antichain
  theorem `no_unbounded_family_coprime307` (C4), extracted from the working development so it builds on Mathlib
  alone. `Forcing.lean` vendored from unit-fraction-solutions@29ba6dd.
- `reproduce/`: commands, expected outputs and `run_cheap.sh` for the EXACT claims.
- `reviews/`: every referee report, copied as written (including those that found errors), with an index.
- New evidence folders: `analytic/` (C9–C13), `derivative-density/` (C14, C30–C36), `number-rings/k3-o19/`
  (C20, C23–C25), `reciprocity/` (C38–C41). `docs/TOOLS.md` and `docs/CONJECTURES.md` are sanitised versions of
  the working files the old README pointed to.
- Paths to the private working folder were removed from copied scripts and reports (`reciprocity/check.py` now
  takes `UFS`; two `python` paths in `analytic/`; `number-rings/gaussian/runall.sh` takes `PYTHON`). Report paths
  to the moved number-ring referee folder were updated.

- The structured-prime-set and near-miss data (`explore307/`, old README item 2) are kept as data but are no longer
  listed as claims: only a summary of the agent's run survives and it was not re-run for this release.

Status record (2026-11-26 to 2026-11-28), including corrections:
- C37 (odd-length theorems) was first described as new. **Correction 2026-11-28:** the prime-factor case is Hughes
  (PALOMAR-2026-11-26-000006, Prop. 14) and Mavrotheris (Zenodo 22085830); ours is the extension to composite
  terms.
- C16, C17: refereed 2026-11-28; the 2+2 factorisation holds only for κ = −1, and the rigidity corollary is the
  weaker "products of leading forms" form. C18: the ℤ[i] family needs Hypothesis H, not a Dickson-type hypothesis.
- C4 (ring T3): the referee found it not new; our Lean is the stronger statement.
- C25: the earlier conjecture "every class-number-one O_d has a solution" was narrowed to O₋₁₉ after the K3
  diagnosis (C24).
- C12 (Theorem M): refereed 2026-11-28 with four corrections, applied.
- C30: refereed 2026-11-28 (wording fixes). C32, C33, C35: refereed 2026-11-28. C34: the referee found a gap
  (sketch); it stays PROOF-UNREFEREED. C36: the constant is 0.4282495, not 0.4282502 as first written.
