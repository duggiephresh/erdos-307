"""Lower bound on max(P u Q): show no solution has all primes <= X.

Complete DFS over subsets U of primes <= X (2 must be in U: without 2 the mass needs >= 1412 primes),
pruned by
 (M) exact mass: T(U) > 2 must remain reachable;
 (L) for every odd l in U: prod_{p in U, p != l} p is a QR mod l   (GF(2)-linear in the indicator vector).
Leaves are checked exactly: N' - 2N and N' + 2N perfect squares (N = prod U, N' = sum N/p).
Mass pruning uses floats with a safety margin 1e-9 (only prunes when the bound is < 2 - 1e-9);
leaves with float mass within 1e-9 of 2 are decided exactly with Fractions.
"""
import sys, time
from math import isqrt
from fractions import Fraction
from sympy import primerange

def leg(a, p):
    r = pow(a % p, (p - 1) // 2, p)
    return 1 if r == 1 else -1

def run(X, verbose=True, TGT=2):
    ps = list(primerange(3, X + 1))       # odd primes <= X (variables 0..n-1)
    n = len(ps)
    inv = [1.0 / p for p in ps]
    suffix = [0.0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + inv[i]
    # E[l][i] = 1 if ps[i] non-residue mod ps[l]; also 2's character
    nr_mask = []   # for row l: mask over vars i (i != l) with ps[i] NR mod ps[l]
    two_c = []     # 1 if 2 is NR mod ps[l]
    for l in range(n):
        m = 0
        for i in range(n):
            if i != l and leg(ps[i], ps[l]) == -1:
                m |= 1 << i
        nr_mask.append(m)
        two_c.append(1 if leg(2, ps[l]) == -1 else 0)
    stats = dict(nodes=0, leaves=0, linprune=0, massprune=0, exact=0, survivors=[])
    EPS = 1e-9

    def insert(basis, m, c):
        # basis: dict lowbit -> (mask, const); returns False if inconsistent
        while m:
            low = m & -m
            if low in basis:
                bm, bc = basis[low]
                m ^= bm; c ^= bc
            else:
                basis[low] = (m, c)
                return True
        return c == 0

    def leaf(chosen):
        stats['leaves'] += 1
        U = [2] + [ps[i] for i in chosen]
        N = 1
        for p in U:
            N *= p
        Np = sum(N // p for p in U)
        if Fraction(Np, N) <= TGT:   # exact mass check
            return
        stats['exact'] += 1
        a = Np - 2 * N; b = Np + 2 * N
        if a >= 0 and isqrt(a) ** 2 == a and isqrt(b) ** 2 == b:
            stats['survivors'].append(U)

    def dfs(j, basis, mass, chosen):
        stats['nodes'] += 1
        if mass + suffix[j] < TGT - EPS:
            stats['massprune'] += 1
            return
        if j == n:
            leaf(chosen)
            return
        bit = 1 << j
        for x in (1, 0):
            if x == 0 and mass + suffix[j + 1] < TGT - EPS:
                stats['massprune'] += 1
                continue
            b2 = dict(basis)
            ok = True
            # fix variable j
            if bit in b2:
                m, c = b2.pop(bit)
                ok = insert(b2, m ^ bit, c ^ x)
            if ok and x == 1:
                # new equation for l = ps[j]: constant from decided vars (2 and chosen), mask over undecided > j
                c = two_c[j]
                row = nr_mask[j]
                for i in chosen:
                    c ^= (row >> i) & 1
                m = row & ~((bit << 1) - 1)
                ok = insert(b2, m, c)
            if not ok:
                stats['linprune'] += 1
                continue
            if x == 1:
                chosen.append(j)
                dfs(j + 1, b2, mass + inv[j], chosen)
                chosen.pop()
            else:
                dfs(j + 1, b2, mass, chosen)

    t0 = time.time()
    sys.setrecursionlimit(10000)
    dfs(0, {}, 0.5, [])
    stats['time'] = time.time() - t0
    stats['n'] = n + 1
    if verbose:
        print(X, {k: (v if k != 'survivors' else len(v)) for k, v in stats.items()}, flush=True)
    return stats

if __name__ == "__main__":
    for X in map(int, sys.argv[1:]):
        run(X)
