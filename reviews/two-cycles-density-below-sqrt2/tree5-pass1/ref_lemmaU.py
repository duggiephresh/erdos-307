"""ref_lemmaU.py -- referee's independent brute force of Lemma U (TREE5.md Sec. 3).

Written from the statement only (not from brute_univ.py).  Exact arithmetic throughout:
  * integer mode: n = product of distinct primes (Python ints), A, B Fractions; all comparisons exact;
    (U5) tested as (d/t)^4 p0^2 > B^3 (S1) and (d/t)^4 p0^2 A > B^4 (non-S1), with Fractions.
  * level mode: a "prime" is an exact rational level x (size e^{x}); products are sums; A = 1, B = 1 + z.
Window test "no divisor in [A, B]" by meet-in-the-middle over the two halves of the prime list (exact).
Floats are used only to REPORT slacks.

Checks on every jumper found (n squarefree, no divisor in [A,B], n_{<=B} >= A):
  U0  each step: q_i exists, q_i <= B_{i-1}, q_i < A_{i-1}, h_i < A_{i-1}, h_i q_i > B_{i-1}, g_i not in [A_i,B_i];
      recursion stops; Pi nonempty
  U1  d | n, d < A          U2  n_{<p0} = t, t*B < A*p0, p0 > B/A
  U3  p0 < q_j < ... < q_1, all q_i > B/A          U4  p0 q_1..q_j > B
  U5  S1: (d/t)^4 p0^2 > B^3 ; non-S1: (d/t)^4 p0^2 A > B^4
  U6  S1 = TREE3 S1 shape: h1 = tP, B/q < P < q, t < A/q, primes of t <= B/q, q^2 > B
  depth bound j < log A / log(B/A)
Controls (must fail somewhere):
  K1  S1 with 0.76 log B instead of 3/4          K2  non-S1 with log B - 0.24 log A instead of 1/4
  K3  non-S1 bound claimed for S1                K4  wrong modulus for j >= 2: t*q_j instead of t*q_1..q_j (non-S1 bound)
  K5  wrong small part for j >= 2: claim n_{<p0} = g_1 (first-level small part)
  K6  wrong modulus h_j*q_1..q_j (= d*prod Pi) claimed < A
Run: nice -n 19 python3 -I -B ref_lemmaU.py > ref_lemmaU.out
"""
from fractions import Fraction as Fr
from itertools import combinations
from bisect import bisect_left, bisect_right
import math, random, sys, time

random.seed(4242)
T0 = time.time()

# ---------------- primality ----------------
def is_prime(n):
    if n < 2: return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    for p in small:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in small:               # deterministic for n < 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def next_prime(n):
    n = max(2, int(n))
    while not is_prime(n): n += 1
    return n

# ---------------- arithmetic modes ----------------
class IntMode:
    one = 1
    mul = staticmethod(lambda x, y: x * y)
    div = staticmethod(lambda x, y: Fr(x) / y)
    @staticmethod
    def prod(xs):
        r = 1
        for x in xs: r *= x
        return r
    @staticmethod
    def log(x): return math.log(x) if not isinstance(x, Fr) else math.log(x.numerator) - math.log(x.denominator)
class LevMode:
    one = Fr(0)
    mul = staticmethod(lambda x, y: x + y)
    div = staticmethod(lambda x, y: x - y)
    @staticmethod
    def prod(xs):
        r = Fr(0)
        for x in xs: r += x
        return r
    @staticmethod
    def log(x): return float(x)

def subset_vals(ps, M):
    v = [M.one]
    for p in ps: v = v + [M.mul(x, p) for x in v]
    return v

def has_div_in(ps, A, B, M):
    """exact: does some divisor of prod(ps) lie in [A, B]?"""
    h = len(ps) // 2
    L1 = subset_vals(ps[:h], M); L2 = sorted(subset_vals(ps[h:], M))
    for x in L1:
        lo = M.div(A, x); hi = M.div(B, x)
        i = bisect_left(L2, lo)
        if i < len(L2) and L2[i] <= hi: return True
    return False

def leq_prod(ps, bound, M):
    return M.prod([p for p in ps if p <= bound])

