"""ref_cert.py -- referee's independent exact certificate for TREE5 (Theorem E, c = 11324/10000).

Not derived from certify_tree5.py.  Checks every per-band inequality used by TREE5 on the WHOLE continuum
beta in [r1 - eps - 1e-12, r2 + eps + 1e-12] (a superset of every band end the proof uses), with parameters defined
pointwise from beta exactly as in TREE5 Sec. 8:
   z_cut = min(beta, 1/(2c - beta)), w2 = z_cut - 2e1, w1 = c - 1/(2beta) + e1, z0 = w2 - w1, K = 1/(2(beta+eps)), c' = c - K.
Method: exact Fractions; on a box [lo, hi] each inequality is bounded below by evaluating each monotone ingredient at the
appropriate end (K, 1/(...) decreasing; z_cut, w2, w1, c' increasing); boxes are bisected until certified.
So the certificate is valid between grid points, not only at them.
Also: identities F (forced supply), IIa (closed form), the ceiling (2c-1)^2 = 8/5, and failure at c = 11325/10000.
Run: nice -n 19 python3 -I -B ref_cert.py > ref_cert.out
"""
from fractions import Fraction as Fr
from math import isqrt
import sys, time
T0 = time.time()

e1 = Fr(1, 10**5); eps = Fr(1, 2 * 10**5)

