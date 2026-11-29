"""brute_U7.py -- TREE7: the combinatorial input of Lemma T' (= T1-T4 of TREE6 Sec. 3) on the TREE7 windows.

TREE7's windows W_X = [A_X, B_X] (levels A_X = c - 1/(2 kappa), B_X = kappa - 2 e1) can be WIDE: log B/log A ranges over
(1 + z/A, infinity) with z >= sqrt2 - c - 2e1, and log B / log A -> infinity as kappa -> 1/(2c).  TREE6 tested B <= A^2
(integers) and B <= 1.9 A (abstract).  Here: B = A^theta with theta up to 12 (integers) and B/A up to 25 (abstract levels),
plus windows of the exact TREE7 shape at c = 1.2247.  decompose()/check() are copied verbatim from TREE6/brute_T.py
(which copied decompose() verbatim from TREE5/brute_univ.py).
Controls C1-C4 as TREE6 (must fail somewhere).  MUTATION test: two mutated decompositions (t := n_{<q_j} instead of g_j;
p0 := max Pi instead of min Pi) must produce violations of T1-T4.
Run: nice -n 19 python3 -I -B brute_U7.py > brute_U7.out
"""
from fractions import Fraction as F
from itertools import combinations
import random

random.seed(20261130)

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

def gt_pow(ar, lhs_terms, rhs_terms):
    """compare prod x^e (lhs) > prod y^f (rhs) exactly; terms: list of (value, exponent as Fraction). Mult: compare
    via integer powers after clearing denominators of exponents (exponents here have denominators 1 or 2)."""
    if ar is Add:
        return sum(e * x for x, e in lhs_terms) > sum(f * y for y, f in rhs_terms)
    L = F(1); R = F(1)
    for x, e in lhs_terms: L *= F(x) ** int(2 * e)
    for y, f in rhs_terms: R *= F(y) ** int(2 * f)
    return L > R

def check(ps, A, B, ar, st, ct):
    D = decompose(ps, A, B, ar)
    if D is None: return
    fails = list(D['fails'])
    if 'qs' not in D:
        st['viol'] += 1; st['ex'].append((ps, A, B, fails)); return
    qs, t, Pi = D['qs'], D['t'], D['Pi']
    p0 = min(Pi); T = P_(t, ar); Q = P_(qs, ar); d = ar.mul(T, Q); D0 = ar.mul(p0, Q)
    # T1
    if p0 in qs or len(set(qs)) != len(qs) or any(x not in ps for x in qs + [p0]): fails.append('T1 D0 | n')
    if not (D0 > B): fails.append('T1 D0>B')
    # T2
    if not gt_pow(ar, [(D0, F(1))], [(p0, F(2))]): fails.append('T2 p0^2<D0')
    # T3
    if not (d < A): fails.append('T3 d<A')
    if any(x not in ps for x in t) or any(x in t for x in qs): fails.append('T3 d | n')
    if sorted(p for p in ps if p < p0) != sorted(t): fails.append('T3 n_{<p0}=t')
    if any(not (x > p0) for x in qs): fails.append('T3 primes of d/t > p0')
    # T4
    if not gt_pow(ar, [(Q, F(4)), (p0, F(2))], [(D0, F(3))]): fails.append('T4')
    # controls
    if not (Q > B): ct['C1'] += 1
    if not gt_pow(ar, [(Q, F(5)), (p0, F(5, 2))], [(D0, F(4))]): ct['C2'] += 1
    if not (ar.mul(p0, qs[0]) > B): ct['C3'] += 1
    if not gt_pow(ar, [(A, F(3, 2))], [(D0, F(1))]): ct['C4'] += 1
    j, m = len(qs), len(Pi)
    key = 'S1' if (j == 1 and m == 1) else 'j=%d,m=%d' % (j, m)
    st['types'][key] = st['types'].get(key, 0) + 1
    st['n'] += 1
    if fails:
        st['viol'] += 1
        if len(st['ex']) < 5: st['ex'].append((ps, A, B, fails))

