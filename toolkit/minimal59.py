"""Enumerate every set of 59 primes with reciprocal sum >= 2 and run the square gate on each (NOTE-4.md section 6.3).

A prime solution needs Sum_{p in P u Q} 1/p >= 2 (AM-GM). With 59 primes the sets are finite in number: the first 58 primes
sum to 1.99874 < 2, so the largest prime is at most 1/(2 - 1.99874) < 794. This script lists them all (exact integer test
T' >= 2T for the sum), then applies to each support T = prod S:
  - the mod-8 gate  (T even: T' = 5 mod 8; T odd: T' = 2 mod 8),
  - the Legendre gate  ((T/p)/p) = +1 for every odd p in S,
  - the square gate  T' + 2T and T' - 2T both perfect squares (one isqrt each).
Expected: 49,961 supports; 12,493 pass the mod-8 gate, none passes the Legendre gate or the square gate. All three
gates are necessary conditions at a solution, so this re-derives, without looking at splits, that no solution has
exactly 59 primes (Bonfioli proves |P u Q| >= 60, kernel-checked in Lean; C3).

Run: python3 -I minimal59.py            (a few seconds)
     python3 -I minimal59.py --selftest
"""
import sys
from math import isqrt

K = 59
PR = [p for p in range(2, 800) if all(p % d for d in range(2, isqrt(p) + 1))]


def supports(k=K, target=2, pr=None):
    """Yield every k-subset of pr (default PR, increasing) with reciprocal sum >= target (exact)."""
    PR_ = PR if pr is None else pr
    rec = [1.0 / p for p in PR_]
    suffix_best = {}  # (i, need) -> sum of rec[i:i+need]

    def best(i, need):
        key = (i, need)
        if key not in suffix_best:
            suffix_best[key] = sum(rec[i:i + need]) if i + need <= len(PR_) else -1.0
        return suffix_best[key]

    chosen = []

    def rec_dfs(i, need, s):
        if need == 0:
            T = 1
            for p in chosen:
                T *= p
            Tp = sum(T // p for p in chosen)
            if Tp >= target * T:  # exact test of sum 1/p >= target
                yield list(chosen), T, Tp
            return
        for jdx in range(i, len(PR_) - need + 1):
            b = best(jdx, need)
            if b < 0 or s + b < target - 1e-9:  # floating prune with a safe margin; leaves are tested exactly
                return
            chosen.append(PR_[jdx])
            yield from rec_dfs(jdx + 1, need - 1, s + rec[jdx])
            chosen.pop()

    yield from rec_dfs(0, k, 0.0)


def gates(S, T, Tp):
    even = T % 2 == 0
    mod8 = (Tp % 8) == (5 if even else 2)
    leg = all(pow((T // p) % p, (p - 1) // 2, p) == 1 for p in S if p > 2)
    up, um = Tp + 2 * T, Tp - 2 * T
    square = isqrt(up) ** 2 == up and um >= 0 and isqrt(um) ** 2 == um
    return mod8, leg, square


def main():
    n = n8 = nl = ns = 0
    holes = {}
    first59 = set(PR[:K])
    maxp = 0
    for S, T, Tp in supports():
        n += 1
        maxp = max(maxp, S[-1])
        h = len(first59 - set(S))
        holes[h] = holes.get(h, 0) + 1
        a, b, c = gates(S, T, Tp)
        n8 += a
        nl += b
        ns += c
    print('supports of 59 primes with reciprocal sum >= 2:', n)
    print('largest prime used:', maxp, '; by number of primes missing from the first 59:', dict(sorted(holes.items())))
    print('pass mod-8 gate:', n8, '; pass Legendre gate:', nl, '; pass square gate:', ns)
    return n, ns


def selftest():
    # 58 primes: no support reaches sum 2; first 58 primes sum below 2, first 59 above
    from fractions import Fraction as F
    assert sum(F(1, p) for p in PR[:58]) < 2 < sum(F(1, p) for p in PR[:59])
    assert next(supports(58), None) is None
    # small analogues: the pruned enumerator agrees with brute force
    from itertools import combinations
    for k, target, n in ((4, 1, 12), (5, 1, 20), (6, 1, 25)):
        pr = PR[:n]
        brute = sum(1 for C in combinations(pr, k) if sum(F(1, p) for p in C) >= target)
        assert sum(1 for _ in supports(k, target, pr)) == brute, (k, target, n)
    # gate logic on synthetic values: T' = M^2 + N^2 passes, T' = M^2 + N^2 + 1 fails
    M, N = 2 * 3 * 7, 5 * 11
    S = [2, 3, 5, 7, 11]
    T = M * N
    assert gates(S, T, M * M + N * N)[2] and not gates(S, T, M * M + N * N + 1)[2]
    print('minimal59 selftest: OK')


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        selftest()
    else:
        n, ns = main()
        assert n == 49961 and ns == 0
