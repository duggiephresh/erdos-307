# Review 3 of the ASO Conjecture 4.1 proof: closing chain (2026-11-27)

Scope: the closing chain for Xu–Das–Bera Conj. 4.1 (ASO definition as stated in the claims; the arXiv paper was not re-read).
(a) and (b) were taken as verified by Review 2. All scripts and logs are in this folder.

| Step | Verdict |
|---|---|
| (c) exchange formula and Robin Hood | VERIFIED |
| (d) E* > 0 for n >= 16 (identities + BnB) | VERIFIED (re-certified with mpmath.iv) |
| (e) E* > 0 for 3 <= n <= 64 | VERIFIED |
| (f) strictness gives uniqueness | VERIFIED |
| **Overall** | **VERIFIED**: no hole found. The proof is complete, conditional only on (a) and (b) as checked by REVIEW2 |

## (c) Exchange: VERIFIED
It was re-derived by hand from Φ(s) = Σ_{i<j} s_i s_j f(n-s_i, n-s_j).
- Moving one vertex A→B changes only two kinds of term: the (A,B) term, which gives pair, and for each other part c, the term t_c·[(a-1)f(n-a+1,n-t) + (b+1)f(n-b-1,n-t) - a f(n-a,n-t) - b f(n-b,n-t)] = t_c·cross_c.
- So Δ = pair + Σ t_c cross_c = Σ_c (t_c/R)(R·cross_c + pair) when R >= 1, and Δ = pair (Lemma P) when R = 0.
- Numerical check (`exchange_check.py`): the formula matches the direct Φ difference to 5e-47 on 3,000 random vectors with zeros, k <= 7.
- Robin Hood: Σs_i² strictly decreases, and the process stops at max-min <= 1, which is the Turán vector. Run exhaustively from every vector with n <= 14 and 2 <= k <= n+2 (zeros allowed, k > number of non-empty parts included): all 4,801 starts reach Turán, and every step has Δ > 0 (minimum 1.2033).
- Empty parts drop out of both Φ and Δ. For b = 0, φ_t(0) = 0. Every f argument has x+y-2 >= n-2 >= 1.
- Theorem E* covers every 1 <= t <= R, not just the sizes Robin Hood produces, so it is more than enough.

## (d) n >= 16: VERIFIED
**Scaling and identities.** These were re-derived by hand:
- f(nX, nY) = sqrt(n)·k(X,Y) with 2ε in the denominator, φ_t = n^{3/2}G, pair = n^{5/2}[T(d0) - T(d0+ε)], and E* = n^{5/2}[(1-α-β)C + P].
- C = ∫_0^ε [G'(β+u) - G'(α-ε+u)] du, over a region of area εδ with v ∈ [β, α].
- P = ∫_{d0}^{d0+ε} ∫_0^d (-T'') dw dd, using T'(0) = 0. The region has area ε(d0 + ε/2) = εδ/2, with w ∈ [0, Δ/2].
- The NEAR and FAR bounds follow, and they hold whatever the sign of the integrands, because R/n >= 0 and interval multiplication handles the signs.

Mechanical checks:
- The scaling identity holds to a relative error of 2e-45 at 300 random (n,a,b,t) with n <= 3000 (`identities.py`).
- The -T' and -T'' closed forms simplify to 0 in sympy.
- The G' and -G'' closed forms are **exactly** 0 by a chain-rule reduction with sqrt(N) and sqrt(D) as formal symbols (`identities_exact.py`). Plain `simplify` is inconclusive here because of branch issues.

**Domain.** Every integer instance with n >= 16 satisfies β >= 0, Δ >= 2ε, τ >= ε, 2β+Δ+τ <= 1 (which is t <= R) and ε <= 1/16. The initial grid [0,1/2]×[0,1]²×[0,1/16] contains that whole region.
- All smooth-function denominators stay >= 1-2ε > 0.
- Of the partition, 366 boxes were pruned as infeasible. All of them are re-checked as **exactly** infeasible with Fractions.
- 1,487 random instances, from n = 16 up to n = 10^12 and including the edges b = 0, a = b+2, a = n-b-1, t = 1 and t = R, all lie in a certified box (`coverage_and_controls.py`).

**Floating point.** The libm concern does not apply. `ia.py` uses only +, -, ×, ÷ and sqrt (no log, exp, atan or pow), all of which are correctly rounded in IEEE.
- Minor: the box tightening in `bnb.py` applies one `nextafter` after two subtractions. That is not sound for general floats, but it is exact here because the endpoints are short dyadics.
- Either way, it is moot: **The certification of all 4,198 boxes (K=4) was re-run in mpmath.iv at 30 digits**. This used an independent implementation of NEAR and FAR and exact rational tightening. Result: **4,198/4,198 certified** (NEAR alone 1,942, FAR alone 2,954), with 0 failures (`iv_bnb.py`, `iv_bnb_K4.txt`).
- Negative control: drop the pair terms and 4,154 of the 4,198 boxes fail. So the certificate is not vacuous.

## (e) 3 <= n <= 64: VERIFIED
- Re-ran `finite_iv.py`: all 349,184 cases OK (`finite_iv_rerun.txt`).
- Independently, all 1,036 cases with n = 3..15 (the range the BnB does not cover) at 60 digits: minimum E* = 1.52786..., at (3,2,0,1). sympy gives the exact value 6 - 2√5 (`finite_spot.py`).
- The margin is about 10^50 times the evaluation error.

## (f) Uniqueness: VERIFIED
- ASO(G) <= Φ(s) is strict unless G = K_s (Lemma M strict, plus the Corollary). Φ(s) < Φ(Turán) is strict unless s is the Turán vector (every step has Δ > 0).
- If both are equalities, then G = T_n(k).

## Global sanity (n <= 12): no counterexample
`brute_small.py`:
- n <= 7: every graph with no K2 component (networkx atlas), with χ computed exactly. For every k, T_n(k) is the unique maximiser up to isomorphism.
- n <= 12: every part vector for every k is strictly below Turán, and random non-complete k-partite graphs (60 per (n,k)) are below Turán as well.
- 0 failures.

## Residual caveats (not holes)
- (a) and (b) rest on Review 2 and were not redone.
- The ASO definition was taken from the claims, not re-read from arXiv:2606.26509v2.
- "k-partite" is read as χ <= k. If it means exactly k non-empty parts, the result still covers it.
