# Referee report M2 (referee b): C102, C103

Reviews claims C102, C103 of section M (statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../anatomy/NOTE-4.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Source refereed: NOTE-4 §2.4–§2.5; rows C102, C103 of the CLAIMS rows;
items A7–A10 of the review-items list. No other referee report was read.
My own check scripts (not shipped) were kept in the scratch folder: `c102.py`, `c103.py`, `c103iii.py`.
Every step below was re-derived by hand; the computations are independent re-implementations, not reruns.

---

## C102 — second-derivative form and largest-prime congruence

**VERDICT: ACCEPT WITH FIXES** (one real fix to the COMPUTED sentence; one edge case in the lemma; one optional
simplification of the cited bound).

### Step-by-step check
1. *M″/M = (Σ_P 1/p)(Σ_Q 1/q).* N = M′ = M·Σ_P 1/p (M squarefree), M″ = N′ = N·Σ_Q 1/q (N squarefree). Correct.
   "#307 asks for k = 1": with N = A, M″ = M is B = M, so D = MN − AB = 0; conversely the frame gives A = N, B = M.
   Correct.
2. *Lemma, congruence step.* N′ = Σ_{q′∈Q} N/q′ ≡ N/q (mod q) since every other term contains q. With k = M″/M an integer,
   kM ≡ N/q (mod q); q ∤ M (coprimality), so M ≡ N/q ⇔ k ≡ 1 (mod q). Correct.
3. *Bound k < q + 1.* Σ_Q 1/q′ ≤ H_q since Q ⊆ {primes ≤ q}. Case M ≥ N: Σ_P 1/p = N/M ≤ 1, so k ≤ H_q. Case M < N: N ≤ q#
   (primorial); if ω(M) ≥ π(q) then M ≥ product of the first π(q) primes = q# ≥ N, contradiction; so ω(M) ≤ π(q) − 1
   and Σ_P 1/p ≤ (sum of reciprocals of the first ω(M) primes) < H_q, giving k < H_q². The step "fewer prime factors ⇒
   reciprocal sum ≤ H_q" is right but should say *why* (the reciprocal sum of any ω(M) primes is at most that of the
   first ω(M) primes). Then 1 ≤ k < max(H_q, H_q²) + small < q + 1 and k ≡ 1 (mod q) ⇒ k = 1. Correct.
   Rosser–Schoenfeld (3.20) as quoted (Σ_{p≤x} 1/p < log log x + B + 1/log²x, x > 1, B = 0.2615) is the standard form;
   the arithmetic 0.2615 + 1/log²3 = 1.09 < 1.1 checks. **Optional fix (removes the citation):** H_q ≤ Σ_{n≤q} 1/n ≤
   1 + log q and (1 + log q)² < q + 1 for q ≥ 11; q ∈ {2,3,5,7} by direct evaluation (H_7² = 1.38 < 8).
   Numerically, max over primes q ≤ 6·10⁵ of H_q²/(q+1) is 0.178 (q = 3).

### Gaps
- **G1 (COMPUTED sentence is false as worded).** "No squarefree M < 3·10⁵ with M′ squarefree and coprime to M has
  M | M″." Every prime M qualifies literally: M′ = 1 is squarefree and coprime to M, and M″ = 1′ = 0, so M | M″.
  There are 25,997 such M (all primes 2 ≤ M < 3·10⁵). The shipped script excludes them (`Nv < 2` skip), and 106,460
  is the count of *composite* eligible M. **Fix:** add "with M′ > 1" (equivalently M composite) to the row and to
  NOTE-4 §2.4.
- **G2 (lemma edge case).** "q is the largest prime of N = M′" presupposes N > 1; for M prime the hypothesis
  M | M″ holds and the lemma is meaningless. **Fix:** same hypothesis M′ > 1 in the lemma.
- G3 (wording, minor). Say k is a positive integer because M | M″ and M″ = N′ > 0 for N ≥ 2.

### Certifiable statement
Let M be squarefree and composite, N = M′ squarefree with gcd(M, N) = 1, P, Q the prime sets of M, N. Then
M″/M = (Σ_P 1/p)(Σ_Q 1/q). If M | M″ and q is the largest prime of N, then M″ = M ⇔ M ≡ N/q (mod q).
COMPUTED: of the squarefree composite M < 3·10⁵ with M′ squarefree and coprime to M (106,460 of them), none has
M | M″.

