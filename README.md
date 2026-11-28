# Erdős #307

**Erdős Problem #307 for primes: barriers, variants, tools.**

Version 0.1.0 (2026-11-28) · see `VERSION` and `CHANGELOG.md`.

> **Read this first.** This is an AI-agent research record. **It does not solve Erdős #307**, and no human
> mathematician has reviewed it. The mathematics was done by Claude agents directed by Doug Phillips
> (`ACKNOWLEDGMENTS.md`). It is built on **V. Bonfioli's paper and Lean development**
> ([ElVec1o/erdos307](https://github.com/ElVec1o/erdos307)); what is his and what is ours is spelled out in
> `PRIOR_ART.md` and in every row of `CLAIMS.md`.

## The problem

Are there finite sets P, Q of primes with

    (Σ_{p∈P} 1/p) · (Σ_{q∈Q} 1/q) = 1 ?

Posed by Erdős and Graham (1980, p. 38; Barbeau 1976). It is **open**: no example is known and no proof that none
exists. Bonfioli shows any solution needs at least 60 primes and is the same problem as a 2-cycle of the arithmetic
derivative (Ufnarovski–Åhlander's Conjecture 4).

## What is here

- **A solved variant.** If the primes are replaced by pairwise-coprime integers > 1 (1 excluded), a solution exists:
  973 integers, kernel-checked in Lean (C1, PALOMAR-2026-11-26-000045).
- **Barriers for primes.** Why sieves and the circle method do not reach the problem (C7, C8), a local limit theorem
  for random prime-reciprocal sums and the "three scales" that separate any distributional method from an exact
  solution (C9–C13), and a heuristic count (C6).
- **Variants.** #307 over imaginary quadratic rings: an extension theorem, rigidity, new examples, a mass table and
  an exhaustive search over O₋₁₉ (C15–C26); a tiling version (C27–C29).
- **Tools.** A density theorem for n and n′ both squarefree, the first of the two conditions in the derivative form
  of #307 (C30–C36); reciprocity and length laws for odd terms, in Lean (C37–C41). `docs/TOOLS.md` lists the methods.

## How to read `CLAIMS.md`

`CLAIMS.md` is the core of the repository: one row per claim, with an ID, the exact statement, a status, the evidence,
the referee report and the credit. The status scale is fixed:

| Status | Meaning |
|---|---|
| LEAN | kernel-checked; theorem name and `repo@commit` given (`LEAN_COVERAGE.md`) |
| EXACT | reproducible exact computation (`reproduce/`) |
| REFEREED | written proof, independently refereed by a separate AI agent; not human-reviewed (`reviews/`) |
| PROOF-UNREFEREED | written proof by one agent; a claim to check |
| HEURISTIC | an estimate in a stated model |
| CONJECTURE | believed true; evidence stated |

Anything not in `CLAIMS.md` is working material, not a claim. Corrections and status changes are dated in
`CHANGELOG.md`; referee reports that found errors are kept as written.

## How to reproduce

- **Exact computations:** `PYTHON=python3 bash reproduce/run_cheap.sh` (about 6 minutes; Python 3 with numpy and
  sympy, a C compiler). Per-claim commands, expected outputs and runtimes: `reproduce/README.md`. Last recorded run:
  `reproduce/run_cheap_result.txt`.
- **Lean:** `bash scripts/axioms.sh` rebuilds this repository's `lean/` and any of the other Lean repositories found
  next to it, and prints `#print axioms` for every headline theorem (output: `scripts/axioms_output.txt`). Lean and
  Mathlib `v4.36.0`.

## View in Lean

- Coprime #307 solution: [`CoprimeSolution.lean`](https://github.com/duggiephresh/unit-fraction-solutions/blob/29ba6dd3a62d41e2be8b26329a8117e5c8bee79d/lean/Erdos307/CoprimeSolution.lean)
  (unit-fraction-solutions) and the Palomar package
  [palomar-unit-fractions](https://github.com/duggiephresh/palomar-unit-fractions/tree/d8766ce13e8b233be387eb63e61b6c209f6f2cf5)
- Odd-length theorems: [`OddLength.lean`](https://github.com/duggiephresh/unit-fraction-solutions/blob/29ba6dd3a62d41e2be8b26329a8117e5c8bee79d/lean/Erdos307/OddLength.lean),
  [palomar-odd-length](https://github.com/duggiephresh/palomar-odd-length/tree/a7a4bec0924c120a54da1fe7c419ebaa39e09caf)
- Reciprocity rule and all-odd coprime #307 laws: [`lean/K1/`](lean/K1/)
- Antichain theorem for the coprime variant: [`lean/Erdos307/Antichain.lean`](lean/Erdos307/Antichain.lean)
- Bonfioli's barrier: [ElVec1o/erdos307 `lean/`](https://github.com/ElVec1o/erdos307/tree/36c3b7979a77e003fcf47016e41f2f7133495415/lean)

## Layout

```
CLAIMS.md            the claims register (start here)
LEAN_COVERAGE.md     LEAN claims -> theorem, file, repo@commit; axiom output
PRIOR_ART.md         whose work is whose
ACKNOWLEDGMENTS.md   who did what; AI authorship
CHANGELOG.md, VERSION
lean/                Lean 4 sources for C2, C4, C38-C41
scripts/axioms.sh    rebuild + #print axioms
reproduce/           run_cheap.sh, expected outputs, per-claim commands
reviews/             every referee report, as written (INDEX.md)
docs/                TOOLS.md, CONJECTURES.md
analytic/            C9-C13 (local limit theorem, Bohr bound, Theorem M)
derivative-density/  C14, C30-C36
number-rings/        C15-C26 (rings/, gaussian/, k3-o19/)
prime-tiling/        C27-C29
reciprocity/         C38-C41 (report and numeric checks)
heuristic-constant/  C6
sieve-barrier/       C7, C8
explore307/          structured prime sets and near-miss data (summary only; not a claim)
```

The reports in the evidence folders are the agents' working notes, copied with a short note at the top where
something needed correcting. Paths inside them sometimes refer to the original working project and are not all in
this repository.

## Contributing

If you see a mistake or missing credit, please open an issue. We would especially value a human check of any
REFEREED or PROOF-UNREFEREED row.

## License

Code (`*.py`, `*.c`, `*.sh`, `*.lean`) is under the Apache License 2.0 (`LICENSE`). Data and documentation (`*.txt`,
`*.md`, `*.json`, `*.jsonl`, `*.log`) are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
