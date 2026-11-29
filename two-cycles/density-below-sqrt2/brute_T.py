"""brute_T.py -- brute-force test of the combinatorial input of Lemma T (TREE6.md Sec. 3), exact arithmetic.

Lemma U (TREE5) is re-run verbatim (decompose() copied from TREE5/brute_univ.py) on every jumper n (squarefree, no divisor
in [A, B], n_{<=B} >= A), giving t, p0, q_1..q_j, d = t q_1..q_j.  Lemma T needs, for EVERY jumper (no type split):
  T1  D0 := p0 q_1 ... q_j divides n and D0 > B
  T2  p0^2 < D0                                   (p0 < q_j)
  T3  d | n, d < A, n_{<p0} = t, every prime of d/t exceeds p0
  T4  (d/t)^4 p0^2 > D0^3, i.e. log(d/t) + (1/2) log p0 > (3/4) log D0      (the saving of case (ii))
Controls (must FAIL somewhere):
  C1  q_1 ... q_j > B             (D0 without the gap prime)
  C2  (d/t)^5 p0^(5/2) > D0^4     (exponent 0.8 instead of 3/4 in T4)
  C3  p0 q_1 > B                  (only the first jump prime)
  C4  D0 < A^(3/2)                (an upper bound that is false in general; D0 < A^2 is what holds)
Sets: as TREE5 (integers, abstract exact levels), plus abstract levels with B/A -> 1 (z0 down to 10^-3), the regime of TREE6.
Run: nice -n 19 python3 -I -B brute_T.py > brute_T.out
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

st, ct = new()
ABs = []
for Anum in [20, 31, 50, 97, 150, 300, 777, 1500, 4000, 10007, 30000]:
    for th in [F(21, 20), F(11, 10), F(6, 5), F(5, 4), F(4, 3), F(3, 2), F(8, 5), F(2)]:
        A = F(Anum); B = F(int(Anum ** float(th)) + 1)
        if B > A: ABs.append((A, B))
for r in range(2, 7):
    for S in combinations(PR[:16], r):
        for (A, B) in ABs: check(list(S), A, B, Mult, st, ct)
report('integers: subsets<=6 of first 16 primes, %d (A,B)' % len(ABs), st, ct)

st, ct = new()
for it in range(40000):
    S = sorted(random.sample(PR, random.randint(3, 9)))
    A = F(random.randint(30, 10 ** 6)); th = F(random.randint(1002, 2000), 1000)
    B = F(int(float(A) ** float(th)) + 1)
    if B <= A: continue
    check(S, A, B, Mult, st, ct)
report('integers: random subsets<=9 of primes<400, random (A,B)', st, ct)

def rnd(lo, hi): return F(random.randint(int(lo * 10 ** 6), int(hi * 10 ** 6)), 10 ** 6)
st, ct = new()
for it in range(200000):
    a = F(1); b = rnd(1.001, 1.9) if random.random() < 0.6 else rnd(1.001, 1.05)
    z = b - a
    pts = [z, a / 2, b / 2, a / 3, b / 3, b / 4, a / 4, b - a / 2, b - a / 3, 2 * z, a - z, a - 2 * z, (b - 2 * z) / 2, a / 2 - z]
    lv = []
    for _ in range(random.randint(2, 9)):
        r = random.random()
        if r < 0.55: lv.append(max(F(1, 10 ** 6), random.choice(pts) + rnd(-0.03, 0.03)))
        elif r < 0.8: lv.append(rnd(0.0005, 0.12))
        else: lv.append(rnd(0.001, 1.2))
    check(sorted(set(lv)), a, b, Add, st, ct)
report('abstract levels, A=1, B in (1.001,1.9), clustered', st, ct)

st, ct = new()
for it in range(150000):
    a = F(1); b = rnd(1.001, 1.6) if random.random() < 0.5 else rnd(1.001, 1.03); z = b - a
    lv = []; Ai, Bi = a, b; ok = True
    for i in range(random.randint(1, 6)):
        lo = z + F(1, 10 ** 6); hi = Ai - F(1, 10 ** 6)
        if hi <= lo: ok = False; break
        q = rnd(float(lo), float(hi)); lv.append(q); Ai, Bi = Ai - q, Bi - q
    if not ok: continue
    for _ in range(random.randint(1, 3)):
        if Bi < F(1, 10 ** 4): break
        lv.append(Bi + rnd(0.000001, max(0.000002, float(min(lv)) * 0.6)))
    for _ in range(random.randint(0, 4)): lv.append(rnd(0.0001, max(0.0002, float(Bi) * 0.9 if Bi > 0 else 0.0002)))
    for _ in range(random.randint(0, 3)): lv.append(rnd(0.001, 1.5))
    check(sorted(set(x for x in lv if x > 0)), a, b, Add, st, ct)
report('abstract levels, constructed nested jumpers (depth<=6)', st, ct)
