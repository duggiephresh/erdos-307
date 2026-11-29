"""brute_univ.py -- brute-force test of Lemma U (universal jumper decomposition) of TREE5.md, exact arithmetic.

For squarefree n with no divisor in [A, B] and n_{<=B} >= A (a "jumper"), Lemma U builds, with NO hypothesis on A < B:
  q_1 = smallest prime with n_{<=q_1} >= A, h_1 = n_{<q_1};  A_i = A/(q_1..q_i), B_i = B/(q_1..q_i);
  g_i = (h_i)_{<=B_i};  if g_i >= A_i: q_{i+1} = smallest prime of g_i with (g_i)_{<=q} >= A_i, h_{i+1} = (g_i)_{<q_{i+1}};
  stop at the first j with g_j < A_j:  t = g_j, Pi_j = primes of h_j above B_j (m = #Pi_j >= 1), p0 = min Pi_j,
  d = t q_1 ... q_j.   "S1" := (j = 1 and m = 1).
Claims tested (all exact: integers / Fractions, levels as exact rationals):
  U0  recursion well defined: g_i not in [A_i, B_i]; q_i < A_{i-1}; h_i < A_{i-1}; h_i q_i > B_{i-1}; Pi_j nonempty
  U1  d | n, d < A
  U2  n_{<p0} = t ;  t < (A/B) p0 ;  p0 > B/A
  U3  p0 < q_j < ... < q_1 ;  every q_i > B/A
  U4  p0 q_1...q_j > B
  U5  S1:      (d/t)^4 p0^2 > B^3            (log(d/t) + log(p0)/2 > (3/4) log B)
      non-S1:  (d/t)^4 p0^2 A > B^4          (log(d/t) + log(p0)/2 > log B - (1/4) log A)
  U6  S1 coincides with TREE3's type S1: h_1 = tP, B/q < P < q, t < A/q, primes of t <= B/q  (and q^2 > B)
Controls (must FAIL somewhere, showing the test has teeth):
  C1  the non-S1 bound claimed for S1 jumpers
  C2  non-S1 bound with exponent 0.3 instead of 1/4 (log B - 0.3 log A replaced by log B - 0.2 log A)
  C3  h_1 = n_{<q_1} in place of t in U2 (i.e. claim n_{<p0} = h_1 / Pi)  -> replaced by: claim t = n_{<q_j}
  C4  S1 bound with exponent 0.8 instead of 3/4
Run: nice -n 19 python3 -I -B brute_univ.py > brute_univ.out
"""
from fractions import Fraction as F
from itertools import combinations
import random, sys

random.seed(20261129)

def prod(xs, one):
    r = one
    for x in xs: r = r * x if one == 1 else r + x
    return r

class Mult:   # integers: product, compare by value
    one = 1
    @staticmethod
    def mul(a, b): return a * b
    @staticmethod
    def div(a, b): return F(a, 1) / b if not isinstance(a, F) else a / b
class Add:    # abstract levels: "product" = sum of levels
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

def check(ps, A, B, ar, stats, ctr):
    D = decompose(ps, A, B, ar)
    if D is None: return
    fails = list(D['fails'])
    if 'qs' not in D:
        stats['viol'] += 1; stats['examples'].append((ps, A, B, fails)); return
    qs, t, Pi = D['qs'], D['t'], D['Pi']
    j, m = len(qs), len(Pi)
    S1 = (j == 1 and m == 1)
    T = P_(t, ar); Q = P_(qs, ar); p0 = min(Pi); d = ar.mul(T, Q)
    RA = ar.div(B, A)   # B/A
    # U1
    if not (d < A): fails.append('U1 d<A')
    # U2
    below = [p for p in ps if p < p0]
    if sorted(below) != sorted(t): fails.append('U2 n_{<p0}=t')
    if ar is Mult:
        if not (T * B < A * p0): fails.append('U2 t<(A/B)p0')
    else:
        if not (T + B < A + p0): fails.append('U2 t<(A/B)p0')
    if not (p0 > RA): fails.append('U2 p0>B/A')
    # U3
    chain = [p0] + qs[::-1]
    if any(not (chain[i] < chain[i + 1]) for i in range(len(chain) - 1)): fails.append('U3 order')
    if any(not (qq > RA) for qq in qs): fails.append('U3 q>B/A')
    # U4
    if not (ar.mul(p0, Q) > B): fails.append('U4')
    # U5 and controls
    if ar is Mult:
        lhs4 = F(Q) ** 4 * p0 ** 2          # (d/t)^4 p0^2
        s1 = lhs4 > B ** 3
        ns1 = lhs4 * A > B ** 4
        c2 = (F(Q) ** 10 * p0 ** 5 * A ** 2 > B ** 10)          # log(d/t)+log p0/2 > log B - 0.2 log A
        c4 = (F(Q) ** 5 * p0 ** F(5, 2) > B ** 4) if False else (F(Q) ** 10 * p0 ** 5 > B ** 8)  # > 0.8 log B
    else:
        lhs = Q + p0 / 2
        s1 = lhs > F(3, 4) * B
        ns1 = lhs > B - A / 4
        c2 = lhs > B - A / 5
        c4 = lhs > F(4, 5) * B
    if S1 and not s1: fails.append('U5 S1')
    if (not S1) and not ns1: fails.append('U5 nonS1')
    if S1 and not ns1: ctr['C1'] += 1
    if (not S1) and not c2: ctr['C2'] += 1
    if S1 and not c4: ctr['C4'] += 1
    hq1 = [p for p in ps if p < qs[-1]]
    if sorted(hq1) != sorted(t): ctr['C3'] += 1
    # U6
    if S1:
        q = qs[0]; P = Pi[0]
        h1 = D['h1']
        ok = sorted(h1) == sorted(t + [P])
        if ar is Mult:
            ok = ok and (B < P * q) and (P < q) and (T * q < A) and all(p * q <= B for p in t) and (q * q > B)
        else:
            ok = ok and (B < P + q) and (P < q) and (T + q < A) and all(p + q <= B for p in t) and (q + q > B)
        if not ok: fails.append('U6 S1 shape')
    key = 'S1' if S1 else ('j=%d,m=%d' % (j, m))
    stats['types'][key] = stats['types'].get(key, 0) + 1
    stats['n'] += 1
    # minimum margins (log-units / level units)
    if fails:
        stats['viol'] += 1
        if len(stats['examples']) < 5: stats['examples'].append((ps, A, B, fails))