# ---------------- Lemma U, from the statement ----------------
def lemmaU(ps, A, B, M):
    """ps sorted. returns dict, plus list of U0 failures."""
    fails = []
    G = list(ps); Ai, Bi = A, B; qs = []; hs = []; gs = []
    for step in range(200):
        # q_i: smallest prime of G with G_{<=q} >= A_i
        acc = M.one; q = None
        for p in G:
            acc = M.mul(acc, p)
            if acc >= Ai: q = p; break
        if q is None: fails.append('U0 q exists'); return None, fails
        h = [p for p in G if p < q]
        H = M.prod(h)
        if not (q <= Bi): fails.append('U0 q<=B_{i-1}')
        if not (q < Ai): fails.append('U0 q<A_{i-1}')
        if not (H < Ai): fails.append('U0 h<A_{i-1}')
        if not (M.mul(H, q) > Bi): fails.append('U0 hq>B_{i-1}')
        qs.append(q); hs.append(h)
        Ai = M.div(Ai, q); Bi = M.div(Bi, q)
        g = [p for p in h if p <= Bi]; gv = M.prod(g); gs.append(g)
        if Ai <= gv <= Bi: fails.append('U0 g in [A_i,B_i]')
        if gv >= Ai:
            G = g; continue
        Pi = [p for p in h if p > Bi]
        if not Pi: fails.append('U0 Pi empty'); return None, fails
        return dict(qs=qs, t=g, Pi=Pi, hs=hs, gs=gs, Aj=Ai, Bj=Bi), fails
    fails.append('U0 no stop'); return None, fails

def check(ps, A, B, M, st):
    if has_div_in(ps, A, B, M): return
    if leq_prod(ps, B, M) < A: return
    D, fails = lemmaU(ps, A, B, M)
    st['n'] += 1
    if D is None:
        st['viol'] += 1; st['ex'].append((ps, A, B, fails)); return
    qs, t, Pi = D['qs'], D['t'], D['Pi']
    j, m = len(qs), len(Pi); S1 = (j == 1 and m == 1)
    T = M.prod(t); Q = M.prod(qs); p0 = min(Pi); d = M.mul(T, Q)
    BA = M.div(B, A)
    # U1
    if M is IntMode:
        nn = M.prod(ps)
        if nn % d != 0: fails.append('U1 d|n')
    if not (d < A): fails.append('U1 d<A')
    # U2
    if sorted(p for p in ps if p < p0) != sorted(t): fails.append('U2 n_{<p0}=t')
    if not (M.mul(T, B) < M.mul(A, p0)): fails.append('U2 tB<Ap0')
    if not (p0 > BA): fails.append('U2 p0>B/A')
    # U3
    ch = [p0] + qs[::-1]
    if any(not (ch[i] < ch[i + 1]) for i in range(len(ch) - 1)): fails.append('U3 order')
    if any(not (x > BA) for x in qs): fails.append('U3 q>B/A')
    # U4
    if not (M.mul(p0, Q) > B): fails.append('U4')
    # depth bound
    if M is IntMode:
        if not (Fr(BA) ** j < A): fails.append('depth')
    else:
        if not (j * BA < A): fails.append('depth')
    # U5 exact + controls
    if M is IntMode:
        Qf, pf, Af, Bf = Fr(Q), Fr(p0), Fr(A), Fr(B)
        u5s1 = Qf ** 4 * pf ** 2 > Bf ** 3
        u5n = Qf ** 4 * pf ** 2 * Af > Bf ** 4
        k1 = Qf ** 100 * pf ** 50 > Bf ** 76
        k2 = Qf ** 100 * pf ** 50 * Af ** 24 > Bf ** 100
        qj = Fr(qs[-1]); k4 = qj ** 4 * pf ** 2 * Af > Bf ** 4
    else:
        lhs = Q + p0 / 2
        u5s1 = lhs > Fr(3, 4) * B; u5n = lhs > B - A / 4
        k1 = lhs > Fr(76, 100) * B; k2 = lhs > B - Fr(24, 100) * A
        k4 = qs[-1] + p0 / 2 > B - A / 4
    if S1 and not u5s1: fails.append('U5 S1')
    if (not S1) and not u5n: fails.append('U5 nonS1')
    c = st['ctl']
    if S1 and not k1: c['K1'] += 1
    if (not S1) and not k2: c['K2'] += 1
    if S1 and not u5n: c['K3'] += 1
    if j >= 2 and not k4: c['K4'] += 1
    if j >= 2 and sorted(p for p in ps if p < p0) != sorted(D['gs'][0]): c['K5'] += 1
    if not (M.mul(M.prod(D['hs'][-1]), Q) < A): c['K6'] += 1
    # U6
    if S1:
        q = qs[0]; P = Pi[0]; h1 = D['hs'][0]
        ok = sorted(h1) == sorted(t + [P]) and M.mul(P, q) > B and P < q and M.mul(T, q) < A \
             and all(M.mul(p, q) <= B for p in t) and M.mul(q, q) > B
        if not ok: fails.append('U6')
    # slacks (report only), in units of log A
    lA, lB = M.log(A), M.log(B)
    sl_lhs = M.log(Q) + M.log(p0) / 2
    slack = (sl_lhs - 0.75 * lB) / lA if S1 else (sl_lhs - lB + 0.25 * lA) / lA
    key = 'S1' if S1 else 'j%d,m%d' % (j, m)
    r = lB / lA
    reg = 'B2>=A3' if r >= 1.5 else ('B3>=A4' if r >= 4 / 3 else ('B4>=A5' if r >= 1.25 else 'B4<A5'))
    st['types'][key] = st['types'].get(key, 0) + 1
    st['reg'][reg] = st['reg'].get(reg, 0) + 1
    st['depth'][j] = st['depth'].get(j, 0) + 1
    if key not in st['slack'] or slack < st['slack'][key][0]: st['slack'][key] = (slack, reg)
    if fails:
        st['viol'] += 1
        if len(st['ex']) < 5: st['ex'].append((ps, A, B, fails))

