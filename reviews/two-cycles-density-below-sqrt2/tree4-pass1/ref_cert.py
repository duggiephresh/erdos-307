"""ref_cert.py -- referee's independent exact check of the TREE4 inequalities (layers D1, D2).

Part A (grid-free): for every REAL beta in [R1lo - eps, R2hi] (R1lo <= r1, R2hi >= r2, own enclosures, coarser than
the author's, so the range contains every author band end) each per-band inequality is certified by exact-rational
interval bisection: s = 1/(2(beta+eps)) is decreasing, w1 = c - 1/(2beta) + e1, z_cut = min(beta, 1/(2c-beta)) and
w2 = z_cut - 2e1 are increasing, so a linear form in (s, w2, w1) has an exact lower bound on [lo, hi].
IIa and F are checked analytically (closed forms below), exactly.
Part B: the author's band grid (beta_j = R1 - eps + j eps, R1 from a Decimal square root, floored to 1e-15 as the
author states), minima of the binding / near-binding inequalities at band ends, exact Fractions.
Part C: c + 1/10000 fails (value at the band end nearest 1); ceilings 1/2 + sqrt(70)/14 and 1/2 + sqrt(6)/4.
Run: nice -n 19 python3 -I -B ref_cert.py D1 > ref_cert_D1.out   (and D2)
"""
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
import sys
getcontext().prec = 60
LAYER = sys.argv[1]
c = Fr(10976, 10000) if LAYER == 'D1' else Fr(11123, 10000)
e1, eps, k = Fr(1, 10 ** 5), Fr(1, 2 * 10 ** 5), 320000

def roots(c):
    disc = Decimal(c.numerator) ** 2 / Decimal(c.denominator) ** 2 - 1
    s = disc.sqrt()
    return Decimal(c.numerator) / Decimal(c.denominator) - s, Decimal(c.numerator) / Decimal(c.denominator) + s, s

def sfun(b): return 1 / (2 * (b + eps))
def w1f(b, c=c): return c - 1 / (2 * b) + e1
def zcf(b, c=c): return min(b, 1 / (2 * c - b))
def w2f(b, c=c): return zcf(b, c) - 2 * e1

# inequalities as (alpha_s, alpha_w2, alpha_w1, const, strict)
INEQ = {
    'I1   z0-3e1 > 0': (0, 1, -1, -3 * e1, True),
    'S3   3w2-4w1 >= 0': (0, 3, -4, 0, False),
    'JJ   3w2/2-2w1 > 0': (0, Fr(3, 2), -2, 0, True),
    'JJ2  2w2-5w1/2 > 0': (0, 2, Fr(-5, 2), 0, True),
    'JJ3  3w2-4w1 > 0': (0, 3, -4, 0, True),
    'LJ1  s+3w2/2-w1-c >= 0': (1, Fr(3, 2), -1, -c, False),
    'SB1  s+3w2/4-c >= 0': (1, Fr(3, 4), 0, -c, False),
    'SB2  s+w2-w1/4-c >= 0': (1, 1, Fr(-1, 4), -c, False),
    'IIIb s+w2-c >= 0': (1, 1, 0, -c, False),
}
if LAYER == 'D1': INEQ['LJ2  s+5(w2-w1)/2-c >= 0'] = (1, Fr(5, 2), Fr(-5, 2), -c, False)

def val(co, b):
    a_s, a2, a1, k0, _ = co
    return a_s * sfun(b) + a2 * w2f(b) + a1 * w1f(b) + k0
def lower(co, lo, hi):
    a_s, a2, a1, k0, _ = co
    return (a_s * (sfun(hi) if a_s > 0 else sfun(lo)) + a2 * (w2f(lo) if a2 > 0 else w2f(hi))
            + a1 * (w1f(lo) if a1 > 0 else w1f(hi)) + k0)

r1, r2, sq = roots(c)
R1lo = Fr(int(r1 * 10 ** 12) - 1, 10 ** 12); R2hi = Fr(int(r2 * 10 ** 12) + 2, 10 ** 12)
assert R1lo * R1lo - 2 * c * R1lo + 1 > 0 and R1lo < 1 and R2hi * R2hi - 2 * c * R2hi + 1 > 0 and R2hi > 1
LO, HI = R1lo - eps, R2hi
print('LAYER %s  c = %s ; r1 = %s ; r2 = %s ; certified range beta in [%.13f, %.13f]' % (LAYER, c, str(r1)[:16], str(r2)[:16], float(LO), float(HI)))

print('\nPart A: grid-free interval certification over all real beta in the range')
allok = True
for name, co in INEQ.items():
    stack = [(LO, HI)]; boxes = 0; minpt = None; bad = None
    while stack:
        lo, hi = stack.pop(); boxes += 1
        lb = lower(co, lo, hi)
        ok = lb > 0 if co[4] else lb >= 0
        if ok: continue
        mid = (lo + hi) / 2
        v = val(co, mid)
        if (v <= 0 if co[4] else v < 0): bad = (mid, v); break
        if hi - lo < Fr(1, 10 ** 13): bad = (mid, v, 'box too small'); break
        stack += [(lo, mid), (mid, hi)]
    # coarse pointwise minimum for reporting (ternary-free: scan 20001 points + local refine)
    pts = [LO + (HI - LO) * i / 20000 for i in range(20001)]
    vm, bm = min((val(co, b), b) for b in pts)
    print('  %-28s %s  (%d boxes)   pointwise min ~ %+.7e at beta ~ %.5f' % (name, 'CERTIFIED' if bad is None else 'FAIL %s' % (bad,), boxes, float(vm), float(bm)))
    allok &= bad is None
