#!/usr/bin/env python3
"""Referee checks for Lemma S2, Theorems R2, R3 and the new R4. Standard library, one thread.
Written from the formulas; imports nothing from Referee 3's scripts.
1. RIGOROUS: interval arithmetic on decimals, each endpoint rounded outward; own log series.
2. EXACT: S2 on analogue solutions (u + s_P)(w + s_Q) = e. (R3's inequality there uses floats.)
3. EXACT: abstract R2/R3 example from the extended ternary Golay code.
4. FLOAT sanity check: finite bound of Proposition K against known kissing configurations.
"""
from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, log, prod, sqrt
import heapq

# ---------------------------------------------------------------- 1. intervals
P = 40
FL, CE = Context(prec=P, rounding=ROUND_FLOOR), Context(prec=P, rounding=ROUND_CEILING)


class I:
    def __init__(s, lo, hi=None):
        s.lo, s.hi = D(lo), D(lo if hi is None else hi)
        assert s.lo <= s.hi

    def __add__(s, o):
        return I(FL.add(s.lo, o.lo), CE.add(s.hi, o.hi))

    def __sub__(s, o):
        return I(FL.subtract(s.lo, o.hi), CE.subtract(s.hi, o.lo))

    def __mul__(s, o):
        c = [(a, b) for a in (s.lo, s.hi) for b in (o.lo, o.hi)]
        return I(min(FL.multiply(a, b) for a, b in c), max(CE.multiply(a, b) for a, b in c))

    def __truediv__(s, o):
        assert o.lo > 0
        c = [(a, b) for a in (s.lo, s.hi) for b in (o.lo, o.hi)]
        return I(min(FL.divide(a, b) for a, b in c), max(CE.divide(a, b) for a, b in c))


ONE, TWO = I(1), I(2)


def sqrt_up(x):
    r = x.sqrt(CE)
    while CE.multiply(r, r) < x or FL.multiply(r, r) < x:      # r*r >= x is verified
        r = CE.next_plus(r)
    return r


def sqrt_dn(x):
    r = x.sqrt(FL)
    while CE.multiply(r, r) > x:                               # r*r <= x is verified
        r = FL.next_minus(r)
    return r


def isqrt_(x):
    return I(sqrt_dn(max(D(0), x.lo)), sqrt_up(max(D(0), x.hi)))


def atanh2(d):
    """2*atanh((d-1)/(d+1)) = ln d for an interval d near [1,2]."""
    z = (d - ONE) / (d + ONE)
    z2, pw, tot = z * z, z, I(0)
    K = 40
    for j in range(K):
        tot = tot + pw / I(2 * j + 1)
        pw = pw * z2
    m = max(abs(pw.lo), abs(pw.hi))                            # bounds |z|^(2K+1)
    assert max(abs(z.lo), abs(z.hi)) < D("0.34")               # so 1/(1-z^2) < 1.2
    t = CE.multiply(m, D(2))
    tot = tot + I(-t, t)
    return tot * TWO


LN2 = atanh2(TWO)


def log2_pt(x):
    d, k = I(x), 0
    while d.lo < 1:
        d, k = d * TWO, k - 1
    while d.hi > 2:
        d, k = d / TWO, k + 1
    return atanh2(d) / LN2 + I(k)


def log2_(x):
    return I(log2_pt(x.lo).lo, log2_pt(x.hi).hi)


def h_pt(x):
    if x == 0:
        return I(0)
    a = I(x)
    b = ONE - a
    return I(0) - a * log2_(a) - b * log2_(b)


def delta_lo_hi(a):
    a = I(a)
    b = ONE - a
    v = (a * a * b) / (b * b + a * a)
    r = isqrt_(ONE - I(4) * v)
    d = (ONE - r) / TWO
    return max(D(0), d.lo), min(D("0.5"), d.hi)


def certify_c2():
    target = log2_pt(D("1.358")).lo
    print("1. log2(1.358) >=", str(target)[:16])
    cache = {}

    def parts(a):
        if a not in cache:
            lo, hi = delta_lo_hi(a)
            H = h_pt(a)
            cache[a] = (H.lo, H.hi, h_pt(lo).lo, h_pt(hi).hi)
        return cache[a]

    def ub(a0, a1):                                            # h and delta_2 are nondecreasing
        return CE.subtract(parts(a1)[1], parts(a0)[2])

    stop = D("0.44135")
    heap = [(-ub(D(0), D("0.5")), D(0), D("0.5"))]             # one starting cell: all of [0, 1/2]
    while -heap[0][0] >= stop:
        _, a0, a1 = heapq.heappop(heap)
        mid = (a0 + a1) / 2                                    # exact: dyadic, far fewer than 28 digits
        assert mid + mid == a0 + a1
        for x, y in ((a0, mid), (mid, a1)):
            heapq.heappush(heap, (-ub(x, y), x, y))
    cells = sorted((a, b) for _, a, b in heap)
    cover = cells[0][0] == 0 and cells[-1][1] == D("0.5") and all(p[1] == q[0] for p, q in zip(cells, cells[1:]))
    up = -heap[0][0]
    low, al = max((FL.subtract(v[0], v[3]), a) for a, v in cache.items())
    print("   cells: %d, they cover [0,1/2] with no gaps: %s, narrowest %s"
          % (len(cells), cover, min(b - a for a, b in cells)))
    print("   %s <= c2 (at a=%s) and c2 <= %s" % (str(low)[:12], al, str(up)[:12]))
    print("   0.4413 < c2:", low > D("0.4413"), "  c2 < log2(1.358):", up < target)


