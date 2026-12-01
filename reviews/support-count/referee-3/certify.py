#!/usr/bin/env python3
"""Rigorous enclosures (Python integers only, standard library, no floats in any bound).

Numbers are integers scaled by S = 2^B. *_dn / *_up are lower / upper bounds.
  h(a) = binary entropy in bits
  k=1 : v = a^2(1-a)/(2(1-a)^2+a^2)   (Referee 2, Theorem R)
  k=2 : v = a^2(1-a)/((1-a)^2+a^2)    (this report, Theorem R2; unrefereed when written)
h, v and delta are nondecreasing on [0,1/2] (proved in REVIEW.md). So on a cell [a0,a1]:
  G <= h_up(a1) - h_dn(delta_dn(a0)).
"""
from math import isqrt
from fractions import Fraction as F

B = 128
S = 1 << B


def fl(n, d):
    return n // d


def ce(n, d):
    return -((-n) // d)


def atanh2(n, d):
    """(lower, upper) scaled bounds for 2*atanh(n/d), with 0 <= n/d <= 1/3."""
    assert 0 <= 3 * n <= d
    zl, zu = fl(n * S, d), ce(n * S, d)
    pl, pu = zl, zu
    z2l, z2u = fl(zl * zl, S), ce(zu * zu, S)
    lo = hi = 0
    K = 45
    for j in range(K):
        lo += fl(pl, 2 * j + 1)
        hi += ce(pu, 2 * j + 1)
        pl, pu = fl(pl * z2l, S), ce(pu * z2u, S)
    # Tail: sum_{j>=K} z^(2j+1)/(2j+1) <= z^(2K+1)*(9/8)/(2K+1), because z^2 <= 1/9.
    # Adding 1 ulp to pu covers zu having been rounded just above 1/3.
    hi += ce((pu + 1) * 2, 2 * K + 1)
    return 2 * lo, 2 * hi


LN2 = atanh2(1, 3)


def neglog2(x):
    """(lower, upper) scaled bounds for -log2(x/S), for an integer 0 < x <= S."""
    k = B - (x.bit_length() - 1)          # x/S = 2^-k * m with 1 <= m < 2
    top = 1 << (B - k)                    # m = x/top
    lo, hi = atanh2(x - top, x + top)     # ln m
    l2lo, l2hi = fl(lo * S, LN2[1]), ce(hi * S, LN2[0])
    return k * S - l2hi, k * S - l2lo


def h_bounds(x):
    """Bounds for h at the exact dyadic x/S, where 0 <= x <= S/2."""
    if x == 0:
        return 0, 0
    a, b = neglog2(x), neglog2(S - x)
    return (fl(x * a[0] + (S - x) * b[0], S), ce(x * a[1] + (S - x) * b[1], S))


def v_bounds(i, N, k):
    """Bounds for v(i/N)."""
    num = i * i * (N - i)
    den = N * ((3 - k) * (N - i) ** 2 + i * i)   # k=1: 2(1-a)^2 + a^2 ; k=2: (1-a)^2 + a^2
    return fl(num * S, den), ce(num * S, den)


def delta_bounds(i, N, k):
    vl, vu = v_bounds(i, N, k)
    # sqrt((S-4v)/S) scaled by S is sqrt((S-4v)*S)
    rad_hi = max(0, S - 4 * vl)
    rad_lo = max(0, S - 4 * vu)
    r_hi = isqrt(rad_hi * S) + 1
    r_lo = isqrt(rad_lo * S)
    return max(0, fl(S - r_hi, 2)), min(S // 2, ce(S - r_lo, 2))


def run(k, N, target_up=None):
    """The grid i/N for i = 0..N/2. N is a power of two, so each i/N is an exact dyadic."""
    assert N & (N - 1) == 0
    H = N // 2
    step = S // N
    hb = [h_bounds(i * step) for i in range(H + 1)]
    db = [delta_bounds(i, N, k) for i in range(H + 1)]
    hd_lo = [h_bounds(d[0])[0] for d in db]
    up, iu = max((hb[i + 1][1] - hd_lo[i], i) for i in range(H))
    low, il = max((hb[i][0] - h_bounds(db[i][1])[1], i) for i in range(H + 1))
    dec = lambda x: "%d.%08d" % (x // S, (x % S) * 10 ** 8 // S)
    print("k=%d, %d cells covering all of [0,1/2], cells 0 and %d included" % (k, H, H - 1))
    print("  max G <= %s + 1e-8 (cell %d, near a=%.6f)" % (dec(up), iu, iu / N))
    print("  max G >= %s         (point a=%d/%d=%.6f)" % (dec(low), il, N, il / N))
    if target_up is not None:
        print("  max G < %s: %s" % (target_up, up * target_up.denominator < target_up.numerator * S))
    return low, up


def log2_bounds(q):
    """Bounds for log2(q), for a rational q with 1 <= q < 2."""
    lo, hi = atanh2(q.numerator - q.denominator, q.numerator + q.denominator)
    return fl(lo * S, LN2[1]), ce(hi * S, LN2[0])


def kl60():
    """KL(60 deg) = p log2 p - q log2 q, with p = (1+s)/(2s) = 1/2 + 1/sqrt(3),
    q = (1-s)/(2s) = p - 1 and s = sqrt(3)/2. This is (1+q)log2(1+q) - q log2 q,
    whose derivative log2((1+q)/q) > 0. So it increases with q."""
    r = isqrt(S * S // 3)                 # floor of S/sqrt(3)
    out = []
    for ql, up in ((r - S // 2, 0), (r + 2 - S // 2, 1)):
        p = F(S + ql, S)
        lp = log2_bounds(p)
        lq = neglog2(ql)
        out.append(fl((S + ql) * lp[0] + ql * lq[0], S) if not up else ce((S + ql) * lp[1] + ql * lq[1], S))
    return tuple(out)


if __name__ == "__main__":
    assert LN2[1] - LN2[0] < 10 ** 4 and h_bounds(S // 2)[0] <= S <= h_bounds(S // 2)[1]
    dec = lambda x: "%d.%010d" % (x // S, (x % S) * 10 ** 10 // S)

    low, up = run(1, 1 << 17, F(56441, 100000))
    l = log2_bounds(F(1479, 1000))
    print("  0.5643 < max G:", low * 10000 > 5643 * S)
    print("  56441/100000 < log2(1.479):", 56441 * S < 100000 * l[0], " log2(1.479) =", dec(l[0]))
    print("  log2(1.47869) < max G < log2(1.47879):",
          log2_bounds(F(147869, 100000))[1] < low, up < log2_bounds(F(147879, 100000))[0])

    low, up = run(2, 1 << 17, F(4414, 10000))
    l = log2_bounds(F(1358, 1000))
    print("  max G < log2(1.358):", up < l[0], " log2(1.358) =", dec(l[0]))

    kl = kl60()
    l = log2_bounds(F(1321, 1000))
    print("KL(60 deg) in [%s, %s + 1e-10]; < log2(1.321) = %s: %s" % (dec(kl[0]), dec(kl[1]), dec(l[0]), kl[1] < l[0]))