def new(): return dict(n=0, viol=0, types={}, ex=[]), dict(C1=0, C2=0, C3=0, C4=0)
def report(name, st, ct):
    print('%-60s instances %7d  violations %d' % (name, st['n'], st['viol']))
    print('   types %s' % dict(sorted(st['types'].items())))
    print('   controls (must be > 0): C1 %d, C2 %d, C3 %d, C4 %d' % (ct['C1'], ct['C2'], ct['C3'], ct['C4']))
    for e in st['ex'][:3]: print('   EXAMPLE', e)


PR = [p for p in range(2, 400) if all(p % q for q in range(2, int(p ** 0.5) + 1))]

# ---------------- integers, wide windows ----------------
st, ct = new()
ABs = []
for Anum in [3, 5, 7, 11, 20, 31, 50, 97, 150, 300, 777, 1500]:
    for th in [F(21, 20), F(3, 2), F(2), F(5, 2), F(3), F(4), F(5), F(7), F(9), F(12)]:
        A = F(Anum); Bf = float(Anum) ** float(th)
        if Bf > 10 ** 30: continue
        B = F(int(Bf) + 1)
        if B > A: ABs.append((A, B))
for r in range(2, 7):
    for S in combinations(PR[:16], r):
        for (A, B) in ABs: check(list(S), A, B, Mult, st, ct)
report('integers: subsets<=6 of first 16 primes, %d wide (A,B), theta<=12' % len(ABs), st, ct)

st, ct = new()
for it in range(30000):
    S = sorted(random.sample(PR, random.randint(3, 10)))
    A = F(random.randint(3, 10 ** 4)); th = F(random.randint(1050, 12000), 1000)
    Bf = float(A) ** float(th)
    if Bf > 10 ** 40: continue
    B = F(int(Bf) + 1)
    if B <= A: continue
    check(S, A, B, Mult, st, ct)
report('integers: random subsets<=10 of primes<400, theta in (1.05,12)', st, ct)

def rnd(lo, hi): return F(random.randint(int(lo * 10 ** 6), int(hi * 10 ** 6)), 10 ** 6)

# ---------------- abstract levels, wide windows ----------------
st, ct = new()
for it in range(150000):
    a = F(1); b = rnd(1.2, 25) if random.random() < 0.6 else rnd(2.0, 4.0)
    z = b - a
    pts = [a / 2, b / 2, a / 3, b / 3, b / 4, a / 4, b - a / 2, b - a / 3, a, a - F(1, 1000), b / 2 + F(1, 1000)]
    lv = []
    for _ in range(random.randint(2, 10)):
        r = random.random()
        if r < 0.5: lv.append(max(F(1, 10 ** 6), random.choice(pts) + rnd(-0.03, 0.03)))
        elif r < 0.8: lv.append(rnd(0.0005, 0.5))
        else: lv.append(rnd(0.001, float(b) * 1.2))
    check(sorted(set(lv)), a, b, Add, st, ct)
report('abstract levels, A=1, B in (1.2,25), clustered', st, ct)

# ---------------- abstract levels, exact TREE7 windows at c = 1.2247 ----------------
st, ct = new()
c7 = F(12247, 10000); e1 = F(1, 10 ** 5)
for it in range(150000):
    kap = rnd(0.40827, 0.4083) if random.random() < 0.1 else rnd(0.4083, 3.0)
    A = c7 - 1 / (2 * kap); B = kap - 2 * e1
    if A <= 0: continue
    pts = [A / 2, B / 2, A / 3, B / 3, B - A / 2, B - A / 3, A, B / 2 + F(1, 10 ** 5)]
    lv = []
    for _ in range(random.randint(2, 10)):
        r = random.random()
        if r < 0.5: lv.append(max(F(1, 10 ** 7), random.choice(pts) + rnd(-0.02, 0.02)))
        elif r < 0.8: lv.append(rnd(0.00001, float(A)))
        else: lv.append(rnd(0.0001, float(B) * 1.3))
    check(sorted(set(lv)), A, B, Add, st, ct)