def roots(c, scale=10**20):
    disc = c * c - 1
    s = Fr(isqrt(disc.numerator * scale * scale // disc.denominator), scale)
    while s * s > disc: s -= Fr(1, scale)
    s_hi = s + Fr(1, scale)
    assert s * s <= disc <= s_hi * s_hi
    return c - s_hi, c - s, c + s, c + s_hi      # r1 in [r1lo, r1hi], r2 in [r2lo, r2hi]

def make(c):
    def K(b): return 1 / (2 * (b + eps))
    def zc(b): return min(b, 1 / (2 * c - b))
    def w2(b): return zc(b) - 2 * e1
    def w1(b): return c - 1 / (2 * b) + e1
    def cp(b): return c - K(b)
    # lower bounds on [lo, hi]
    def LB(name, lo, hi):
        if name == 'SB2':  return K(hi) + w2(lo) - w1(hi) / 4 - c
        if name == 'L8':   return K(hi) + Fr(5, 6) * w2(lo) - c
        if name == 'JJp':  return K(hi) + Fr(7, 8) * w2(lo) - c
        if name == 'R5B':  return K(hi) + Fr(5, 4) * w2(lo) - w1(hi) / 2 - c          # 3w2/4 + z0/2 = 5w2/4 - w1/2
        if name == 'R5A0': return 4 * cp(lo) - 2 * w2(hi)
        if name == 'R5A':
            Dlo = 4 * cp(lo) - 2 * w2(hi); Dhi = 4 * cp(hi) - 2 * w2(lo)
            if Dlo <= 0: return Fr(-1)
            return 2 * w2(lo) - 2 * cp(hi) - e1 + 1 / Dhi - c
        if name == 'IIa':  return e1 - eps / (2 * lo * (lo + eps))      # = w1 + K - c exactly (see identity check)
        if name == 'IIIb': return w2(lo) + K(hi) - c
        if name == 'I1':   return w2(lo) - w1(hi) - 3 * e1
        if name == 'Fg':   return min(c - 1 / (2 * lo), lo / 2)          # = c - 1/(2 z_cut) (see identity check)
        raise KeyError
    def PT(name, b):   # pointwise exact value
        z0 = w2(b) - w1(b)
        return {'SB2': K(b) + w2(b) - w1(b) / 4 - c, 'L8': K(b) + Fr(5, 6) * w2(b) - c, 'JJp': K(b) + Fr(7, 8) * w2(b) - c,
                'R5B': K(b) + Fr(3, 4) * w2(b) + z0 / 2 - c, 'R5A0': 4 * cp(b) - 2 * w2(b),
                'R5A': 2 * (w2(b) - cp(b)) - e1 + 1 / (4 * cp(b) - 2 * w2(b)) - c, 'IIa': w1(b) + K(b) - c,
                'IIIb': w2(b) + K(b) - c, 'I1': z0 - 3 * e1, 'Fg': c - 1 / (2 * zc(b))}[name]
    return K, zc, w2, w1, cp, LB, PT

NAMES = ['SB2', 'L8', 'JJp', 'R5B', 'R5A0', 'R5A', 'IIa', 'IIIb', 'I1', 'Fg']
STRICT = {'R5A0', 'I1', 'Fg'}

def certify(c, verbose=True):
    K, zc, w2, w1, cp, LB, PT = make(c)
    r1lo, r1hi, r2lo, r2hi = roots(c)
    lo0 = r1lo - eps - Fr(1, 10**12); hi0 = r2hi + eps + Fr(1, 10**12)
    res = {}
    for nm in NAMES:
        N0 = 400
        stack = [(lo0 + (hi0 - lo0) * i / N0, lo0 + (hi0 - lo0) * (i + 1) / N0) for i in range(N0)]
        boxes = 0; fail = None; ptmin = None
        minw = Fr(1, 10**10)
        while stack:
            lo, hi = stack.pop()
            v = LB(nm, lo, hi)
            ok = v > 0 if nm in STRICT else v >= 0
            if ok:
                boxes += 1
                p = PT(nm, lo)
                if ptmin is None or p < ptmin[0]: ptmin = (p, lo)
                continue
            if hi - lo < minw:
                fail = (lo, hi, v); break
            mid = (lo + hi) / 2
            stack.append((lo, mid)); stack.append((mid, hi))
        res[nm] = (fail, boxes, ptmin)
        if verbose:
            if fail: print('  %-5s FAIL on [%.12f, %.12f]: lower bound %+.3e' % (nm, float(fail[0]), float(fail[1]), float(fail[2])))
            else: print('  %-5s certified on the continuum with %6d boxes; smallest value seen %+.9f at beta=%.6f' %
                        (nm, boxes, float(ptmin[0]), float(ptmin[1])))
            sys.stdout.flush()
    return res, (lo0, hi0)

c = Fr(11324, 10000)
print('c = %s ; e1 = %s ; eps = %s' % (c, e1, eps))
r1lo, r1hi, r2lo, r2hi = roots(c)
print('r1 in [%.15f, %.15f], r2 in [%.15f, %.15f]' % (float(r1lo), float(r1hi), float(r2lo), float(r2hi)))
print('\n1. continuous certificate (every beta in [r1-eps-1e-12, r2+eps+1e-12]):')
res, (lo0, hi0) = certify(c)
allok = all(v[0] is None for v in res.values())

print('\n2. identities (exact, at 2000 rational points incl. the first band and beyond r2):')
K, zc, w2, w1, cp, LB, PT = make(c)
pts = [lo0 + (hi0 - lo0) * Fr(i, 1999) for i in range(2000)] + [r1lo - eps, r1lo, r2hi]
bad = 0
for b in pts:
    F_val = b / 2 + 1 / (2 * zc(b)) - c
    F_id = max(b / 2 + 1 / (2 * b) - c, Fr(0))                  # F = max(beta/2 + 1/(2beta) - c, 0) >= 0
    if F_val != F_id: bad += 1
    if w1(b) + K(b) - c != e1 - eps / (2 * b * (b + eps)): bad += 1
    if c - 1 / (2 * zc(b)) != min(c - 1 / (2 * b), b / 2): bad += 1
    if not (b > 1 / (2 * c)): bad += 1
print('  F = max(beta/2+1/(2beta)-c, 0) (so F >= 0, = 0 exactly on [r1, r2]); IIa = e1 - eps/(2beta(beta+eps)); '
      'gamma = min(c-1/(2beta), beta/2) > 0: mismatches %d' % bad)
allok = allok and bad == 0
print('  E: eps/(2 lo0^2) = %.3e < e1: %s' % (float(eps / (2 * lo0 ** 2)), eps / (2 * lo0 ** 2) < e1))

print('\n3. ceiling: SB2 with eps, e1 -> 0 at beta = 1 is 1/s - 5s/8, s = 2c - 1:')
for cc in [Fr(11324, 10000), Fr(11325, 10000)]:
    s = 2 * cc - 1
    print('   c = %s: s^2 = %.7f (8/5 = 1.6), 1/s - 5s/8 = %+.3e' % (cc, float(s * s), float(1 / s - 5 * s / 8)))
print('   c* = 1/2 + sqrt(10)/5: (2c*-1)^2 = 4*10/25 = 8/5 exactly; f(beta) = 5/(8beta) + 1/(2c-beta) - 5c/4 has f(1) = 1/s - 5s/8 and')
print("   f'(1) = 1/s^2 - 5/8 = 0 at s^2 = 8/5, f'' > 0: the minimum over beta is at beta = 1 exactly at the ceiling.")
print('   11324/10000 < c* < 11325/10000:', (2 * Fr(11324, 10000) - 1) ** 2 < Fr(8, 5) < (2 * Fr(11325, 10000) - 1) ** 2)

print('\n4. control: the same continuous certificate at c = 11325/10000 (SB2 must fail):')
res2, _ = certify(Fr(11325, 10000), verbose=True)

print('\n5. band-independent (c = 11324/10000, k = 340000):')
k = 340000
w2max = max(w2(r2hi + eps), w2(r1lo - eps))
mu_lo = min(w2(b) for b in pts) / 2; mu_hi = max(w1(b) for b in pts)
for nm, ok, v in [('K1 (k-2)e1 >= c', (k - 2) * e1 >= c, float((k - 2) * e1)),
                  ('K2 k e1 > 2(w2max+e1)', k * e1 > 2 * (w2max + e1), float(2 * (w2max + e1))),
                  ('mu range [min w2/2, max w1] inside [0.3, 0.9]', Fr(3, 10) < mu_lo and mu_hi < Fr(9, 10), (float(mu_lo), float(mu_hi))),
                  ('Lemma 4 t = beta+eps in [0.6, 1.7]', Fr(6, 10) < lo0 and hi0 + eps < Fr(17, 10), (float(lo0), float(hi0))),
                  ('depth bound w1/z0 (max over continuum, coarse)', True, max(float(w1(b) / (w2(b) - w1(b))) for b in pts)),
                  ('T3: 1/(2c) < r1 - eps', 1 / (2 * c) < lo0, float(1 / (2 * c))),
                  ('T3: l0 - 0.1 > 0 and 1/(2(l0-0.1)) > c', 1 / (2 * c) - Fr(1, 10) > 0 and 1 / (2 * (1 / (2 * c) - Fr(1, 10))) > c, float(1 / (2 * (1 / (2 * c) - Fr(1, 10))))),
                  ('H cases: M - 3c >= c, M - 5c - 1/10 >= c, 3c <= 11, c <= 1.65', 10 - 4 * c >= 0 and 10 - 6 * c - Fr(1, 10) >= 0 and 3 * c <= 11 and c <= Fr(165, 100), None),
                  ('2 > c', 2 > c, None)]:
    print('  %-58s %s  %s' % (nm, 'OK' if ok else 'FAIL', v))
    allok = allok and ok
print('\nRESULT: %s  (%.0fs)' % ('ALL CERTIFIED' if allok else 'FAILURES', time.time() - T0))
