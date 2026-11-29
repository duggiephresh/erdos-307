"""brute_tree8.py -- TREE8: the two new combinatorial inputs taken from Lemma U (TREE5), exact arithmetic.

  (J2)  depth j >= 2:     log(d/t) + (1/2) log p0 >= (5/6) log B        [exact: (d/t)^6 p0^3 >= B^5]
  (M2)  j = 1, |Pi| >= 2: log t + 2 log p0 < log A                      [exact: t p0^2 < A]
Controls (must fail somewhere): (J2) with 6/7 in place of 5/6; (M2) with t p0^3 < A.
MUTATION: p0 := max Pi instead of min Pi must violate (M2) somewhere.
Instances: (I) integers: random subsets of primes < 600, windows A < B with B = A^theta, theta in (1.01, 3);
           (II) abstract exact rational levels (Add), A = 1, B in (1.01, 3), nested constructions of depth <= 4.
decompose() is copied verbatim from TREE7/brute_U7.py (itself a verbatim copy of TREE5/brute_univ.py).
Run: nice -n 19 python3 -I -B brute_tree8.py > brute_tree8.out
"""
from fractions import Fraction as F
import random, math
random.seed(20261201)

class Mult:
    one = 1
    @staticmethod
    def mul(a, b): return a * b
    @staticmethod
    def div(a, b): return F(a, 1) / b if not isinstance(a, F) else a / b
class Add:
    one = F(0)
    @staticmethod
    def mul(a, b): return a + b
    @staticmethod
    def div(a, b): return a - b

def P_(xs, ar):
    r = ar.one
    for x in xs: r = ar.mul(r, x)
    return r

def divisors_hit(ps, A, B, ar):
    vals = [ar.one]
    for p in ps:
        vals += [ar.mul(v, p) for v in vals]
    return any(A <= v <= B for v in vals)

# ---- copied verbatim from TREE5/brute_univ.py ----
def decompose(ps, A, B, ar):
    """ps sorted increasing (primes or levels). Returns dict or None if not a jumper."""
    if divisors_hit(ps, A, B, ar): return None
    if P_([p for p in ps if p <= B], ar) < A: return None
    fails = []
    Ai, Bi = A, B
    S = list(ps)
    qs = []
    # first jump on S = all primes, window (A, B)
    def jump(S, Ai):
        acc = ar.one
        for p in S:
            acc = ar.mul(acc, p)
            if acc >= Ai: return p
        return None
    q = jump(S, Ai)
    while True:
        h = [p for p in S if p < q]
        Ah, Bh = Ai, Bi
        if not (q < Ai): fails.append('U0 q<A_{i-1}')
        if not (P_(h, ar) < Ai): fails.append('U0 h<A_{i-1}')
        if not (ar.mul(P_(h, ar), q) > Bi): fails.append('U0 hq>B_{i-1}')
        qs.append(q)
        Ai, Bi = ar.div(Ai, q), ar.div(Bi, q)
        g = [p for p in h if p <= Bi]
        G = P_(g, ar)
        if Ai <= G <= Bi: fails.append('U0 g in window')
        if G < Ai:
            t = g; Pi = [p for p in h if p > Bi]
            if not Pi: fails.append('U0 Pi empty'); return {'fails': fails}
            return dict(fails=fails, qs=qs, t=t, Pi=Pi, h1=[p for p in ps if p < qs[0]], hj=h, Aj=Ai, Bj=Bi)
        S = g
        q = jump(S, Ai)
        if q is None: fails.append('U0 no q'); return {'fails': fails}
# ---- end of copy ----

def primes_upto(n):
    s = [1] * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if s[i]:
            for j in range(i * i, n + 1, i): s[j] = 0
    return [i for i in range(n + 1) if s[i]]
PR = primes_upto(600)

stats = dict(n=0, J2=0, M2=0, vJ2=0, vM2=0, cJ2=0, cM2=0, mut=0, mutn=0)
def check(D, B, A, ar, mode):
    if D is None or D.get('fails'): 
        if D is not None and D.get('fails'): print('Lemma U failure', D['fails'])
        return
    stats['n'] += 1
    qs, t, Pi = D['qs'], D['t'], D['Pi']; p0 = min(Pi)
    T = P_(t, ar); Q = P_(qs, ar)
    if len(qs) >= 2:
        stats['J2'] += 1
        if mode == 'mult':
            if not (Q ** 6 * p0 ** 3 >= B ** 5): stats['vJ2'] += 1
            if not (Q ** 14 * p0 ** 7 >= B ** 12): stats['cJ2'] += 1
        else:
            if not (6 * Q + 3 * p0 >= 5 * B): stats['vJ2'] += 1
            if not (14 * Q + 7 * p0 >= 12 * B): stats['cJ2'] += 1
    if len(qs) == 1 and len(Pi) >= 2:
        stats['M2'] += 1
        pm = max(Pi)
        if mode == 'mult':
            if not (T * p0 * p0 < A): stats['vM2'] += 1
            if not (T * p0 ** 3 < A): stats['cM2'] += 1
            stats['mutn'] += 1
            if not (T * pm * pm < A): stats['mut'] += 1
        else:
            if not (T + 2 * p0 < A): stats['vM2'] += 1
            if not (T + 3 * p0 < A): stats['cM2'] += 1
            stats['mutn'] += 1
            if not (T + 2 * pm < A): stats['mut'] += 1

# (I) integers
for it in range(150000):
    ps = sorted(random.sample(PR[:random.choice([25, 60, 109])], random.randint(3, 9)))
    A = random.randint(10, 40000); theta = random.uniform(1.01, 3.0)
    B = F(int(A ** theta) + random.randint(0, 3))
    if B <= A: continue
    check(decompose(ps, F(A), B, Mult), B, F(A), Mult, 'mult')
nI = dict(stats)
# (II) abstract levels, including nested depth constructions
for it in range(150000):
    Bv = F(random.randint(101, 300), 100); Av = F(1)
    m = random.randint(3, 10)
    ps = sorted(F(random.randint(1, 300), 300) for _ in range(m))
    if random.random() < 0.5:                       # nested: chains of jump primes just above B/A
        z = Bv - Av
        ps = sorted(ps[:3] + [z + F(random.randint(1, 60), 300) for _ in range(random.randint(2, 5))])
    ps = sorted(set(ps))                            # distinct levels (real primes are distinct)
    check(decompose(ps, Av, Bv, Add), Bv, Av, Add, 'add')
print('jumpers checked: %d (integers %d, abstract %d)' % (stats['n'], nI['n'], stats['n'] - nI['n']))
print('(J2) depth >= 2 instances: %d, violations %d ; CONTROL 6/7: failures %d (must be > 0)' % (stats['J2'], stats['vJ2'], stats['cJ2']))
print('(M2) j = 1, |Pi| >= 2 instances: %d, violations %d ; CONTROL t p0^3 < A: failures %d (must be > 0)' % (stats['M2'], stats['vM2'], stats['cM2']))
print('MUTATION p0 := max Pi in (M2): %d instances, violations %d (must be > 0)' % (stats['mutn'], stats['mut']))
ok = stats['vJ2'] == 0 and stats['vM2'] == 0 and stats['cJ2'] > 0 and stats['cM2'] > 0 and stats['mut'] > 0 and stats['J2'] > 0 and stats['M2'] > 0
print('RESULT:', 'ALL PASS' if ok else 'SOME FAIL')
