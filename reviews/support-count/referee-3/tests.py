#!/usr/bin/env python3
"""Attempts to falsify the claims (standard library only, one thread).
A. Exact test of Lemma S (M(K) | c) and Lemma S2 (M(K)^2 | c) on real solutions of the analogue
   (u + s_P)(w + s_Q) = e, with e = +1 or -1, P and Q sets of primes, u and w in [-3,3].
   The divisibility proof carries over unchanged. Pairs compared share u, w and e.
B. Finite families: the constructions must be no larger than the exact finite-n form of Steps 2-3.
C. Random-coding (Gilbert-Varshamov) exponent for the abstract condition, in floating point. It must be <= G(a).
Condition t (t=1 is Theorem R, t=2 is Theorem R2): |P^P'| >= t|Q&Q'|, P != P', |P| = |Q| = k.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb, log2, prod, sqrt, exp
import random


def factor(n):
    n, r, d = abs(n), [], 2
    while d * d <= n and d < 3000:
        while n % d == 0:
            r.append(d)
            n //= d
        d += 1
    if n > 1:
        if n >= 9 * 10 ** 6:
            return None                     # not fully factored: skipped (only lowers coverage)
        r.append(n)
    return r


def test_A():
    pr = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
    nsol = pairs = nonempty = bad1 = bad2 = eq = nondet = 0
    for u in range(-3, 4):
        for w in range(-3, 4):
            sols = set()
            for k in range(6):
                for Q in combinations(pr, k):
                    m = prod(Q)
                    A = w * m + sum(m // q for q in Q)
                    f = factor(A) if A else None
                    if f is None or len(set(f)) != len(f):
                        continue
                    mp = prod(f)
                    Bp = u * mp + sum(mp // p for p in f)
                    if abs(Bp) == m:
                        sols.add((frozenset(f), frozenset(Q), 1 if A * Bp > 0 else -1))
            sols = list(sols)
            nsol += len(sols)
            for (P, Q, e), (P1, Q1, e1) in combinations(sols, 2):
                if e != e1:
                    continue
                for a, b, a1, b1 in ((P, Q, P1, Q1), (Q, P, Q1, P1)):
                    pairs += 1
                    D, MK = a ^ a1, prod(b & b1)
                    if not D:
                        nondet += 1
                        continue
                    c = prod(D) * (sum(F(1, p) for p in a) - sum(F(1, p) for p in a1))
                    nonempty += MK > 1
                    bad1 += c.denominator != 1 or c == 0 or c % MK != 0
                    bad2 += c.denominator != 1 or c == 0 or c % MK ** 2 != 0
                    eq += MK > 1 and abs(c) == MK ** 2
    print("A. solutions %d, comparisons %d (both directions), with K nonempty %d, determination failures %d"
          % (nsol, pairs, nonempty, nondet))
    print("   failures of M(K)|c: %d, failures of M(K)^2|c: %d, cases with K nonempty and |c| = M(K)^2: %d"
          % (bad1, bad2, eq))


def finite_bound(n, k, t):
    """Best exact bound over all cell types (number of P, Q and neither elements inside C)."""
    N0, best = n - 2 * k, comb(n, k)        # P determines the member
    for p in range(k + 1):
        for q in range(k + 1):
            for z in range(N0 + 1):
                c = p + q + z
                if c in (0, n):
                    parts = [(n, k, k)]
                else:
                    parts = [(c, p, q), (n - c, k - p, k - q)]
                up = sum(F(2 * x * (s - x), s) for s, x, _ in parts)
                lo = sum(F(g * g, s) for s, _, g in parts)
                den = t * lo - up
                if den > 0:
                    m = int(t * k / den)    # m^2*up >= t*(m^2*lo - m*k)
                    m = max(m, 1)
                    fit = comb(k, p) * comb(k, q) * comb(N0, z)
                    best = min(best, m * comb(n, c) // fit)
    return best


def test_B():
    rng = random.Random(307)
    print("B. n k t : largest family found (randomised greedy) <= finite bound")
    for n, k in [(4, 2), (5, 2), (6, 2), (6, 3), (7, 2), (7, 3), (8, 2), (8, 3), (8, 4), (9, 3), (10, 5), (12, 6)]:
        V = []
        for P in combinations(range(n), k):
            mp = sum(1 << i for i in P)
            rest = [i for i in range(n) if not mp >> i & 1]
            for Q in combinations(rest, k):
                V.append((mp, sum(1 << i for i in Q)))
        out = []
        for t in (1, 2):
            best = 0
            for _ in range(max(3, min(300, 60000 // len(V)))):
                rng.shuffle(V)
                fam = []
                for P, Q in V:
                    if all(P != P1 and bin(P ^ P1).count("1") >= t * bin(Q & Q1).count("1") for P1, Q1 in fam):
                        fam.append((P, Q))
                best = max(best, len(fam))
            b = finite_bound(n, k, t)
            out.append("t=%d: %d <= %d %s" % (t, best, b, best <= b))
        print("   n=%d k=%d  " % (n, k) + " | ".join(out))


def h(x):
    return 0.0 if x <= 0 or x >= 1 else -x * log2(x) - (1 - x) * log2(1 - x)


def G(a, t):
    v = a * a * (1 - a) / ((3 - t) * (1 - a) ** 2 + a * a)
    return h(a) - h((1 - sqrt(max(0.0, 1 - 4 * v))) / 2)


def gv(a, t):
    """min I(W;W') over couplings with both marginals (a, a, 1-2a) that violate the condition,
    meaning 2*J_PP + t*J_QQ >= 2a. The tilted couplings are computed by symmetric scaling."""
    w = [a, a, 1 - 2 * a]
    idx = [i for i in range(3) if w[i] > 1e-12]

    def joint(lam):
        K = [[1.0] * 3 for _ in range(3)]
        K[0][0], K[1][1] = exp(2 * lam), exp(t * lam)
        x = [1.0] * 3
        for _ in range(3000):
            for i in idx:
                x[i] = sqrt(x[i] * w[i] / sum(K[i][j] * x[j] for j in idx))
        return [[x[i] * K[i][j] * x[j] if i in idx and j in idx else 0.0 for j in range(3)] for i in range(3)]

    val = lambda J: 2 * J[0][0] + t * J[1][1]
    if 2 * a * a + t * a * a >= 2 * a - 1e-12:
        return 0.0
    lo, hi = 0.0, 12.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if val(joint(mid)) < 2 * a:
            lo = mid
        else:
            hi = mid
    J = joint(hi)
    return sum(J[i][j] * log2(J[i][j] / (w[i] * w[j])) for i in idx for j in idx if J[i][j] > 0)


def test_C():
    print("C. a : random-coding exponent <= G(a)   (t=1)  | (t=2)")
    top = [0, 0]
    for a in (.05, .1, .15, .18, .2, .24, .27, .3, 1 / 3, .4, .45, .5):
        r = [(gv(a, t), G(a, t)) for t in (1, 2)]
        top = [max(top[i], r[i][0]) for i in range(2)]
        print("   %.3f: %.4f <= %.4f %s | %.4f <= %.4f %s"
              % (a, *r[0], r[0][0] <= r[0][1] + 1e-9, *r[1], r[1][0] <= r[1][1] + 1e-9))
    print("   largest random-coding exponent on this grid: t=1 %.4f, t=2 %.4f" % tuple(top))
    print("   a=1/2, t=1: G = %.6f, classical Elias-Bassalygo at relative distance 1/3 = %.6f"
          % (G(.5, 1), 1 - h((1 - sqrt(1 / 3)) / 2)))


if __name__ == "__main__":
    test_A()
    test_B()
    test_C()