report('abstract levels, TREE7 windows (A_X, B_X), kappa in (1/(2c), 3)', st, ct)

# ---------------- constructed nested jumpers, wide windows and TREE7 windows ----------------
def constructed(a, b, st, ct, depth_max=6):
    z = b - a
    lv = []; Ai, Bi = a, b
    for i in range(random.randint(1, depth_max)):
        lo = z + F(1, 10 ** 6); hi = Ai - F(1, 10 ** 6)
        if hi <= lo: break
        q = rnd(float(lo), float(hi)); lv.append(q); Ai, Bi = Ai - q, Bi - q
    if not lv: return
    for _ in range(random.randint(1, 3)):
        if Bi < F(1, 10 ** 4): break
        lv.append(Bi + rnd(0.000001, max(0.000002, float(min(lv)) * 0.6)))
    for _ in range(random.randint(0, 4)):
        if Ai > F(2, 10 ** 4): lv.append(rnd(0.0001, max(0.0002, float(Ai) * 0.9)))
    for _ in range(random.randint(0, 3)): lv.append(rnd(0.001, float(b) * 1.5))
    check(sorted(set(x for x in lv if x > 0)), a, b, Add, st, ct)

st, ct = new()
for it in range(120000):
    constructed(F(1), rnd(1.2, 25) if random.random() < 0.7 else rnd(1.2, 2.5), st, ct)
report('abstract levels, constructed jumpers, A=1, B in (1.2,25)', st, ct)
st, ct = new()
for it in range(120000):
    kap = rnd(0.40827, 0.42) if random.random() < 0.2 else rnd(0.42, 3.0)
    A = c7 - 1 / (2 * kap); B = kap - 2 * e1
    if A <= 0: continue
    constructed(A, B, st, ct)
report('abstract levels, constructed jumpers, TREE7 windows', st, ct)

# ---------------- MUTATION test ----------------
def mutate(which):
    def dec(ps, A, B, ar):
        D = decompose(ps, A, B, ar)
        if D is None or 'qs' not in D: return D
        D = dict(D)
        if which == 't=n_{<q_j}':
            D['t'] = [p for p in D['hj']]          # whole h_j (includes Pi): wrong t
        elif which == 'p0=max Pi':
            D['Pi'] = [max(D['Pi'])] + [p for p in D['Pi'] if p != max(D['Pi'])]
            D['p0override'] = max(D['Pi'])
        return D
    return dec

def check_mut(dec, ps, A, B, ar, cnt):
    D = dec(ps, A, B, ar)
    if D is None or 'qs' not in D: return
    qs, t = D['qs'], D['t']
    p0 = D.get('p0override', min(D['Pi'])); T = P_(t, ar); Q = P_(qs, ar); d = ar.mul(T, Q); D0 = ar.mul(p0, Q)
    bad = (not (D0 > B)) or (not gt_pow(ar, [(D0, F(1))], [(p0, F(2))])) or (not (d < A)) \
        or sorted(p for p in ps if p < p0) != sorted(t) or (not gt_pow(ar, [(Q, F(4)), (p0, F(2))], [(D0, F(3))]))
    cnt['n'] += 1; cnt['bad'] += bad

for which in ('t=n_{<q_j}', 'p0=max Pi'):
    cnt = dict(n=0, bad=0); dec = mutate(which)
    random.seed(7)
    for it in range(60000):
        a = F(1); b = rnd(1.05, 6)
        lv = sorted(set(rnd(0.0005, float(b) * 1.1) for _ in range(random.randint(3, 9))))
        check_mut(dec, lv, a, b, Add, cnt)
    print('MUTATION %-14s jumpers %6d, violations of T1-T4: %d   (must be > 0)' % (which, cnt['n'], cnt['bad']))
