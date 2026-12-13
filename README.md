# Erdős #307

**Erdős Problem #307 for primes: barriers, variants, tools.**

Version 0.3.0 (2026-12-13) · see `VERSION` and `CHANGELOG.md`.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25167536.svg)](https://doi.org/10.5281/zenodo.25167536) (all versions; 0.2.0 is [10.5281/zenodo.25167537](https://doi.org/10.5281/zenodo.25167537))

> **Read this first.** **This repository does not solve Erdős #307**, and no human mathematician has reviewed it.
> The mathematics, code and proofs were produced with AI assistance (Claude); D. Phillips directed and checked
> (`ACKNOWLEDGMENTS.md`). It is built on **V. Bonfioli's paper and Lean development**
> ([ElVec1o/erdos307](https://github.com/ElVec1o/erdos307)); what is his and what is added here is spelled out in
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
- **Ratio 1/2.** A prime solution of (Σ_P 1/p)(Σ_Q 1/q) = 1/2 with 12 primes, kernel-checked in Lean (C98,
  `ratio-1-2/HALF-NOTE.md`). It says nothing about ratio 1.
- **Barriers for primes.** Why sieves and the circle method do not reach the problem (C7, C8), a local limit theorem
  for random prime-reciprocal sums and the "three scales" that separate any distributional method from an exact
  solution (C9–C13), and a heuristic count (C6).
- **Near-misses.** Assuming RH, there are infinitely many disjoint (P, Q) with 0 < MN − AB ≤ (MN)^{τ+ε} for
  τ = 2 − φ, (5 − √13)/4, (7 − √33)/4 ≈ 0.3139, 5/16 = 0.3125 and (87 − √801)/188 ≈ 0.31222, the last being the best
  (C91–C94, C96); unconditionally, for τ = (3225 − √4313265)/2720 ≈ 0.4221 (C95). No tree of the method behind 5/16
  gets below 5/16 (C97, a lock); C96 leaves that method. See `gap-ladder/NOTE.md`, `NOTE-2.md` and `NOTE-3.md`. These
  concern small non-zero gaps only and do not bring a solution closer.
- **The closing condition.** What a last step must satisfy, in several equivalent forms (forced closers; a square
  gate T′ ± 2T = □ that decides every split of a support with one square root; recovery of a split from its gap; a
  second-derivative form; an exact determinant line), barriers to steering it with local choices (three same-side
  primes: at most d^{1+o(1)} residue triples; bilinear and block bounds; one ramified exception of size d^{7/6}),
  chains of gates (a congruence theorem and elliptic curves of rank 0), the Gram lattice of a split (cyclic
  discriminant group; the 973-term coprime solution is not ℤⁿ), and small-side floors (|Q| = 2 with 2 ∈ P needs
  ≥ 114,916,200 primes; |Q| = 4 needs ≥ 142, computer-assisted). Refereed twice per row (C99–C118 without C107,
  `anatomy/NOTE-4.md`). None of it brings a solution closer.
- **Barriers to constructions.** Why fixed covers, zero-sum certificates, binary switches and one-prime payments
  cannot build a solution, structure lemmas for the gap, and a congruence-only limit that admits "solutions at
  infinity" (C119–C130, `barriers/NOTE-5.md`; refereed twice per row).
- **Toolkit for searchers.** `toolkit/`: test a candidate support or split fast, compute the forced closers of a
  parent at any ratio, recover a split from its gap, and see where not to look (`toolkit/README.md`).
- **Variants.** #307 over imaginary quadratic rings: an extension theorem, rigidity, further examples, a mass table and
  an exhaustive search over O₋₁₉ (C15–C26); a tiling version (C27–C29).
- **A neighbouring problem.** Small multipliers c with c·Σ_{q|m} 1/q + 1/m an integer (Erdős #313 is c = 1): infinitely many m with c < m^{0.5987} (C83, C86, C88; C88 uses the square-divisor exponent θ = 1/2 + 1/475 of C87, `square-moduli/NOTE.md`), an elementary line at exponent 1/3 (C84), and a conditional route below it (C85); upper bounds for how often c is small, for τ > 0, and for weak Giuga numbers (C89, C90), with Yi Yu's Erdős #313 count credited (`twist-ladder/RARITY.md`). `twist-ladder/NOTE.md`.
- **Tools.** A density theorem for n and n′ both squarefree, the first of the two conditions in the derivative form
  of #307 (C30–C36, C42–C51); reciprocity and length laws for odd terms, in Lean (C37–C41). `docs/TOOLS.md` lists the methods.

## How to read `CLAIMS.md`

`CLAIMS.md` is the core of the repository: one row per claim, with an ID, the exact statement, a status, the evidence,
the verification and the credit. The status scale is fixed:

| Status | Meaning |
|---|---|
| LEAN | kernel-checked; theorem name and `repo@commit` given (`LEAN_COVERAGE.md`) |
| EXACT | reproducible exact computation (`reproduce/`) |
| REFEREED | written proof, independently re-derived by a separate referee; not human-reviewed (`reviews/`) |
| PROOF-UNREFEREED | written proof not independently checked; a claim to check |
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
- Near-misses, the elementary core of C96 and the lock C97: [`lean/Nearmiss/`](lean/Nearmiss/)
- Ratio-1/2 solution (C98): [`lean/CloseCert/Half.lean`](lean/CloseCert/Half.lean)
- Bonfioli's barrier: [ElVec1o/erdos307 `lean/`](https://github.com/ElVec1o/erdos307/tree/36c3b7979a77e003fcf47016e41f2f7133495415/lean)

## Layout

```
CLAIMS.md            the claims register (start here)
LEAN_COVERAGE.md     LEAN claims -> theorem, file, repo@commit; axiom output
PRIOR_ART.md         whose work is whose
ACKNOWLEDGMENTS.md   credits; AI-use statement
CHANGELOG.md, VERSION
CITATION.cff         how to cite (each tagged release is archived with a DOI)
lean/                Lean 4 sources (claims in LEAN_COVERAGE.md; C96-C97 in Nearmiss/, C98 in CloseCert/)
scripts/axioms.sh    rebuild + #print axioms
reproduce/           run_cheap.sh, expected outputs, per-claim commands
reviews/             reviews of claims (INDEX.md)
docs/                TOOLS.md, CONJECTURES.md
analytic/            C9-C13 (local limit theorem, Bohr bound, Theorem M)
derivative-density/  C14, C30-C36
number-rings/        C15-C26 (rings/, gaussian/, k3-o19/)
prime-tiling/        C27-C29
reciprocity/         C38-C41 (report and numeric checks)
kloosterman/         C71 (short Kloosterman sums to cube-free moduli; used by C72-C73 in two-cycles/)
square-moduli/       C87 (exponent pair (2/7, 4/7) for Merikoski's square-moduli sums; Li's sieve rerun in sieve/)
heuristic-constant/  C6
sieve-barrier/       C7, C8 (NOTE.md)
gap-ladder/          C91-C97 (near-misses for #307: NOTE.md, rungs.py, chain_rh.py for C91-C93 under RH;
                     NOTE-2.md, rungs2.py for C94 under RH and C95 unconditionally;
                     NOTE-3.md, rungs3.py for C96 under RH and the lock C97)
anatomy/             C99-C118 (NOTE-4.md: the closing condition; identities.py, exact_checks.py, ec.gp,
                     lattice.gp, charvec973.py, rigidity58.py, collision59.gp; c110/ for C110; small-side/ for C116)
barriers/            C119-C130 (NOTE-5.md: barriers to constructions, and structure lemmas)
toolkit/             programs for searchers (closing.py, gate.py, filters.py, minimal59.py, q2_floor.gp; README.md)
ratio-1-2/           C98 (HALF-NOTE.md, half_check.py, solutions.csv: a solution at ratio 1/2 and other ratios)
prime-reciprocal-graphs/  C78 (graphs on primes with reciprocal edge sum 1)
explore307/          structured prime sets and near-miss data (not a claim)
```

The reports in the evidence folders are the supporting write-ups for the claims; where a review changed a claim, the
correction is stated in the report.

## Contributing

If you see a mistake or missing credit, please open an issue. We would especially value a human check of any
REFEREED or PROOF-UNREFEREED row.

## License

Code (`*.py`, `*.c`, `*.sh`, `*.lean`) is under the Apache License 2.0 (`LICENSE`). Data and documentation (`*.txt`,
`*.md`, `*.csv`, `*.json`, `*.jsonl`, `*.log`) are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