def kappa_from_s(s):
    """kappa = p log2 p - q log2 q, with p = (1+s)/(2s) and q = (1-s)/(2s)."""
    p, q = (ONE + s) / (TWO * s), (ONE - s) / (TWO * s)
    return p * log2_(p) - q * log2_(q)


def certify_kappa():
    k60 = kappa_from_s(isqrt_(I(3)) / TWO)
    t = log2_pt(D("1.321"))
    print("   kappa(60) in [%s, %s] < log2(1.321) = %s...: %s"
          % (str(k60.lo)[:16], str(k60.hi)[:16], str(t.lo)[:12], k60.hi < t.lo))
    c = I("0.454")                                             # cos of theta', which is about 63 degrees
    s = isqrt_(ONE - c * c)
    e = kappa_from_s(s) + log2_(TWO * (ONE - c)) / TWO          # kappa + log2(2 sin(theta'/2))
    print("   R4 at cos(theta') = 0.454: exponent in [%s, %s]" % (str(e.lo)[:16], str(e.hi)[:16]))
    for b in ("1.3205", "1.3204", "1.3203"):
        t = log2_pt(D(b))
        print("   R4 exponent < log2(%s) = %s...: %s" % (b, str(t.lo)[:12], e.hi < t.lo))


# ---------------------------------------------------------------- 2. analogue solutions
def primes_to(n):
    s = bytearray([1]) * (n + 1)
    s[:2] = b"\0\0"
    for i in range(2, int(n ** .5) + 1):
        if s[i]:
            s[i * i::i] = bytes(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if s[i]]