def new_st(): return dict(n=0, viol=0, types={}, reg={}, depth={}, slack={}, ex=[], ctl=dict(K1=0, K2=0, K3=0, K4=0, K5=0, K6=0))
def report(name, st):
    print('\n== %s ==  (%.0fs)' % (name, time.time() - T0))
    print('  jumpers %d   violations %d' % (st['n'], st['viol']))
    print('  regimes', dict(sorted(st['reg'].items())), '  depths', dict(sorted(st['depth'].items())))
    print('  types  ', dict(sorted(st['types'].items(), key=lambda kv: (kv[0] != 'S1', kv[0]))))
    print('  min slack of U5 per type (log A units; S1 vs 3/4 log B, others vs log B - 1/4 log A):')
    for k, (s, rg) in sorted(st['slack'].items(), key=lambda kv: (kv[0] != 'S1', kv[0])):
        print('     %-8s %+.6f  (%s)' % (k, s, rg))
    print('  controls (must be > 0):', st['ctl'])
    for e in st['ex'][:3]: print('  EXAMPLE', e)
    sys.stdout.flush()

PR = [p for p in range(2, 5000) if is_prime(p)]
TOT = new_st()
def merge(st):
    for k in ('n', 'viol'): TOT[k] += st[k]

# ---- G1: exhaustive small integers: subsets (size 2..6) of the first 17 primes x 90 (A, B), B/A down to A^0.03
st = new_st()
ABs = []
for Anum in [24, 37, 61, 100, 211, 499, 1009, 3001, 10007, 50021, 200003]:
    for th in [Fr(103, 100), Fr(107, 100), Fr(112, 100), Fr(118, 100), Fr(5, 4), Fr(13, 10), Fr(4, 3), Fr(3, 2), Fr(7, 4), Fr(2)]:
        A = Fr(Anum) + Fr(1, 3); B = Fr(int(Anum ** float(th))) + Fr(1, 7)
        if B > A: ABs.append((A, B))
pr = PR[:16]
for r in range(2, 7):
    for S in combinations(pr, r):
        for (A, B) in ABs: check(list(S), A, B, IntMode, st)
report('G1 integers: all subsets (2..6) of first 16 primes x %d (A,B)' % len(ABs), st); merge(st)

# ---- G2: constructed deep nestings with real primes (A up to 1e18), many primes near the gap levels
st = new_st()
def lp(lo, hi):   # random prime log-uniform in (lo, hi)
    lo = max(lo, 2.0); hi = max(hi, lo * 1.0001)
    return next_prime(math.exp(random.uniform(math.log(lo), math.log(hi))))
