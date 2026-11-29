"""indep_cert.py -- referee's independent exact check of the TREE3 inequalities (does not import certify_tree3.py).

All Fractions. For a given root-enclosure scale, builds the band system beta_j = R1 - eps + j*eps (j = 0.. until
beta_j + eps > R2), computes the band parameters (BASE Sec. 3 / TREE2 Sec. 2) and checks, in every band:
  S3  3w2 - 4w1 >= 0                       Lemma S' hypothesis
  JJ  2(3w2/2 - 2w1) > 0, JJ2 2w2 - 5w1/2 > 0, JJ3 3w2 - 4w1 > 0     row 9
  LJ1 1/(2(b+eps)) + 3w2/2 - w1 - c >= 0   row 8a
  LJ2 1/(2(b+eps)) + 5(w2-w1)/2 - c >= 0   row 8b
  SA  z0 - dmin - e1 > 0                   row 5 step 1 (K0 A <= B)
  I1  z0 - 3e1 > 0
  IIa w1 + 1/(2(b+eps)) - c >= 0;  IIb2 dmin + 1/(2w1) - c >= 0;  IIIb w2 + 1/(2(b+eps)) - c >= 0
  F   b/2 + 1/(2zc) - c >= 0;  0 < gamma = c - 1/(2zc) <= 11;  zc <= b
  extra: w1 < b (M's primes e^{(b+eps)S}-smooth in 8a), w2 > w1, 3.09 > w2 + e1 (error exponent beats every level),
         (k-2) e1 >= 3.09 >= c, k e1 > 2(w2max + e1), E: eps/(2 b^2) < e1.
Reports min margins and argmins; full-range SA scan at c = 1.0874 (control).
Run: nice -n 19 python3 -I -B indep_cert.py > indep_cert.out
"""
from fractions import Fraction as F
from math import isqrt
import sys

def roots(c, scale):
    d = c * c - 1
    s = F(isqrt(d.numerator * scale * scale // d.denominator), scale)
    while s * s > d: s -= F(1, scale)
    while (s + F(1, scale)) ** 2 <= d: s += F(1, scale)
    sh = s + F(1, scale)
    R1, R2 = c - sh, c + sh
    # R1 <= r1: quadratic >= 0 and R1 < c (left of the vertex); R2 >= r2 similarly
    assert R1 * R1 - 2 * c * R1 + 1 >= 0 and R1 < c and R2 * R2 - 2 * c * R2 + 1 >= 0 and R2 > c
    return R1, R2

def run(c, scale, e1=F(1, 10**5), eps=F(1, 2 * 10**5), k=310000, full=True):
    R1, R2 = roots(c, scale)
    mins = {}
    def upd(name, val, b):
        if name not in mins or val < mins[name][0]: mins[name] = (val, b)
    j = 0; nb = 0; w2max = None
    while True:
        b = R1 - eps + j * eps
        nb += 1
        zc = b if b <= 1 / (2 * c - b) else 1 / (2 * c - b)
        w2 = zc - 2 * e1; w1 = c - 1 / (2 * b) + e1; z0 = w2 - w1
        dmin = c - 1 / (2 * w1) + e1
        if dmin < e1: dmin = e1
        s = 1 / (2 * (b + eps))
        w2max = w2 if w2max is None else max(w2max, w2)
        if full:
            upd('S3 3w2-4w1', 3 * w2 - 4 * w1, b)
            upd('JJ 3w2/2-2w1', F(3, 2) * w2 - 2 * w1, b)
            upd('JJ2 2w2-5w1/2', 2 * w2 - F(5, 2) * w1, b)
            upd('LJ1', s + F(3, 2) * w2 - w1 - c, b)
            upd('LJ2', s + F(5, 2) * z0 - c, b)
            upd('I1 z0-3e1', z0 - 3 * e1, b)
            upd('IIa', w1 + s - c, b)
            upd('IIb2', dmin + 1 / (2 * w1) - c, b)
            upd('IIIb', w2 + s - c, b)
            upd('F', b / 2 + 1 / (2 * zc) - c, b)
            upd('Fg gamma', c - 1 / (2 * zc), b)
            upd('Fg2 11-gamma', 11 - (c - 1 / (2 * zc)), b)
            upd('zc b-zc', b - zc, b)
            upd('extra b-w1', b - w1, b)
            upd('extra 3.09-(w2+e1)', F(309, 100) - (w2 + e1), b)
            upd('E e1-eps/(2b^2)', e1 - eps / (2 * b * b), b)
        upd('SA z0-dmin-e1', z0 - dmin - e1, b)
        if b + eps > R2: break
        j += 1
    return R1, R2, nb, mins, w2max

strict = {'JJ 3w2/2-2w1', 'JJ2 2w2-5w1/2', 'I1 z0-3e1', 'SA z0-dmin-e1', 'Fg gamma', 'extra b-w1', 'extra 3.09-(w2+e1)',
          'E e1-eps/(2b^2)'}
c = F(10873, 10000); e1 = F(1, 10**5); k = 310000
allok = True
for scale in (10**15, 10**18):
    R1, R2, nb, mins, w2max = run(c, scale)
    print('c = %s, root scale 1e%d: R1 = %.15f, R2 = %.15f, bands = %d' % (c, len(str(scale)) - 1, float(R1), float(R2), nb))
    for name, (v, b) in mins.items():
        ok = v > 0 if name in strict else v >= 0
        allok &= ok
        print('   %-22s min %+.9f at beta = %.6f  %s' % (name, float(v), float(b), 'OK' if ok else 'FAIL'))
    for name, ok, val in [('K1 (k-2)e1 >= 3.09 >= c', (k - 2) * e1 >= F(309, 100) >= c, float((k - 2) * e1)),
                          ('K2 k e1 > 2(w2max+e1)', k * e1 > 2 * (w2max + e1), float(2 * (w2max + e1))),
                          ('lambda = w2max+e1', w2max + e1 <= 2, float(w2max + e1))]:
        allok &= ok; print('   %-22s %s  %s' % (name, 'OK' if ok else 'FAIL', val))
# control: SA at c = 1.0874 over the full range
R1, R2, nb, mins, _ = run(F(10874, 10000), 10**15, full=False)
v, b = mins['SA z0-dmin-e1']
print('control c = 1.0874: SA min %+.6e at beta = %.6f (%s)' % (float(v), float(b), 'fails as claimed' if v <= 0 else 'DOES NOT FAIL'))
# where is the ceiling? bisection on c for SA (coarse, exact per c)
lo, hi = F(10873, 10000), F(10874, 10000)
for _ in range(6):
    mid = (lo + hi) / 2
    _, _, _, m, _ = run(mid, 10**15, full=False)
    if m['SA z0-dmin-e1'][0] > 0: lo = mid
    else: hi = mid
print('SA ceiling (this e1, eps): c in [%.7f, %.7f]' % (float(lo), float(hi)))
print('RESULT:', 'ALL OK' if allok else 'SOME FAIL')