def analogue():
    small = primes_to(47)
    trial = primes_to(30000)

    def fac(n):                                                # squarefree factorisation, or None
        r = []
        for p in trial:
            if p * p > n:
                break
            if n % p == 0:
                n //= p
                if n % p == 0:
                    return None
                r.append(p)
        if n > 1:
            assert n < 30000 ** 2                              # so n really is prime
            r.append(n)
        return frozenset(r)

    R = range(-4, 5)
    sols = {}
    for k in range(6):
        for Q in combinations(small, k):
            m = prod(Q)
            A0 = sum(m // q for q in Q)
            for w in R:
                num = w * m + A0
                if num == 0:
                    continue
                Pset = fac(abs(num))
                if Pset is None:
                    continue
                mp = prod(Pset)
                B0 = sum(mp // p for p in Pset)
                for u in R:
                    n2 = u * mp + B0
                    if abs(n2) == m:
                        e = F(n2, mp) * F(num, m)
                        assert abs(e) == 1 and not (Pset & set(Q))
                        sols.setdefault((u, w, int(e)), set()).add((Pset, frozenset(Q)))
    st = dict(sols=sum(map(len, sols.values())), cmp=0, K=0, K2=0, JK=0, cross=0, bothcross=0, notdet=0,
              bad_div=0, bad_val=0, bad_size=0, bad_geom=0, eq=0)
    recips, all_primes = {}, trial

    def X(y):
        if y not in recips:
            recips[y] = sum((F(1, p) for p in all_primes if p <= y), F(0))
        return recips[y]

    for (u, w, e), S in sols.items():
        S = sorted(S, key=lambda t: (sorted(t[0]), sorted(t[1])))
        for (P0, Q0), (P1, Q1) in combinations(S, 2):
            for a, b, a1, b1 in ((P0, Q0, P1, Q1), (Q0, P0, Q1, P1)):
                st["cmp"] += 1
                Dd, K, J = a ^ a1, b & b1, a & a1
                if not Dd:
                    st["notdet"] += 1
                    continue
                c = prod(Dd) * (sum((F(1, p) for p in a), F(0)) - sum((F(1, p) for p in a1), F(0)))
                MK = prod(K)
                st["K"] += bool(K)
                st["K2"] += 2 in K
                st["JK"] += bool(K) and bool(J)
                st["cross"] += bool(a & b1) or bool(b & a1)
                st["bothcross"] += bool(a & b1) and bool(b & a1)
                st["bad_div"] += c == 0 or c.denominator != 1 or c % (MK * MK) != 0
                for q in K:                                    # check each prime q of K on its own
                    x, v = abs(c.numerator), 0
                    while x and x % q == 0:
                        x, v = x // q, v + 1
                    st["bad_val"] += v < 2
                st["eq"] += bool(K) and abs(c) == MK * MK
                y = max(a | b | a1 | b1)
                if y <= 30000:
                    Xy = X(y)
                    st["bad_size"] += not (MK * MK <= abs(c) < Xy * prod(Dd)
                                           and (prod(J) * MK) ** 2 < Xy * prod(a) * prod(a1))
                    th = lambda T: sum(log(p) for p in T)
                    bound = max(abs(u), abs(w)) + float(Xy)    # bounds both |u + s_P| and |w + s_Q|
                    inner = th(a & a1) + th(b & b1) - th(a & b1) - th(b & a1)
                    n0, n1 = th(a | b), th(a1 | b1)
                    st["bad_geom"] += not (inner < (n0 + n1) / 4 + (log(float(Xy)) + log(bound)) / 2 + 1e-9)
                else:
                    st["big_y"] = st.get("big_y", 0) + 1
    print("2. analogue (u+s_P)(w+s_Q)=+-1, |u|,|w| <= 4, Q within primes <= 47, |Q| <= 5:")
    print("   " + ", ".join("%s=%d" % kv for kv in st.items()))


# ---------------------------------------------------------------- 3. abstract example
def finite_plotkin(n, k):
    """Finite form of R2, Steps 2-3 (the factor-2 condition), |P|=|Q|=k. Returns the best bound."""
    best = None
    N0 = n - 2 * k
    for p, q, z in product(range(k + 1), range(k + 1), range(N0 + 1)):
        c = p + q + z
        cells = [(s, x, g) for s, x, g in ((c, p, q), (n - c, k - p, k - q)) if s]
        up = sum(F(2 * x * (s - x), s) for s, x, g in cells)
        lo = sum(F(2 * g * g, s) for s, x, g in cells)
        if lo > up:                                            # m*up >= m*lo - 2k
            m = F(2 * k) / (lo - up)
            b = F(m.numerator // m.denominator) * comb(n, c) / (comb(k, p) * comb(k, q) * comb(N0, z))
            if best is None or b < best:
                best = b
    return best


def golay():
    # Extended ternary Golay code [I | B], self-dual, minimum weight 6 (both checked below).
    B = [(0, 1, 1, 1, 1, 1), (1, 0, 1, 2, 2, 1), (1, 1, 0, 1, 2, 2),
         (1, 2, 1, 0, 1, 2), (1, 2, 2, 1, 0, 1), (1, 1, 2, 2, 1, 0)]
    G = [tuple(int(i == j) for j in range(6)) + B[i] for i in range(6)]
    words = set()
    for co in product(range(3), repeat=6):
        words.add(tuple(sum(c * g[i] for c, g in zip(co, G)) % 3 for i in range(12)))
    wts = {}
    for w in words:
        k = sum(x != 0 for x in w)
        wts[k] = wts.get(k, 0) + 1
    V = [tuple(-1 if x == 2 else x for x in w) for w in words if sum(x != 0 for x in w) == 6]
    mx = max(sum(a * b for a, b in zip(x, y)) for x, y in combinations(V, 2))
    bal = [x for x in V if sum(x) == 0]
    bad = 0
    for x, y in combinations(bal, 2):
        J = sum(a == b == 1 for a, b in zip(x, y))
        K = sum(a == b == -1 for a, b in zip(x, y))
        d = 6 - 2 * J
        bad += d < 2 * K or (6 - 2 * K) < 2 * J
    print("3. extended ternary Golay: weights", dict(sorted(wts.items())))
    print("   weight-6 words: %d, largest inner product %d (R3's abstract limit is 3)" % (len(V), mx))
    b = finite_plotkin(12, 3)
    print("   with |P|=|Q|=3: %d words, violations of |P^P'| >= 2|Q&Q'| in either direction: %d, finite R2 bound: %s"
          % (len(bal), bad, b and float(b)))
    print("   Prop. K bound for dimension 12 at 60 degrees: %.0f" % prop_K(12, .5))


# ---------------------------------------------------------------- 4. finite Proposition K
def top_zero(n, k):
    """Largest zero of q_{k+1}, found by Sturm bisection on the (k+1)x(k+1) Jacobi matrix (floats)."""
    b2 = [j * (j + n - 3) / ((2 * j + n - 2) * (2 * j + n - 4)) for j in range(1, k + 1)]
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        d, ok = mid, True
        for b in b2:
            if d <= 0:
                ok = False
                break
            d = mid - b / d
        if ok and d > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def prop_K(n, s):
    best = float("inf")
    for k in range(1, 4 * n + 10):
        lam = top_zero(n, k)
        if lam > s + 1e-9:
            best = min(best, (1 - s) / (lam - s) * (comb(n + k - 1, k) + comb(n + k - 2, k - 1)))
    return best


def kissing():
    known = {4: 24, 5: 40, 6: 72, 7: 126, 8: 240, 16: 4320, 24: 196560}
    r = {n: (K, round(prop_K(n, .5))) for n, K in known.items()}
    print("4. n: (known kissing configuration, Prop. K bound):", r)
    print("   none is larger than its bound:", all(a <= b for a, b in r.values()))


if __name__ == "__main__":
    certify_c2()
    certify_kappa()
    analogue()
    golay()
    kissing()
