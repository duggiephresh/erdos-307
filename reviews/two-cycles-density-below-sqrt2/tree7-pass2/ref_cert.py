"""ref_cert.py -- referee's independent exact certificate for TREE7 Theorem G (c = 1.22472).
Method differs from the author's: (1) exact algebraic minimisation (no AM-GM quoted): each per-kappa function
f(k) = 1/(2k) + a*k + b is convex on k>0; we locate its minimiser k* = 1/sqrt(2a) inside an exact rational bracket
[lo, hi] (lo^2 <= 1/(2a) <= hi^2) and bound min f >= 1/(2 hi) + a*lo + b (rigorous, since f decreasing then increasing:
on [lo,hi] f >= 1/(2hi)+a*lo+b, outside the bracket f >= f(lo) or f(hi)).  (2) a uniform grid with an explicit
Lipschitz remainder on the whole range [1/(2c), 11], each cell certified by f >= min(f(k0),f(k1)) - Lip*h/... replaced by
the monotone-split bound f(k) >= 1/(2 k1) + a k0 + b  (no floats in decisions).
Also checks every side margin used by the rows: H1 for W/J/LL, pin cutoffs, row T, and A_X>0.
"""
from fractions import Fraction as F
import sys
c  = F(sys.argv[1]) if len(sys.argv) > 1 else F(122472, 100000)
e1 = F(1, 10**5); k = 130000
KMIN, KMAX = 1/(2*c), F(10)   # non-H: kappa <= 10 (P1 < e^{10S}); author's cap 11 is looser
ok = True
def rep(name, v, cond):
    global ok; ok &= cond; print('%-58s %+.10f %s' % (name, float(v), 'OK' if cond else 'FAIL'))

def sqrt_bracket(q, den=10**12):
    # rational lo<=sqrt(q)<=hi, hi-lo <= 1/den
    from math import isqrt
    n = isqrt(q.numerator*den*den // q.denominator)
    lo = F(n, den); hi = F(n+1, den)
    assert lo*lo <= q <= hi*hi
    return lo, hi

def convex_min(a, b):
    """lower bound for min_{k>0} 1/(2k) + a k + b."""
    lo, hi = sqrt_bracket(1/(2*a))
    return 1/(2*hi) + a*lo + b

# row J : 1/(2k) + 3/4 (k - 2e1) - c
rep('J   min_k 1/(2k)+3/4(k-2e1) - c', convex_min(F(3,4), -F(3,2)*e1 - c), convex_min(F(3,4), -F(3,2)*e1 - c) >= 0)
# row LL: 1/(2k) + k - 4e1 - c
v = convex_min(F(1), -4*e1 - c); rep('LL  min_k 1/(2k)+k-4e1 - c', v, v >= 0)
# WIN: z_X = k + 1/(2k) - c - 2e1 must exceed e1 + margin  (used: A_X + e1 < k ; Pi0 > 8XL needs z_X > 0)
v = convex_min(F(1), -3*e1 - c); rep('WIN min_k k+1/(2k)-c-3e1 (>0 strictly)', v, v > 0)
rep('K1  (k-2)e1 - c', (k-2)*e1 - c, (k-2)*e1 >= c)
rep('LLpin zeta >= 1/(2c)-4e1 > 0', KMIN - 4*e1, KMIN - 4*e1 > 0)
rep('H2  R_k >= e^{3e1 S}: 1/(2c) - 3e1 > 0', KMIN - 3*e1, KMIN > 3*e1)
rep('H   (10-1/10)/6 - c', F(99,60) - c, F(99,60) >= c)
rep('H   10 - 4c > 0, 11 - 3c >= 0', min(10-4*c, 11-3*c), 10-4*c > 0 and 11-3*c >= 0)
rep('D   2 - c', 2-c, 2 > c)

# uniform grid, monotone split bound per cell, on [KMIN, KMAX]
N = 200000
cells = []
pts = [KMIN, F(80,100), F(83,100), KMAX]          # fine cells around kappa* = sqrt(2/3)
for (u, v, n) in ((pts[0], pts[1], 40000), (pts[1], pts[2], 100000), (pts[2], pts[3], 60000)):
    hh = (v-u)/n
    cells += [(u+i*hh, u+(i+1)*hh) for i in range(n)]
mins = {'J': None, 'LL': None, 'WIN': None, 'J_at': None}
for (k0, k1) in cells:
    s = 1/(2*k1)
    J  = s + F(3,4)*(k0-2*e1) - c
    LL = s + k0 - 4*e1 - c
    WN = s + k0 - c - 3*e1
    if mins['J'] is None or J < mins['J']: mins['J'] = J; mins['J_at'] = k0
    if mins['LL'] is None or LL < mins['LL']: mins['LL'] = LL
    if mins['WIN'] is None or WN < mins['WIN']: mins['WIN'] = WN
rep('grid J   (%d cells, covering [1/(2c),10]) min cell bound' % len(cells), mins['J'], mins['J'] >= 0)
print('     at kappa ~ %.6f' % float(mins['J_at']))
rep('grid LL  min cell bound', mins['LL'], mins['LL'] >= 0)
rep('grid WIN min cell bound', mins['WIN'], mins['WIN'] > 0)
# row T: kappa <= 1/(2c) gives 1/(2 max(kappa,1/(2c))) = c exactly (identity) ; row W: identity.
# sensitivity: smallest c at which J fails
for cc in (F(1224729,10**6), F(122473,10**5)):
    v = convex_min(F(3,4), -F(3,2)*e1 - cc)
    print('  sensitivity c=%s: J margin %+.3e' % (float(cc), float(v)))
print('RESULT:', 'ALL PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
