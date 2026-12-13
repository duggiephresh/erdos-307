# Changelog

Versions follow `VERSION`. Every change of a claim's status is listed here with its date.

## 0.3.0 (2026-12-13)

- `README.md`: Zenodo DOI badge (concept DOI 10.5281/zenodo.25167536; 0.2.0 is 10.5281/zenodo.25167537). `CITATION.cff`: `doi:` line.

### 2026-12-13, the closing condition (C99–C118), barriers and structure lemmas (C119–C130), and a toolkit

- `CLAIMS.md`: added section M with C99–C106 and C108–C118, from `anatomy/NOTE-4.md`. Every row had two independent
  referee passes (C104 three: the earlier pass in `reviews/anatomy-three-prime/` and two in this release), and the
  referees' fixes are applied in the statements; where the two passes differ, the weaker statement is kept and the
  difference is noted in the row. Statuses: REFEREED for every proved part (C113 and C116 (i)–(iii) computer-assisted; C116 (iv) rests on one of the two passes);
  EXACT for the computations (among them C117, the 49,961 supports of 59 primes with Σ 1/p ≥ 2, none of which passes
  the Legendre or the square gate, and the crossing of C115). C116's corollary |P ∪ Q| ≥ 145 is CONDITIONAL on an
  earlier computation whose programs are not in this repository. **C107 is withdrawn**: both referee passes reject the
  simultaneous local approximation statement (`anatomy/NOTE-4.md` §3.4) as proved; it is listed under "What is not
  claimed", and its two witnesses remain exact computations only.
- `CLAIMS.md`: added section N with C119–C130, from `barriers/NOTE-5.md` (fixed covers, zero-sum certificates and the
  Davenport constant, parallelograms on xy = 1, payments and terminal batches, quotient completion, the antichain,
  shared primes of the gap, the forced 1+1 close, three added primes, irreducibility of δ, a common factor by
  construction, and spurious limits in the profinite integers). Every row is REFEREED after two independent passes,
  with the referees' fixes applied. C99 now cites C126, which proves the forced closers and the role of gcd(D, MN)
  again.
- "What is not claimed": C107 as above; the factor-free form of C104's bound and the even-d constant of C105 (iv)
  (numerical only); C116's conditional floor without its condition; torsion ℤ/4 beyond the computed range of C110;
  the "marked gluing" reading of `anatomy/NOTE-4.md` §5.2; the remarks of §§7–8 of that note; the remarks of
  `barriers/NOTE-5.md` that are not rows.
- Evidence added: `anatomy/NOTE-4.md`; `anatomy/identities.py` (sympy), `anatomy/exact_checks.py` (standard library),
  `anatomy/ec.gp`, `anatomy/lattice.gp`, `anatomy/collision59.gp` (PARI/GP), `anatomy/charvec973.py` (reads the C1
  certificate in unit-fraction-solutions), `anatomy/rigidity58.py`, `anatomy/c110/` (the descents and the rank sweep
  for C110), and `anatomy/small-side/` (`q4_certificate.py`, `q4_crosscheck.py`, `high144.c`, `verify144.c`,
  `q4_no3.gp`); each with its output. `barriers/NOTE-5.md` (proofs of C119–C130).
- Toolkit added: `toolkit/` (`arith307.py`, `closing.py`, `gate.py`, `filters.py`, `minimal59.py`, `q2_floor.gp`,
  `README.md`; Python 3 standard library, gmpy2 optional; outputs `selftest.out`, `minimal59.out`, `q2_floor.out`).