def new_stats(): return dict(n=0, viol=0, types={}, examples=[])
def new_ctr(): return dict(C1=0, C2=0, C3=0, C4=0)

def report(name, st, ct):
    print('%-58s instances %7d  violations %d  types %s' % (name, st['n'], st['viol'], dict(sorted(st['types'].items()))))
    print('%-58s controls: C1 %d, C2 %d, C3 %d, C4 %d' % ('', ct['C1'], ct['C2'], ct['C3'], ct['C4']))
    for e in st['examples'][:3]: print('   EXAMPLE', e)

PR = [p for p in range(2, 400) if all(p % d for d in range(2, int(p ** 0.5) + 1))]

# ---- set 1: integers, subsets of the first 16 primes (size <= 6), many rational (A, B) incl. B^3 < A^4, B^4 < A^5
st, ct = new_stats(), new_ctr()
ABs = []
for Anum in [20, 31, 50, 97, 150, 300, 777, 1500, 4000, 10007, 30000]:
    for th in [F(21, 20), F(11, 10), F(6, 5), F(5, 4), F(13, 10), F(4, 3), F(7, 5), F(3, 2), F(8, 5), F(17, 10), F(9, 5), F(2)]:
        A = F(Anum); B = F(int(Anum ** float(th)) + 1)
        if B > A: ABs.append((A, B))
pr16 = PR[:16]
for r in range(2, 7):
    for S in combinations(pr16, r):
        for (A, B) in ABs:
            check(list(S), A, B, Mult, st, ct)
report('integers: subsets<=6 of first 16 primes, %d (A,B)' % len(ABs), st, ct)

# ---- set 2: integers, random subsets of primes < 400 of size <= 9
st, ct = new_stats(), new_ctr()
for it in range(60000):
    S = sorted(random.sample(PR, random.randint(3, 9)))
    A = F(random.randint(30, 10 ** 6)); th = F(random.randint(1005, 2000), 1000)
    B = F(int(float(A) ** float(th)) + 1)
    if B <= A: continue
    check(S, A, B, Mult, st, ct)
report('integers: random subsets<=9 of primes<400, random (A,B)', st, ct)

# ---- set 3: abstract exact rational levels, clustered at the critical points of every depth
st, ct = new_stats(), new_ctr()
def rnd(lo, hi):
    return F(random.randint(int(lo * 10 ** 6), int(hi * 10 ** 6)), 10 ** 6)
for it in range(250000):
    a = F(1); b = rnd(1.02, 1.9)
    z = b - a
    pts = [z, a / 2, b / 2, a / 3, b / 3, b / 4, a / 4, b - a / 2, b - a / 3, 2 * z, a - z, a - 2 * z, (b - 2 * z) / 2, a / 2 - z]
    k = random.randint(2, 9)
    lv = []
    for _ in range(k):
        r = random.random()
        if r < 0.55:
            base = random.choice(pts); lv.append(max(F(1, 10 ** 6), base + rnd(-0.03, 0.03)))
        elif r < 0.8: lv.append(rnd(0.0005, 0.12))
        else: lv.append(rnd(0.001, 1.2))
    lv = sorted(set(lv))
    check(lv, a, b, Add, st, ct)
report('abstract levels, A=1, B in (1.02,1.9), clustered', st, ct)

# ---- set 4: abstract levels built as deliberately nested jumpers (depth 1..4), random B
st, ct = new_stats(), new_ctr()
for it in range(150000):
    a = F(1); b = rnd(1.01, 1.6); z = b - a
    depth = random.randint(1, 4)
    lv = []; Ai, Bi = a, b
    ok = True
    for i in range(depth):
        lo = z + F(1, 10 ** 5); hi = Ai - F(1, 10 ** 5)
        if hi <= lo: ok = False; break
        q = rnd(float(lo), float(hi)); lv.append(q); Ai, Bi = Ai - q, Bi - q
    if not ok: continue
    m = random.randint(1, 3)
    for _ in range(m):
        if Bi < F(1, 10 ** 4): break
        lv.append(Bi + rnd(0.00001, max(0.00002, float(min(lv)) * 0.6)))
    for _ in range(random.randint(0, 4)): lv.append(rnd(0.0001, max(0.0002, float(Bi) * 0.9 if Bi > 0 else 0.0002)))
    for _ in range(random.randint(0, 3)): lv.append(rnd(0.001, 1.5))
    lv = sorted(set(x for x in lv if x > 0))
    check(lv, a, b, Add, st, ct)
report('abstract levels, constructed nested jumpers (depth<=4)', st, ct)
