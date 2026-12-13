"""Exact computations for NOTE-4.md (Python 3.8+, standard library only).

Run: python3 -I exact_checks.py > exact_checks.out   (seconds)
Every block prints the section of NOTE-4 it supports. All arithmetic is exact (integers, fractions).
"""
import sys
from fractions import Fraction as Fr
from itertools import product
from math import gcd, isqrt, prod

sys.setrecursionlimit(10000)


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)


def MA(S):
    m = prod(S)
    return m, sum(m // s for s in S)


# ---------------------------------------------------------------- 2.5 the exact determinant line
def determinant_line():
    print('[2.5] exact determinant line m n - a b = d: one integral hit per d consecutive steps')
    frames = [(3, 1), (10, 7), (7, 4)]
    cases = 0
    for m, a in frames:
        for d in range(1, 60):
            if gcd(d, m * a) != 1:
                continue
            # base solution: m n0 = d (mod a)
            n0 = next(nn for nn in range(1, a + 1) if (m * nn - d) % a == 0)
            b0 = (m * n0 - d) // a
            k0 = 0
            while b0 + m * k0 <= 0:
                k0 += 1
            for start in (k0, k0 + 7 * d + 3):  # two windows of d consecutive k
                live = hits = 0
                for k in range(start, start + d):
                    n, b = n0 + a * k, b0 + m * k
                    assert m * n - a * b == d and n > 0 and b > 0
                    if gcd(n, d) != 1:
                        continue
                    live += 1
                    one = (m * m + a * n) % d == 0
                    two = (m * b + n * n) % d == 0
                    assert one == two  # equivalence of the two divisibilities for live points
                    hits += one
                assert live == phi(d) and hits == 1, (m, a, d, live, hits)
                cases += 1
    print('  frames (m, a) =', frames, '; d < 60 coprime to ma; windows checked:', cases, '; violations: 0')


# ---------------------------------------------------------------- 2.3 second derivative
def second_derivative(LIM=300000):
    print('[2.4] squarefree M < %d with N = M\' > 1 squarefree, gcd(M, N) = 1, and M | M\'\''
          ' (M prime is excluded: then M\' = 1 and M\'\' = 0)' % LIM)
    top = 2 * LIM
    spf = list(range(top + 1))
    for i in range(2, isqrt(top) + 1):
        if spf[i] == i:
            for k in range(i * i, top + 1, i):
                if spf[k] == k:
                    spf[k] = i

    def sqfree_primes(n):
        ps = []
        while n > 1:
            p = spf[n]
            n //= p
            if n % p == 0:
                return None
            ps.append(p)
        return ps

    eligible = divisible = 0
    for Mv in range(2, LIM):
        PM = sqfree_primes(Mv)
        if PM is None:
            continue
        Nv = sum(Mv // p for p in PM)
        if Nv > top or Nv < 2 or gcd(Mv, Nv) != 1:
            continue
        PN = sqfree_primes(Nv)
        if PN is None:
            continue
        eligible += 1
        Npr = sum(Nv // qq for qq in PN)
        if Npr % Mv == 0:
            divisible += 1
            print('  M | M\'\':', Mv, Nv, Npr)
    print('  eligible M (M\' > 1):', eligible, '; with M | M\'\':', divisible)
    # the bound H_q^2 < q + 1 used in the lemma (H_q = sum of 1/l over primes l <= q), and the cited form
    # H_q < log log q + 0.2615 + 1/log^2 q (Rosser-Schoenfeld, stated there for q >= 286), for all primes 3 <= q <= 10^5
    from math import log
    H, worst, bad = 0.5, 0.0, 0
    for qq in range(3, 10 ** 5 + 1, 2):
        if spf[qq] != qq:
            continue
        H += 1 / qq
        worst = max(worst, H * H / (qq + 1))
        bad += not (H < log(log(qq)) + 0.2615 + 1 / log(qq) ** 2 and H * H < qq + 1 and H <= 0.5 + 0.5 * log(qq))
    print('  primes 3 <= q <= 10^5: H_q < log log q + 0.2615 + 1/log^2 q, H_q <= 1/2 + (log q)/2 and H_q^2 < q + 1 fail'
          ' for %d q; max H_q^2/(q + 1) = %.3f' % (bad, worst))
    assert bad == 0


# ---------------------------------------------------------------- 3.4 data (no claim is made in 3.4)
def witnesses():
    print('[3.4] data only: two configurations with E_P = A - N - jM = 0 and E_Q = B - M + jN != 0 (not gates)')
    for P, Q, jj in (([2, 2003], [5, 401], 0), ([2, 3, 5, 59], [89], 1)):
        Mv, Av = MA(P)
        Nv, Bv = MA(Q)
        assert Av == Nv + jj * Mv
        print('  P =', P, 'Q =', Q, ': M\' =', Av, '= N + %d*M;' % jj, 'E_Q = N\' - (M - jN) =', Bv - (Mv - jj * Nv))


def slice_example():
    print('[8] a transverse integral hit with a prime gap (one closer is 1, so it is not a #307 solution)')
    P, Q, pp, qq = [3, 11], [5], 331, 1559
    Mv, Av = MA(P)
    Nv, Bv = MA(Q)
    Dv = Mv * Nv - Av * Bv
    m_, n_ = Mv * pp, Nv * qq
    a_, b_ = Av * pp + Mv, Bv * qq + Nv
    d = m_ * n_ - a_ * b_
    xx, yy = Fr(m_ * b_ + n_ * n_, d), Fr(m_ * m_ + a_ * n_, d)
    assert is_prime(d) and gcd(d, m_ * n_) == 1 and (xx, yy) == (1, 2)
    print('  parent D =', Dv, '; child (m, n, a, b) =', (m_, n_, a_, b_), '; d =', d, '(prime); closers', xx, yy)


# ---------------------------------------------------------------- 3.2 bilinear congruences
def bilinear_maxima():
    print('[3.2] max #solutions of c xy + f x + g y + h = 0 mod L over primitive coefficients, vs B(L)')
    for L in (3, 4, 5, 8, 9):
        primes = [p for p in range(2, L + 1) if L % p == 0 and is_prime(p)]
        best = 0
        for cc, f, g, hh in product(range(L), repeat=4):
            if any(cc % p == 0 and f % p == 0 and g % p == 0 and hh % p == 0 for p in primes):
                continue
            cnt = sum(1 for xx in range(L) for yy in range(L) if (cc * xx * yy + f * xx + g * yy + hh) % L == 0)
            best = max(best, cnt)
        BL = Fr(sum(gcd(xx, L) for xx in range(L)))
        print('  L = %d: max %d, B(L) = %s' % (L, best, BL))
        assert best == BL


# ---------------------------------------------------------------- 3.1 three same-side primes
def three_same_side():
    print('[3.1] max over S and unit T of #{(a, b, c) units: a + b + c = S, abc = T} mod d')
    expect = {5: 6, 7: 9, 25: 40, 27: 54, 49: 70, 125: 225}
    for d, e in expect.items():
        U = [k for k in range(d) if gcd(k, d) == 1]
        cnt = {}
        for a_ in U:
            for b_ in U:
                ab = a_ * b_
                for c_ in U:
                    key = ((a_ + b_ + c_) % d, ab * c_ % d)
                    cnt[key] = cnt.get(key, 0) + 1
        best = max(cnt.values())
        # the proved bound d * prod_{l != 3} (e + 5) * prod_{l = 3} (4e + 14)/3 over l^e || d
        bound, dd, l = Fr(d), d, 2
        while dd > 1:
            if dd % l == 0:
                ex = 0
                while dd % l == 0:
                    dd //= l
                    ex += 1
                bound *= Fr(4 * ex + 14, 3) if l == 3 else ex + 5
            l += 1
        print('  d = %d: max %d (expected %d); proved bound d*prod c_l(e) = %s' % (d, best, e, bound))
        assert best == e and best <= bound


# ---------------------------------------------------------------- 3.3 the 2+1 family at 11^6
def ramified_family():
    print('[3.3] the 2+1 family mod d = 11^6')
    d = 11 ** 6
    s, t, h = 296063, 1378416, 590921

    def F(T):
        return (1 - s * T) ** 2 + 4 * h * T ** 3 * (T - t)
    # derivatives at T = 1 by exact expansion of F(1 + e) in e
    coeff = [0] * 5
    # F(1+e) as a polynomial in e: compute by evaluating at 5 points and solving is messy; expand directly
    # (1 - s - s e)^2 + 4h (1+e)^3 (1 + e - t)
    c0 = 1 - s
    poly = {0: c0 * c0, 1: -2 * c0 * s, 2: s * s}
    for i, bi in enumerate((1, 3, 3, 1)):          # (1+e)^3
        for jdx, cj in ((0, 1 - t), (1, 1)):        # (1 - t + e)
            poly[i + jdx] = poly.get(i + jdx, 0) + 4 * h * bi * cj
    for i in range(5):
        coeff[i] = poly.get(i, 0)

    def v11(n):
        if n == 0:
            return 99
        k = 0
        while n % 11 == 0:
            n //= 11
            k += 1
        return k
    print('  11-adic valuations of the Taylor coefficients of F at T = 1 (orders 0..4):', [v11(cc) for cc in coeff])
    assert all(v11(cc) >= 6 for cc in coeff[:3]) and v11(coeff[3]) == 0
    assert (s % 11, t % 11, h % 11) == (9, 6, 1)
    # exact count of admissible unit triples (x, y, z) mod d: x + y = 1/T - s, xy = -hT(T - t), z = T - t
    total, close = count_2plus1(11, 6, s, t, h)
    print('  admissible ordered triples: %d; d^(7/6) = 11^7 = %d; ratio to d = %s' % (total, 11 ** 7, Fr(total, d)))
    print('  of these, with x = y mod 11^3: %d; with x != y mod 11^3: %d' % (close, total - close))
    assert total == 20292426 and close == 19488502 and total >= 11 ** 7
    # the same family at p = 13: q a root of 3q^2 + 6q - 1 mod 13^6, h = 1/(4q), s = (1 + 3q)/(2q), t = 3 + q
    p, e = 13, 6
    d13 = p ** e
    q0 = [r for r in range(p) if (3 * r * r + 6 * r - 1) % p == 0][0]
    qv = q0
    for k in range(1, e):                       # Hensel lift (the root is simple: 6q + 6 is a unit mod 13)
        m = p ** (k + 1)
        f, fp = 3 * qv * qv + 6 * qv - 1, 6 * qv + 6
        qv = (qv - f * pow(fp, -1, m)) % m
    assert (3 * qv * qv + 6 * qv - 1) % d13 == 0
    h13 = pow(4 * qv, -1, d13)
    s13 = (1 + 3 * qv) * pow(2 * qv, -1, d13) % d13
    t13 = (3 + qv) % d13
    total13, _ = count_2plus1(p, e, s13, t13, h13)
    print('  family at d = 13^6 (q = %d): admissible ordered triples %d; 13^7 = %d' % (qv, total13, 13 ** 7))
    assert total13 >= 13 ** 7


def count_2plus1(p, e, s, t, h):
    """Admissible unit triples (x, y, z) mod p^e (p odd): x + y = 1/T - s, xy = -hT(T - t), z = T - t.
    Returns (total, number with x = y mod p^ceil(e/2))."""
    d = p ** e
    roots = [0] * d
    for w in range(d):
        roots[w * w % d] += 1
    total = close = 0
    for T in range(d):
        if T % p == 0 or (T - t) % p == 0:
            continue
        sig = (pow(T, -1, d) - s) % d
        pi = (-h * T * (T - t)) % d
        disc = (sig * sig - 4 * pi) % d
        total += roots[disc]                    # 2 is a unit: x = (sig + w)/2 is fixed by the square root w
        if disc == 0:
            close += roots[0]                   # then w = 0 mod p^ceil(e/2), i.e. x = y mod p^ceil(e/2)
    return total, close


# ---------------------------------------------------------------- 7 deletion walk
def deletion_law():
    print('[7] E_k = mean of chi(s_k^2 - 4) after k deletions with uniform nonzero steps, from chi(s_0^2 - 4) = 1')
    for l in (5, 7, 11, 13):
        chi = [0] + [1 if pow(v, (l - 1) // 2, l) == 1 else -1 for v in range(1, l)]
        f = [chi[(v * v - 4) % l] for v in range(l)]
        starts = [v for v in range(l) if f[v] == 1]
        for s0 in starts:
            dist = [Fr(0)] * l
            dist[s0] = Fr(1)
            for k in range(0, 7):
                Ek = sum(dist[v] * f[v] for v in range(l))
                formula = Fr(-1, l) + Fr(-1, l - 1) ** k * (1 + Fr(1, l))
                assert Ek == formula, (l, s0, k, Ek, formula)
                new = [Fr(0)] * l
                for v in range(l):
                    for step in range(1, l):
                        new[(v - step) % l] += dist[v] / (l - 1)
                dist = new
        print('  l = %d: %d starting points, k = 0..6: exact agreement' % (l, len(starts)))


# ---------------------------------------------------------------- 7 derivative returns, forced cases
def forced_returns():
    print('[7] forced cases of returns p | N\'')
    bad = 0
    count = 0
    for Nv in range(3, 100000, 2):
        n, ps, k, sq = Nv, [], 3, True
        while k * k <= n:
            if n % k == 0:
                n //= k
                if n % k == 0:
                    sq = False
                    break
                ps.append(k)
            k += 2
        if not sq:
            continue
        if n > 1:
            ps.append(n)
        count += 1
        Npr = sum(Nv // qq for qq in ps)
        bad += ((Npr % 2 == 0) != (len(ps) % 2 == 0))
    print('  odd squarefree 3 <= N < 10^5:', count, '; failures of (2 | N\' iff omega(N) even):', bad)
    assert bad == 0
    pr = [p for p in range(5, 200) if is_prime(p)]
    tot = ret = agree = 0
    for i in range(len(pr)):
        for jj in range(i + 1, len(pr)):
            for kk in range(jj + 1, len(pr)):
                q1, q2, q3 = pr[i], pr[jj], pr[kk]
                Nv = q1 * q2 * q3
                r3 = (q1 * q2 + q1 * q3 + q2 * q3) % 3 == 0
                same = q1 % 3 == q2 % 3 == q3 % 3
                tot += 1
                ret += r3
                agree += (r3 == same)
    print('  N = q1 q2 q3, primes 5 <= q < 200: %d triples, 3 | N\' in %d (%.4f), criterion "all q equal mod 3" exact in %d'
          % (tot, ret, ret / tot, agree))
    assert agree == tot


if __name__ == '__main__':
    determinant_line()
    second_derivative()
    witnesses()
    slice_example()
    bilinear_maxima()
    three_same_side()
    ramified_family()
    deletion_law()
    forced_returns()
    print('all exact checks OK')
