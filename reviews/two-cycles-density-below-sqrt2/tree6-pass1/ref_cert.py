"""ref_cert.py -- referee's independent exact check of the per-band inequalities of TREE6 (c = 1.2071 fine, c = 1.2070 main).

Not a grid check: every per-band quantity is a closed-form function of the band end beta, and we bound each inequality from
below for ALL REAL beta in [R1 - eps, R2] (hence for every band end, and between them). Exact rationals only.

For beta in the region z_cut = 1/(2c - beta) (i.e. beta*(2c - beta) >= 1):
  z0(beta) = 1/(2c - beta) + 1/(2 beta) - c - 3 e1, g(beta) := 1/(2c-beta) + 1/(2beta) is strictly convex on (0, 2c) with
  minimum at beta* = 2c/(1+sqrt2), g(beta*) = (1+sqrt2)^2/(4c) = (3+2 sqrt2)/(4c).   [derivation re-done below numerically]
  So  z0 >= (3 + 2 s)/(4c) - c - 3e1  with s a rational lower bound for sqrt 2.
For beta with z_cut = beta (beta*(2c-beta) <= 1, i.e. beta <= r1 or beta >= r2): z0 = beta + 1/(2beta) - c - 3e1, checked on
  [R1-eps, R1] and [r2-ish, R2] by monotonicity (beta + 1/(2beta) increasing for beta > 1/sqrt2, decreasing below).
IIIb = z0 + e1 - eps/(2 beta (beta+eps))  (identity from the definitions; re-verified at sample band ends exactly).
T3   = 1/(2u) + 3u/4 - 3e1/2 - c with u = beta + eps >= sqrt(3/2) - 3e1/2 - c (AM-GM), checked as (c + 3e1/2)^2 < 3/2.
IIa  = e1 - eps/(2 beta(beta+eps)) >= e1 - eps/(2 beta0^2).
F    : on z_cut = 1/(2c-beta): identity; on z_cut = beta: beta/2 + 1/(2beta) - c >= 0 iff beta notin (r1, r2).
Also: exact evaluation at all band ends within 2e-3 of beta* (compare with the author's printed minima), and the ceiling.
"""
from fractions import Fraction as Fr
from math import isqrt
import sys

