"""ref_cert.py -- referee's own certificate for TREE6 (independent of certify_tree6.py).

Rigorous for EVERY real beta in [R1 - eps, R2] (not only band ends): every per-band inequality of TREE6 is reduced
analytically to a band-independent rational inequality, which is then checked in exact arithmetic (Fractions).

Reductions (beta > 0, z_cut = min(beta, 1/(2c - beta)), w2 = z_cut - 2e1, w1 = c - 1/(2 beta) + e1, K = 1/(2(beta+eps))):
  z0 = w2 - w1 = z_cut + 1/(2beta) - c - 3e1.
  min(beta, 1/(2c-beta)) + 1/(2beta) >= min(beta + 1/(2beta), g(beta)),  g(beta) = 1/(2c-beta) + 1/(2beta), 0 < beta < 2c.
  beta + 1/(2beta) >= sqrt 2 (AM-GM);  g convex on (0, 2c), g' = 0 at beta* = 2c/(1+sqrt2), g(beta*) = (3 + 2 sqrt2)/(4c).
  Hence for all beta in (0, 2c): z0 >= min(sqrt2, (3+2sqrt2)/(4c)) - c - 3e1 =: Z0LB.
    ord  : z0 > 0          <= Z0LB > 0
    I1   : z0 - 3e1 > 0    <= Z0LB > 3e1
    IIIb : w2 + K - c = z0 + e1 - eps/(2 beta(beta+eps)) >= z0 + e1 - eps/(2 beta^2) > z0   (by E)
    IIa  : w1 + K - c = e1 - eps/(2 beta (beta+eps)) > 0                                      (by E)
    T3   : K + 3/4 (beta + eps - 2e1) - c = 1/(2u) + 3u/4 - 3e1/2 - c, u = beta+eps  >= sqrt(3/2) - 3e1/2 - c
    T2   : 1/(2 lam) + 3/4 (lam - 2e1) - c  >= sqrt(3/2) - 3e1/2 - c  for every lam > 0
  E needs beta >= R1 - eps: eps/(2 (R1-eps)^2) < e1.
All square roots are replaced by squared comparisons (exact).
"""
from fractions import Fraction as F
from math import isqrt
import sys

def run(c, e1, k):
    eps = e1 / 2
    out = []
    # root enclosure of t^2 - 2ct + 1: R1 lower bound of r1
    disc = c * c - 1
    SC = 10**18
    s_hi = F(isqrt(disc.numerator * SC * SC // disc.denominator) + 1, SC)
    while s_hi * s_hi < disc: s_hi += F(1, SC)
    R1 = c - s_hi; R2 = c + s_hi            # R1 <= r1, R2 >= r2
    assert R1 * R1 - 2 * c * R1 + 1 >= 0 and R2 * R2 - 2 * c * R2 + 1 >= 0
    bmin = R1 - eps
    # Z0LB > 3e1  <=>  (3+2sqrt2)/(4c) > c + 6e1  and  sqrt2 > c + 6e1
    # first: 2 sqrt2 > 4c(c+6e1) - 3 =: Q ; Q > 0 here, so  8 > Q^2
    Q = 4 * c * (c + 6 * e1) - 3
    I1 = (Q <= 0) or (8 > Q * Q)
    I1b = (c + 6 * e1) ** 2 < 2
    Qo = 4 * c * c - 3 + 12 * c * e1       # ord: z0 > 0 <=> (3+2sqrt2)/(4c) > c + 3e1
    ORD = (Qo <= 0) or (8 > Qo * Qo)
    E = eps / (2 * bmin * bmin) < e1
    T = (c + F(3, 2) * e1) ** 2 < F(3, 2)
    K1 = (k - 2) * e1 >= c
    # Lemma 4 smoothness range used: [w2min, R2+eps] inside [1/2, 2]; w2min >= z_cut(bmin) - 2e1 = bmin - 2e1 (z_cut = beta there)
    L4 = (bmin - 2 * e1 > F(1, 2)) and (R2 + eps < 2)
    # Lemma 3 modulus range: max(w2max + e1, R2 + eps) <= R2 + eps < 2
    L3 = R2 + eps < 2
    out = dict(I1=I1 and I1b, ord=ORD, E=E, T2T3=T, K1=K1, L4range=L4, L3range=L3)
    # numeric margins for the report (floats only for printing)
    import math
    z0lb = min(math.sqrt(2), (3 + 2 * math.sqrt(2)) / (4 * float(c))) - float(c) - 3 * float(e1)
    marg = dict(Z0LB=z0lb, I1=z0lb - 3 * float(e1), T=math.sqrt(1.5) - 1.5 * float(e1) - float(c),
                E=float(eps / (2 * bmin * bmin)), R1=float(R1), R2=float(R2))
    return out, marg

if __name__ == '__main__':
    for (cs, e1, k) in [('1.2070', F(1, 10**5), 380000), ('1.2071', F(1, 10**6), 3800000),
                        ('1.20711', F(1, 10**6), 3800000), ('1.2071068', F(1, 10**7), 38000000),
                        ('1.20710', F(1, 10**5), 380000)]:
        c = F(cs)
        o, m = run(c, e1, k)
        print('c = %-10s e1 = %-10s k = %-9d  %s  ALL %s' % (cs, e1, k, ' '.join('%s:%s' % (n, 'OK' if v else 'FAIL') for n, v in o.items()),
                                                              'PASS' if all(o.values()) else 'FAIL'))
        print('    z0 lower bound %+.4e  I1 margin %+.4e  T2/T3 margin %+.4e  E %.3e  R1 %.7f R2 %.7f' %
              (m['Z0LB'], m['I1'], m['T'], m['E'], m['R1'], m['R2']))
    # sup of c certifiable at given e1 by I1: (3+2sqrt2)/(4c) - c = 6e1
    import math
    for e1 in (1e-5, 1e-6):
        a = 3 + 2 * math.sqrt(2)
        cmax = (-6 * e1 + math.sqrt(36 * e1 * e1 + a)) / 2
        print('I1 ceiling at e1 = %g: c < %.9f  (ceiling e1 -> 0: (1+sqrt2)/2 = %.9f)' % (e1, cmax, (1 + math.sqrt(2)) / 2))
