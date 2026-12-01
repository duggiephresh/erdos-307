"""Exact tools for certify_c4.py: outward-rounded logarithms and exact 3x3 rational matrix helpers.
Every bound is an exact Fraction; every rounding is an explicit floor (rd) or
ceiling (ru) onto the dyadic grid 2^-P.
"""
from fractions import Fraction as Fr
from math import isqrt

P = 200
SCALE = 1 << P


def rd(q):
    """Largest multiple of 2^-P that is <= q (exact floor; Fraction denominators are positive)."""
    q = Fr(q)
    return Fr((q.numerator << P) // q.denominator, SCALE)


def ru(q):
    """Smallest multiple of 2^-P that is >= q (exact ceiling)."""
    q = Fr(q)
    return Fr(-((-q.numerator << P) // q.denominator), SCALE)


NTERMS = 70  # z <= 1/3, so the tail after 70 terms is < 3^-141 < 2^-223, below the grid


def atanh_iv(z):
    """[lo, hi] with lo <= atanh(z) <= hi for rational 0 <= z <= 1/3.
    atanh z = sum_{k>=0} z^(2k+1)/(2k+1), all terms >= 0; tail after K terms <= z^(2K+1)/((2K+1)(1-z^2))."""
    z = Fr(z)
    assert 0 <= z <= Fr(1, 3)
    if z == 0:
        return Fr(0), Fr(0)
    z2_lo, z2_hi = rd(z * z), ru(z * z)
    p_lo, p_hi = rd(z), ru(z)          # bounds on z^(2k+1)
    s_lo, s_hi = Fr(0), Fr(0)
    for k in range(NTERMS):
        s_lo += rd(p_lo / (2 * k + 1))
        s_hi += ru(p_hi / (2 * k + 1))
        p_lo, p_hi = rd(p_lo * z2_lo), ru(p_hi * z2_hi)
    # now p_hi >= z^(2K+1) with K = NTERMS
    one_minus_lo = 1 - z2_hi  # lower bound on 1 - z^2 (> 0)
    assert one_minus_lo > 0
    s_hi += ru(p_hi / ((2 * NTERMS + 1) * one_minus_lo))
    return s_lo, s_hi


_a = atanh_iv(Fr(1, 3))
LN2_LO, LN2_HI = 2 * _a[0], 2 * _a[1]   # ln 2 = 2 atanh(1/3)
assert 0 < LN2_LO <= LN2_HI


def log2_iv(x):
    """[lo, hi] with lo <= log2(x) <= hi for rational x > 0."""
    x = Fr(x)
    assert x > 0
    # exact reduction x = 2^m * y, 1 <= y < 2
    m = x.numerator.bit_length() - x.denominator.bit_length()
    y = x / Fr(2) ** m
    while y >= 2:
        y /= 2
        m += 1
    while y < 1:
        y *= 2
        m -= 1
    z = (y - 1) / (y + 1)          # 0 <= z < 1/3, ln y = 2 atanh z >= 0
    t_lo, t_hi = atanh_iv(z)
    return m + rd(2 * t_lo / LN2_HI), m + ru(2 * t_hi / LN2_LO)


def eta_lo(x):
    """Lower bound on -x log2 x for rational 0 <= x <= 1."""
    x = Fr(x)
    assert 0 <= x <= 1
    if x == 0 or x == 1:
        return Fr(0)
    return max(Fr(0), rd(-x * log2_iv(x)[1]))


def eta_hi(x):
    """Upper bound on -x log2 x for rational 0 <= x <= 1."""
    x = Fr(x)
    assert 0 <= x <= 1
    if x == 0 or x == 1:
        return Fr(0)
    return ru(-x * log2_iv(x)[0])


def sqrt_iv(x):
    """[lo, hi] with lo <= sqrt(x) <= hi, rational x >= 0."""
    x = Fr(x)
    assert x >= 0
    n = (x.numerator << (2 * P)) // x.denominator      # floor(x 4^P)
    r = isqrt(n)                                        # r^2 <= x 4^P < (r+1)^2
    lo, hi = Fr(r, SCALE), Fr(r + 1, SCALE)
    assert lo * lo <= x <= hi * hi
    return lo, hi


# ---------------- exact 3x3 rational matrices ----------------

def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def madd(A, B, ca=1, cb=1):
    return [[ca * A[i][j] + cb * B[i][j] for j in range(3)] for i in range(3)]


def mtr(A):
    return A[0][0] + A[1][1] + A[2][2]


def mT(A):
    return [[A[j][i] for j in range(3)] for i in range(3)]


def det3(A):
    return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
            - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))


def inv3(A):
    d = det3(A)
    assert d != 0
    C = [[A[(j + 1) % 3][(i + 1) % 3] * A[(j + 2) % 3][(i + 2) % 3]
          - A[(j + 1) % 3][(i + 2) % 3] * A[(j + 2) % 3][(i + 1) % 3] for j in range(3)] for i in range(3)]
    return [[C[i][j] / d for j in range(3)] for i in range(3)]


def is_pd(A):
    """Exact Sylvester test (A symmetric): all leading principal minors > 0."""
    assert all(A[i][j] == A[j][i] for i in range(3) for j in range(3))
    return A[0][0] > 0 and A[0][0] * A[1][1] - A[0][1] * A[1][0] > 0 and det3(A) > 0


I3 = [[Fr(int(i == j)) for j in range(3)] for i in range(3)]


def cayley(K):
    """Exact rational orthogonal matrix (I - K)(I + K)^{-1} for exact skew-symmetric K."""
    assert all(K[i][j] == -K[j][i] for i in range(3) for j in range(3))
    Q = mmul(madd(I3, K, 1, -1), inv3(madd(I3, K)))
    assert mmul(mT(Q), Q) == I3
    return Q
