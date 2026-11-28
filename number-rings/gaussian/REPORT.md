# Erdos 307 over Z[i] and Z[w] (exploratory, 2026-11-27)

> **Notes added for publication (2026-11-28).**
> - Prior art: Bonfioli's paper (V. Bonfioli, *On the equation n″ = n and Erdős Problem #307*, ElVec1o/erdos307, remarks "The obstruction is ordered-archimedean" and "The wall is
>   the orderability of Q", and Theorem "Existence of twisted derivative two-cycles") already treats #307 over Z[i],
>   Z[√−2], Z[ω] and real quadratic rings, with sixteen Gaussian cycles. The Z[i] example below
>   (Q = {1+i, 2+7i, 6+11i}) is, up to units, his smallest Gaussian cycle. Existence over these rings is his result.
> - Correction: the "Z[w] smallest" example in the counts paragraph lists the wrong P. The exactly verified Z[ω] solution is
>   Q = {1+2ω, 2ω, 4+7ω}, P = {−2−3ω, −3−2ω, 1−3ω} (ω² = −1 − ω), as re-checked by the referee script in
>   `../../reviews/number-rings/ref_verify.py`. The P printed below does not give product 1 under any choice of associates.
Code: ring.py (exact int-pair arithmetic), search.py (filter search), brute.py (independent brute force cross-check), out_*.txt (raw runs). No prior Gaussian/Eisenstein mention in SPRINT.md / LEDGER.md / sprint IDEAS; web search found nothing on "Erdos 307 Gaussian".

## 1. Problem set-up
Find finite P, Q of prime elements, each set pairwise NON-associate, P and Q disjoint up to associates, with (sum_P 1/pi)(sum_Q 1/rho)=1.
- (a) any associate: term is u/pi, u a unit (4 units in Z[i], 6 in Z[w]); equivalently signed/rotated sums. Global unit on P is absorbed by the opposite unit on Q.
- (b) fixed normalised associate: Z[i] primary (=1 mod (1+i)^3, and 1+i); Z[w] pi = 2 mod 3 (and 1+2w for the ramified prime).
- Primes allowed: split, ramified (1+i; sqrt-3) and inert (3,7,.. in Z[i]; 2,5,.. in Z[w]) -- both with and without inert Q-primes tested.
Trivial/degenerate (excluded): (i) repeating a prime through associates: u1/pi+...+uk/pi = c/pi, c any Gaussian integer, so P = c associate copies of pi and Q = pi associate copies of... gives product 1 trivially (the analogue of 1/p added p times); excluded by non-associate rule. (ii) pi and conj(pi) in the same set are NOT degenerate (they are non-associate, 1/pi+1/conj pi = 2Re(pi)/N(pi) rational), they are allowed and in fact appear in solutions. (iii) A_P = 0 cancellations (1/pi - 1/pi) are excluded by distinctness.

## 2. Exact filter
Write A(P)=n_P/M_P with M_P=prod pi, n_P=sum u_pi M_P/pi. For each pi in P, n_P = u M_P/pi mod pi, which is nonzero because the other primes are non-associate to pi. So gcd(n_P,M_P)=1 STILL HOLDS in the UFD Z[i] / Z[w], provided the primes in a set are pairwise non-associate. It FAILS exactly when associates share a set (e.g. 1/pi + 1/(i pi) = (1-i)/pi, numerator divisible by pi) -- that is the trivial family above. What changes vs Z: everything holds only up to units. A_P A_Q=1 gives n_P n_Q = M_P M_Q, hence n_P = eps*M_Q and n_Q = eps^-1*M_P with eps a unit: the prime set of P is forced to be the prime factorisation of the NUMERATOR of A(Q) (must be squarefree), and vice versa. In (a) eps is absorbed by the free associates; in (b) eps must come out 1 (extra 1/4 or 1/6 filter). Search used this: enumerate Q (with units), compute n_Q incrementally, require N(n_Q) to be 10^4-smooth and squarefree as a Gaussian integer, read off P, then test all unit patterns of P exactly (integers only; final verification with Fractions, re-verified for the smallest by sympy).

## 3. Results (all verified exactly)
Z[i], version (a): solutions EXIST and are small. Smallest by norm product (|Q|=3,|P|=4; the two found are complex-conjugate mirrors):
  Q = {1+i, 2+7i, 6+11i}   (norms 2,53,157),  P = {-3i, 1-2i, 2-i, 6+5i} (norms 9,5,5,61)
  sum_Q 1/rho = (9585 - 11685 i)/16642, sum_P 1/pi = 213/305 + (779/915) i, product = 1 exactly (sympy-checked).
All-split(+1+i) example, no inert prime on either side: Q={1+i,1+2i,1+4i,7+8i}, P={1-2i,2+3i,1-4i,-1-6i} (norms Q 2,5,17,113; P 5,13,17,37).
Counts, version (a): Z[i] 5 distinct class-sets (10 with conjugate mirrors) across all runs, smallest norm products ~2.3e8 (the |Q|=3,|P|=4 one above); Z[w] 13 class-sets found (smallest norm product 2.8e5: |Q|=3,|P|=3). Z[w] smallest: Q={1+2w (=sqrt-3), 2, 4+7w} (norms 3,4,37), P={1-2w, -1-3w, -4-3w} (norms 7,7,13), product 1 exactly.
Version (b) (fixed primary/normalised associate): NONE. Z[i]: Q-norm<=1000,|Q|<=3 and norm<=300,|Q|<=4 (P-primes up to norm 10^4, |P|<=7); same for Z[w]. Not covered: Q primes beyond norm 1000 with |Q|=3, or |Q|>=5 (a search to |Q|<=10, norm 10^4 is far out of 60 min of Python).
Sanity: brute.py (independent enumeration, |P|,|Q|<=3, norm<=40, all units) agrees with search.py (Z[i] none; Z[w] hits match).
Bounds for (a): Z[i] norm<=300,|Q|<=3; norm<=200,|Q|<=4; Z[w] norm<=300,|Q|<=3; norm<=100,|Q|<=4. |P|<=7 everywhere.

## 4. Why they escape the Z-obstruction
Not the filter: gcd(n,M)=1 and n_P=eps*M_Q hold as in Z. It is size/positivity: in Z all terms are positive and tiny, so each sum is pinned in a narrow window needing many primes (M huge) before an exact hit; with unit rotation a handful of small primes already tunes |A| and arg(A), so the "forced-P" equation n_P=eps M_Q is met at norm products of order 10^5..10^8. The cancellation mechanism is partial phase cancellation among rotated terms (and, in Z[w], conjugate pairs 1/pi+1/conj(pi) which are rational), landing both sums on a common small-denominator complex number. No hit is an artefact of repeated associates.
Heuristic count: given Q, P is forced, and success needs one equation in Z[i] (two real equations) among integers of size |M_P|: probability ~ c*4^{|P|-1}*(4 values of eps)/N(M_P) per Q in (a) versus ~1/M_P in Z (with no unit multiplicity and sums forced near 1 so M_P is at least ~10^4 anyway). Empirically (a) ~ 1.5e-6 hits per Q-candidate; (b) loses a factor ~4^(|P|+|Q|-1) ~ 10^4-10^5 (and eps=1), giving expected < 1 hit in the searched box, consistent with none found. So (b) is not shown to be empty; expect first solutions at larger sets/norms (|Q|>=4, norms in the thousands). Over Z[i] with fixed associates the problem is "Z-like but without positivity", which is the cleaner-version-of-307 question; I would not claim it is easier or solved.
