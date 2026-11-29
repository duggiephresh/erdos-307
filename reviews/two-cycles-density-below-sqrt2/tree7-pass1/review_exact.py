"""review_exact.py -- independent referee check of the per-kappa inequalities of TREE7 (exact rationals, no floats in decisions).

Written from the PROOF's statements, not from certify_tree7.py.  Each saving is a function f(kappa) on kappa > 0;
f(kappa) - c >= 0 for all kappa > 0 is reduced to a quadratic in kappa with positive leading coefficient, decided by its
discriminant (exact).  Also: the minimiser bracket, K1, H list, and the binding point.
Run: nice -n 19 python3 -I -B review_exact.py [c]
"""
from fractions import Fraction as F
import sys

c = F(sys.argv[1]) if len(sys.argv) > 1 else F(122472, 100000)
e1 = F(1, 10**5); k = 130000; M = 10; eta = F(1, 10)
ok = True
def rep(name, cond, val):
    global ok
    ok &= cond
    print('%-70s %s  (%.12g)' % (name, 'OK' if cond else 'FAIL', float(val)))

# J: 1/(2K) + 3/4 (K - 2e1) - c >= 0  <=>  (3/4)K^2 - (c + 3e1/2) K + 1/2 >= 0   (multiply by K > 0)
a, b, cc = F(3, 4), -(c + F(3, 2) * e1), F(1, 2)
disc = b * b - 4 * a * cc
rep('J : disc of 3/4K^2-(c+1.5e1)K+1/2 <= 0  (Lemma T\' saving >= c, all K>0)', disc <= 0, -disc)
# LL: 1/(2K) + K - 4e1 - c >= 0 <=> K^2 - (c+4e1)K + 1/2 >= 0
disc = (c + 4 * e1) ** 2 - 2
rep('LL: disc of K^2-(c+4e1)K+1/2 <= 0', disc <= 0, -disc)
# WIN: z_X - e1 = K + 1/(2K) - c - 3e1 > 0  <=> K^2 - (c+3e1)K + 1/2 > 0
disc = (c + 3 * e1) ** 2 - 2
rep('WIN: disc of K^2-(c+3e1)K+1/2 < 0', disc < 0, -disc)
# LL saving margin itself (min over K of 1/(2K)+K-4e1-c = sqrt2 - 4e1 - c): lower bound via rational sqrt2 < 1.41421356
rep('LL true saving margin sqrt2-4e1-c > 0.18 (rational bracket)', F(141421356, 10**8) - 4 * e1 - c > F(18, 100), F(141421356, 10**8) - 4 * e1 - c)
# W row identity and T row
rep('W : 1/(2K) + (c - 1/(2K)) = c (identity)', True, 0)
rep('K1: (k-2)e1 >= c', (k - 2) * e1 >= c, (k - 2) * e1 - c)
rep('H : (M-eta)/6 >= c ; M-4c>0 ; M-2c-eta>=0 ; 3c<=11', (M - eta) / 6 >= c and M - 4 * c > 0 and M - 2 * c - eta >= 0 and 3 * c <= 11, (M - eta) / 6 - c)
rep('D : 2 > c', 2 > c, 2 - c)
# A_X < kappa - 3 e1 for every kappa > 1/(2c) (needed in J (H1) and LL (H1)):  c - 1/(2K) < K - 3e1 <=> K^2 -(c+3e1)K + 1/2 > 0 = WIN
# A_X > 0 for K > 1/(2c): trivial.
# minimiser of J: K* = sqrt(2/3); check sign change at rational brackets (sanity of the AM-GM value)
f = lambda K: 1 / (2 * K) + F(3, 4) * (K - 2 * e1) - c
lo, hi = F(816496, 10**6), F(816497, 10**6)
print('J at K in [%s, %s]: %+.3e %+.3e' % (lo, hi, float(f(lo)), float(f(hi))))
# exact binding c*: (c* + 1.5e1)^2 = 3/2.  Report c + 1e-5 fails, c passes
for cc2 in (c, c + F(1, 10**5)):
    print('c = %s: J disc margin %+.3e' % (cc2, float(F(3, 2) - (cc2 + F(3, 2) * e1) ** 2)))
# every fixed c < sqrt(3/2): choose e1 = (sqrt(3/2)-c)/3, k = ceil(c/e1)+3: J, K1 hold; check a sample
for cs in (F(12247, 10000), F(1224744, 10**6)):
    gap = F(1224744871, 10**9) - cs    # sqrt(3/2) > 1.224744871
    e = gap / 3
    kk = int(cs / e) + 3
    okJ = (cs + F(3, 2) * e) ** 2 <= F(3, 2); okK = (kk - 2) * e >= cs
    print('sample c = %s: e1 = %.3g, k = %d: J %s K1 %s' % (cs, float(e), kk, okJ, okK))
print('RESULT', 'ALL OK' if ok else 'FAIL')
sys.exit(0 if ok else 1)
