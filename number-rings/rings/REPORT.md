# #307 across imaginary quadratic rings (2026-11-27), summary saved by main session (full text in the session transcript)

> **Notes added for publication (2026-11-28).** Read with `../../reviews/number-rings/REVIEW.md` and the "Referee corrections" below,
> which are binding. Bonfioli's paper (ElVec1o/erdos307) already treats #307 over Z[i], Z[√−2], Z[ω] and real
> quadratic rings: existence of solutions there, the descent of conjugation-stable cycles to Z, the unit-rank
> dichotomy, and "cycles do not breed" are his. The Z[i] and Z[√−2] bases below are, up to units, cycles he lists.
> T3 is not new: over Z it is Bonfioli's "No polynomial families" and our earlier Lean `no_unbounded_family_coprime307`.
> "The ring results look new" and "no #307 over number rings found in the literature" below are superseded.

PROVED (hand-checked by the agent; NOT yet independently refereed):
- T1 Extension theorem (any UFD): a solution properly containing a sub-solution adds ≥2 primes per side; new numerators divisible by c_Q², c_P² (doubly exponential growth). 2+2 extensions ⇔ factorisations (z−w)(z+w)=T(μ).
- T2 Polynomial rigidity: every polynomial family contains a constant sub-solution, and the leading forms agree up to units, so linear families have twin-prime-type structure (Green–Tao–Ziegler/Kai route blocked).
- T3 Positivity: over Z with positive terms no solution contains another (antichain), so no polynomial family or continuation exists for prime #307. Existence mechanisms all need cancellation.
VERIFIED: solutions in Z[√−2] (units ±1; main session re-checked exactly: Q={√−2, 3+√−2, −3+16√−2}, P={1−√−2, −1−√−2, 5, 5−3√−2}), in Z[(1+√−7)/2] (incl. |P|=2) and in Z[(1+√−11)/2]. 80 extensions of one Z[ω] base, 12 of the Z[i] base.
CONCLUSION: the unit group is not what matters; complex directions (cancellation) plus mass per cost |1/π|=N^(−1/2) are.
CONDITIONAL: infinitely many solutions in Z[ω] under Schinzel's Hypothesis H (explicit quadratic family, certified); in Z[i] under a Dickson-type conjecture (linear family).
OPEN anomaly: no hits for d=−19, −43, −67, −163 where the rate predicts ~15 for −19/−43/−67; unexplained (maybe 2 and 3 both inert).
Prior-art note: T2 overlaps our earlier no-polynomial-family results for the coprime variant (sprint/fable-ideas/IDEAS2.md Lead 3; Lean no_unbounded_family_coprime307). The extension theorem and the ring results look new; no #307 over number rings found in the literature.
Code: ring.py, extend.py, family*.py, famcert.py, cs2.c, verify.py, brute.py, runs/.

## Referee corrections (2026-11-28, ../../reviews/number-rings/REVIEW.md), binding for any write-up

- Lemma 0, T1: VERIFIED. The converse needs P0∪P1 and Q0∪Q1 pairwise non-associate (stated hypothesis). Fix: the 2+2 case is z² + κw² = … with κ = ε0²η; it is a factorisation (z−w)(z+w) only when −κ is a unit square. extend.py searched only κ = −1, so 'exactly the factorisations' is too strong (other κ are norm-form equations).

- T2: VERIFIED with a weaker corollary: only PRODUCTS of leading forms match. Precise form: each new Q-element's linear part is proportional to some new P-element's, which breaks GTZ/Kai finite complexity; relevant only for multi-parameter families.

- T3: VERIFIED but NOT NEW (Lean no_unbounded_family_coprime307, Round10NoGo.lean:1932, is stronger; T2 over Z is IDEAS2 Lead 3). NEW: T1, T2 over any UFD, the ring examples.

- Z[ω] family under Hypothesis H: VERIFIED (needs the offset μ1 = (−2,−2); without it 2 divides every value).

- Z[i] family: VERIFIED on x ≡ 2, 6 mod 8, but its norms are quadratic, so it needs Hypothesis H, NOT a Dickson-type conjecture. Relabel.

- All examples (5 bases, 80 Z[ω] + 12 Z[i] extensions, d=−11, −2) re-verified exactly.