### Computed
Independent sieve over 2 ≤ M < 3·10⁵: composite eligible 106,460 (matches), with M | M″: 0 (matches); prime M
(N = 1): 25,997, all with M | M″ = 0. N = M′ never exceeded 2M (so the script's `Nv > top` skip never fires).
For every composite eligible M, the rational k = M″/M satisfied k ≤ max(H_q, H_q²) (the proof's case bound); max
k/(q+1) = 0.056 (M = 21). H_q² < q + 1 checked for all primes q ≤ 6·10⁵.

---

## C103 — the determinant line

**VERDICT: ACCEPT WITH FIXES.** (i), (ii) identities and (iv) are correct as stated. The sketch (iii) can be completed
and I give a complete proof below, but its statement needs two hypotheses it omits (n squarefree; d ≥ 1), and without
the first it is false. The τ(md + a²)/2 count in NOTE-4 §2.5 (not in the row) needs d > 0 and is false otherwise.

### (i) exact determinant line — correct
Since gcd(m, a) = 1, all integer points are n = n₀ + ak, b = b₀ + mk. As gcd(a, d) = 1, n mod d runs through every
residue once in any d consecutive k: exactly φ(d) have gcd(n, d) = 1, and exactly one has n ≡ −m²a⁻¹ (mod d), i.e.
d | m² + an; that n is a unit mod d (gcd(m, d) = 1), so it is among the φ(d). The identity
a(n² + mb) = n(m² + an) − m(mn − ab) = n(m² + an) − md (verified by expansion) gives d | m² + an ⇒ d | a(n² + mb) ⇒
d | n² + mb (a a unit mod d). So exactly one of the d points (and of the φ(d) live ones) has both closers integral.
Holds for negative m, a, d too (with |d|). Minor wording: "by 1.3" refers to an identity stated for (M, N, A, B, D);
write the specialised identity out. Only the direction m² + an ⇒ n² + mb is needed and it does not use gcd(n, d) = 1.

### (ii) divisor forms — correct
n = pq, n′ = p + q: m(mpq − a(p + q) − d) = (mp − a)(mq − a) − (md + a²). n = pqr, G = mp − a:
G(mpqr − a(pq + pr + qr) − d) = (Gq − ap)(Gr − ap) − (Gd + a²p²). Both checked by hand and by `identities.py`.
- **Gap (NOTE-4 only, not in the row): "at most τ(md + a²)/2 two-prime solutions".** True when m, a ≥ 1 and d > 0:
  then both factors cannot be negative, since (a − mp)(a − mq) < a² ≤ md + a². False for d < 0. **Counterexample:**
  (m, a, d) = (1, 10, −79), gcd(d, ma) = 1: md + a² = 21, τ(21)/2 = 2, but pq ∈ {3·7, 11·31, 13·17} are three
  solutions (21 − 100 = 341 − 420 = 221 − 300 = −79). Search over m ≤ 5, a ≤ 24, primes < 400: 0 violations with
  d > 0, 46 with d < 0. **Fix:** add "m, a, d ≥ 1".

### (iii) bounded weight — sketch completed, statement must be restricted
**Counterexample to the row as worded** (no squarefreeness): take m = a = 1, n = 5⁴ = 625: n′ = 500,
d = n − n′ = 125, gcd(d, ma) = 1, ω(n) = 1, B₁ = 2aw = 2, 2dB₁ = 500 < 625. The sketch's step "δ_i has denominator
U_i, so δ_i ≥ 1/U_i" and the tail bound a·Σ1/p ≤ aw/p both use n squarefree. **Fix:** "n squarefree" (true in the
child setting n = Nq). Also d ≥ 1 is needed (for d ≤ 0 the bound 2dB_w is ≤ 0), and m, a ≥ 1.

*Complete proof (m, a, d ≥ 1, n squarefree with primes p₁ < … < p_w).* Let U_i = p₁⋯p_i (U₀ = 1) and
δ_i = m − a·Σ_{j≤i} 1/p_j = (mU_i − aU_i′)/U_i. δ_i is nonincreasing and δ_w = d/n > 0, so each numerator is a
positive integer and δ_i ≥ 1/U_i (δ₀ = m ≥ 1). Also δ_i − δ_w = a·Σ_{j>i} 1/p_j ≤ a(w − i)/p_{i+1} ≤ aw/p_{i+1}.
Let i* be the least i with δ_i < 2δ_w (exists, i* ≤ w since δ_w < 2δ_w). For i < i*: δ_w ≤ δ_i/2, so
aw/p_{i+1} ≥ δ_i/2 ≥ 1/(2U_i), so p_{i+1} ≤ 2awU_i and U_{i+1} ≤ 2awU_i². By induction U_i ≤ B_i for i ≤ i*
(B is nondecreasing). If i* < w: d/n = δ_w > δ_{i*}/2 ≥ 1/(2U_{i*}), so n < 2dU_{i*} ≤ 2dB_w. If i* = w: n = U_w ≤ B_w
≤ 2dB_w. ∎ (B_i = (2aw)^{2^i − 1}.)

*Finiteness of d.* If d | m² + an, y = (m² + an)/d is a positive integer and y ≤ m²/d + an/d ≤ m² + 2aB_w. Expanding,
(my − a)n − ay·n′ = y(mn − an′) − an = yd − an = m². Since ay·n′ > 0, my − a ≥ 1, so n solves (2.3) with
(m̃, ã, d̃) = (my − a, ay, m²), all ≥ 1, same w; the bound (which needs no coprimality) gives n ≤ 2m²·B̃_w(ay, w).
So n, hence d = mn − an′, ranges over a finite set for fixed (m, a, w). Only one closer's integrality is used.
The argument is valid; state it for d ≥ 1 and squarefree n.

### (iv) Q determines P — correct
At a solution A = N, B = M, so M = N′ = e_{w−1}(Q), N = e_w(Q). Conversely if M := e_{w−1}(Q) satisfies M′ = N:
for q ∈ Q, e_{w−1}(Q) ≡ N/q ≢ 0 (mod q), so gcd(M, N) = 1; if p² | M then p | M′ = N, p ∈ Q, contradicting p ∤ M; so
M is squarefree, A = M′ = N, B = N′ = M, D = 0. "Squarefreeness and coprimality follow" is right; write out this
two-line argument (it is not in the note). Needs w ≥ 1 and Q a set of distinct primes.

### Attributions (not checked)
Bado's defect identity at (δ, δ − 1, δ²) and the Grau–Sánchez Galán corollary were not checked against the sources.
m = a = d = 1: n − n′ = 1 ⇔ Σ1/p + 1/n = 1 for squarefree n, the primary-pseudoperfect equation. Correct.

### Certifiable statement
(i) as in the row (any nonzero d, with |d| consecutive points). (ii) the two identities as in the row; and for
m, a, d ≥ 1 at most ⌊τ(md + a²)/2⌋ two-prime solutions. (iii) For m, a, d ≥ 1 and n **squarefree** with ω(n) = w
solving mn − an′ = d: n ≤ 2dB_w; and for fixed (m, a, w) only finitely many d ≥ 1 admit a squarefree solution of
weight w with (m² + an)/d integral. (iv) as in the row. Status of (iii) may move from sketch to PROVED with the proof
above inserted.

### Computed
- (i): 125 random frames with m, a ∈ [−60, 60], d ∈ [−150, 150], gcd(d, ma) = 1, random windows k ∈ [−10⁶, 10⁶]:
  live count = φ(|d|), exactly one point with both closers, divisibility equivalence on live points: 0 violations.
- (ii): τ bound search above (0 failures for d > 0; 46 for d < 0); counterexample confirmed in gp.
- (iii): all squarefree n < 2·10⁵, m ≤ 7, a ≤ 11, d > 0: 7,212,816 cases, 0 failures of n ≤ 2dB_w, 0 failures of
  y ≤ m² + 2aB_w and of the identity (my − a)n − ayn′ = m² with my − a ≥ 1. Tightest ratio n/(2dB_w) = 1/2
  (m = a = 1, n = 2). Non-squarefree counterexample n = 625 confirmed in gp.
- `identities.py` rerun: the two 2.5 identities print OK.
