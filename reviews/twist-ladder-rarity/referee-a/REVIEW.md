# Referee A: report on the first version of `twist-ladder/RARITY.md` (2026-12-05)

Independent referee report (Referee A) on the first version of the proof of C89 and C90. Claim names are those of the first version; the repairs listed here are applied in `../../../twist-ladder/RARITY.md`. The report is kept as written, apart from paths and a few phrases.

Labels: PROVED (re-derived by the referee), COMPUTED (referee's own scripts), READ (primary source read), INFERRED.
Method: each proof was rebuilt from the statement alone before being compared line by line with the version under review.

Referee scripts (this folder): `ref_census.py X` computes a(m) and the minus-sign twin b(m) for every squarefree
composite m ≤ X from the global formula a = −(Σ m/q)⁻¹ mod m, b = +(Σ m/q)⁻¹ mod m. This route is independent of
the version's recursive census. `ref_tests.py` runs the tests below. Run from a scratch directory so numpy loads.

## Verdicts

| Claim | Verdict |
|---|---|
| Lemma D (divisor congruence) | VERIFIED |
| Lemma P, Lemma W′ | VERIFIED |
| Lemma S (dense divisors, H = jc + 1) | VERIFIED |
| Theorem B, N_τ ≪ X^{1/2+3τ/2}(log X/log log X)^{1/2}, W(X) ≤ 3√(X(J+1)) + O(1) | REPAIRABLE (error term only); the leading bounds hold. Not original for the τ = 0 case: see Literature |
| N_{1/3}(X) ≪ X(log log X/log X)² | VERIFIED |
| (b) ½log²(τ/(1−2τ))·X, (c) ρ(1/τ)·X | VERIFIED; (b) needs the structure lemma stated globally (repair below) |
| Weak Giuga transfer | REPAIRABLE: true once m is restricted to composites, and then sharper (H = jc) |
| Task 3 | Containment and fixed-c thinness VERIFIED; "GTZ cannot detect" is a sound INFERRED meta-claim, not a theorem |

## Details

**Lemma D. PROVED, COMPUTED.** Same proof as mine: for q | d, c·t·(d/q) ≡ −1 ≡ a(d)(d/q) mod q. Then cancel d/q and
apply CRT. COMPUTED: 908,440 pairs (m, d), covering all m ≤ 2·10⁵ plus 20,000 random m ≤ 10⁷, with 0 failures for
either sign.

**Lemma P, W′. PROVED, COMPUTED.** R = K − cΣ_{q|e}1/q lies in (1/e)ℤ, is positive, and is at most
(cω(m/e)+1)/P⁻(m/e), using 1/m ≤ 1/P⁻(m/e). COMPUTED: every proper divisor e of every squarefree composite m ≤ 2·10⁶
(1,066,943 numbers), 0 failures.

**Lemma S. PROVED, COMPUTED.** My induction matches the version. In the overlap case the junction at x_i is covered,
because 0 lies in the set, so x_i lies in the shifted copy, and the old set has a point within L below x_i.
COMPUTED: all 1,066,943 squarefree composite m ≤ 2·10⁶, 0 violations. The worst value of ratio/(jc+1) is 0.838,
matching the version's 0.84.

**Theorem B. PROVED with one repair.** The version claims an error of O(C). Summing X/d² over d > D = √(X/H) gives
√(XH) + H, not √(XH) + O(1).
- Repair: N(C; X) ≤ (2C+1)√(XH) + C(H+1) = (2C+1)√(XH) + O(JC²).
- The extra term is below the leading term whenever JC³ ≲ X, so every stated consequence for τ < 1/3 survives. That
  includes W(X) ≤ 3√(X(J+1)) + O(J).
- The window argument is otherwise right: H_m ≤ H for each m, and d ≤ √(XH) < m, so t > 1.
- COMPUTED: N(C; 10⁷) = 4, 7, 24, 379, 3801 for C = 1, 2, 10, 100, 1000, and N_τ for τ = 1/4, 1/3, 1/2 at
  X = 10⁴…10⁷ (7/10/17/32, 14/26/55/134, 60/186/593/2021). Both match the version exactly.
- The list with a(m) = 1 below 10⁷ is 6, 42, 1806, 47058.
- Not re-checked: the τ = 0.6 row and the U/R1 random-model columns.

**Improvement available (READ, INFERRED).** Take the least divisor r ≥ u instead of any divisor in the window. That r
is "rough": P⁻(r) > r/u. A Selberg sieve then saves a factor (log H)^{1/2}, giving
N(C; X) ≪ C√(XH/log H), and for #313, W(X) ≪ √(X log X)/log log X. This is exactly the step in the Zenodo note
below.

**Corollary (a). PROVED.**
- The structure lemma checks out: two primes of w would force w > X^{2−4α} ≥ X^α.
- In the case w = 1, p_i > X^{1−α}/2.
- Costs: (I) is at most CX/Q = X^{1−ε}, and Lemma R is re-derived. (II) is at most 2C·X^{1−α} = 2X^{1−ε}.
  (III) is at most X(Σ1/p)² ≈ X(9ε)².
- With ε = 2 log log X/log X, X^{−ε} = (log X)^{−2}, which gives the bound.

**(b), (c). PROVED.**
- Repair for (b): the version apply the structure lemma on (X/2, X], and summing those dyadic blocks doubles the
  constant. Use thresholds X^α and X^{1−α} for every m ≤ X instead. Then w = 1 gives P⁺(m) ≥ m/X^α > X^α once
  m > X^{2α}, and the m ≤ X^{2α} are o(X). This recovers ½log²(τ/(1−2τ)), where ½ comes from ordered pairs q′ < q.
- Numbers checked: 0.0119 at τ = 0.35 and 0.1056 at τ = 0.38. ρ(2) = 1 − log 2 = 0.307 and ρ(5/3) = 0.489.
- (c) needs √(CX) log X = o(X), so τ < 1. That holds.

**Weak Giuga transfer. PROVED with a repair, COMPUTED.** Define b(m) by b·(m/q) ≡ +1 mod q.
- Repair: the version's sketch misses that every prime has b(p) = 1, because Σ1/p − 1/p = 0. So W′ fails at e = 1 for
  m prime, and the theorem must count composite m only, as LPS's definition does.
- For composite m: R = cΣ_{q|m/e}1/q − 1/m > 0, because some q | m/e is < m. This gives P⁻(m/e) ≤ c·ω(m/e)·e, so
  Lemma S holds with H = jc, with no +1.
- Result: #weak Giuga ≤ x is at most 3√(xJ) + O(J) ≪ (x log x/log log x)^{1/2}. This beats LPS's "easy" O(x^{2/3}).
- COMPUTED (minus sign, all composite squarefree m ≤ 2·10⁶):
  - Lemma D, the P-analogue, W′ (with no +1) and S with H = jc: 0 failures.
  - S is tight. The worst ratio/H is 0.9992, at m = p(p+2) for twin primes, where b = (p+1)/2 and the ratio is
    p/(p+1).
  - Weak Giuga numbers ≤ 10⁷: 30, 858, 1722, 66198, which agrees with OEIS A007850's opening terms.
  - Minus-side counts: N(C; 10⁷) = 4, 8, 47, 573, 5187 for C = 1, 2, 10, 100, 1000. Bound (C = 1): 26,842.

**Task 3.**
- Trivial containment: PROVED.
- Fixed-c thinness: PROVED, my version.
  - Pseudo-divide F_i by ψ_i in one variable. R_i ≡ 0 iff ∏_{j≠i}ψ_j is constant on the hyperplane ψ_i = 0, which
    forces proportional linear parts. So rank ≥ 2 gives some i with R_i ≢ 0.
  - Then points with R_i(n′) = 0 number O(N^{d−1}), and the rest give N^{o(1)} values each.
  - This is uniform for c ≤ N^{O(1)}, so the sum over c ≤ N^{kτ} is o(N^d/log^k N) when kτ < 1.
- "Linear-forms counts cannot detect a(m) small": INFERRED and correct in substance. A leading term plus o(leading term) error
  cannot certify a subset of relative density o(1) is nonempty. It is a statement about the method, not a theorem.
- The version's own gap statement (small d, large k, τ near 1/3) is accurate.

## Literature (READ unless marked)

- **Luca–Pomerance–Shparlinski, "On Giuga numbers".** Read in two versions: the IJMM preprint (received 11/2007,
  revised 5/2008) at math.dartmouth.edu/~carlp/PDF/LPSIJMM1.pdf, and Giuga10.pdf.
  - Their "Giuga numbers" are counterexamples to Giuga's conjecture: p²(p−1) | n − p.
  - Theorem: #G(x) = O(x^{1/2}/(log x)²). The abstract says o(x^{1/2}).
  - The method uses p − 1 | n − 1, i.e. the Carmichael condition, as the version say.
  - "Weak Giuga" = composite n with p² | n − p, equivalently Σ1/p ≡ 1/n mod 1. That is exactly b(n) = 1.
  - Quote: "it is easy to show that the counting function of the weak Giuga numbers n ≤ x is O(x^{2/3})". No proof
    is given.
- **Grau–Luca–Oller-Marcén, arXiv:1103.3428**, and **Grau–Oller-Marcén–Sondow, arXiv:1309.7941.**
  - 1309.7941 defines weak primary pseudoperfect numbers and proves only density results for related sets.
  - It notes that a weak number that is not primary pseudoperfect needs ≥ 58 primes.
  - Neither paper gives a counting bound for weak Giuga numbers or for the plus sign.
- **Prior art found: Yi Yu, "Primary Pseudoperfect Numbers (OEIS A054377): A Logarithmic Saving in a Short-Interval
  Bound", Zenodo record 24720979, v1, 1 Dec 2026, CC-BY.**
  - Self-described as AI-produced, AI-reviewed, not peer reviewed, not in Lean.
  - It proves the divisor congruence, the step q_i ≤ (k+1)D·R_{i−1} (= W′), and the divisor-interval cover
    (= Lemma S). It then adds a Selberg-sieve "least divisor ≥ u" step.
  - Its result: primary pseudoperfect numbers in any interval of length H in [2, X] number
    O(1 + √(H log X)/log log X). Globally that is √(X log X)/log log X, stronger by (log log X)^{1/2} than Theorem B
    at τ = 0.
  - It treats Σ = 1 only. INFERRED: its argument carries over verbatim to integer sums (weak) and to a(m) ≤ C.
  - I read the proof and found no error. It is a sketch-level check, not a full referee.
  - Consequence: Lemma S and the #313 bound W(X) ≪ (X log X)^{1/2} are **not original as of 1 Dec 2026**, even though
    neither appears in a peer-reviewed source. The "not found in the sources searched" for these should be withdrawn.
- **Not found in the sources searched:**
  - The general N(C; X) / N_τ bounds for τ > 0.
  - N_{1/3} ≪ X(log log X/log X)² and corollaries (b), (c).
  - The weak Giuga bound ≪ (x log x/log log x)^{1/2}. The Zenodo note does not do the minus sign; LPS only remark
    x^{2/3}.
- **Not reached:** erdosproblems.com/313 comments, Tipu (Canad. Math. Bull. 2007) in full, Butske–Jaje–Mayernik,
  Brenton–Hill, MathSciNet. This was no systematic scan.
