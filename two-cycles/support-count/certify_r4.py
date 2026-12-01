#!/usr/bin/env python3
"""Certificate for the constants of Theorems R3 and R4 (NOTE.md, sections 5.2 and 5.4).

Standard library only. No floating point and no Decimal: every number is an integer or an exact Fraction, and every
rounding is an explicit floor or ceiling in the safe direction. Run: python3 -I certify_r4.py

With c = cos(theta'), s = sqrt(1 - c^2) and r = (1 - s)/(2s):
  kappa = (1+r)log2(1+r) - r log2 r   (increasing in r, so increasing in c on [0, 1))
  g(c)  = kappa + (1/2)log2(2(1-c))   (the second term is decreasing in c)
So on a cell [c0, c1], g >= kappa(c0) + (1/2)log2(2(1-c1)). The cells cover c in [0, 1/2], that is 60 <= theta' <= 90
degrees. A cell that fails the test is split in half.
"""
from fractions import Fraction as F
from math import isqrt

B = 160
ONE = 1 << B


def down(x):  # largest multiple of 2^-B that is <= x
    return F((x.numerator << B) // x.denominator, ONE)


def up(x):  # smallest multiple of 2^-B that is >= x
    return F(-((-x.numerator << B) // x.denominator), ONE)


def atanh_bounds(u):
    """Bounds for atanh(u) with 0 <= u <= 1/3, from its series. The upper bound includes the whole tail."""
    assert 0 <= u <= F(1, 3)
    ul, uh = down(u), up(u)
    sl, sh = down(ul * ul), up(uh * uh)
    tl, th, lo, hi = ul, uh, F(0), F(0)
    n = 60
    for k in range(n):
        lo += down(tl / (2 * k + 1))
        hi += up(th / (2 * k + 1))
        tl, th = down(tl * sl), up(th * sh)
    # tail = sum_{k>=n} u^(2k+1)/(2k+1) <= u^(2n+1)/((2n+1)(1-u^2)), and th >= u^(2n+1)
    return lo, hi + up(th / ((2 * n + 1) * (1 - sh)))


L2LO, L2HI = (2 * v for v in atanh_bounds(F(1, 3)))  # ln 2 = 2 atanh(1/3)


def ln_bounds(x):
    """Bounds for ln x, for an exact rational x > 0. The scaling by powers of 2 is exact."""
    assert x > 0
    m = 0
    while x >= 2:
        x /= 2
        m += 1
    while x < 1:
        x *= 2
        m -= 1
    lo, hi = atanh_bounds((x - 1) / (x + 1))  # 1 <= x < 2, so 0 <= u < 1/3
    a, b = (L2LO, L2HI) if m >= 0 else (L2HI, L2LO)
    return 2 * lo + m * a, 2 * hi + m * b


def log2_bounds(x):
    lo, hi = ln_bounds(x)
    return (down(lo / (L2HI if lo >= 0 else L2LO)), up(hi / (L2LO if hi >= 0 else L2HI)))


def sqrt_bounds(x):
    n = (x.numerator << (2 * B)) // x.denominator
    q = isqrt(n)
    lo, hi = F(q, ONE), F(q + 1, ONE)
    assert lo * lo <= x < hi * hi
    return lo, hi


def kappa_at(r):
    """Bounds for kappa as a function of an exact rational r >= 0."""
    if r == 0:
        return F(0), F(0)
    al, ah = log2_bounds(1 + r)
    bl, bh = log2_bounds(r)
    return (1 + r) * al - r * bh, (1 + r) * ah - r * bl


def kappa_c(c):
    """Bounds for kappa at cos(theta) = c."""
    if c == 0:
        return F(0), F(0)
    sl, sh = sqrt_bounds(1 - c * c)
    sh = min(sh, F(1))
    rl, rh = down((1 - sh) / (2 * sh)), up((1 - sl) / (2 * sl))
    return kappa_at(rl)[0], kappa_at(rh)[1]  # kappa is increasing in r


def half_log(c):
    lo, hi = log2_bounds(2 * (1 - c))
    return lo / 2, hi / 2


def show(x):
    return "%d.%012d" % (int(x), int((x - int(x)) * 10**12))  # truncated, for display only


def check(name, ok):
    print(("PASS  " if ok else "FAIL  ") + name)
    assert ok


k60 = kappa_c(F(1, 2))
c = F(454, 1000)
g = kappa_c(c)[0] + half_log(c)[0], kappa_c(c)[1] + half_log(c)[1]
l1321, l13204, l13203 = (log2_bounds(F(n, 10**4)) for n in (13210, 13204, 13203))
print("kappa(60 deg)    in [%s, %s] (truncated)" % tuple(map(show, k60)))
print("g(arccos 0.454)  in [%s, %s] (truncated)" % tuple(map(show, g)))
print("log2 1.321, 1.3204, 1.3203 >= %s, %s, %s (truncated)" % tuple(show(v[0]) for v in (l1321, l13204, l13203)))
check("R3: kappa(60 deg) < log2(1.321)", k60[1] < l1321[0])
check("R4: g(arccos 0.454) < 0.400945 < log2(1.3204)", g[1] < F(400945, 10**6) < l13204[0])
check("R4: g(arccos 0.454) < kappa(60 deg), so the minimum is not at 60 deg", g[1] < k60[0])

target = F(400878, 10**6)
check("0.400878 > log2(1.3203)", target > l13203[1])
stack, cells, covered = [(F(0), F(1, 2))], 0, F(0)
while stack:
    c0, c1 = stack.pop()
    if kappa_c(c0)[0] + half_log(c1)[0] > target:
        cells += 1
        covered += c1 - c0
    else:
        assert c1 - c0 > F(1, 2**30), "cell too small"
        mid = (c0 + c1) / 2
        stack += [(c0, mid), (mid, c1)]
check("kappa* > 0.400878 (%d cells, total width %s)" % (cells, covered), covered == F(1, 2))
