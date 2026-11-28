# sanity test of certify_U.lower(): lower(box) <= V(pt) for random rational points pt in random boxes (exact)
import random
from fractions import Fraction as F
from certify_U import lower, V
random.seed(7); bad = 0; N = 3000
for _ in range(N):
    def iv(lo=600, hi=3500):
        a = random.randint(lo, hi); w = random.choice([1, 5, 20, 100, 400]); return F(a, 1000), F(a + w, 1000)
    lb, la = iv(), iv(); tb = (lb[0] + F(random.randint(0, 300), 1000),) ; tb = (tb[0], tb[0] + F(random.choice([1, 5, 50, 300]), 1000))
    ta = (la[0] + F(random.randint(0, 300), 1000),); ta = (ta[0], ta[0] + F(random.choice([1, 5, 50, 300]), 1000))
    box = {'lb': lb, 'la': la, 'tb': (max(tb[0], lb[0]), tb[1]), 'ta': (max(ta[0], la[0]), ta[1])}
    L = lower(box)
    for _ in range(5):
        p = {k: box[k][0] + (box[k][1] - box[k][0]) * F(random.randint(0, 100), 100) for k in box}
        if p['tb'] < p['lb'] or p['ta'] < p['la']: continue
        if V(p)[0] < L: bad += 1
print('soundness: %d violations in %d boxes x 5 points' % (bad, N))
