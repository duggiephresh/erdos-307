# Reproducing the EXACT claims

One command reruns every cheap exact check and diffs it against the expected output:

    PYTHON=python3 bash reproduce/run_cheap.sh

It needs Python 3 with numpy and sympy, and a C compiler (`cc`). The last check also needs a checkout of
[unit-fraction-solutions](https://github.com/duggiephresh/unit-fraction-solutions) next to this repository (or set
`UFS=...`); without it that check is reported as SKIP, never as PASS. The exit status is the number of failures.

Expected outputs: where an original run log exists, the script compares against it directly (`orig` in the script);
otherwise against a file in `reproduce/expected/` captured on 2026-11-28 (`captured`). The last recorded run is in
`reproduce/run_cheap_result.txt`.

Reference machine: Apple M5 Pro (18 cores, 64 GB), macOS 26.5, Apple clang 21, Python 3.15.2, numpy 2.5.5,
sympy 1.14.0. Everything is single-threaded.

## Per claim

| Claim | Command (from the repository root unless a folder is given) | Expected output | Runtime | In `run_cheap.sh` |
|---|---|---|---|---|
| C15, C19 | `cd reviews/number-rings && python3 ref_verify.py` | `reproduce/expected/ring_examples.out`; last line `ALL EXAMPLES OK` | < 1 s | yes |
| C18 | `cd reviews/number-rings && python3 ref_family.py` | `reproduce/expected/ring_families.out` (irreducible, content 1, LC > 0, no fixed prime in the classes used) | < 1 s | yes |
| C19 (tiny O₋₁₁) | `python3 reproduce/rings/tiny_d11.py` | `product ... equals 1: True`, norms `[3, 5, 3, 5]`, `OK` | < 1 s | yes |
| C21 | `python3 reproduce/rings/mass_table.py` | m(d) = 5, 4, 5, 4, 4, 5, 7, 8, 10 for d = −1, −2, −3, −7, −11, −19, −43, −67, −163 | < 1 s | yes |
| C20 | `cd number-rings/k3-o19 && python3 verify_hits.py 0 2 f_m2_B100_s2-5.txt` | 2 orbits, both `verified=True`; the new one has normsP = [3299, 2, 41], normsQ = [3, 19, 3, 1129] | < 1 s | yes |
| C22 (validation) | `cd number-rings/rings/d19 && cc -O2 -o mim mim.c && ./mim pr_d11_val.txt 1 3 > h.txt && python3 verify.py 1 3 pr_d11_val.txt < h.txt` | `h.txt` identical to `hits_d11_val.txt` (2 hits); both re-verified `EXACT prod= 1` | ~2.5 min | yes |
| C22 (norm ≤ 47) | `./mim pr_d19_47.txt 1 5` | stderr `K=17 entries=64570081 … done nonzero=64570081 hits=0` (as `log_d19_47.txt`); no stdout | ~2.5 min | yes |
| C22 (validation, ℤ[√−2]) | `./mim pr_m2_val.txt 0 2` then `verify.py 0 2 pr_m2_val.txt` | as `hits_m2_val.txt`; re-verified exact | ~2.5 min | no (rerun 2026-11-28 by hand: identical) |
| C22 (norm ≤ 61) | `./mim pr_d19_61.txt 1 5` | `K=19 entries=581130733 … hits=0` (as `log_d19_61.txt`) | ~30 min, several GB RAM | no |
| C29 | `cd prime-tiling && python3 johnson.py` | 48 distinct terms, sum 1; triangles include (11, 17, 19); `bipartite? (False, …)` | < 1 s | yes |
| C29 | `cd prime-tiling && python3 desc.py 41 600` | `Pmax 41 primes 13 sols 0 nodes 4544661 complete True` | ~2 s | yes |
| C31 | `python3 reviews/derivative-density/referee_check.py 1e8` | the three `theta` lines of `reviews/derivative-density/run_1e8.txt` | ~1 s | yes |
| C31 (10⁹) | `python3 reviews/derivative-density/referee_check.py 1e9` | `run_1e9.txt` (225,742,215 observed at θ = 0.55) | ~8 s | no |
| C36 | `python3 derivative-density/extend/full_count.py 1e8` | the `c =` and `Y=` lines of `derivative-density/extend/run_1e8.txt` (S(10⁸) = 43,739,509) | ~20 s | yes |
| C36 (referee) | `python3 reviews/derivative-density-extension/ref_count.py 1e8` | the `X=1e+05 … 1e+08` lines of `ref_run_1e9.txt` | ~8 s | yes |
| C36 (10⁹) | `full_count.py 1e9`; `ref_count.py 1e9` | S(10⁹) = 436,505,274 in both | ~4 min and ~1 min | no |
| C38–C41 (numerics) | `UFS=../unit-fraction-solutions python3 reciprocity/check.py` | identical to `reciprocity/check_out.txt` (0 failures) | ~12 s | yes |
| C26 | `cd number-rings/gaussian && PYTHON=python3 bash runall.sh` | the `out_*.txt` files (no solutions) | hours | no |
| C99–C106, C110–C111, C114 (identities) | `cd anatomy && python3 -I identities.py` | `anatomy/identities.out`; last line `all identities OK` | seconds | no |
| C102–C106, C118 | `cd anatomy && python3 -I exact_checks.py` | `anatomy/exact_checks.out`; last line `all exact checks OK` | < 1 min | no |
| C110 | `cd anatomy && gp -q ec.gp` | `anatomy/ec.out` | < 1 min | no |
| C110 (family, p < 10⁶) | `cd anatomy/c110 && echo 'read("sweep.gp"); sweep(10^6, 10^6, 0)' \| gp -q` | the `PMAX=1000000` block of `anatomy/c110/sweep.out` (2,335 members, no failures) | ~25 min | no |
| C111 | `cd anatomy && gp -q lattice.gp` | `anatomy/lattice.out` (400 random, 101 rows passed) | seconds | no |
| C112 | `python3 -I anatomy/charvec973.py ../unit-fraction-solutions/erdos307-coprime/certificate.txt` | `anatomy/charvec973.out` | < 1 s | no |
| C113 | `cd anatomy && python3 -I rigidity58.py` | `anatomy/rigidity58.out`; last line `rank 59 counterexample: 216 217 1059` | seconds | no |
| C114 | `cd anatomy && gp -q collision59.gp` | `anatomy/collision59.out` | seconds | no |
| C115 | `cd toolkit && gp -q q2_floor.gp` | `toolkit/q2_floor.out`; `FLOOR \|P u Q\| >= 114916200` | ~20 s | no |
| C116 | `anatomy/small-side/`: see `anatomy/NOTE-4.md` §10 | `high144.out`, `verify144.out`, `q4_certificate.out`, `q4_crosscheck.out`, `q4_no3.out` | ~3 min | no |
| C117 | `cd toolkit && python3 -I minimal59.py` | `toolkit/minimal59.out` (49961 supports; 0 pass) | seconds | no |

Lean claims are reproduced by `scripts/axioms.sh`, not by this script (see `LEAN_COVERAGE.md`).

## What the cheap run does not cover

The O₋₁₉ search to norm 61, the 10⁹ counts and the normal-form ring searches are too slow for the cheap run; their
original logs are committed next to the code. The heuristic constant (C6) is HEURISTIC, so it is not here; its code
is in `heuristic-constant/` (`python3 run_main.py`, needs numpy).
