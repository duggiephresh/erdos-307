"""Certificate for the constants of Theorems R5 and R6 (NOTE.md, section 5.7; the output calls them C1 and C2).

Everything certified uses integers and Fractions. A real number is enclosed by integers lo, hi meaning
lo/ONE <= value <= hi/ONE. Every inexact step calls fdiv (floor) or cdiv (ceiling) explicitly.
Natural logs are used throughout, so no division by ln 2 is ever made.
Floats appear only in suggest(), which proposes gamma. A bad suggestion can only make a cell fail.

With xi(x) = -x ln x, for cell [a0,a1] and rational 0 <= g < a0/2:
  ln2 * exponent(a) = xi(1-2g) + 2 xi(a) - 2 xi(a-g) + 2(1-2g) * h(B),   h = entropy in nats.
Entropy part: ln2*(H3 - 2a h2(g/a)) = 2xi(g)+xi(1-2g) - 2(xi(g)+xi(a-g)-xi(a)), so the xi(g) terms cancel.
Its a-derivative is 2 ln((a-g)/a) <= 0, so a0 gives its maximum over the cell.
G increases in alpha (<= 1/2) and decreases in delta, so alpha' = (a1-g)/(1-2g) and delta' = a0/(1-2g) give its maximum.
G = 0 when u <= 0 or the radicand is negative (Lemma J+ in NOTE.md).
Run: nice python3 -I -B certify_c2.py   (writes cells_128980.json and cells_128978.json next to this file)
"""
from fractions import Fraction as Fr
from math import isqrt
import math, json, sys, os

P = 140
ONE = 1 << P
HERE = os.path.dirname(os.path.abspath(__file__))


def fdiv(a, b):
    assert b > 0
    return a // b


