# Referee review: ASO Conjecture 4.1 claims (Xu–Das–Bera, arXiv:2606.26509v2), 2026-11-27

Scope: RESULTS.md claims (1), A, B. I checked every step by hand, re-derived the key inequalities, and wrote my own code for the numeric checks. The scripts are in the session scratchpad: myboxlp.py, exh.py, cmp.py, sa.py.

## Verdicts
| claim | verdict |
|---|---|
| (1) all k-partite graphs, n <= 48 | VERIFIED |
| A: K_{k+1}-free, Delta <= n - ceil(n/k) gives ASO <= ASO(T_n(k)) | VERIFIED |
| B: balanced k-partition gives ASO <= ASO(T_n(k)), n >= 3 | VERIFIED. One certificate item is mis-stated (cosmetic); see below |

No counterexample was found anywhere.

## Statement fidelity (flag for the write-up)
The paper defines ASO only for connected graphs with |V| >= 3 (l.24). The claims assume the weaker condition "no K2 component" and allow empty parts, so they are a superset of the paper's setting. That is fine.

The displayed right-hand side of Conjecture 4.1 (PDF p.27) contains two typos:
- the cross term has denominator n - 2, where the Turán value has 2n - ceil(n/k) - floor(n/k) - 2. These agree only when k = 2;
- the C(k-r, 2) term is missing its square root.

Read literally, the right-hand side is false for T_n(k) itself. For example, when k | n the third-term structure gives D/(D-1) < D/sqrt(D-1). So the only sensible reading is RHS = ASO(T_n(k)), which is what the prose says and what the claims use. RESULTS.md says the paper's RHS "is the closed form of ASO(T_n(k))". It should say "the intended RHS; the printed formula has typos". Also, the "equality iff G = T_n(k)" part of the conjecture is NOT proved by any claim. Only "<=" is proved.

## (1) n <= 48: VERIFIED
- Part-box soundness, checked by hand:
  - h(x, y) is convex on x + y > 2;
  - a non-pendant vertex in part i has degree in [2, n - s_i];
  - a pendant edge has value at most max(f(1,2), f(1, max A));
  - there are at most (s_i - p_i)(s_j - p_j) non-pendant edges between parts i and j;
  - UB is multilinear in p, so maximising over the vertices {0, s_i} (and {0, 1, s_i} for the p >= 1 region) is valid.
- Nothing is assumed about part sizes. Every partition of n into at most n parts is enumerated: parts = p(n) - 1, e.g. 147272 at n = 48. Through the running max over j <= k, a k-partite graph with fewer nonempty parts is covered.
- Turán sizes with p = 0 are handled by an exact corner check, for every j. The monotonicity ASO(T_n(j)) < ASO(T_n(k)) is checked.
- isqrt_scaled gives correct floor/ceil bounds.
- The part-LP rows (handshake, count, pairs, nbrcap, pendant >= 1) are sums of valid per-part constraints. The dual repair is followed by an exact column check, so weak duality holds.
- Independent re-check (own code, own formulation):
  - My own part-box finds exactly the same failing vectors at n = 9, 12, 16, 20, 24: only 2-part vectors, e.g. (9,7), (12,8), (11,9), (15,9), (14,10), (13,11).
  - My own bipartite LP, with a dual verified exactly by squaring, certifies each of them below ASO(T_n(2)). The LP optimum equals ASO(K_{s1,s2}).
  - Re-running aso.py at n = 27 reproduces ALL OK.
  - The run log covers n = 4..48 with fail=[]. n = 3 (P3 = T_3(2) has pendant vertices) is closed by brute force.

## A: VERIFIED (by hand)
- Chord row: G minus its pendant vertices is K_{k+1}-free on n - n_1 vertices, so it has at most t(n - n_1, k) edges. t(., k) has nondecreasing increments m - floor(m/k), so t(m)/m is nondecreasing. Hence t(n - n_1) <= T(1 - n_1/n), and the row is valid.
- Dual feasibility:
  - psi(D)^2 >= h(a, b) on [2, D]^2: the corners reduce to (D-2)^2 >= 0;
  - T/n >= D/2, because the minimum degree of the Turán graph is D;
  - (D/2)^2 psi(D)^2 >= max(5, (1 + D^2)/(D - 1)) for D >= 3 (it fails at D = 2, which is n <= 5);
  - the n_1 column is tight. The other columns are 0.
- T1: h(D, D+1) - psi(D)^2 has numerator D^2 - D - 1 > 0, and psi is increasing for d >= 2.
- D <= 2 forces n <= 5 (k >= 2). k = 1 gives D = 0, which is trivial. k >= n gives D = n - 1, i.e. all graphs versus K_n. Both are fine.
- Exhaustive check of all graphs with n <= 9 (geng; own code), for every k with omega <= k and Delta <= D: no violation. The only ties are the Turán graphs.
- Annealing inside the A-class (K_{k+1}-free, Delta-capped, starting from non-k-partite graphs; n = 7..18, k = 2..5): best found = ASO(T) exactly, never above.

## B: VERIFIED (by hand), one cosmetic certificate error
- No pendant vertices: every edge is at most the corner (A_i, A_j).
  - B1b reduces to (B-3)(B-4) >= 0.
  - B1c reduces to (3B-7)(B-2) >= 0.
  - B1a reduces to (B-2)^2 >= 0.
  - Then sum s_i s_j f(A_i, A_j) = ASO(T).
- Pendant vertices present:
  - non-pendant edges number at most t(n - P, k), each worth at most psi(D2);
  - B2 holds for D >= 2: c^2 = 1.2544 gives 1.0176 >= 1 and 5.0176 >= 5;
  - MVT gives Delta psi / psi(D1) <= 1/(2 D1);
  - the alpha = 1 - 1/k bookkeeping reduces to Q with alpha >= 1/2;
  - Q is concave in P, and its endpoints P = 1 and P = n both reduce to (n-1)^2/2 >= 2cn, which holds for n >= 7 and fails at n = 6. Correct.
- **Certificate error (cosmetic):** the items B1d/B1e in zone_a.py prove h(B,B) >= 2 and h(B-1,B) >= 2. The needed comparison is against h(2,2) = 8/2 = 4, not 2. The true statements still hold: h(B,B) - 4 has numerator (B-2)^2, and h(B-1,B) - 4 has numerator 2B^2 - 10B + 13, whose discriminant is < 0. So there is no mathematical gap. Fix the two items to "- 4".
- n = 3..6 is covered by (1) and by my exhaustive n <= 9 check.

## Numeric attack summary (own code)
- All graphs with n <= 9 (geng; 273,623 at n = 9 with no K2 component): the conjecture holds for every k >= chi. The only ties are T_n(k).
- Every complete multipartite K_s (all partitions, n <= 45), and all K_s with at most 4 parts for n <= 400: ASO(K_s) < ASO(T_n(len s)). The minimum gap is 1.20 (n = 6, s = (4,2)). ASO(T_n(k)) is strictly increasing in k.
- Annealing over k-partite graphs with balanced, random and skewed partitions (n = 7..18, k = 2..5): never above ASO(T).

## Open (as RESULTS.md already says)
- Unbalanced part sizes for n >= 49 are unproved.
- The equality characterization is unproved.
- The low part-box slacks at k = 3 (e.g. n = 36, s = (15,11,10), slack 0.32) come from the loose corner (2, A_j) that the part-box uses. Real graphs (K_s) sit far below there.
