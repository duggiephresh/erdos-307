# Referee report M5 (referee b): C111, C112, C113, C114 (NOTE-4 §5.1–§5.6; review-items list A20–A26, B.1)

Reviews claims C111, C112, C113, C114 of section M (statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../anatomy/NOTE-4.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Date 2026-12-13. Sources read: the CLAIMS rows rows C111–C114, NOTE-4 §1 and §5,
the review-items list, the five scripts, the C1 certificate and its README / `verify_independent.py` (format only).
No other referee report was read.

## Summary

| Claim | Verdict | Most serious issue |
|---|---|---|
| C111 | ACCEPT WITH FIXES | §5.3 asserts "positive semidefinite of corank one" and "unimodular" without proof (both true; two-line proofs below); "close iff forced closers" needs the enlarged set pairwise coprime |
| C112 | ACCEPT WITH FIXES | the "no integral frame" sentence omits u_p·u_p′ = 0 and v_q·v_q′ = 0, so as worded it is not what is proved |
| C113 | ACCEPT WITH FIXES | the CLAIMS row drops "both sides non-empty"; without it the statement is false (counterexample below). The by-hand reconstruction is only outlined in NOTE-4; I reconstructed it and it goes through. B.1: the script checks exactly the inequalities needed |
| C114 | ACCEPT | cosmetic only (stale output line, wrong run time, say "both added to the P side") |

## What I computed

- Re-ran `rigidity58.py` (0.2 s), `charvec973.py` on `unit-fraction-solutions/erdos307-coprime/certificate.txt`,
  `collision59.gp` (1.6 s) and `lattice.gp` (copied with this repository's `ratio-1-2/solutions.csv` into a scratch
  layout). Outputs agree with the shipped `.out` files except one line of `collision59.out` (below).
- Re-derived by hand: det G = MN − AB; G⁻¹ column for e_q (gives −(M/p)(N/q)/D); α·α, β·β, α·β; the Schur complement;
  the kernel vector; the collision identities and the (1 + hd)² identity; the mod-8 / reciprocity derivation in §5.4.
- Independent check of the rank-59 vector (own script, explicit 59×59 Gram): norm 1059, coefficients 108, 72, 31, 5 on
  2, 3, 7, 41, coefficient 1 at 1061; Σ_{first 58 primes} 1/p = 1.99874, plus 1/1061 = 1.99968 < 2 (so the rank-59
  lattice is positive definite and the example is meaningful).
- Brute-force sanity check of the vector bound (PARI `qfminim`, all vectors of norm ≤ p_n): first n primes, n = 4..24,
  six bipartitions each (one of them P = {2,3,7,41} ∩ first n). No vector v with v² ≤ b (b = largest length in its
  support) other than ±e_b and the norm-2 case ±(e_b − e_2), 2 opposite b. (Sanity only; the proof is the argument below.)

## C111 — Gram lattice of a split. ACCEPT WITH FIXES

**Certifiable statement.** Let P, Q be disjoint finite sets of pairwise-coprime integers > 1, both non-empty,
G = [[diag P, J], [Jᵀ, diag Q]]. Then det G = D = MN − AB; adj(G)_{pq} = −(M/p)(N/q); for D ≠ 0, ℤⁿ/Gℤⁿ ≅ ℤ/|D| and
α·α = AN/D, β·β = BM/D, α·β = −AB/D. G is positive definite iff D > 0. Adding x to P and y to Q, the Schur complement is
(1/D)[[Dx − BM, MN], [MN, Dy − AN]] and det G_new = ((Dx − BM)(Dy − AN) − T²)/D. If D > 0 and the enlarged set is
pairwise coprime with entries > 1, then det G_new = 0 iff x = (N² + MB)/D, y = (M² + AN)/D. At a solution (D = 0) G is
positive semidefinite of corank 1 with primitive kernel vector k = (−M/p, N/q) and ℤⁿ/ℤk is an odd unimodular positive
definite lattice; if the last step closes a parent Λ with D = 1, it is ≅ Λ ⊕ ℤ; a step that adds r elements and keeps
D = 1 splits off ℤʳ. A characteristic vector of norm < rank proves the lattice is not ℤⁿ.

Checked: all algebra (A20, A21) is correct. Cyclicity: gcd_{p,q}((M/p)(N/q)) = gcd_p(M/p)·gcd_q(N/q) = 1, so the
(n−1)-minors have gcd 1 — correct. The 5.4 residue-law derivation (A23) is correct: T′ ≡ T_odd(1 + 2(n₁ − n₃)) (mod 8);
n₃ odd would force T_odd ≡ 1 (mod 8) against T_odd ≡ 3 (mod 4); with n₃ even, T_odd ≡ 5, so c₃ + c₅ odd, and the
Legendre product (T/p | p) = 1 then forces n₃(n₃ − 1)/2 odd, i.e. n₃ ≡ 2 (mod 4).

Gaps and fixes:
1. **§5.3 psd / corank one is asserted, not proved.** Fix: the form is Σd_i v_i² + 2XY ≥ X²/σ_P + Y²/σ_Q + 2XY
   (Cauchy–Schwarz on each side, σ_P = Σ_P 1/p), which is psd iff σ_Pσ_Q ≤ 1 and definite iff < 1; at D = 0 every proper
   principal minor M′N′(1 − σ_{P′}σ_{Q′}) is > 0, so corank exactly 1. Also needed for "Λ positive definite" when D = 1.
2. **§5.3 unimodularity is asserted.** Fix: for a corank-1 integral form with primitive kernel k, adj(G) = det(ℤⁿ/ℤk)·kkᵀ
   (C_ii is the determinant of ⊕_{j≠i}ℤe_j, which has index |k_i| in ℤⁿ/ℤk). The cofactor formula of 5.1 is polynomial,
   so at D = 0 the (p, q) cofactor −(M/p)(N/q) = k_p k_q, giving det = 1. Primitivity: gcd(M/p, N/q) = 1. Oddness: at most
   one entry is even, so some e_i has odd norm.
3. **"close holds iff x, y are the forced closers"** (row and §5.2) needs the frame, i.e. the enlarged set pairwise
   coprime with entries > 1 (or primes, as in §1.2); without it det G_new = 0 has other solutions (any factorisation of
   T² in the right classes). The note says "with the frame"; the row should say it too.
4. **"steps that keep D = 1 split off ℤ"**: a step adding one element (as in C1's chain) splits off ℤ; a step adding one
   element to each side splits off a rank-2 unimodular lattice, which is ℤ². Say "ℤʳ, r the number of added elements".
5. `lattice.gp` header says the first eight rows of solutions.csv are "transcribed below"; they are not. It reads
   `../ratio-1-2/solutions.csv`, which exists in the release tree but not in the pre-release folder (run from there it silently
   skips the 101 rows). Fix the comment.

## C112 — the 973-term solution is not standard. ACCEPT WITH FIXES

**Certifiable statement.** The C1 precursor Λ (Q = {2, 3, 7, 41}, |P| = 54 + 913, deviation 1, rank 971) is positive
definite unimodular and has the characteristic vector e₃ + e₇ + e₄₁ of norm 51 < 971, so Λ ≇ ℤ⁹⁷¹; the solution lattice
is ≅ Λ ⊕ ℤ with a characteristic vector of norm 52 < 972, so it is not ℤ⁹⁷². Equivalently there are no vectors in ℤ⁹⁷²
with u_p·u_p = p, v_q·v_q = q, u_p·v_q = 1, **u_p·u_{p′} = 0, v_q·v_{q′} = 0**.

Checked (A24): the certificate's deviation is M(Q)M(P) − A(Q)A(P) = D; the closing elements (README) are exactly the
forced closers (1.2) at D = 1, one added to each side, so 5.3 applies (k has no zero entry). Parity: rows of P give 3,
G_pp odd (P coprime to 2 ∈ Q); rows of Q give q·[q ∈ c], matching q (0 ≡ 2 for q = 2). Norm 3 + 7 + 41 = 51. Consistent
with van der Blij: 51 ≡ 971 ≡ 3, 52 ≡ 972 ≡ 4 (mod 8). The frame consequence: a map ℤ⁹⁷³ → ℤ⁹⁷² realising G has kernel
the saturated rank-1 radical = ℤk, so its image is a full-rank unimodular sublattice of ℤ⁹⁷², hence equal to it — the
contradiction is valid.

Gaps and fixes:
1. **Frame wording** (row and NOTE-4 §5.4): add u_p·u_{p′} = 0 and v_q·v_{q′} = 0. Without them the Gram is not G and
   the conclusion is not proved.
2. `charvec973.py` checks oddness of P0 only and takes D_final = 1 from the file; oddness of the 913 chain elements and
   D_final = 1 come from C1's verifiers. This is "Uses C1" as stated; fine, but the docstring's "every element of P is
   odd" is inherited, not checked here.
3. Note the entries are pairwise coprime, not prime; §5's definitions are phrased for "a split" of primes. All of §5.1–5.3
   holds for pairwise-coprime entries > 1 (the frame A = N, B = M at D = 0 follows from gcd(A, M) = gcd(B, N) = 1); say so
   once in §5.

## C113 — rigidity through rank 58. ACCEPT WITH FIXES

**Certifiable statement.** Let L have a basis e_i with pairwise-coprime squared lengths d_i > 1, e_i·e_j = 1 across a
bipartition with **both sides non-empty** and 0 within a side, rank ≤ 58. Then any other basis of L of this kind is
(after reordering) {±e_i} with one common sign, or, if 2 is a length, its image under the reflection in e₂ (possibly
composed with −1); the isometry group of L is {±1} or {±1} × ⟨s_{e₂}⟩ and acts on L^#/L ≅ ℤ/D by ±1. At rank 59 the
vector bound fails (first 58 primes and 1061, P = {2,3,7,41}: norm 1059 < 1061). Rigidity at rank 59 is not decided.

**Gap 1 (statement, CLAIMS row).** The row omits "both sides non-empty" (NOTE-4 has it). Counterexample with an empty
side: L = ⟨3⟩ ⊕ ⟨5⟩ with presentations (e₁, e₂) and (e₁, −e₂); not related by a common sign, and diag(1, −1) acts on
ℤ/15 as multiplication by 4 (≡ 1 mod 3, ≡ −1 mod 5), not ±1. Fix: add the hypothesis to the row.

**Gap 2 (proof written only as an outline).** NOTE-4 §5.5 gives one paragraph; the by-hand part (A25) is not written.
I reconstructed it; it is correct and should be written out:
- *Comparison with primes.* Pairwise-coprime d_i > 1 have distinct least prime factors, so the i-th smallest d is ≥ p_i
  and Σ1/d_i ≤ Σ_{i≤n}1/p_i = s_n (< 2 for n ≤ 58).
- *Vector bound.* For v with largest support length b = d_m, coefficient k there and l = Σ_{others}|v_i|:
  v² = Σd_i v_i² + 2XY ≥ W(l) + k²b − ⌊(l + |k|)²/2⌋, using 2|X||Y| ≤ (|X| + |Y|)²/2, 2XY ∈ ℤ, |X| + |Y| ≤ l + |k|; W(l)
  the least Σd_i v_i² over the other m − 1 lengths with L¹-norm l, ≥ the greedy (convex marginal costs d, 3d, 5d, …)
  value on the first m − 1 primes. Also v² ≥ (1 − s/2)Σd_i v_i² ≥ (1 − s/2)k²b (Cauchy–Schwarz plus
  √(s_P s_Q) ≤ s/2), so v² ≤ b forces k² ≤ 2/(2 − s).
- *Reconstruction.* Let L_c be the span of vectors of norm ≤ c. The bound gives L_c = span{e_i : d_i ≤ c}, so the
  lengths are the values where rank L_c jumps (invariant), and each f_j of another presentation is a vector of norm d_j
  outside span{e_i : d_i < d_j}: f_j = ±e_j, or ±(e_j − e₂) with 2 on the other side.
- *Signs.* Cross pairs force ε_iε_j = 1; the complete bipartite graph is connected, so one sign, and the bipartition is
  the same up to swap. *Reflection:* if some f_j = e_j − e₂ (set R) and others on that side are e_j (set U), then
  (e_j − e₂)·e_{j′} = −1 and the non-zero-product graph contains a triangle (e₂ or any opposite vector, r ∈ R, u ∈ U),
  so it is not bipartite; hence R or U is empty, and R = whole side is s_{e₂} (with e₂ ↦ −e₂).
- *Discriminant action.* s_{e₂}(x) − x = −(x·e₂)e₂ ∈ L for x ∈ L^#, so the reflection acts trivially; ±1 act as ±1.

**B.1 (rigidity58.py) — confirmed.** The script checks exactly the needed inequalities:
- `kmax = isqrt(2 // (2 − s))` = ⌊√(2/(2 − s))⌋, the k bound above (s over the first n primes, which bounds the true s).
- `excess = W(l) + (k² − 1)p_n − ⌊(l + k)²/2⌋` is the lower bound for v² − b; using p_n and the first n − 1 primes is
  the extremal case (excess is monotone increasing in every length since k² − 1 ≥ 0). The floor is justified because 2XY
  is an integer.
- Cut-off: W(l) ≥ l²/t (Cauchy–Schwarz, t = s − 1/p_n ≥ true t); for l > 3kt/(2 − t),
  l²(2 − t)/(2t) > (3k/2)l ≥ kl + 1/2, so W(l) > l²/2 + kl + 1/2, which suffices for k = 1, and for k ≥ 2 because
  (k² − 1)b ≥ k²/2. The loop covers l ≤ ⌊kmax·3t/(2 − t)⌋ (inclusive, exact Fraction), every k ≤ kmax.
- n = 1 and l = 0 are trivial (v = ke_b, |k| = 1).
- Equality case: the only allowed zero excess is l = k = 1, which needs W(1) = 2 (a length 2 in the support) and
  |X| = |Y| = 1 on opposite sides: v = ±(e_b − e₂), norm exactly b. Nothing else is exempted.
The gap is only that none of this derivation is in NOTE-4 or in the script beyond two comment lines; write it down
(fix as in Gap 2).

## C114 — determinant collisions. ACCEPT

**Certifiable statement.** As in the row, with a, x (resp. b, y) both added to the P side of the core. Identities
verified by hand: D(P ∪ {a, x}) = axd − c(a + x), and substituting x = b + kv gives abd − c(a + b) + kuv, symmetrically
for (b, y); dD + c² = uv(1 + dk) = (1 + hd)²uv for k = h(2 + hd). Witness re-run: core of 57 distinct primes all ≤ 317,
x and y prime (223, 224 digits), D of 332 digits, both forced-closer divisibilities fail, u ≠ v,
D > 317·max(u, v), gcd(D, cNabuvxy) = 1.

Non-isometry (A26) is valid: a vector with coefficient κ ≠ 0 on the last generator has norm ≥ κ²·D/u (resp. D/v), the
squared distance to the prefix; D/max(u, v) > 317; every prefix basis vector has norm ≤ 317 (max core/added prime 317),
so the span of norm-≤317 vectors is exactly the prefix, of determinant u resp. v, and u ≠ v.

Minor fixes: say explicitly that both added elements go on the P side (the identities use c = MB only because of this);
`collision59.out` last line says "largest added element" but the script now prints "largest added element" (regenerate);
the script header says "about a minute", it runs in under 2 s.