# IIa analytic: w1 + s - c = e1 - eps/(2 beta (beta+eps)) >= e1 - eps/(2 LO^2)
iia = e1 - eps / (2 * LO * LO)
print('  IIa  w1+s-c = e1 - eps/(2b(b+eps)) >= e1 - eps/(2 LO^2) = %+.4e  %s' % (float(iia), 'OK' if iia > 0 else 'FAIL'))
# F analytic: beta < r1 -> z_cut = beta and beta/2+1/(2beta)-c > 0 ; beta in [r1, r2] -> identity 0
print('  F    identity on [r1,r2] (z_cut = 1/(2c-beta)); for beta < r1: beta/2+1/(2beta)-c at LO = %+.4e (decreasing on (0,1))' % float(LO / 2 + 1 / (2 * LO) - c))
fg = c - 1 / (2 * zcf(LO)); fg2 = 11 - (c - 1 / (2 * zcf(HI)))
print('  Fg   c-1/(2z_cut) > 0 min at LO: %+.4f ; Fg2 11-gamma at HI: %+.4f' % (float(fg), float(fg2)))
allok &= iia > 0 and fg > 0 and fg2 >= 0 and LO / 2 + 1 / (2 * LO) - c >= 0
# band-independent
w2max = w2f(HI)
print('  K1 (k-2)e1 = %s >= c: %s ; K2 k e1 = %s > 2(w2max+e1) = %.6f: %s ; lambda = %.5f' % (float((k - 2) * e1), (k - 2) * e1 >= c, float(k * e1), float(2 * (w2max + e1)), k * e1 > 2 * (w2max + e1), float(w2max + e1)))
print('  E eps/(2 LO^2) = %.3e < e1 ; T3 threshold 1/(2c) = %.4f < LO: %s ; H steps M-3c = %.4f, M-5c-1/10 = %.4f >= c: %s ; c <= 1.65: %s'
      % (float(eps / (2 * LO ** 2)), float(1 / (2 * c)), 1 / (2 * c) < LO, float(10 - 3 * c), float(10 - 5 * c - Fr(1, 10)), 10 - 5 * c - Fr(1, 10) >= c, c <= Fr(165, 100)))
print('  V_CHECK T3: l0-0.1 = %.4f > 0, s(l0-0.1) = %.4f > c ; Case 3 M-4c = %.4f' % (float(1 / (2 * c) - Fr(1, 10)), float(1 / (2 * (1 / (2 * c) - Fr(1, 10)))), float(10 - 4 * c)))

print('\nPart B: author band grid, exact minima at band ends')
disc = Decimal(c.numerator) ** 2 / Decimal(c.denominator) ** 2 - 1
s_lo = Fr(int(disc.sqrt() * Decimal(10) ** 15), 10 ** 15); s_hi = s_lo + Fr(1, 10 ** 15)
R1, R2 = c - s_hi, c + s_hi
names = ['LJ2  s+5(w2-w1)/2-c >= 0', 'SB1  s+3w2/4-c >= 0', 'SB2  s+w2-w1/4-c >= 0'] if LAYER == 'D1' else \
        ['S3   3w2-4w1 >= 0', 'JJ   3w2/2-2w1 > 0', 'LJ1  s+3w2/2-w1-c >= 0', 'SB1  s+3w2/4-c >= 0']
mins = {n: None for n in names}; j = 0; nb = 0; near1 = None
while True:
    b = R1 - eps + j * eps; nb += 1
    for n in names:
        v = val(INEQ[n], b)
        if mins[n] is None or v < mins[n][0]: mins[n] = (v, b)
    if near1 is None or abs(b - 1) < abs(near1 - 1): near1 = b
    if b + eps > R2: break
    j += 1
print('  bands: %d' % nb)
for n in names: print('  %-28s min %+.9e at beta = %.6f' % (n, float(mins[n][0]), float(mins[n][1])))

print('\nPart C: c + 1/10000 and the ceilings')
cn = c + Fr(1, 10000)
def valc(co, b, cc):
    a_s, a2, a1, k0, _ = co
    k0 = -cc if k0 != 0 else 0
    return a_s * sfun(b) + a2 * w2f(b, cc) + a1 * w1f(b, cc) + k0
for n in names:
    print('  at c+1e-4, beta = 1:  %-28s = %+.4e' % (n, float(valc(INEQ[n], Fr(1), cn))))
for nm, cs, rhs in (('D1 ceiling 1/2+sqrt(70)/14 (LJ2 at beta=1, (2c-1)^2 = 10/7)', None, Fr(10, 7)),
                    ('D2 ceiling 1/2+sqrt(6)/4 (S3=SB1=JJ=LJ1 at beta=1, (2c-1)^2 = 3/2)', None, Fr(3, 2))):
    for cc in (Fr(10976, 10000), Fr(10977, 10000), Fr(11123, 10000), Fr(11124, 10000)):
        pass
    cstar = Decimal(1) / 2 + (Decimal(rhs.numerator) / Decimal(rhs.denominator)).sqrt() / 2
    print('  %s = %s' % (nm, str(cstar)[:14]))
for cc in (Fr(10976, 10000), Fr(10977, 10000)):
    print('    (2c-1)^2 - 10/7 at c = %s: %+.3e' % (float(cc), float((2 * cc - 1) ** 2 - Fr(10, 7))))
for cc in (Fr(11123, 10000), Fr(11124, 10000)):
    print('    (2c-1)^2 - 3/2  at c = %s: %+.3e' % (float(cc), float((2 * cc - 1) ** 2 - Fr(3, 2))))
print('\nRESULT %s: %s' % (LAYER, 'ALL CERTIFIED' if allok else 'FAILURE'))
sys.exit(0 if allok else 1)