- Reviews added: `reviews/anatomy-three-prime/` (the earlier pass on C104, with the referee's scripts and outputs),
  `reviews/anatomy-M1/` to `reviews/anatomy-M6/` (two independent passes, `referee-a/` and `referee-b/`, on each
  packet of section M) and `reviews/barriers-1213/` (two independent passes on each packet of section N). The reports
  are kept as written apart from paths, tool and file names and a few phrases; the scripts of the section M and N
  referees are not kept.
- Credit: the square gate and the uniqueness of the split are Bado's union criterion (Bado (1), Thm 8.1–8.5); the
  equation m·n − a·n′ = d contains Bado's defect identity (Bado (2)) as a special case (`PRIOR_ART.md`).
- `README.md` (version, bullets for the closing condition, the barriers and the toolkit, layout), `reviews/INDEX.md`,
  `PRIOR_ART.md`, `reproduce/README.md` (per-claim commands for section M), `VERSION` (0.3.0), `CITATION.cff` (version
  0.3.0, date), `LEAN_COVERAGE.md` (count 17 of 129; no Lean added): updated. `scripts/coverage.py` unchanged.

## 0.2.0 (2026-12-12)

Rolls up every change since 0.1.0: the dated entries under this heading (listed before as "Unreleased") and the
following.

### 2026-12-12, near-misses C96–C97 and the ratio-1/2 solution C98

- `CLAIMS.md` section L: added C96 (REFEREED, two independent passes on each of Lemma C with Corollary C1, Proposition C2 and the clustered cycle, and a whole-note pass; repairs applied; conditional on RH; elementary core LEAN): G(τ*), τ* = (87 − √801)/188 = 0.3122237…, the smaller root of 94τ² − 87τ + 18 = 0, from a period-2 cycle that alternates a clustered step (parents certified by Lemma A, then restricted by pigeonhole to an interval of length V^{1−e}; threshold Δ = V^β with β < 1; collision count by Proposition C2, which rests on the three-collision curvature Lemma C) with an ordinary step of C94. Added C97 (REFEREED, two independent passes and the whole-note pass; repairs applied; assumes nothing; the pairing LEAN): the lock, Σ_{j<n} W_j(h_j − 5/16) ≥ 0 under (L1) and (L2) with the cap c(h) = min(2h, (1 + h)/2), so no tree of the method of C94–C95 gets below 5/16. C94 marked superseded as to the exponent by C96. The section L preamble now names C96 and C97. Repairs applied in the note: the cap of the lock (the draft's min(2h, 1 − h) failed for h > 1/2, and for 1/3 < h < 1/2 under NOTE-2's (5.1) with its min(K², ·)); the draft's claim that Lemma C gives no gain withdrawn (C96 is the cycle that breaks it); in Lemma C the integrality of the differences, partner uniqueness, the explicit size condition (3.1) and tighter constants; Proposition C2 stated with L_max and the L_max^{1/2} form of its last term, the far tolerance 3LG/U², an unused hypothesis dropped; the seed form min(τ₀, 5/16) and the error bookkeeping of the lock; the interval for β_A; grid values of the dynamic programmes labelled as such. Not claimed: the unconditional value 0.4219127 with the moment exponent optimised (`gap-ladder/NOTE-3.md` §8.1; one independent check), the floor-free model (§8.2), any optimality statement.
- `CLAIMS.md` section A: added C98 (LEAN): a prime solution at ratio 1/2, P = {2, 5, 13, 37691, 627920955477149}, Q = {3, 7, 11, 23, 43, 103, 101585879582567}. Not claimed: the closing identities, the anatomy, the results on denominators and the heuristics of `ratio-1-2/HALF-NOTE.md` §§2–5 (proved or computed there, not refereed).
- Evidence added: `gap-ladder/NOTE-3.md`, `gap-ladder/rungs3.py` (output `rungs3.out`; Python 3, standard library); `ratio-1-2/HALF-NOTE.md`, `ratio-1-2/half_check.py` (output `half_check.out`; standard library, sympy optional; reads `ratio-1-2/solutions.csv`, 101 prime solutions at 68 ratios; the one 32-digit prime in the table is proved prime by PARI/GP's isprime when `gp` is present).
- Reviews: `reviews/gap-ladder-0312/` (lock Referees A and B, C2 Referees A and B, Lemma C Referees A and B, and a whole-note referee); the referees' scripts are not kept.
- Lean: `lean/Nearmiss/` (C96's elementary core, C97's pairing) and `lean/CloseCert/` (`Basic.lean`, `Tactic.lean`, `Half.lean`; `CloseCert.half_solution`, C98), registered as the libraries `Nearmiss` and `CloseCert` in `lean/lakefile.toml`, with PrimeCert (b-mehta/PrimeCert@d84a15c) as a dependency (`lake-manifest.json` updated); `lean/Axioms.lean` and `scripts/axioms.sh` print the added theorems; axioms propext, Classical.choice, Quot.sound.
- `README.md` (version, the near-miss bullet, a ratio-1/2 bullet, View in Lean, the layout; `*.csv` under CC BY 4.0), `LEAN_COVERAGE.md` (count 17 of 98; rows for C96–C98), `reviews/INDEX.md`, `PRIOR_ART.md` (the inputs of C96–C97, Bonfioli's version 1.78.1, C98), `VERSION` (0.2.0), `CITATION.cff` (version 0.2.0, date 2026-12-12): updated.
- `scripts/coverage.py`: reads only the "Other repositories" table of `LEAN_COVERAGE.md` (it read every later table too and printed 22); it now agrees with the stated count, 17 of 98.

### 2026-12-11, Bado credit

- `PRIOR_ART.md`, `CLAIMS.md` (C40, C56, C57, C82): Bado's first two preprints are now read at first hand. Proposition numbers corrected to the version read (per-prime congruence Prop 7.4, parity Prop 9.2; Bonfioli cites them as 8.1 and 8.2); the parity rule is credited to Bado as well as Bonfioli; the Legendre condition and the mod-8 / mod-16 laws confirmed absent from Bado's paper; the d = 42 sector result stated from the source. No claim's status changes.

### 2026-12-06, near-misses C94–C95

- `CLAIMS.md` section L: added C94 (REFEREED, two independent passes; repairs applied; conditional on RH): G(5/16), from the tree of C92–C93 with a collision threshold Δ = V^β allowed above the parent scale (Lemma 4.1: no separate G/U term when β ≥ 1) and window exponents alternating between (1/3, 1) and (3/10, 11/10), perturbed by η because Lemma A at step 2 and packing hold with equality at the exact cycle; β₁ = 1 is kept. Added C95 (REFEREED, two independent passes; repairs applied; unconditional): G((3225 − √4313265)/2720) = G(0.4221175…), with Lemma A from Gafni–Tao (arXiv:2505.24017) Thm 1.2 and the zero-density bounds of Ingham, Guth–Maynard (needed on [7/10, 4/5)) and Ivić, via a tiling by intervals of length x^{h−η}, and the collision count from Trudgian–Yang's m_14 ≤ 259/114 (Thm 2.2); fallbacks (95 − √3745)/80 = 0.4225449… (Heath-Brown's twelfth moment) and (405 − √68145)/340 = 0.4233941… (Bourgain's exponent pair). C93 marked superseded as to the exponent by C94. The section L preamble now says that C95 is unconditional. Repairs applied in the note: Lemma A's constants (both claims); prime powers O(log²Y); the bound for the smooth sum near |t| ≍ D; no same-parent collision and the injective partner map; β₁ = 1 with recomputed margins (C94); β strictly below tight packing (C95); the seeds by a Brun–Titchmarsh cell count; the borderline equalities flagged; Guth–Maynard listed as an input; citations of Trudgian–Yang Thm 2.2 at A = 14 and A = 178/13; μ(h) ≤ (3/2)(1 − h) as an inequality. Not claimed: any optimisation over A in Trudgian–Yang Thm 2.2; the period-2 scan below 5/16 (a remark).
- Evidence added: `gap-ladder/NOTE-2.md`, `gap-ladder/rungs2.py` (output `rungs2.out`; Python 3, standard library).
- Reviews: `reviews/gap-ladder-516/` (Referee A, Referee B), `reviews/gap-ladder-0421/` (Referee A, Referee B); the referees' scripts are not kept.
- `reviews/INDEX.md`, `PRIOR_ART.md` (Bado's approximation theorem and deviation parameter, next to Bonfioli; the inputs of C94–C95 credited), `README.md` (the near-miss bullet and the layout line), `LEAN_COVERAGE.md` (count 14 of 95): updated.

### 2026-12-06

- `CLAIMS.md`: added section L (near-misses, the gap ladder), after section K. All three rows assume the Riemann Hypothesis and concern small non-zero gaps D = MN − AB only, not solutions. Added C91 (REFEREED, two independent passes; repairs applied; conditional on RH): for every ε > 0, infinitely many disjoint (P, Q) with 0 < D ≤ S^{2−φ+ε}, and with −S^{2−φ+ε} ≤ D < 0 (2 − φ = 0.381966…), from a single chain whose nodes are certified against the RH mean square for primes in short intervals (Saffari–Vaughan, Ann. Inst. Fourier 27 (1977); statement as quoted by Goldston–Yıldırım, the 1977 paper not consulted). Only Referee A's report is kept; the second pass has no report file. Added C92 (REFEREED, two independent passes; repairs applied; conditional on RH): G((5 − √13)/4) = G(0.348612…), from a pruned tree with a deterministic collision count (Lemma B) and a Caro–Wei extraction. Added C93 (REFEREED, two independent passes; repairs applied; conditional on RH): G((7 − √33)/4) = G(0.313859…), with Lemma B″ (dyadic blocks, Plancherel, Lindelöf, the Montgomery–Vaughan large sieve) bringing every multi-collision term down to the diagonal; the remaining binding term is the trivial K² count of single collisions, which is attained for arbitrary well-spaced parents (stated as a remark, not a claim). C91 and C92 marked superseded as to the exponent by C93. Repairs applied in the note: the loss arguments for all three recursions (eigenvalues φ and −1/φ; (3 ± √13)/4 and 0; 1.686 and −1.186 with the early transient); the start size; generation 1 without Lemma B; the short-sum bound by Kusmin–Landau and Perron in place of Euler–Maclaurin; Lemma A at the shifted point; the exponential sum Σu^{2it}.
- Evidence added: `gap-ladder/NOTE.md`, `gap-ladder/rungs.py`, `gap-ladder/chain_rh.py` (outputs `*.out`; Python 3, standard library).
- Reviews: `reviews/gap-ladder-0382/` (Referee A, Referee B), `reviews/gap-ladder-lemma-b/` (Referee A, Referee B), `reviews/gap-ladder-dyadic/` (Referee A, Referee B).
- `reviews/INDEX.md`, `PRIOR_ART.md`: C91–C93 added. `README.md`: a near-miss bullet (conditional on RH); layout lists `gap-ladder/`.

### 2026-12-06, later

- Lean anchors: every Lean file that carries a claim now names it in a `-- Claims: Cnn` line after its imports (for the vendored C2 and C4 files the line is in `lean/Erdos307.lean`, so those files stay unchanged). Comments only; `lake build` re-run, successful.
- `scripts/coverage.py` (standard library): counts the claims with a Lean component from those anchors and the "Other repositories" table, and fails if a row that mentions LEAN has neither. Current count: 14 of 93 claims.
- `LEAN_COVERAGE.md`: new section "Coverage audit", with the count, how to re-run it, and a table of what is not formalised and what blocks it.
- `CITATION.cff` added. `README.md` layout lists it.

### 2026-12-05

- `CLAIMS.md`: new section J (small multipliers, a neighbour of Erdős #313). Added C83 (PROOF-UNREFEREED): T(2999/5001), from Merikoski's square divisors of shifted primes applied to one CRT class, with the uniformity in the class read from his proofs; and C84 (PROOF-UNREFEREED): the line at 1/3; and C85 (PROOF-UNREFEREED): T(1/(2^j − 1)) for every j under Schinzel's Hypothesis H, from a Sylvester-type tower of primes, and Lemma W (m ≤ (j(a(m) + 1))^{2^j − 1}), which is sharp; and C86 (PROOF-UNREFEREED, sieve count numerical): T(1049/1751), from R. Li's θ = 1/2 + 1/700. Li's printed partial sieve losses do not reproduce; the recomputed total is 0.99636 < 1 under the subset reading of his Type II condition, argued valid, and 1.0632 under the literal reading.
- New evidence: `twist-ladder/li-sieve/` (sieve recomputation, numpy/scipy).
- New evidence: `twist-ladder/NOTE.md`, `twist-ladder/check.py` (output `check.out`).
- `CLAIMS.md`: added C89 (REFEREED, one independent pass): upper bounds for N_τ(X), the number of squarefree m ≤ X with a(m) ≤ m^τ: N(C; X) ≤ (2C + 1)√(XH) + C(H + 1) with H = JC + 1, so N_τ(X) ≪ X^{1/2+3τ/2}(log X)^{1/2} for τ < 1/3; N_{1/3}(X) ≪ X(log log X/log X)²; (½log²(τ/(1 − 2τ)) + o(1))X for 1/3 < τ < 2/5; (ρ(1/τ) + o(1))X for 2/5 ≤ τ < 1; and the thinness of the set of n with a(s·∏ψ_i(n)) = c for linear forms of rank ≥ 2. Added C90 (REFEREED, one independent pass): the number of weak Giuga numbers ≤ x is at most 3√(xJ) + O(J). The τ = 0 count (Erdős #313) and the dense-divisor lemma are Yi Yu's (Zenodo 24720979, v1, 1 December 2026) and are not claimed; the referee's repairs (error term C(H + 1) in Theorem B; the structure lemma stated for all m ≤ X; composite m only, tolerance jc, for weak Giuga numbers) are applied.
- Evidence added: `twist-ladder/RARITY.md`, `twist-ladder/rarity/` (scripts, outputs, hit list; Python 3 with numpy); review: `reviews/twist-ladder-rarity/referee-a/`.
- `CLAIMS.md`: added section K (square divisors of shifted primes). Added C87: (i) REFEREED (two independent passes, both VERIFIED with routine repairs; repairs applied): for the sums of Merikoski's (6.9) to moduli m²·Q1, Poisson, exact stationary phase mod p², two A-steps on the dual with a sup-norm extraction, a four-fold correlation bound from a pole count on a curve, and completion give the q-analogue of the exponent pair (2/7, 4/7), S ≪ X^{O(δ)}(N^{2/7}q1^{2/7} + N^{1/2}Q1^{1/2}) + (Merikoski's zero-frequency term), for q1^{5/9}X^{cδ} ≤ N; used in place of his Lemma 16, his condition (6.13) 19σ + 90ϖ + 71δ < 1 becomes 18σ + 80ϖ + Cδ < 1 with C ≤ 66. (ii) PROOF-UNREFEREED, sieve count NUMERICAL: R. Li's decomposition rerun at ϖ = 1/950, σ = (1 − 80ϖ − 71ε)/18 has total loss 0.99759 ± 0.00012 at ε = 3·10⁻⁶, so for fixed a ≠ 0 infinitely many primes p have a square divisor d² > p^{477/950} of p − a (θ = 1/2 + 1/475; Li: 1/2 + 1/700). Credits Merikoski (arXiv:1907.02246) and Li (arXiv:2505.23779).
- `CLAIMS.md`: added C88 (PROOF-UNREFEREED, sieve count numerical): T(1423/2377), by C83's Lemma 1 and CRT argument with θ = 477/950 from C87. C86 row: superseded as to the exponent by C88. The blank line that split the section J table before C86 is removed.
- Evidence added: `square-moduli/NOTE.md`, `local_check.py`, `local_check2.py`, `global_check.py`, `arith.py`, `typeII.py` (outputs `*.out`; standard library); `square-moduli/sieve/` (the C86 recomputation with σ, ϖ as parameters and an adaptive sampling box for region B; scans; numpy/scipy). Reviews: `reviews/square-moduli-exponent-pair/` (Referee A and Referee B, with their scripts and outputs).
- `reviews/INDEX.md`: C87 added. `README.md`: the small-multiplier bullet now reads c < m^{0.5987} (C88); layout lists `square-moduli/`. `twist-ladder/NOTE.md`: context bullet for C87 and C88.

### 2026-11-30

- `CLAIMS.md`: added C80 (REFEREED; two independent passes on the first version, both REPAIRABLE with no fatal error; repairs applied; then a final independent pass on the repaired version, VERIFIED given the cited inputs): N(x) ≤ x·exp(−(c + o(1))√(log x·log₂x)) for every fixed c < 2. Asymptotic only; no x₀ is computed. Method: shells of top primes whose width δ = (log x)^{−c′} shrinks with x (c′ < 1/2), so each member carries k ≍ 1/δ top primes; Lemma Q, a q-van der Corput count modulo d² uniform as δ → 0 and k → ∞ (proved in full); and the near-miss, pin and two-count credit of C77 in the thin row, which saves (1/2 + c′)/κ + κ ≥ √(2 + 4c′). Inputs: the Weil–Bombieri bound for rational functions (Bombieri 1966, Thm. 5, P¹ case; primary text not consulted, checked against a verbatim secondary quotation), for type-1 primes only; no Kloosterman or Estermann bound. The remark in C77 that its case organisation is capped at √2 concerns that organisation only. C77 marked superseded by C80 as to the constant.
- New evidence: `two-cycles/density-below-2/` (note, `checks.py` and output); new reviews: `reviews/two-cycles-density-below-2/` (Referee A and Referee B on the first version, the final referee on the repaired version, the source check of the Weil–Bombieri citation; the referees' scripts and outputs).
- `reviews/INDEX.md`, `PRIOR_ART.md`: C80 added.
- `CLAIMS.md`: added C81 (REFEREED; its integer divisibility and non-vanishing are LEAN): support counts for ordered prime solutions of #307 with all primes ≤ y. Theorem A is explicit for every y ≥ 5 and gives 1.8898…^{(1+o(1))π(y)}. For all large y, with no starting point computed, the bounds are 1.479^{π(y)} (Theorem R), 1.358^{π(y)} (Theorem R2), 1.321^{π(y)} (Theorem R3) and 1.3204^{π(y)} (Theorem R4, exponent κ* < 0.400945 < log₂1.3204). R3 and R4 rest on Proposition K, a full proof of the asymptotic Kabatiansky–Levenshtein bound by its standard linear-programming method. It is not a new bound, and the 1978 paper was not read and is not a dependency. R4 also uses Lemma C of the support-count note, a known type of cap step (Sardari–Zargar, and earlier work they credit, not read). Two different solutions satisfy: (gcd(a, a′)·gcd(b, b′))² divides a′b − ab′ ≠ 0. P6 and determination are Bonfioli's, and the method of R3 follows Helfgott–Venkatesh. These counts do not decide existence and do not change N(x). The C55 row now says that C81 implies its bound on the number of solutions for all large y, but not its intermediate bound or any bound on the third-largest prime; its status is unchanged.
- `CLAIMS.md`: added C82 (LEAN): all seven 2 ∈ P laws (T6), with no parity assumption on |P|. New compared with earlier formalisations: item 4 entirely, and items 5 and 6 for even |P|. Pruning (COMPUTED, random samples): no new exclusions (C57's Theorem B′ already gives a largest prime ≥ 577); taken alone, item 7 prunes about 75% of supports, but Theorem B′'s search already uses it. C40 and "What is not claimed" updated.
- New Lean files: `lean/Erdos307/TwoSolutions.lean` and `TwoInP.lean` (imported by `Erdos307.lean`; main theorems added to `Axioms.lean`, `scripts/axioms.sh` and `LEAN_COVERAGE.md`). `TwoInP.lean` gets its quadratic reciprocity from `K1.recip_sum_rule'`.
- New evidence: `two-cycles/support-count/NOTE.md` and `certify_r4.py` there (output `certify_r4.out`: the constants of R3 and R4 in integers and exact fractions; Referee 5's script is not fully outward-rounded), `reciprocity/check_t6.py` (output `check_t6.out`); new reviews: `reviews/support-count/` (five referees, with scripts and re-run outputs). Referee 4 proved Proposition K, Lemma C of the support-count note and Theorem R4. Referee 5, who did not write those proofs, rated all three VERIFIED.
- `reciprocity/REPORT.md`: T6 is now Lean. Correction: the earlier formalisations it mentions are not in unit-fraction-solutions; they are unpublished.
- `reviews/INDEX.md`, `PRIOR_ART.md`: C81 added.

### 2026-11-29

- `CLAIMS.md`: added C79 (EXACT): sets of distinct odd squarefree semiprimes with reciprocal sum 1 with 827 terms, and with every prime ≤ 283; every such set uses a prime ≥ 257. Credits Problem 76 of The Prime Puzzles & Problems Connection (E. Vantieghem; 2587 terms). New evidence: `prime-reciprocal-graphs/check_odd.py`, `check_odd.out`, `witnesses/odd_*.json`, NOTES section C79.

- `CLAIMS.md`: added C78 (new section I, prime reciprocal graphs: graphs on primes with Σ_{pq∈E} 1/(pq) = 1). (a) LEAN: for a proper χ-colouring and weights f ≥ 0, 2χ·Σ_E f(u)f(v) ≤ (χ − 1)(Σ f)², so a bipartite prime reciprocal graph has Σ 1/p ≥ 2 (the #307 mass barrier); a weighted Turán inequality, weaker than Motzkin–Straus. (b) EXACT: witnesses with chromatic number 3 (22 primes ≤ 79) and bipartite (89 primes ≤ 461; 107 primes with biclique-partition number 10; 166 primes ≤ 5527 with biclique-partition number 9); #307 is the case of biclique-partition number 1. Semiprime sets with reciprocal sum 1 (Johnson; Barbeau) are credited.
- New evidence: `prime-reciprocal-graphs/` (note, witnesses, exact checker and output); new Lean file `lean/Erdos307/PrimeReciprocalGraph.lean` (imported by `Erdos307.lean`; axioms added to `Axioms.lean`, `scripts/axioms.sh`, `LEAN_COVERAGE.md`).
- `CLAIMS.md`: C57 now states Theorem B′ (REFEREED): every prime solution has max(P ∪ Q) ≥ 577 (was ≥ 503), by a complete search over the primes ≤ 571 with exact mass pruning, the GF(2) Legendre system and a mod-4 rule (#{odd p ∈ U : p ≡ 1 mod 4} ≡ 2 mod 4 when 2 ∈ U): 3,485,326,143,838 nodes, two leaves, neither a solution.
- New evidence: `min-size/maxprime_mod4.c` (as run), `maxprime_mod4_fixed.c` (one-line fix of a defect that does not affect the run), `run571.out`, `check_run571_leaves.py` (output `.out`); new review: `reviews/min-size-577/`.
- `CLAIMS.md`: C63 now also states Theorem E″ (REFEREED, computational, with an independent exact recompute): free divisor windows (Lemma F of C69) as separate count instances, separate Prop.-3.1 windows for the two members and a relaxed b-side condition, with Brun–Titchmarsh in the form already used for E′: N(10^100) ≤ 10^{95.52} (was 10^{96.29}), N(10^200) ≤ 10^{191.68} (was 10^{192.59}). The other E′ values stand; values computed with the short-interval Brun–Titchmarsh form of a preprint are not claimed.
- New evidence: `two-cycles/EFFECTIVE_FREE.md`, `two-cycles/effective_free/` (code, instance files, outputs, Lemma S test); new review: `reviews/two-cycles-effective-free/` (independent exact recompute).
- `CLAIMS.md`: added C77 (REFEREED; TREE3–TREE8 and Lemma C in two independent passes each, BASE in two passes plus one on its draft, TREE1–TREE2 in one pass each; cited inputs audited): N(x) ≤ x·exp(−(c + o(1))√(log x·log₂x)) for every fixed c < √2 (certified c = 1.41420; c = 1.2909 without Lemma C). Asymptotic only; x₀ is astronomically large and not computed. Method: an archimedean count of the small parts of both members with the k-variable count of C61 (Theorem W, c = 1.04), eight certified case trees, and Lemma C, a single-shift q-van der Corput count for composite moduli d² (an instance of the classical q-analogue of van der Corput; proved in full). Inputs: Estermann's bound and the Weil–Bombieri bound for rational functions (Bombieri 1966, Thm. 5, (D + m − 2)√ℓ; quoted in its standard form and checked numerically for ℓ ≤ 211). Remark: the proof's case organisation is capped at √2. C75 marked superseded by C77 as to the constant (it remains the best bound without exponential sums).
- New evidence: `two-cycles/density-below-sqrt2/` (notes, certificates, tests and outputs); new reviews: `reviews/two-cycles-density-below-sqrt2/` (19 reports with the referees' scripts and outputs).
- `CLAIMS.md`: added C76 (REFEREED; new section H, the arithmetic derivative modulo primes): for a prime ℓ, n′/n mod ℓ^k is equidistributed over ℓ ∤ n (Halász, Selberg–Delange; error order (log y)^{−1−1/(ℓ−1)} for odd ℓ), with the densities 2/9 (A369658), 4/25 (A369968) and 1/5 (A369967), which settle open conjectures of A. Karttunen on OEIS; 1/8 (A360109) and 1/3 (A359430), for which no conjecture was posed; 1/4 (A353557), a classical fact; and the closed form δ_ℓ(k) for the density of v_ℓ(n′) = k. The method is standard; C42 is the squarefree level-ℓ² case; Bonfioli uses Halász on a Jacobi-twisted variant.
- New evidence: `derivative-mod-primes/NOTES.md`; new review: `reviews/derivative-mod-primes/` (script and outputs).
- `CLAIMS.md`: added C75 (REFEREED; two derivations, two passes): N(x) ≤ x·exp(−(θ + o(1))√(log x·log₂x)) for every θ < 1, with no exponential sums (no Kloosterman, Estermann or Weil bound). Method: a box count for C·xy ≡ x + y (mod q) for any modulus q with gcd(C, q) = 1 and unequal sides (Lemma 1; extends Cilleruelo–Garaev Thm. 1(4) from prime to arbitrary modulus), with the congruence modulo d² for the two largest primes, smooth cofactors, and the free and restricted windows of C69–C70, the divisor taken in a* = a/gcd(a, m′). The value of the option set is exactly 1 (lower bound by hand; exact-rational check V ≥ 1 − 10⁻⁵). No effective-number claim is made. C72 and C73 rows: the constant is superseded by C75, which uses no exponential sums; C71 stays as a standalone exponential-sum result. C74 marked superseded by C75. Cosmetic errata fixed: the constant-free ratio of Lemma 1 is ≤ 1.405 for general corners; the certifier's threshold is 1 − 10⁻⁵.
- New evidence: `two-cycles/ELEMENTARY_ONE.md`; new review: `reviews/two-cycles-elementary-one/` (author's and reviewers' scripts and outputs).
- Credit Bado (2026) in PRIOR_ART and C40, C56, C57, C65.
- `CLAIMS.md`: added C74 (REFEREED, two independent exact certifications of the constant): N(x) ≤ x·exp(−(θ + o(1))√(log x·log₂x)) for every θ < 0.80044648, certified enclosure 0.80044648 ≤ θ_U ≤ 0.80044648971. Method: an extension to arbitrary modulus of Cilleruelo–Garaev's count of the solutions of xy ≡ a (mod q) in a box (box principle plus the divisor bound; Lemmas L, R, A, M, Proposition 2) on top of the free and restricted windows of C69–C70. It does not use the short Kloosterman bound of C71; it does use Estermann's classical bound through the k-variable count of C61 (the review corrected a summary that said "no Kloosterman sums"). C70 marked improved by C74 among results not using C71; C73's pointer to the best bound without the short-Kloosterman input of C71 now names C74 (θ < 0.80044648).
- New evidence: `two-cycles/LATTICE.md`; new review: `reviews/two-cycles-lattice/` (both certifiers and their outputs, lemma tests).
- `CLAIMS.md`: added C71 (REFEREED; new section G, exponential sums): a bound for short Kloosterman sums to cube-free moduli by iterated q-van der Corput, in which a shift by ℓ alone turns the modulus ℓ² into ℓ, so that primes up to N^{1−ε} may divide the modulus. Two regimes are stated separately: smoothness tending to 0 (δ ≥ 2^{−1/η}η²/(1+η)) and primes up to N^{1−ε} (δ* = η·2^{−⌈4/(ηε)⌉}/(k₀+2)); a first summary that put them side by side was false as phrased and is corrected. The Weil-type bound for rational phases (Cochrane–Pinner) is cited from a secondary source. Extends Cochrane–Granville–Zheng (arXiv:2601.10927, which needs ℓ² ≤ N^{1−ε}); for q = ℓ² it lies just above the open range N ≤ √q of Korolev–Shparlinski; novelty plausible, not certified (MathSciNet not queried).
- `CLAIMS.md`: added C72 (REFEREED, two independent passes): N(x) ≤ x·exp(−(c + o(1))√(log x·log₂x)) for every c < √(2/3), and C73 (REFEREED, two independent full passes): the same for every c < 1. Both use the k-variable count modulo a divisor of a member that is smooth relative to the other member's k-th largest prime (a consequence of C71), together with the free windows of C69–C70; C73 also uses that the divisors of the gap proposition are smooth, which covers the diagonal. Both are wholly ineffective: the number of variables grows like 2^{O(1/(1−c))} (about 2^{7054} at c = 0.9). The constant 1 is the natural limit of the method. C70 is marked superseded by C73 asymptotically; C70 remains the best bound obtained without the short-Kloosterman input of C71. The shape beats Pomerance's 2015 amicable bound; Pollack's 2026 amicable bound is far stronger and its method does not transfer. The set of cycle members is conjecturally empty; #307 is not decided.
- New evidence: `kloosterman/CUBEFREE.md`, `kloosterman/numerics.py`, `two-cycles/NEAR_ONE.md`; new reviews: `reviews/kloosterman-cubefree/`, `reviews/two-cycles-near-one/`.
- `CLAIMS.md`: added C69 (REFEREED, two independent passes): N(x) ≤ x·exp(−θ√(log x·log₂x)) for every θ < 0.6706796, by divisor windows from greedy multiplication of the primes of a member (the free window, Lemma F), combined with the smooth cofactor of C67; and C70 (REFEREED): the same for every θ < 0.7762517, also using the k-variable count of C61 and the restricted window (Lemma F′). The constants are infima of explicit max-of-five-terms functions, certified by exact rational branch and bound: 0.6706796 ≤ c₁* ≤ 0.6706798 and 0.7762517 ≤ c_k* ≤ 0.7762519. C68 marked superseded by C70; C67 gained the remark that the gap-proposition optimality of Proposition 5 does not cover the free windows of C69. The shape beats Pomerance's 2015 amicable bound; Pollack's 2026 amicable bound is far stronger and its method does not transfer. The set of cycle members is conjecturally empty; #307 is not decided.
- New evidence: `two-cycles/FREE_WINDOWS.md`; new review: `reviews/two-cycles-free-windows/`.
- `CLAIMS.md`: added C67 (REFEREED, two independent passes): N(x) ≤ x·exp(−(√(3/8) + o(1))√(log x·log₂x)), by a smooth cofactor on top of the divisor window (Proposition 5: √(3/8) is optimal for windows from the gap proposition; other window sources can do better). Added C68 (REFEREED): N(x) ≤ x·exp(−(2/3 + o(1))√(log x·log₂x)), combining the smooth cofactor with the k-variable count of C61. C61 gained the note "superseded by C68" (as to the constant). The shape beats Pomerance's 2015 amicable bound; Pollack's 2026 amicable bound is far stronger and its method does not transfer. The set of cycle members is conjecturally empty; #307 is not decided.
- New evidence: `two-cycles/SMOOTH_COFACTORS.md`; new review: `reviews/two-cycles-smooth-cofactors/`.
- `CLAIMS.md`: C63 now states Theorem E′ (REFEREED, computational, with an independent recompute): N(10^100) ≤ 10^{96.29}, N(10^200) ≤ 10^{192.59}, and values at 10^60, 10^80, 10^150, 10^300; the Theorem E values at 10^500, 10^1000 and 10^5000 are kept. Without Brun–Titchmarsh: 10^{97.14} and 10^{193.29}.
- New evidence: `two-cycles/EFFECTIVE.md`, `effective2.py`, `psirec.py`, `test_psirec.py`, `t3.py`, `effective2.out`; new review: `reviews/two-cycles-effective/`.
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
- `CLAIMS.md`: added C61 (REFEREED, two independent passes): #{n ≤ x : n″ = n ≠ n′} ≤ x·exp(−((1−2ε)/√6 + o(1))√(log x·log₂x)) for each fixed ε ≤ 1/12, so the constant is 1/√6 ≈ 0.408, by a
  k-prime Kloosterman (Estermann) count on top of the divisor window of C62. C53, C58, C59 gained the note "superseded by C61". Added C62 (LEAN, with squarefreeness as a hypothesis): every 2-cycle has a divisor of a member in
  (Δ, 2σ(b)KΔ³] or (Δ, 2KΔ³]. Added C63 (REFEREED, effective): N(10^200) ≤ 10^197.98, N(10^500) ≤ 10^493.44, N(10^1000) ≤ 10^987.82, N(10^5000) ≤ 10^4961.35.
  Added C64 (REFEREED, superseded by C61): ≪ x(log₂x)³(log₃x)⁴ log₄x/(log x)³. Added C65 (REFEREED): the density of squarefree N with (N/ℓ | ℓ) = 1 for all ℓ | N is 0.549818·X/√log X (ineffective error term).
  Added C66 (REFEREED): non-trivial solutions of n′ = n + c up to x number ≤ x^{3/5+o(1)}, uniformly for 0 < |c| ≤ x^{1/20}, with the structure of the lines and a Jacobi law for general c (prior art credited in the row).
  The shape √(log x·log₂x) is stronger than Pomerance's 2015 amicable bound (a different problem); Pollack (arXiv 2610.05661, 2026) has a much stronger amicable bound whose method does not transfer. The set of cycle members is conjecturally empty; #307 is not decided.
- New evidence: `two-cycles/WINDOW.md`, `SUBEXP.md`, `LOCAL_CLASSES.md`, `LEGENDRE_DENSITY.md`, `SHIFTED_LINES.md` and their scripts; new reviews: `reviews/two-cycles-window/`, `reviews/two-cycles-subexp/`, `reviews/two-cycles-local-classes/`,
  `reviews/two-cycles-legendre-density/`, `reviews/shifted-lines/`.
- `lean/Erdos307/TwoCycleWindow/`: Lean proof of Theorem 2 of `two-cycles/WINDOW.md`, `Erdos307.TwoCycleWindow.theorem2` and `theorem2_sig`; axioms propext, Classical.choice, Quot.sound. C62 status is LEAN.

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