def cdiv(a, b):
    assert b > 0
    return -((-a) // b)


def atanh2(u):
    """enclosure of 2*atanh(u), rational 0 <= u <= 1/5"""
    assert 0 <= u <= Fr(1, 5)
    p, q = u.numerator, u.denominator
    ul, uh = fdiv(p * ONE, q), cdiv(p * ONE, q)
    sql, sqh = fdiv(ul * ul, ONE), cdiv(uh * uh, ONE)
    pl, ph, sl, sh = ul, uh, 0, 0
    K = 40
    for k in range(K):
        sl += fdiv(pl, 2 * k + 1)
        sh += cdiv(ph, 2 * k + 1)
        pl = fdiv(pl * sql, ONE)
        ph = cdiv(ph * sqh, ONE)
    # 0 <= tail <= u^(2K+1)/((2K+1)(1-u^2)), with 1/(1-u^2) <= 25/24 as u <= 1/5
    sh += cdiv(ph * 25, 24 * (2 * K + 1))
    return 2 * sl, 2 * sh


_a, _b = atanh2(Fr(1, 7)), atanh2(Fr(1, 17))  # ln2 = 2 ln(4/3) + ln(9/8)
assert Fr(4, 3) ** 2 * Fr(9, 8) == 2
LN2 = (2 * _a[0] + _b[0], 2 * _a[1] + _b[1])


def ln(x):
    """enclosure of ln(x), rational x > 0"""
    assert x > 0
    m, r = 0, x
    while r > Fr(3, 2):
        r /= 2
        m += 1
    while r < Fr(3, 4):
        r *= 2
        m -= 1
    u = (r - 1) / (r + 1)  # exact, |u| <= 1/5
    if u >= 0:
        lo, hi = atanh2(u)
    else:
        l, h = atanh2(-u)
        lo, hi = -h, -l
    if m >= 0:
        return lo + m * LN2[0], hi + m * LN2[1]
    return lo + m * LN2[1], hi + m * LN2[0]


def xi(x):
    """enclosure of -x ln x, rational 0 <= x <= 1"""
    assert 0 <= x <= 1
    if x == 0 or x == 1:
        return 0, 0
    lo, hi = ln(x)
    p, q = x.numerator, x.denominator
    return fdiv(p * (-hi), q), cdiv(p * (-lo), q)


def sqrt_up(x):
    """rational r >= sqrt(x), denominator 2^80"""
    assert x >= 0
    S = 1 << 80
    c = cdiv(x.numerator * S * S, x.denominator)
    r = isqrt(c)
    if r * r < c:
        r += 1
    r = Fr(r, S)
    assert r * r >= x
    return r


def sqrt_dn(x):
    assert x >= 0
    S = 1 << 80
    r = Fr(isqrt(fdiv(x.numerator * S * S, x.denominator)), S)
    assert r * r <= x
    return r


def G_up(al, de):
    """integer upper bound of ONE*ln2*G(al,de)"""
    assert 0 < al <= Fr(1, 2) and 0 < de <= 1
    rad = 4 * al * (1 - al) - de * (2 - de)  # exact
    if rad < 0:
        return 0
    u = sqrt_up(rad) - de
    if u <= 0:
        return 0
    assert u < 1
    B = (1 - sqrt_dn(1 - u * u)) / 2  # rational upper bound of B; the other steps are exact
    assert 0 <= B <= Fr(1, 2)
    return xi(B)[1] + xi(1 - B)[1]


def cell_up(a0, a1, g):
    assert 0 < a0 < a1 <= Fr(1, 2) and 0 <= g < a0 / 2
    rem = 1 - 2 * g
    cost = xi(rem)[1] + 2 * xi(a0)[1] - 2 * xi(a0 - g)[0]
    al, de = (a1 - g) / rem, a0 / rem
    f = 2 * rem
    return cost + cdiv(f.numerator * G_up(al, de), f.denominator)


def suggest(a0, a1):
    am = (a0 + a1) / 2

    def val(g):
        rem = 1 - 2 * g
        X = lambda t: -t * math.log(t) if t > 0 else 0.0
        c = X(rem) + 2 * X(am) - 2 * X(am - g)
        al, de = (am - g) / rem, am / rem
        rad = 4 * al * (1 - al) - de * (2 - de)
        u = math.sqrt(rad) - de if rad > 0 else 0.0
        if u <= 0:
            return c
        B = (1 - math.sqrt(1 - u * u)) / 2
        return c + 2 * rem * (X(B) + X(1 - B))

    best = min(range(0, 400), key=lambda i: val(am * 0.49 * i / 400))
    return Fr(int(am * 0.49 * best / 400 * 100000), 100000)


def dec(num, up, places=12):
    """num/ONE/ln2 (bits) as a decimal string, rounded up or down; for printing only"""
    T = 10 ** places
    v = cdiv(num * T, LN2[0]) if up else fdiv(num * T, LN2[1])
    return f"{v // T}.{v % T:0{places}d}"


def build(target, path):
    """Split [1/100, 1/2] until each cell passes; cells are stored as exact integers."""
    D = 10 ** 3 * 2 ** 20
    T = ln(target)[0]
    cells = []
    todo = [(i * 2 ** 20, (i + 1) * 2 ** 20) for i in range(10, 500)]
    while todo:
        p, q = todo.pop()
        a0, a1 = Fr(p, D), Fr(q, D)
        g = suggest(float(a0), float(a1))
        if not g < a0 / 2:
            g = Fr(0)
        if cell_up(a0, a1, g) < T:
            cells.append([p, q, g.numerator, g.denominator])
        else:
            if q - p <= 64 or (q - p) % 2:
                print("   FAILED: no certificate near a =", float(a0))
                return False
            todo += [(p, (p + q) // 2), ((p + q) // 2, q)]
    cells.sort()
    json.dump({"D": D, "target": [target.numerator, target.denominator], "cells": cells}, open(path, "w"))
    return True


def verify(path):
    """Reload the cells. Check exact coverage, then every cell again. No floats are used here."""
    o = json.load(open(path))
    D, cells = o["D"], o["cells"]
    t = Fr(*o["target"])
    T = ln(t)[0]
    assert Fr(cells[0][0], D) == Fr(1, 100) and Fr(cells[-1][1], D) == Fr(1, 2)
    for x, y in zip(cells, cells[1:]):
        assert x[1] == y[0]
    worst, wc, edge, gz, zero = -1, None, 0, 0, 0
    for p, q, gn, gd in cells:
        a0, a1, g = Fr(p, D), Fr(q, D), Fr(gn, gd)
        v = cell_up(a0, a1, g)
        assert v < T
        rem = 1 - 2 * g
        zero += G_up((a1 - g) / rem, a0 / rem) == 0
        E = lambda a: a / 2 - a * a - g + g * g + a * g  # sign of alpha'(1-alpha') - delta'_J; concave in a
        edge += min(E(a0), E(a1)) <= 0
        gz += (g == 0)
        if v > worst:
            worst, wc = v, (a0, a1, g)
    print(f"   coverage [1/100, 1/2] is exact: {len(cells)} adjoining cells ({gz} with gamma=0)")
    print(f"   cells that reach or pass the edge of Prop J part 2 (Lemma J+ used): {edge}; cells with G bounded by 0: {zero}")
    print(f"   max certified exponent <= {dec(worst, True)} < log2({t}) (>= {dec(T, False)})")
    print(f"   worst cell: a in [{float(wc[0]):.8f}, {float(wc[1]):.8f}], gamma = {wc[2]}")


if __name__ == "__main__":
    print("ln2 enclosure width (units of 2^-%d): %d" % (P, LN2[1] - LN2[0]))
    h = [xi(Fr(1, 100))[1] + xi(Fr(99, 100))[1]]
    small = 2 * h[0]
    print("small weights: 2 h2(1/100) <=", dec(small, True))
    assert small < ln(Fr(12898, 10000))[0]

    print("C1")
    # u <= 1/3 for all alpha, as (alpha+1/3)^2 - (2 alpha - 3 alpha^2) = (2 alpha - 1/3)^2. Checked as polynomials:
    assert [Fr(1, 9), Fr(2, 3) - 2, 1 + 3] == [Fr(1, 9), Fr(-4, 3), 4]
    Bhi = (1 - sqrt_dn(Fr(8, 9))) / 2
    Blo = (1 - sqrt_up(Fr(8, 9))) / 2
    hi = 2 * (xi(Bhi)[1] + xi(1 - Bhi)[1])
    lo = 2 * (xi(Blo)[0] + xi(1 - Blo)[0])
    print("   2 h2(1/2 - sqrt2/3) in [", dec(lo, False, 20), ",", dec(hi, True, 20), "]")
    assert hi < ln(Fr(129648, 100000))[0]
    assert lo > ln(Fr(129647, 100000))[1]
    assert hi < ln(Fr(12964776, 10000000))[0]
    print("   certified: log2(1.29647) < optimum < log2(1.2964776) < log2(1.29648) >=", dec(ln(Fr(129648, 100000))[0], False))

    for name, t in [("C2 target 1.2898", Fr(12898, 10000)), ("C2 extra target 1.28978", Fr(128978, 100000))]:
        print(name)
        path = os.path.join(HERE, "cells_%d.json" % (t * 100000))
        if build(t, path):
            verify(path)
    print("DONE")
