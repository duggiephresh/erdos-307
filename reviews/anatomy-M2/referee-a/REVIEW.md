# Referee report M2 (referee a): C102, C103 — NOTE-4 §2.4–§2.5, items A7–A10

Reviews claims C102, C103 of section M (statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../anatomy/NOTE-4.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Read: the packet text (M2), the CLAIMS rows C102/C103, NOTE-4 §1–§2.5, review-items list items 7–10,
anatomy/exact_checks.py [2.5],[2.3], anatomy/identities.py 2.5. No other referee report was read.
My scripts (c102.py, c103.py) are not shipped; outputs are quoted below.

---

## C102 — second-derivative form + largest-prime lemma + search

**VERDICT: ACCEPT WITH FIXES** (proof correct; the computed sentence is false as literally stated).

### Certifiable statement
Let M > 1 be squarefree with N = M′ > 1 squarefree and gcd(M, N) = 1 (P, Q the prime sets). Then
M″/M = (Σ_P 1/p)(Σ_Q 1/q). If M | M″ and q is the largest prime of N, then M″ = M ⇔ M ≡ N/q (mod q).
No squarefree M < 3·10⁵ with M′ > 1 squarefree and coprime to M has M | M″ (106,460 such M).

### Step check
- Identity: M″ = N′ = N Σ_Q 1/q, N = M Σ_P 1/p. Correct.
- Mod q: N′ ≡ N/q (other terms divisible by q); N/q ≢ 0 (squarefree). kM ≡ N/q; q ∤ M, so M ≡ N/q ⇔ k ≡ 1 (mod q). Correct.
- k ≥ 1 needs M″ > 0, i.e. N > 1 (implicit since q exists). Fine.
- Case M ≥ N: Σ_P 1/p = N/M ≤ 1, k ≤ H_q. Correct.
- Case M < N ≤ q#: if ω(M) ≥ π(q) then M ≥ q# ≥ N, contradiction; so ω(M) = r < π(q). The step
  "so Σ_P 1/p ≤ H_q" needs one more sentence: P's primes need not be ≤ q, but any r distinct primes have reciprocal
  sum ≤ that of the first r primes ≤ H_{p_r} ≤ H_q. True; **add the sentence**.
- k < q + 1: q = 2 gives k ≤ 1/2, i.e. the hypotheses are vacuous (fine). For q ≥ 3 the Rosser–Schoenfeld
  (3.20) route is correct (1/log²3 ≈ 0.829, 0.2615 + 0.829 < 1.1), but the citation is unnecessary and was not
  re-read by the authors. **Suggested citation-free replacement:** for odd n ≥ 3, 1/n ≤ ½∫_{n−2}^{n} dx/x, so
  H_q ≤ ½ + ½ log q, hence H_q² ≤ (1 + log q)²/4 < q + 1 for all q ≥ 2. (Checked numerically for q < 10⁶;
  max H_q²/(q+1) = 0.178.)

### Gap (must fix)
**G1. The search claim is false as written.** For M prime, M′ = 1 is squarefree and coprime to M, and M″ = 0, so
M | M″. There are 25,997 primes < 3·10⁵, each a counterexample to "No squarefree M < 3·10⁵ with M′ squarefree and
coprime to M has M | M″". The script silently excludes them (`Nv < 2`), and the count 106,460 is the count with
N ≥ 2. Fix: write "M′ > 1" (equivalently M composite) in both the CLAIMS row and NOTE-4 §2.4 COMPUTED line.
Minor: the script tag is [2.3] while the section is §2.4.

### Computed
Independent recount with sympy factorint (different code path from exact_checks.py): squarefree M in [2, 3·10⁵)
with M′ squarefree and coprime: 132,457 total = 25,997 primes (N = 1) + **106,460** with N ≥ 2; of the latter,
M | M″ for **none**. Matches the note after fix G1.

---

## C103 — the determinant line

**VERDICT: ACCEPT WITH FIXES** ((i), (ii) identities, (iv) correct; (ii) counting remark and (iii) need hypotheses;
(iii) sketch completes under them.)

### Certifiable statement
Let m, a ≥ 1 coprime and d an integer with gcd(d, ma) = 1.
(i) The integer points of mn − ab = d are (n₀ + ak, b₀ + mk); among any |d| consecutive k exactly φ(|d|) have
gcd(n, d) = 1, and exactly one of all |d| has d | m² + an and d | mb + n² (that one has gcd(n, d) = 1).
(ii) With b = n′: for n = pq, (mp − a)(mq − a) = md + a²; for n = pqr and G = mp − a,
(Gq − ap)(Gr − ap) = Gd + a²p². If d ≥ 1 there are at most τ(md + a²)/2 two-prime solutions.
(iii) If d ≥ 1 and n is **squarefree** with ω(n) = w solving mn − an′ = d, then n ≤ 2d·B_w (B₀ = 1,
B_{i+1} = 2awB_i²); for fixed (m, a, w) only finitely many d ≥ 1 admit a squarefree solution with
d | m² + an.
(iv) A solution (P, Q) of #307 with |Q| = w has N = e_w(Q), M = e_{w−1}(Q), M′ = N; conversely for a set Q of
primes, M := e_{w−1}(Q) with M′ = e_w(Q) is squarefree, coprime to N, and gives a solution.

### (i) — A8: correct
n ≡ n₀ + ak runs over all residues mod |d| once (a invertible mod d), giving φ(|d|) live points. d | m² + an fixes
n ≡ −m²a⁻¹, one class, which is a unit (gcd(m, d) = 1), so live. With the 1.3 identity
a(n² + mb) = n(m² + an) − md and gcd(a, d) = 1, d | m² + an ⇒ d | mb + n²; conversely on live points
d | mb + n² ⇒ d | n(m² + an) ⇒ d | m² + an. So exactly one point has both. Correct.
Minor wording: NOTE-4 "the hit rate on the line is exactly 1/φ(d)" — it is 1/φ(d) among live points (1/d per
point). For d < 0 read |d|.
Computed: all m, a ≤ 12 coprime, |d| < 50 of both signs coprime to ma, three windows each (incl. negative k):
12,834 windows, 0 violations (also checked c2 ⇒ c1 on live points).

### (ii) — A9: identities correct; the τ/2 bound needs d > 0
Both identities re-derived by hand: (mp − a)(mq − a) = m(mn − an′) + a²; (Gq − ap)(Gr − ap) − a²p² =
G(Gqr − ap(q + r)) and Gqr − ap(q + r) = mn − an′. Correct.
**G2.** "at most τ(md + a²)/2 two-prime solutions" fails for d < 0 (md + a² may be negative; factor pairs of
opposite sign). Counterexamples (gcd(d, ma) = 1 holds): (m, a, d) = (1, 4, −17): md + a² = −1, τ/2 = 1/2, but
n = 3·5 solves; (1, 8, −79): md + a² = −15, τ/2 = 2, three solutions 3·11, 5·13, 7·23. 15 such cases with
m ≤ 5, a < 25, |d| ≤ 200, all with d < 0; none with d > 0. For d > 0 the bound is right: md + a² > 0 and both
factors negative is impossible since (a − mp)(a − mq) < a² < md + a²; p < q excludes X = Y. Fix: add "d ≥ 1".

### (iii) — A10 (sketch): completes, under two added hypotheses
**G3. Squarefreeness is needed.** Counterexample for non-squarefree n: m = a = 1, n = 5⁴ = 625, n′ = 500,
d = 125 (gcd(d, ma) = 1), ω(n) = 1, B₁ = 2, bound 2dB₁ = 500 < 625. (The only failure found for n < 20,000,
m, a ≤ 4; zero squarefree failures.) Fix: assume n squarefree (as it is in context, n = Nq).
**G4. d ≥ 1 is used** (the deficit d/n must be positive). Add it to the statement.

Reconstruction of the bound (squarefree n = r₁⋯r_w, r₁ < … < r_w, U_i = r₁⋯r_i, δ_i = m − aΣ_{j≤i}1/r_j):
δ_i = (mU_i − aU_i′)/U_i is decreasing with δ_w = d/n > 0, so δ_i has a positive integer numerator: δ_i ≥ 1/U_i.
For i = 0, …, w−1: either d/n ≥ 1/(2U_i), whence n ≤ 2dU_i; or δ_i − δ_w > δ_i/2 ≥ 1/(2U_i), and
a(w − i)/r_{i+1} ≥ aΣ_{j>i}1/r_j > 1/(2U_i) gives r_{i+1} < 2awU_i, U_{i+1} < 2awU_i². By induction U_i ≤ B_i while
the second case persists; if it persists to i = w − 1 then n < B_w. B is nondecreasing, d ≥ 1, so n ≤ 2dB_w in all
cases. Note the note's sketch must say "if the first case never occurs, n = U_w < B_w" — at i = w the dichotomy is
empty, which the parenthetical glosses over.

Finiteness: n ≤ 2dB_w is equivalent to d/n ≥ 1/(2B_w), so y = (m² + an)/d = m²/d + a·n/d ≤ m² + 2aB_w — this
is why "y is bounded" (the note asserts it without reason; add this line). Also y > a/m because d < mn, so
m̃ := my − a ≥ 1. Then (my − a)n − (ay)n′ = y(mn − an′) − an = m² is (2.3) with (m̃, ã, d̃) = (my − a, ay, m²),
all ≥ 1 (the bound does not use any gcd condition). Applying the bound: n ≤ 2m²·B̃_w with ã ≤ a(m² + 2aB_w),
a function of (m, a, w) only; then d < mn is bounded. Finitely many d. ∎
Computed: for squarefree n < 20,000, m, a ≤ 4, every solution with integral closer satisfies y ≤ m² + 2aB_w,
my − a > 0 and (my − a)n − ayn′ = m² (0 failures).
(The bounds are doubly exponential and useless numerically; the claim is only finiteness, which is fine.)

### (iv): correct
Frame (C2): D = 0 ⇒ M = B = N′ = e_{w−1}(Q), N = e_w(Q), and A = N is M′ = N. "Squarefreeness and coprimality
follow": q ∤ M since M ≡ N/q ≢ 0 (mod q), so gcd(M, N) = 1; if ℓ² | M then ℓ | M′ = N, so ℓ ∈ Q, contradicting
q ∤ M. So M is squarefree, P ∩ Q = ∅, and D = MN − AB = MN − NM = 0. Correct; the note should give this two-line
reason rather than just assert it.

---

## Summary of required fixes
1. C102: "M′ > 1" (primes are 25,997 counterexamples to the search sentence as written). Add the
   "any r primes ≤ first r primes" sentence; optionally replace Rosser–Schoenfeld with H_q ≤ ½ + ½ log q.
2. C103 (ii): "at most τ(md + a²)/2" only for d ≥ 1 (counterexample (1, 4, −17)).
3. C103 (iii): hypotheses n squarefree and d ≥ 1 (counterexample n = 625, m = a = 1, d = 125); write out the
   y-bound (y ≤ m² + 2aB_w) and the "never first case ⇒ n < B_w" step. Status can move from sketch to proved with
   the reconstruction above.
4. C103 (i): "hit rate 1/φ(d)" → "among the φ(d) points with gcd(n, d) = 1"; use |d|.