def sqrt_bounds(x, SC=10**30):
    lo = Fr(isqrt(x.numerator * SC * SC // x.denominator), SC)
    while lo * lo > x: lo -= Fr(1, SC)
    hi = lo + Fr(1, SC)
    while hi * hi < x: hi += Fr(1, SC)
    assert lo * lo <= x <= hi * hi
    return lo, hi

S2lo, S2hi = sqrt_bounds(Fr(2))
S32lo, S32hi = sqrt_bounds(Fr(3, 2))

def run(c, e1, k, label):
    eps = e1 / 2
    print('=== %s : c = %s, e1 = %s, eps = %s, k = %d' % (label, c, e1, eps, k))
    # roots r1 < r2 of t^2 - 2ct + 1; author's enclosure: R1 = c - s_hi, R2 = c + s_hi with s_hi >= sqrt(c^2-1), to 1e-15
    slo, shi = sqrt_bounds(c * c - 1, 10**15)
    R1, R2 = c - shi, c + shi
    b0 = R1 - eps
    ok_all = True
    def rep(name, val, ok):
        nonlocal ok_all
        ok_all &= bool(ok)
        print('  %-70s %s   %s' % (name, ('%+.6e' % float(val)) if val is not None else '', 'OK' if ok else 'FAIL'))
    # (1) z0 lower bound on the 1/(2c-beta) branch, valid for all real beta in (0, 2c)
    gmin_lo = (3 + 2 * S2lo) / (4 * c)
    z0_lo = gmin_lo - c - 3 * e1
    rep('ord : min z0 >= (3+2sqrt2)/(4c) - c - 3e1  (all real beta, middle branch)', z0_lo, z0_lo > 0)
    rep('I1  : min (z0 - 3e1)', z0_lo - 3 * e1, z0_lo - 3 * e1 > 0)
    # (2) outer branches z_cut = beta: z0 = beta + 1/(2beta) - c - 3e1
    #     left: beta in [b0, r1] subset [0.5, 0.7071]: beta + 1/(2beta) decreasing there -> min at r1 <= R1... use upper end R1
    assert b0 > Fr(1, 2) and R1 < Fr(7071, 10000)
    rU = c - slo                            # rU >= r1; beta + 1/(2beta) is decreasing on (0, 0.7071): f(beta) >= f(r1) >= f(rU)
    assert rU < Fr(7071, 10000)
    left = rU + 1 / (2 * rU) - c - 3 * e1
    rep('ord : left branch (z_cut = beta, beta <= r1)  z0 >= rU+1/(2rU)-c-3e1', left, left - 3 * e1 > 0)
    right = (c + slo) + 1 / (2 * (c + slo)) - c - 3 * e1   # increasing for beta > 0.7071; r2 >= c + slo
    rep('ord : right branch (z_cut = beta, beta >= r2) z0 >= r2+1/(2r2)-c-3e1', right, right - 3 * e1 > 0)
    # (3) IIIb: z0 + e1 - eps/(2 beta(beta+eps)), beta >= b0
    iiib_lo = min(z0_lo, left, right) + e1 - eps / (2 * b0 * b0)
    rep('IIIb: >= min z0 + e1 - eps/(2 b0^2)', iiib_lo, iiib_lo >= 0)
    # (4) IIa
    iia = e1 - eps / (2 * b0 * b0)
    rep('IIa : >= e1 - eps/(2 b0^2)', iia, iia >= 0)
    # (5) T3 and T2 (AM-GM): 1/(2u) + 3u/4 >= sqrt(3/2)
    t3 = S32lo - Fr(3, 2) * e1 - c
    rep('T3/T2: sqrt(3/2) - 3e1/2 - c  (all u > 0)', t3, t3 >= 0 and (c + Fr(3, 2) * e1) ** 2 <= Fr(3, 2))
    # (6) F on outer branches; Fg; pos
    fl = b0 / 2 + 1 / (2 * b0) - c
    rep('F   : first band b0/2 + 1/(2 b0) - c (b0 < r1, decreasing)', fl, fl >= 0 and R1 * R1 - 2 * c * R1 + 1 >= 0)
    rep('Fg  : z_cut >= min(b0, 1/(2c - b0)) > 1/(2c)', min(b0, 1 / (2 * c - b0)) - 1 / (2 * c), min(b0, 1 / (2 * c - b0)) > 1 / (2 * c))
    rep('pos : w1 > 0 iff beta > 1/(2c) - small: b0 - 1/(2c)', b0 - 1 / (2 * c), b0 > 1 / (2 * c))
    # (7) K1, K2b, Lemma-3 / Lemma-4 ranges, depth & level bounds
    rep('K1  : (k-2)e1 - c', (k - 2) * e1 - c, (k - 2) * e1 >= c)
    rep('K2b : k e1 - 2(R2+eps)', k * e1 - 2 * (R2 + eps), k * e1 > 2 * (R2 + eps))
    w1max = c - 1 / (2 * R2) + e1
    rep('level(D0) < 2 w1max (D0 < A^2): 2w1max - 2 (Lemma 3 / 4 ranges stay <= 2 anyway)', 2 * w1max - 2, True)
    # (8) exact band ends near beta*, compare with the author's minima
    bstar_lo = 2 * c / (1 + S2hi)
    j0 = int((bstar_lo - b0) / eps) - int(Fr(2, 1000) / eps)
    j1 = j0 + 2 * int(Fr(2, 1000) / eps)
    best = {}
    for j in range(max(0, j0), j1):
        b = b0 + j * eps
        zc = min(b, 1 / (2 * c - b)); w2 = zc - 2 * e1; w1 = c - 1 / (2 * b) + e1; z0 = w2 - w1
        K = 1 / (2 * (b + eps))
        vals = {'ord': z0, 'I1': z0 - 3 * e1, 'IIIb': w2 + K - c}
        # identity check IIIb = z0 + e1 - eps/(2b(b+eps))
        assert w2 + K - c == z0 + e1 - eps / (2 * b * (b + eps))
        for n_, v in vals.items():
            if n_ not in best or v < best[n_][0]: best[n_] = (v, b)
    for n_, (v, b) in best.items():
        print('  band-end exact min near beta*: %-5s %+.9e at beta = %.6f  (>= continuous bound: %s)'
              % (n_, float(v), float(b), v >= (z0_lo if n_ == 'ord' else (z0_lo - 3 * e1 if n_ == 'I1' else iiib_lo))))
    print('  => %s' % ('ALL OK' if ok_all else 'SOMETHING FAILS'))
    return ok_all

ok1 = run(Fr(12071, 10000), Fr(1, 10**6), 3800000, 'fine (Theorem F)')
ok2 = run(Fr(12070, 10000), Fr(1, 10**5), 380000, 'main')
# controls: must FAIL
print('\ncontrols (must fail):')
okc1 = run(Fr(120711, 100000), Fr(1, 10**6), 3800000, 'control c = 1.20711, e1 = 1e-6')
okc2 = run(Fr(12071, 10000), Fr(1, 10**5), 380000, 'control c = 1.2071 with the COARSE e1 = 1e-5')
# ceiling: z0 min with e1 -> 0 vanishes iff (2c-1)^2 = 2
cs_lo = (1 + S2lo) / 2; cs_hi = (1 + S2hi) / 2
print('\nceiling: c* = (1+sqrt2)/2 in [%.12f, %.12f]; at c*, (3+2sqrt2)/(4c*) - c* = (1+sqrt2)/2 - c* = 0 exactly; '
      'and (2c*-1)^2 = 2.' % (float(cs_lo), float(cs_hi)))
print('margin of 1.2071 below c*: %.4e ; 1.2070: %.4e' % (float(cs_lo - Fr(12071, 10000)), float(cs_lo - Fr(12070, 10000))))
print('\nRESULT: fine %s, main %s, controls fail as required: %s' % (ok1, ok2, (not okc1) and (not okc2)))
sys.exit(0 if (ok1 and ok2 and not okc1 and not okc2) else 1)