tries = 0
t2 = time.time()
while time.time() - t2 < 150 and tries < 60000:
    tries += 1
    LA = random.uniform(8, 40)                       # log A
    th = random.choice([1.02, 1.04, 1.06, 1.1, 1.15, 1.2, 1.25, 1.3, 1.34, 1.4, 1.5, 1.7]) + random.uniform(-0.01, 0.01)
    A = Fr(int(math.exp(LA))) + Fr(1, 2); B = Fr(int(math.exp(LA * th))) + Fr(1, 3)
    if B <= A: continue
    BA = float(B / A)
    ps = set()
    Ai, Bi = float(A), float(B)
    depth = random.randint(0, 5)
    for i in range(depth):
        if Ai <= BA * 1.01: break
        q = lp(BA * 1.001, Ai * 0.999); ps.add(q); Ai /= q; Bi /= q
    for _ in range(random.randint(1, 4)):            # gap primes just above B_j (and near sqrt A, B/A)
        if Bi > 2: ps.add(lp(Bi * 1.0001, Bi * random.choice([1.01, 1.3, 2.0, 4.0])))
    for _ in range(random.randint(0, 3)):
        tgt = random.choice([BA, math.sqrt(float(A)), math.sqrt(float(B)), float(B) / math.sqrt(float(A)), float(A) ** (1 / 3)])
        ps.add(lp(tgt * 0.97, tgt * 1.03))
    for _ in range(random.randint(0, 4)): ps.add(lp(2, max(3, min(BA, Bi))))
    for _ in range(random.randint(0, 3)): ps.add(lp(2, float(B) * 3))
    ps = sorted(ps)
    if len(ps) < 2 or len(ps) > 18: continue
    check(ps, A, B, IntMode, st)
report('G2 integers: constructed nestings, A in [e^8, e^40], log B/log A in [1.01, 1.71] (%d tries)' % tries, st); merge(st)

# ---- G3: random integers: random subsets of primes < 5000, random A, B
st = new_st()
for it in range(30000):
    S = sorted(random.sample(PR, random.randint(3, 12)))
    LA = random.uniform(3, 25); th = random.uniform(1.01, 2.0)
    A = Fr(int(math.exp(LA))) + Fr(1, 5); B = Fr(int(math.exp(LA * th))) + Fr(2, 7)
    if B <= A: continue
    check(S, A, B, IntMode, st)
report('G3 integers: random subsets of primes < 5000, random (A,B)', st); merge(st)

# ---- G4: exact rational levels, A = 1, B = 1+z, z in [0.01, 1], clustered at critical points, deep nestings
st = new_st()
def R(lo, hi, den=10**7):
    lo, hi = Fr(lo), Fr(hi)
    if hi <= lo: return lo
    return lo + (hi - lo) * Fr(random.randint(0, den), den)
t1 = time.time()
it = 0
while time.time() - t1 < 150:
    it += 1
    z = R(Fr(1, 100), Fr(1)) if random.random() < 0.6 else R(Fr(1, 100), Fr(3, 10))
    A = Fr(1); B = 1 + z
    lv = []
    Ai, Bi = A, B
    depth = random.randint(0, 7)
    for i in range(depth):
        if Ai - z < Fr(1, 10**5): break
        mode = random.random()
        if mode < 0.4: q = z + R(Fr(1, 10**6), min(Ai - z, Fr(1, 50)))    # jump prime just above B/A
        elif mode < 0.6: q = Ai - R(Fr(1, 10**6), min(Ai - z, Fr(1, 50)))  # just below A_i
        else: q = R(z + Fr(1, 10**6), Ai - Fr(1, 10**6))
        lv.append(q); Ai -= q; Bi -= q
    for _ in range(random.randint(1, 5)):
        if Bi > 0: lv.append(Bi + R(Fr(1, 10**7), max(Fr(2, 10**7), Bi * random.choice([Fr(1, 100), Fr(1, 5), Fr(1)]))))
    pts = [z, A / 2, B / 2, B - A / 2, B / 3, A / 3, B / 4, A / 4, 2 * z, A - z, B - 2 * z, (B - z) / 2]
    for _ in range(random.randint(0, 4)):
        lv.append(max(Fr(1, 10**6), random.choice(pts) + R(Fr(-1, 100), Fr(1, 100))))
    for _ in range(random.randint(0, 4)): lv.append(R(Fr(1, 10**5), max(Fr(2, 10**5), min(z, abs(Bi) if Bi > 0 else z))))
    for _ in range(random.randint(0, 2)): lv.append(R(Fr(1, 10**4), 2 * B))
    lv = sorted(set(x for x in lv if x > 0))
    if len(lv) < 2 or len(lv) > 20: continue
    check(lv, A, B, LevMode, st)
report('G4 exact levels: A=1, B=1+z, z in [0.01,1], nested + clustered (%d tries)' % it, st); merge(st)

print('\nTOTAL jumpers %d, violations %d  (%.0fs)' % (TOT['n'], TOT['viol'], time.time() - T0))
