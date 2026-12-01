"""Second-referee checks. Standard library, one thread. Run:
   nice -n 10 python3 -I -B checks.py
A-C are exact (integers and rationals). D uses 40-digit decimal logs and monotonicity on a grid.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from decimal import Decimal as Dec, getcontext
from bisect import bisect_right
from collections import defaultdict

getcontext().prec = 40


def primes(y):
    return [p for p in range(2, y + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def icbrt(n):
    lo, hi = 0, 1 << (n.bit_length() // 3 + 2)
    while lo < hi:
        m = (lo + hi + 1) // 2
        if m ** 3 <= n:
            lo = m
        else:
            hi = m - 1
    return lo


def products(v):
    r = [1]
    for p in v:
        r += [p * x for x in r]
    return sorted(r)


def check_A():
    print("A. exact 3*#{theta(S) <= theta/3 + log X} / 2^pi(y)  [M(S)^3 <= M(V) X^3]")
    for y in (5, 30, 60, 100, 130):
        V = primes(y)
        X = sum(F(1, p) for p in V)
        B = icbrt((prod(V) * X ** 3).__floor__())
        left, right = products(V[::2]), products(V[1::2])
        cnt = sum(bisect_right(right, B // m) for m in left)
        print(f"   y={y:3d} pi={len(V):2d} count={cnt} ratio={float(F(3 * cnt, 2 ** len(V))):.6f}")


def check_B():
    V = primes(31)
    X = sum(F(1, p) for p in V)
    MV = prod(V)
    tested = bad = both = case1 = case2 = 0
    fibre = defaultdict(int)
    for w in product((0, 1, 2), repeat=len(V)):
        P = [p for p, s in zip(V, w) if s == 1]
        Q = [p for p, s in zip(V, w) if s == 2]
        if not P or not Q:
            continue
        a, b = prod(P), prod(Q)
        sp, sq = sum(F(1, p) for p in P), sum(F(1, p) for p in Q)
        assert gcd(sp.numerator, a) == 1 and sp.denominator == a
        fibre[(a * b, sp * sq)] += 1
        # size balance actually used in the proof: b >= a/X  (one-sided)
        if b * X < a:
            continue
        tested += 1
        c1 = a ** 3 <= MV                       # theta(P) <= theta/3
        c2 = F(MV, a * b) ** 3 < MV * X ** 3    # theta(V\U) < theta/3 + log X
        case1 += c1
        case2 += c2
        both += c1 and c2
        bad += not (c1 or c2)
    two_sided = sum(1 for (_n, _v) in ())  # placeholder, counted below
    cnt2 = 0
    for w in product((0, 1, 2), repeat=len(V)):
        a = prod(p for p, s in zip(V, w) if s == 1)
        b = prod(p for p, s in zip(V, w) if s == 2)
        if a > 1 and b > 1 and b * X >= a and a * X >= b:
            cnt2 += 1
    print("B. primes <= 31: one-sided balanced ordered pairs", tested, "uncovered", bad,
          "| case1", case1, "case2", case2, "both", both)
    print("   pairs with the two-sided balance:", cnt2)
    print("   P6 generalised (same U, same value sigma_P*sigma_Q): max fibre", max(fibre.values()),
          "over", sum(fibre.values()), "ordered splits; fibres with value 1:",
          sum(1 for k in fibre if k[1] == 1))


def check_C():
    V = primes(31)
    subs = []
    for w in product((0, 1), repeat=len(V)):
        P = tuple(p for p, s in zip(V, w) if s)
        if P:
            M = prod(P)
            subs.append((M, sum(M // p for p in P)))
    X = sum(F(1, p) for p in V)
    tot = nontriv = bad = 0
    worst = F(0)
    for i in range(len(subs)):
        M1, A1 = subs[i]
        for j in range(i):
            M2, A2 = subs[j]
            tot += 1
            g = gcd(A1, A2)
            if g == 1:
                continue
            nontriv += 1
            G = gcd(M1, M2)
            D = (M1 // G) * (M2 // G)
            num = A1 * M2 - A2 * M1
            # sigma_1 - sigma_2 = num/(M1*M2); multiplied by D it is an integer c
            t, r = divmod(num * D, M1 * M2)
            if r or t == 0 or t % g or not abs(t) < D * X or not g < D * X:
                bad += 1
            worst = max(worst, g / (D * X))
    print("C. Lemma S on all pairs of nonempty subsets of primes <= 31, modulus gcd(A1,A2):")
    print("   pairs", tot, "with gcd>1:", nontriv, "failures:", bad, "max g/(M(D)X) = %.6f" % float(worst))


LN2 = Dec(2).ln()


def h(x):
    return Dec(0) if x <= 0 or x >= 1 else -(x * x.ln() + (1 - x) * (1 - x).ln()) / LN2


def delta(a):
    v = a * a * (1 - a) / (2 * (1 - a) ** 2 + a * a)
    return (1 - (1 - 4 * v).sqrt()) / 2


def check_D():
    # h, v(a) and delta(a) increase on [0,1/2], so on [a0,a1]: G <= h(a1) - h(delta(a0)).
    N = 10000
    best = (Dec(-1), None)
    val = (Dec(-1), None)
    hs = [h(Dec(i) / (2 * N)) for i in range(N + 1)]
    ds = [h(delta(Dec(i) / (2 * N))) for i in range(N + 1)]
    for i in range(N):
        best = max(best, (hs[i + 1] - ds[i], i))
    for i in range(N + 1):
        val = max(val, (hs[i] - ds[i], i))
    print("D. G(a) = h(a) - h(delta(a)) on [0,1/2], grid step 1/20000")
    print("   certified upper bound max G <= %.8f, base <= %.8f" % (best[0], (best[0] * LN2).exp()))
    print("   largest grid value %.8f at a=%.5f, base %.8f" % (val[0], val[1] / (2 * N), (val[0] * LN2).exp()))
    print("   log2(1.479) = %.8f; certified below it: %s" % (Dec("1.479").ln() / LN2, best[0] < Dec("1.479").ln() / LN2))
    print("   3/2^(2/3) = %.8f, h(1/3) = %.8f" % (3 / (2 * LN2 / 3).exp(), h(Dec(1) / 3)))


if __name__ == "__main__":
    check_A()
    check_B()
    check_C()
    check_D()
