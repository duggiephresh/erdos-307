# Tiling by 1/p x 1/q rectangles (2026-11-27)

## Step 0: variants, and what is settled
- T1: distinct unordered sizes {p,q}, p != q.  T2: also p = q, each size once.  T3: sizes may repeat.  T4: target is any rectangle of area 1.
- Natural variant: T4 with distinct sizes. Erdos 307 (grid P x Q, with P and Q disjoint per erdosproblems) is a T1/T4 tiling of the (sum 1/p) x (sum 1/q) rectangle, NOT of the unit square.
- T3 is trivial: six 1/2 x 1/3 tiles tile the unit square (2 x 3 grid); four 1/2 x 1/2 squares also do.
- Unit square, T1 and T2: IMPOSSIBLE (proof below). T1/T2 with unit square would also need Sum 1/r = 1 along each edge, which is not itself contradictory (Johnson's 48 semiprimes have area 1, verified), so the obstruction is the p-adic one.

### Orientation lemma (proof)
Tile set with Sum 1/(pq) = 1 tiles an a x b rectangle, ab = 1. a, b are sums of reciprocals of primes, so v_p(a) >= -1 for every prime p, and b = 1/a gives v_p(b) = -v_p(a).
Take a prime p and a horizontal line crossing m tiles with horizontal side 1/p; the other tiles contribute terms with v_p >= 0, so m/p + (p-integral) = a. Hence m = 0 mod p unless v_p(a) = -1.
- v_p(a) = 0 (e.g. the unit square): v_p(a)=v_p(b)=0, so every line crossing a p-wide tile crosses a multiple of p of them, and likewise for p-high tiles. 
- v_p(a) = -1: p-high tiles must be crossed by a multiple of p of them by vertical lines.
- v_p(a) = +1: same with roles swapped.
Let n_p = number of tiles having p as a side. If n_p < p, a multiple of p (>= p) tiles of one orientation cannot exist, so ALL p-sides are horizontal, or ALL vertical, and the case v_p(a)=0 is impossible.
Consequences:
1. Unit square (a = 1): every used prime has v_p(a)=v_p(b)=0, so each used p needs m >= p tiles of width 1/p crossing a line. Take p = largest prime M: those m >= M tiles have distinct partners q <= M (distinct sizes) but only pi(M) <= M-1 exist. Contradiction. So T1 and T2 cannot tile the unit square. With multiplicities: some size {M,q} must occur >= ceil(M/pi(M)) times.
2. Any area-1 rectangle: for primes with n_p < p, give each a side sigma(p) in {H,V}. A tile {p,q} with both p,q of this kind needs sigma(p) != sigma(q). So the graph of such "large-large" tiles must be bipartite. (A square tile {p,p} of such a prime is impossible.)

## Johnson's 48-semiprime set (distinct pq, Sum 1/pq = 1, verified exactly with Fractions: johnson.py)
Primes used: 2,3,5,7,11,13,17,19,23,29,31,41,43,53. Primes with n_p < p: 11,13,17,19,23,29,31,41,43,53. Large-large tiles include 187=11*17, 209=11*19, 323=17*19: a triangle 11-17-19, so the graph is not bipartite.
=> Johnson's 48 tiles cannot tile ANY rectangle of area 1 (nor the unit square), in any arrangement. No placement search needed. Same for any set containing an odd cycle among its large primes.

## Correction (2026-12-01)
The B = 41 result below is wrong. desc.py tests, at each prime M, only the partners smaller than M, but M also pairs with larger primes chosen earlier in the descent, so the test pruned valid branches. witness_41.py gives 61 distinct products pq with p < q <= 41 and sum of 1/(pq) = 1, checked exactly. With primes <= 31 the total area of all pairs is below 1, so that case stands. The results for B = 37, 43 and 47 below come from the same faulty search and are withdrawn.

## Step 2: exact search
desc.py: process primes from the largest down; for prime M choose its partner set N among smaller primes subject to Sum_{q in N} 1/q = 0 mod M (necessary: v_M of the rest of the sum is >= 0), then exact check of total area = 1 with bound pruning. Exhaustive over all T1 tile sets (distinct sizes, p != q) on prime sets {primes <= B}:
- B = 23, 31, 37: 0 area solutions (for <= 31 the total area of all pairs is already < 1).
- B = 41: 0 area solutions, 4.5M nodes, complete.
- area.py (plain subset DFS, squares included, T2): 0 solutions for primes <= 19 with squares, <= 23 without.
- B = 43, 47: see the result lines appended below.
So no tile set with area 1 exists with all primes <= 41 (T1). Since no area solution exists, no placement search was run: nothing to place. Smallest known area solutions (Johnson 48 semiprimes, max prime 53; Barbeau 101 terms) are killed by the lemma.

## Step 1: prior art
- Meir-Moser (1/n x 1/(n+1) into unit square): open for the full sequence. Paulhus (algorithm; some lemmas fixed by Grzegorek-Januszewski), Tao 2022/2023 (squares n^-t, 1/2<t<1, late tails pack exactly), Januszewski-Zielonka (1/2<t<=2/3), Zhu-Joos (first 1.35e11 rectangles), Kislovskiy-Lerner-Senkevich (Slack-Pack, 2412.17151), 2609.28791 (late tails of 1/n x 1/(n+1)). All use consecutive/harmonic sizes with slack; none concerns primes.
- erdosproblems.com/307 (search result): P, Q must be disjoint, sum over P u Q of 1/p >= 2 so >= 60 primes. No tiling formulation found in any source. The tiling variant was not found stated anywhere (web search).
- Area identity: Barbeau (1977), A. W. Johnson (48 terms) via MathOverflow 320838 (second-hand; not independently checked beyond the sum).

## Step 3: interpretation
Grid (#307) = complete bipartite orientation: all P-sides horizontal, all Q-sides vertical, edge set = P x Q, target (Sum_P)(Sum_Q). The lemma says any area-1 tiling with large primes is a *bipartite* structure: large primes split into H-primes and V-primes and every tile joins an H-prime to a V-prime. So the free-tiling question = "bipartite graph G between H and V primes (not nec. complete) with Sum_{edges} 1/(pq) = 1" plus a geometric realisation. Free tilings have more freedom (incomplete bipartite graphs) at the area level, but the p-adic conditions per prime are the same as #307's. Guillotine tilings: not analysed computationally; every guillotine tiling of an a x b rectangle splits into two sub-rectangles of areas that must themselves be sums of 1/(pq), so the a-side is a sum of widths along each cut: a natural intermediate, worth a recursive search over Sum-of-reciprocal-width rectangles once an area solution with bipartite structure is found.

## Result lines for B = 43, 47
- B = 43: 0 solutions found in 604M nodes, search NOT complete (240 s cap). B = 47: not completed (killed). So exhaustive "none" is established for B <= 41 only.
