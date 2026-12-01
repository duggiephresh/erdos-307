# Changelog

Versions follow `VERSION`. Every change of a claim's status is listed here with its date.

## Unreleased (2026-11-30)

- `CLAIMS.md`: added C80 (REFEREED; two independent passes on the first version, both REPAIRABLE with no fatal error; repairs applied; then a final independent pass on the repaired version, VERIFIED given the cited inputs): N(x) ≤ x·exp(−(c + o(1))√(log x·log₂x)) for every fixed c < 2. Asymptotic only; no x₀ is computed. Method: shells of top primes whose width δ = (log x)^{−c′} shrinks with x (c′ < 1/2), so each member carries k ≍ 1/δ top primes; Lemma Q, a q-van der Corput count modulo d² uniform as δ → 0 and k → ∞ (proved in full); and the near-miss, pin and two-count credit of C77 in the thin row, which saves (1/2 + c′)/κ + κ ≥ √(2 + 4c′). Inputs: the Weil–Bombieri bound for rational functions (Bombieri 1966, Thm. 5, P¹ case; primary text not consulted, checked against a verbatim secondary quotation), for type-1 primes only; no Kloosterman or Estermann bound. The remark in C77 that its case organisation is capped at √2 concerns that organisation only. C77 marked superseded by C80 as to the constant.
- New evidence: `two-cycles/density-below-2/` (note, `checks.py` and output); new reviews: `reviews/two-cycles-density-below-2/` (Referee A and Referee B on the first version, the final referee on the repaired version, the source check of the Weil–Bombieri citation; the referees' scripts and outputs).
- `reviews/INDEX.md`, `PRIOR_ART.md`: C80 added.
- `CLAIMS.md`: added C81 (REFEREED; its integer divisibility and non-vanishing are LEAN): support counts for ordered prime solutions of #307 with all primes ≤ y. Theorem A is explicit for every y ≥ 5 and gives 1.8898…^{(1+o(1))π(y)}. For all large y, with no starting point computed, the bounds are 1.479^{π(y)} (Theorem R), 1.358^{π(y)} (Theorem R2), 1.321^{π(y)} (Theorem R3) and 1.3204^{π(y)} (Theorem R4, exponent κ* < 0.400945 < log₂1.3204). R3 and R4 rest on Proposition K, a full proof of the asymptotic Kabatiansky–Levenshtein bound by its standard linear-programming method. It is not a new bound, and the 1978 paper was not read and is not a dependency. R4 also uses Lemma C of the support-count note, a known type of cap step (Sardari–Zargar, and earlier work they credit, not read). Two different solutions satisfy: (gcd(a, a′)·gcd(b, b′))² divides a′b − ab′ ≠ 0. P6 and determination are Bonfioli's, and the method of R3 follows Helfgott–Venkatesh. These counts do not decide existence and do not change N(x). The C55 row now says that C81 implies its bound on the number of solutions for all large y, but not its intermediate bound or any bound on the third-largest prime; its status is unchanged.
- `CLAIMS.md`: added C82 (LEAN): all seven 2 ∈ P laws (T6), with no parity assumption on |P|. New compared with earlier formalisations: item 4 entirely, and items 5 and 6 for even |P|. Pruning (COMPUTED, random samples): no new exclusions (C57's Theorem B′ already gives a largest prime ≥ 577); taken alone, item 7 prunes about 75% of supports, but Theorem B′'s search already uses it. C40 and "What is not claimed" updated.
- New Lean files: `lean/Erdos307/TwoSolutions.lean` and `TwoInP.lean` (imported by `Erdos307.lean`; main theorems added to `Axioms.lean`, `scripts/axioms.sh` and `LEAN_COVERAGE.md`). `TwoInP.lean` gets its quadratic reciprocity from `K1.recip_sum_rule'`.
- New evidence: `two-cycles/support-count/NOTE.md` and `certify_r4.py` there (output `certify_r4.out`: the constants of R3 and R4 in integers and exact fractions; Referee 5's script is not fully outward-rounded), `reciprocity/check_t6.py` (output `check_t6.out`); new reviews: `reviews/support-count/` (five referees, with scripts and re-run outputs). Referee 4 proved Proposition K, Lemma C of the support-count note and Theorem R4. Referee 5, who did not write those proofs, rated all three VERIFIED.
- `reciprocity/REPORT.md`: T6 is now Lean. Correction: the earlier formalisations it mentions are not in unit-fraction-solutions; they are unpublished.
- `reviews/INDEX.md`, `PRIOR_ART.md`: C81 added.

## Unreleased (2026-11-29)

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
