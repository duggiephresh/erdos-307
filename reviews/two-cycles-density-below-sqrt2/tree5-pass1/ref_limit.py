"""ref_limit.py -- referee's exact check of the TREE5 Sec. 11 limit configuration (row 7, LL, beta = 1).
Levels are exact rationals (prime of level x = e^{xS}); products = sums; o(1) tolerance TOL (chain bottom).
Checks: Lemma 1(ii) at every cutoff Z -> p^- (the binding cutoffs), both light, no divisor of a in [w1, w2+e1], of b in [w1, w2],
a has >= (stand-in) primes above w2+e1, b's supply above z_cut; and the sign of z0 = w2 - w1 (is the tree even defined?).
Also: IIIb - z0 = e1 - eps/(2beta(beta+eps)) identically (so 'K + w2 >= c' is 'z0 >= -e1 + tiny').
"""
from fractions import Fraction as Fr
e1 = Fr(1, 10**5); eps = Fr(1, 2 * 10**5); TOL = Fr(1, 10**7)
def subsums(xs):
    s = {Fr(0)}
    for x in xs: s |= {y + x for y in s}
    return s
for cc in [Fr(12, 10), Fr(12071, 10000), Fr(121, 100)]:
    b = Fr(1); zc = min(b, 1 / (2 * cc - b)); w2 = zc - 2 * e1; w1 = cc - 1 / (2 * b) + e1; K = 1 / (2 * (b + eps))
    half = (w2 + 2 * e1) / 2
    fa, fb, tot, lam, turn = [], [], Fr(0), TOL, 0
    while tot + lam <= w2 + 2 * e1:
        (fa if turn == 0 else fb).append(lam); tot += lam; lam = tot; turn ^= 1
    da, db = half - sum(fa), half - sum(fb)
    if da > 0: fa.append(da)
    if db > 0: fb.append(db)
    a = fa + [w2 + Fr(3, 2) * e1 + i * TOL for i in range(5)] + [Fr(1)] * 3 + [Fr(11, 10)]
    bb = fb + [zc + e1 + i * TOL for i in range(5)] + [Fr(1)] * 3 + [Fr(12, 10)]
    allp = sorted(set(a) | set(bb))
    worst = min((sum(x for x in a if x < l) + sum(x for x in bb if x < l) - l, l) for l in allp)
    smalla = [x for x in a if x <= w2]; smallb = [x for x in bb if x <= w2]
    # divisors: chain parts are dense, so test with all subset sums of the small parts (exact) plus big primes
    da_ = subsums(smalla); db_ = subsums(smallb)
    nodiv_a = not any(w1 <= s <= w2 + e1 for s in da_) and min(x for x in a if x > w2) > w2 + e1
    nodiv_b = not any(w1 <= s <= w2 for s in db_) and min(x for x in bb if x > w2) > w2
    print('c = %s: w1 = %.6f w2 = %.6f z0 = %+.6f (tree defined needs z0 > 3e1: %s); Lemma 1 worst slack %+.1e at level %.6f'
          % (cc, float(w1), float(w2), float(w2 - w1), w2 - w1 > 3 * e1, float(worst[0]), float(worst[1])))
    print('   light: a_{<=B} %.6f < w1: %s, b_{<=B} %.6f < w1: %s; no divisor a in [w1,w2+e1]: %s, b in [w1,w2]: %s'
          % (float(sum(smalla)), sum(smalla) < w1, float(sum(smallb)), sum(smallb) < w1, nodiv_a, nodiv_b))
    print('   K + w2 + 2e1 - c = %+.6f ;  IIIb - z0 - (e1 - eps/(2b(b+eps))) = %s' % (float(K + w2 + 2 * e1 - cc), (w2 + K - cc) - (w2 - w1) - (e1 - eps / (2 * b * (b + eps)))))
