# Referee report M5 (referee a): C111, C112, C113, C114 (NOTE-4 §5.1–§5.6; review-items list A20–A26, B.1)

Reviews claims C111, C112, C113, C114 of section M (statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../anatomy/NOTE-4.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Date: 2026-12-13. Read: the CLAIMS rows rows C111–C114, NOTE-4 §5 (and §1 for
notation), the review-items list, the scripts `lattice.gp`, `charvec973.py`, `rigidity58.py`, `collision59.gp`,
`identities.py` (5.4), and the public certificate README (`unit-fraction-solutions/erdos307-coprime/`). No other
referee report was read.

| Claim | Verdict |
|---|---|
| C111 | ACCEPT WITH FIXES |
| C112 | ACCEPT WITH FIXES (minor) |
| C113 | ACCEPT WITH FIXES (the row is false as worded: hypothesis "both sides non-empty" is missing) |
| C114 | ACCEPT WITH FIXES (minor) |

## What I computed

- `rigidity58.py` re-run: output identical to `rigidity58.out`. Instrumented: 2,404,868 inner (l, k) checks; asserts
  confirmed active (a deliberately strengthened assert fails at (n, l, k) = (3, 2, 1)).
- **Independent re-implementation** of the B.1 inequality (my own derivation; scratch `indep.py`): W(l) from sorted
  marginal costs (not a heap), the tighter integer bound 2|XY| ≤ 2⌊(l+k)²/4⌋, and an l-cutoff computed as the
  largest real root of l²/t + (k²−1)b − (l+k)²/2 over k ≤ k_max. Passes for every n = 2..58, only equality (l, k) = (1, 1).
- **Brute force of the vector lemma** (PARI `qfminim`): 90 lattices (first n primes, n = 2..16, random bipartitions):
  0 vectors with v² ≤ b other than ±e_b, 295 equality vectors, every one of the form e_b − e_2 with 2 on the
  opposite side. **Automorphism groups** (`qfauto`): ranks 10, 10, 20, 20, 30 (first n primes, random splits): |Aut| = 4
  each time = {±1, ±r_2}, as the claim predicts (2 is always a length there). (Higher ranks overflowed memory; not pursued.)
- Rank-59 example: lattice positive definite (det > 0), 1061 prime, vector (216, 217, norm 1059) reproduced.
- `lattice.gp`: 400 random configurations pass. **From the pre-release folder the 101 solution rows are silently skipped**
  (`../ratio-1-2/solutions.csv` absent there); with this repository's `ratio-1-2/` linked in, 101 rows pass.
- `collision59.gp` re-run (2 s): all checks 1; additionally u > 0, v > 0 (109 digits each), the largest length in the
  prefixes is 317. **`collision59.out` does not match the shipped script**: line 8 reads "largest added element", the script
  prints "largest added element". Regenerate.
- `identities.py` re-run: identical output; 5.4 identities OK. I also re-derived them by hand (below).
- `charvec973.py`: read; it checks structure only and takes D_913 = 1 from the certificate (fine: this is C1, Lean-checked).
  I re-derived the certificate's recursion: adding s to P gives D′ = sD − MB, so the certificate's "deviation" is exactly
  NOTE-4's gap D = MN − AB, and the README's closers x = BM + N², y = AN + M² are (1.2) at D = 1.

## C111 (§5.1–§5.4) — ACCEPT WITH FIXES

Certified: for pairwise-coprime integers > 1 with P, Q non-empty, det G = D; (G⁻¹)_{pq} = −(M/p)(N/q)/D; ℤⁿ/Gℤⁿ ≅ ℤ/|D|
when D ≠ 0; 1_Pᵀ G⁻¹ 1_P = AN/D, 1_Qᵀ G⁻¹ 1_Q = BM/D, 1_Pᵀ G⁻¹ 1_Q = −AB/D; the Schur complement formula and
"det G_new = 0 together with the frame iff x, y are the forced closers"; at a solution ℤⁿ/ℤk is odd unimodular;
closing a D = 1 parent Λ gives Λ ⊕ ℤ; a characteristic vector of norm < rank proves non-standardness.

Checked by hand: det via Schur complement on diag P (MN(1 − AB/MN)); the solve of Gx = e_q (Z = Σz = MN/(qD),
y_p = −Z/p); gcd of cofactors = gcd_p(M/p)·gcd_q(N/q) = 1; the three pairings; the Schur complement entries
(1 + AB/D = MN/D); PSD-ness (diag Q − (A/M)11ᵀ is PSD iff AB ≤ MN); kernel vector Gk = 0 uses B = M, A = N; the
frame holds for pairwise-coprime integers too (gcd(M, A) = 1 ⇒ M | B, likewise N | A, then ab = 1). The 61-prime
residue-law derivation (A23): T′ ≡ T_odd(1 + 2(n₁ − n₃)) ≡ T_odd(1 + 4n₃) (mod 8) for 60 odd primes; T′ = M² + N²
with one of them 2·odd gives T′ ≡ 5; hence n₃ even, T_odd ≡ 5, c₃ + c₅ odd; the product of the (T/p | p) = 1 is
(−1)^{c₃+c₅}(−1)^{n₃(n₃−1)/2}, forcing n₃ ≡ 2 (mod 4), n₁ ≡ 2 (mod 4). Correct.

Gaps and fixes:
1. **Unimodularity of ℤⁿ/ℤk at a solution is asserted, not proved** (§5.3 first sentence; the D = 1 argument only
   covers towers with a unimodular seed). Fix (two lines): k is primitive (gcd of its entries = 1); for a corank-1
   integral G with primitive kernel vector k, adj(G) = det(L)·kkᵀ (conjugate by a unimodular U with Ue_n = k). The
   cofactor identity −(M/p)(N/q) is a polynomial identity in the entries (it holds on the dense set D ≠ 0), so it holds
   at D = 0, and comparing the (p, q) entry gives det L = 1. Odd: two pairwise-coprime entries cannot both be even.
2. **"Every step that keeps D = 1 splits off a copy of ℤ"** is right only for one-element steps (as in C1's chain,
   which adds one element to P per step). In §1's own language a step adds p to P and q to Q; such a step keeping D = 1
   splits off a rank-2 unimodular positive definite lattice, i.e. ℤ². Fix: "a step adding r elements and keeping
   D = 1 splits off ℤ^r". Conclusion (the lattice type of the seed is kept) unchanged.
3. Notation: "α·α = AN/D" should read αᵀGα = 1_Pᵀ G⁻¹ 1_P (α is a coefficient vector; its Euclidean dot product is
   not meant). State P, Q non-empty for the cofactor statement.
4. "Closing is a marked gluing": the proved content is the Schur complement and the forced-closer equivalence (which
   needs the frame, C2, and x, y added elements). The gluing sentence is a reading; the primitivity it uses is true
   (ℤ^{n+2}/(ℤⁿ + ℤk) ≅ ℤ²/ℤ(−M, N) ≅ ℤ since gcd(M, N) = 1; the marked class is β = G⁻¹1_Q mod L). Either add that
   line or mark the sentence as interpretation in the row.
5. `lattice.gp`: the "101 rows" check only runs when the script sits beside `ratio-1-2/` (public layout); it prints a
   skip message otherwise. Say so in §10, or make the script fail when the file is missing.

## C112 (§5.4) — ACCEPT WITH FIXES (minor)

Certified as stated. Λ: P = P0 ∪ {s_0, …, s_912} (all odd: pairwise coprime with 2 ∈ Q), Q = {2, 3, 7, 41}, D = 1,
rank 54 + 913 + 4 = 971, positive definite (D > 0). c = e₃ + e₇ + e₄₁: (Gc)_p = 3 ≡ p, (Gc)_2 = 0 ≡ 2, (Gc)_q = q for
q ∈ {3, 7, 41}; norm 51 (no cross terms within Q). Consistent with van der Blij (51 ≡ 971 ≡ 3 mod 8; 52 ≡ 972 ≡ 4).
§5.3 applies to the last step: it adds x to P and y to Q, closing a D = 1 parent; k has non-zero entries at x and y,
so Λ ↪ L, and a unimodular sublattice splits off: L ≅ Λ ⊕ ℤ, with characteristic vector (c, 1) of norm 52 < 972.

Fixes:
1. The "no integral frame in ℤ⁹⁷²" step is not argued. Add: a frame in ℤ⁹⁷² is a map ℤ⁹⁷³ → ℤ⁹⁷² preserving the
   (degenerate) Gram form; the radical maps to vectors of norm 0, i.e. to 0, so it factors through L; L unimodular of
   full rank embeds with index² = det L / det ℤ⁹⁷² = 1, so L ≅ ℤ⁹⁷², contradiction.
2. The proof depends on gap fix 1 of C111 only through 5.3's splitting, which is proved; no dependency problem.
3. `charvec973.py` checks structure, not D; say in the row that D_913 = 1 and pairwise coprimality are taken from C1.

## C113 (§5.5; B.1) — ACCEPT WITH FIXES

**The row is false as written**: it omits "both sides non-empty" (the note has it). Counterexample: lengths {3, 5}, both
on one side (an admissible "bipartition" with one empty part): e₃ ↦ −e₃, e₅ ↦ e₅ is another presentation not obtained
by simultaneous negation, and this isometry acts on ℤ/15 ≅ ℤ/3 ⊕ ℤ/5 as multiplication by 11 ≢ ±1. Fix: add "both
sides non-empty" to the row. ("Distinct" is redundant given pairwise coprime and > 1.)

Certified (with that hypothesis): rank n ≤ 58, lengths d_i pairwise coprime > 1, inner products 1 across a bipartition
with both parts non-empty and 0 within. Then (a) every v ≠ ±e_m with v² ≤ d_m (m the longest basis vector in the support)
has v² = d_m and v = ±(e_m − e_i) with d_i = 2 on the opposite side; (b) every other such presentation is the given one up
to order, exchange of side labels, simultaneous negation and the reflection in the length-2 vector; (c) Aut(L) = {±1}
or {±1, ±r₂}, acting on ℤ/D by ±1. Rank 59: the stated vector exists (norm 1059 < 1061), lattice positive definite.

**B.1 — the script checks a sufficient set of inequalities, and the right ones.** Derivation (none of this is written
in the note; it should be): v² = Σ d_i v_i² + 2XY with X, Y the side sums. Let k = |v_m|, l = Σ_{i<m}|v_i|.
(i) Cauchy–Schwarz on each side gives v² ≥ (1 − s/2)Σ d_i v_i², so v² ≤ d_m forces k² ≤ 2/(2 − s);
`kmax = isqrt(2//(2-s))` equals ⌊√(2/(2−s))⌋ exactly. (ii) Σ_{i<m} d_i v_i² ≥ W(l), the greedy (convex marginal costs
d(2a+1)) minimum; the heap implements it exactly. (iii) 2|XY| ≤ ⌊(l + k)²/2⌋. So v² − d_m ≥ W(l) + (k² − 1)d_m −
⌊(l+k)²/2⌋ = `excess`. (iv) Cut-off: W(l) ≥ l²/t, and (k² − 1)b ≥ k²/2 − 1/2 for all k ≥ 1, b ≥ 2, so excess > 0 once
l²(2 − t)/(2t) > kl + 1/2, which holds for l > 3kt/(2 − t) (gives 3kl/2 > kl + 1/2). The loop covers
l ≤ ⌊k_max·3t/(2−t)⌋ for all k ≤ k_max. (v) **Reduction to the first primes (needed, unstated)**: the i-th smallest of
pairwise-coprime d's is ≥ the i-th prime (d_1..d_i carry i distinct prime factors, the largest ≥ p_i), s_d ≤ s_p,
so W_d ≥ W_p, (k² − 1)d_m ≥ (k² − 1)p_m and k_max can only shrink; the check for the first m primes covers every
lattice of rank ≥ m at that m. Equality forces d_1 = 2, l = k = 1, opposite sides. l = 0 is trivial (k²d_m > d_m for k ≥ 2).

By-hand part (A25), to be written out:
1. Filtration: L_0 = 0, L_j = L_{j−1} + ℤ·(a shortest vector outside L_{j−1}). By (a), the vectors outside L_{j−1} of
   norm ≤ d_j are ±e_j and possibly ±(e_j − e_1) (d_1 = 2, opposite side); both give the same L_j and the same minimum
   d_j. Applying (a) to the second presentation f (also rank ≤ 58, so the same lemma applies) gives d′ = d and
   f_j ∈ {±e_j, ±(e_j − e_1)}.
2. Signs and marking: cross inner products e_p·(e_q − δe_1) = 1 for p ≠ 1 are non-zero, so f's bipartition is e's.
   If two Q-vectors had different δ, f_q·f_{q′} = ±1 and f_1 has non-zero product with both: a triangle, impossible in a
   bipartite pattern. So δ is constant; δ = 0 gives ±(identity) (complete bipartite graph is connected, both sides
   non-empty), δ = 1 gives the reflection r(x) = x − (x·e_1)e_1. r acts trivially on L#/L (x·e_1 ∈ ℤ for x ∈ L#), −1
   by −1; with §5.1 (cyclic ℤ/D) this is the ±1 statement.
3. Positive definiteness is automatic (s < 2), worth stating since the theorem says "a lattice".

## C114 (§5.6) — ACCEPT WITH FIXES (minor)

Certified as stated, with both added elements added to the **P side**. Hand check: adding e to P gives D′ = eD − c,
c′ = ec; two additions give efd − c(e + f); with f = b + kv this is abd − c(a + b) + kuv, symmetric in (a, b);
dD + c² = (ad − c)(bd − c) + dkuv = uv(1 + dk) = uv(1 + hd)² for k = h(2 + hd). Witness re-run: equal gaps, D > 0,
x, y prime (PARI `isprime`, a proof), gcd conditions, neither configuration has integral forced closers.
Non-isometry: D > 0 makes both lattices positive definite (so u, v > 0, confirmed); any vector with coefficient κ ≠ 0
on the last generator has norm ≥ κ²·D/u (resp. D/v) > 317; the prefixes are generated by vectors of norm ≤ 317
(largest prefix length is 317 itself, from Q; a = 313, b = 277); so an isometry maps prefix to prefix and u = v, false.

Fixes:
1. Row and §5.6: say both a, x (resp. b, y) go on P (the row's "P ∪ {a, b + kv}" is easy to read as one on each side, for
   which the formula is different).
2. In the non-isometry argument state the projection bound (norm ≥ κ² det L / det prefix) and that every prefix basis
   length is ≤ 317; otherwise "the span … is the rank-58 prefix" is unsupported.
3. Regenerate `collision59.out` (label mismatch with the script, line 8).

## Most serious issue

C113's row drops the hypothesis "both sides non-empty", without which both the uniqueness and the "±1 on ℤ/D" statements
are false (lengths {3, 5} on one side). Second: the rigidity proof in §5.5 is an outline; the reduction to the first
primes, the filtration and the sign/triangle argument must be written (all are correct; see above). The computer part
(B.1) checks exactly a sufficient set of inequalities and was confirmed by an independent implementation.
