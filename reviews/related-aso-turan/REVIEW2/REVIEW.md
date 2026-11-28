# Review 2 of the ASO Conjecture 4.1 proof: exchange step (2026-11-27)

| Claim | Verdict |
|---|---|
| T1 (Lemma M + Corollary) | VERIFIED |
| T2 (k = 2, Lemma P) | VERIFIED |
| Reduction "conjecture <=> balanced s maximises Phi" | VERIFIED |
| Exchange decomposition / Lemma E as sufficient condition | GAP: the formula is wrong, and verify_E.py checks the wrong inequality |

## T1: VERIFIED
Checked by hand:
- The identity h(x,z) - h(x+1,z) = N1/(S(S+1)) with N1 = z² - (2x+1)z - x² + 3x + 2.
- N1 - S(S+1) = -(4x-2)z - 2x² + 6x <= 0, so each change in h is at most 1.
- N1(1) = N1(2x) = -(x-2)(x+1), and N1 is convex in z. So for x >= 2 a loss needs z >= 2x+1. For x = 1 a loss can occur at every z >= 2.
- Each loss is < 1/(2f(x+1,z)), and f(x+1,z) >= sqrt((3x+2)/2).
- The total at u is < x/sqrt(2(3x+2)) <= sqrt(x/6), because 6x <= 6x+4.
- Cauchy gives sqrt(x/6) + sqrt(y/6) <= sqrt((x+y)/3) < sqrt((x+y+2)/2) <= f(x+1,y+1). The last step needs x+y > 0.

Edge cases:
- If u is isolated, there is no loss at u.
- A common neighbour w of u and v keeps its degree, so it is fine.
- G+uv cannot contain a K2 component.
- The empty graph is trivial.

Corollary: the argument "some missing cross edge has a non-isolated endpoint" is correct.

Adversarial tests:
- Exhaustive over all graphs with n <= 8 (geng; 181,089 edge additions; mpmath at 50 digits): 0 decreases. The minimum gain is 1.5279 (P3 -> K3). See t1_exhaustive.txt.
- Abstract worst case (every neighbour of u and v given the degree that maximises its loss; x, y <= 40): the margin stays >= 1.5279. The largest single loss is 0.236, at (x,z) = (1,2).
- 105 targeted constructions: hubs with leaves, hubs joined through pendant P2s, leaf to leaf of a star, isolated vertex to a star leaf, pendant-path end to a hub. Minimum gain 1.72. See t1_targeted.txt.

## T2: VERIFIED
- g(u) = (p-u)²(q+u) and g' = (p-u)(p-2q-3u), which is < 0 for u < p. So θ = ab·f(n-a, n-b) is strictly decreasing in |a-b|, and each Robin-Hood step raises Φ strictly.
- The denominator 2n-S-2 = n-2 > 0.

## Reduction: VERIFIED. Exchange step: GAP
The equivalence is correct: one direction is trivial, and the other follows from the Corollary.

The exchange step has an error.
- Part c (size t_c) contributes t_c·a·f(n-a, n-t_c) to Φ. So the correct exchange is

  **Δ = pair + Σ_c t_c·cross_c**

  not pair + Σ_c cross_c as PROOF.md writes it. Exact check: for s = (10,3,4), the true Δ is 19.3960, the PROOF.md formula gives 18.6039, and the t-weighted formula gives 19.3960. The other two test vectors agree the same way. See reduction_check.txt.
- The condition that actually suffices is therefore **E\* := R·cross + pair >= 0**, because Δ = Σ_c (t_c/R)(R·cross_c + pair).
- Lemma E as stated is R·cross + t·pair. The difference is E\* = E - (t-1)·pair <= E, so E\* is the stronger statement. Lemma E with t >= 2 does not imply the step.
- verify_E.py tests E, so "Conjecture 4.1 holds for all n <= 1000" is unsupported as written. For t = 1 the two coincide, and the minimum PROOF.md reports was at t = 1.

What I verified exactly (mpmath, 40 digits):
- E\* >= 0 with 0 negatives for every n <= 80 and every admissible (a,b,t).
- Exhaustive over all part-size vectors with n <= 40 and k <= 8: max Φ = Φ(Turán), and every Robin-Hood step has Δ >= 1.2033 (at n = 6, (4,2)).

The conclusion does not appear false, so this is a GAP.

Fix: in verify_E.py, change `E=R*cross+t*pair` to `E=R*cross+pair`, and change absum to `R*(...)+(pair_new+pair_old)`, then rerun up to 1000. Also correct the Δ decomposition and Lemma E in PROOF.md §2.

Files in this folder: t1_exhaustive.py/.txt, t1_targeted.py/.txt, reduction_check.py/.txt.
