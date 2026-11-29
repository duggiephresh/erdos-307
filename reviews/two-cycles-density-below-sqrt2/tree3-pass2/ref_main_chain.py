"""ref_main_chain.py -- brute force for Lemma 7' (TREE3 Sec. 4): if primes r1<...<rt of squarefree N satisfy
r_j <= K*r1...r_{j-1}, consecutive divisors of N have ratio <= K.  Exact (Fractions); 'primes' = distinct rationals >1
(the proof never uses primality).  Control: one element pushed above K*prefix (the statement then may fail).
Run: nice -n 19 python3 -I -B ref_main_chain.py > ref_main_chain.out"""
import random
from fractions import Fraction as F
def divs(ps):
    d = [F(1)]
    for p in ps: d += [x * p for x in d]
    return sorted(d)
def maxratio(ps):
    d = divs(ps); return max(b / a for a, b in zip(d, d[1:]))
rng = random.Random(20261129)
viol = inst = 0; ctl = ctlfail = 0
for it in range(20000):
    K = F(rng.randint(2, 50), rng.randint(1, 5))
    if K <= 1: continue
    t = rng.randint(1, 8)
    ps = []; pre = F(1)
    for j in range(t):
        lo = ps[-1] if ps else F(1)
        hi = K * pre
        if hi <= lo: break
        u = rng.choice([F(1), F(rng.randint(1, 999), 1000), F(rng.randint(1, 99), 10**6)])
        p = lo + (hi - lo) * u
        if p == lo: p = lo + (hi - lo) / 7
        ps.append(p); pre *= p
    if not ps: continue
    inst += 1
    if maxratio(ps) > K: viol += 1
    # control: insert an element above K * prefix at a random position j>=1
    if len(ps) >= 2:
        j = rng.randint(1, len(ps) - 1)
        pre = F(1)
        for p in ps[:j]: pre *= p
        bad = K * pre * F(rng.randint(1001, 3000), 1000)
        qs = sorted(set(ps[:j] + [bad] + [x * bad for x in ps[j:]]))
        # keep increasing order consistent: elements after are scaled to stay above bad
        ctl += 1
        if maxratio(qs) > K: ctlfail += 1
print('Lemma 7prime: %d instances, %d violations' % (inst, viol))
print('control (one element > K*prefix): %d instances, %d with a gap > K' % (ctl, ctlfail))
