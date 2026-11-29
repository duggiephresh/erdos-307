"""ref_bruteT.py -- referee's independent brute force for the combinatorial input of Lemma T (TREE6 Sec. 3).

Lemma U is RE-IMPLEMENTED here from the statement in TREE5.md Sec. 3 (no code copied from brute_T.py / brute_univ.py).
Two arithmetics: (M) real squarefree integers, exact (Python ints / Fractions for A_i, B_i);
                 (L) abstract exact rational levels (a 'prime' is its level; products are sums; distinct primes may have
                     levels differing by 1e-9, i.e. many primes at the gap level).
For every jumper n (squarefree, no divisor in [A, B], n_{<=B} >= A) we check:
  U0  recursion well defined (q_i exists, q_i < A_{i-1}, h_i < A_{i-1}, h_i q_i > B_{i-1}, stop with Pi nonempty)
  T1  D0 := p0 q1..qj divides n (p0 not a q_i, all distinct primes of n) and D0 > B
  T2  p0^2 < D0
  T3  d = t q1..qj divides n, d < A, n_{<p0} = t, every prime of d/t exceeds p0
  T4  log(d/t) + (1/2) log p0 > (3/4) log D0
  T4' (the exact form used in case (ii)) log d - (1/2) log t + (1/2) log p0 > (3/4) log D0   [weaker than T4 since t>=1]
  UB  D0 < A^2  (bounds level(D0) < 2 w1, used by the referee for the Lemma 4 / Lemma 3 range)
  PI  t < (A/B) p0  (so tau < pi0 - z0: the symmetric pin's max(0, pi0/2 - tau/2) is pi0/2 - tau/2)
Controls (each MUST fail somewhere; they show the generators reach the extremal regions):
  K1  exponent 0.76 instead of 3/4 in T4                      (T4 is sharp: p0 ~ q_j, j = 1, t = 1)
  K2  D0 > B^2/A                                              (D0 can be barely above B)
  K3  q1..qj > B                                              (the gap prime is needed)
  K4  depth j >= 3 occurs (generator reaches deep nests)      [counts instances with j >= 3; 'fails' = j >= 3]
Mutation test (the checker itself must be able to fail): replace p0 by the largest prime of t (when t > 1) and re-run T1..T4;
the number of mutated instances that pass all of T1-T4 is reported (must be < number of mutated instances).
Run: nice -n 19 python3 -I -B ref_bruteT.py > ref_bruteT.out
"""
from fractions import Fraction as Fr
from itertools import combinations
import random, sys

random.seed(777123)

# ---------- arithmetic ----------
class Mul:
    one = 1
    def prod(xs):
        r = 1
        for x in xs: r *= x
        return r
    def quo(a, b): return Fr(a) / b
    def gt_pow(lhs, rhs):   # lhs, rhs: lists of (value, exponent as Fraction with denominator | 100) ; exact compare
        L = Fr(1); R = Fr(1)
        for x, e in lhs: L *= Fr(x) ** int(100 * e)
        for x, e in rhs: R *= Fr(x) ** int(100 * e)
        return L > R
class Lev:
    one = Fr(0)
    def prod(xs): return sum(xs, Fr(0))
    def quo(a, b): return a - b
    def gt_pow(lhs, rhs): return sum(e * x for x, e in lhs) > sum(e * x for x, e in rhs)

def has_div_in(ps, lo, hi, ar):
    vals = [ar.one]
    for p in ps:
        new = []
        for v in vals:
            w = v * p if ar is Mul else v + p
            new.append(w)
        vals += new
    return any(lo <= v <= hi for v in vals)

# ---------- Lemma U, implemented from its statement ----------
def lemma_U(ps, A, B, ar):
    """ps: sorted list of distinct primes (or levels). Returns (info, errors)."""
    errs = []
    G = list(ps); Ai, Bi = A, B; qs = []
    while True:
        # q_i := smallest prime of G with G_{<= q} >= A_{i-1}
        q = None
        for idx, p in enumerate(G):
            if ar.prod(G[:idx + 1]) >= Ai: q = p; break
        if q is None: errs.append('U0:no q'); return None, errs
        h = [p for p in G if p < q]
        if not q < Ai: errs.append('U0:q<A')
        if not ar.prod(h) < Ai: errs.append('U0:h<A')
        hq = ar.prod(h) * q if ar is Mul else ar.prod(h) + q
        if not hq > Bi: errs.append('U0:hq>B')
        qs.append(q)
        Ai, Bi = ar.quo(Ai, q), ar.quo(Bi, q)
        g = [p for p in h if p <= Bi]
        Gv = ar.prod(g)
        if Ai <= Gv <= Bi: errs.append('U0:g in window')
        if Gv >= Ai:
            G = g; continue
        t = g; Pi = [p for p in h if p > Bi]
        if not Pi: errs.append('U0:Pi empty'); return None, errs
        return dict(qs=qs, t=t, Pi=Pi), errs

def check_one(ps, A, B, ar, st):
    ps = sorted(ps)
    if has_div_in(ps, A, B, ar): return
    if ar.prod([p for p in ps if p <= B]) < A: return
    info, errs = lemma_U(ps, A, B, ar)
    st['n'] += 1
    if info is None:
        st['viol'] += 1; st['ex'].append((ps, A, B, errs)); return
    qs, t, Pi = info['qs'], info['t'], info['Pi']
    p0 = min(Pi)
    res = verify(ps, A, B, ar, qs, t, p0)
    errs += res
    j = len(qs); m = len(Pi)
    st['types'][(min(j, 9), min(m, 9))] = st['types'].get((min(j, 9), min(m, 9)), 0) + 1
    Q = ar.prod(qs); D0 = Q * p0 if ar is Mul else Q + p0; T = ar.prod(t)
    # controls
    if not ar.gt_pow([(Q, Fr(1)), (p0, Fr(1, 2))], [(D0, Fr(76, 100))]): st['K1'] += 1
    B2A = Fr(B) * B / A if ar is Mul else 2 * B - A
    if not D0 > B2A: st['K2'] += 1
    if not Q > B: st['K3'] += 1
    if j >= 3: st['K4'] += 1
    # level-gap records (Lev only): min T4 slack in units of level
    if ar is Lev:
        sl = (Q + p0 / 2) - Fr(3, 4) * D0
        if st['minT4'] is None or sl < st['minT4']: st['minT4'] = sl
        zz = B - A
        if st['minz0'] is None or zz < st['minz0']: st['minz0'] = zz
    # mutation: p0 := largest prime of t
    if t:
        st['mut'] += 1
        if not verify(ps, A, B, ar, qs, t[:-1], t[-1]): st['mut_pass'] += 1
    if errs:
        st['viol'] += 1
        if len(st['ex']) < 5: st['ex'].append((ps, A, B, errs))

def verify(ps, A, B, ar, qs, t, p0):
    e = []
    allp = qs + [p0]
    if len(set(allp)) != len(allp) or any(x not in ps for x in allp): e.append('T1:D0|n')
    Q = ar.prod(qs); D0 = Q * p0 if ar is Mul else Q + p0; T = ar.prod(t)
    d = T * Q if ar is Mul else T + Q
    if not D0 > B: e.append('T1:D0>B')
    if not ar.gt_pow([(D0, Fr(1))], [(p0, Fr(2))]): e.append('T2')
    if not d < A: e.append('T3:d<A')
    if any(x in qs for x in t) or any(x not in ps for x in t): e.append('T3:d|n')
    if sorted(p for p in ps if p < p0) != sorted(t): e.append('T3:n_{<p0}=t')
    if any(not x > p0 for x in qs): e.append('T3:qs>p0')
    if not ar.gt_pow([(Q, Fr(1)), (p0, Fr(1, 2))], [(D0, Fr(3, 4))]): e.append('T4')
    if not ar.gt_pow([(d, Fr(1)), (p0, Fr(1, 2))], [(D0, Fr(3, 4)), (T, Fr(1, 2))]): e.append("T4'")
    A2 = Fr(A) * A if ar is Mul else 2 * A
    if not D0 < A2: e.append('UB:D0<A^2')
    tp = Fr(T) * B if ar is Mul else T + B
    Ap = Fr(A) * p0 if ar is Mul else A + p0
    if not tp < Ap: e.append('PI:t<(A/B)p0')
    return e

def new(): return dict(n=0, viol=0, ex=[], types={}, K1=0, K2=0, K3=0, K4=0, mut=0, mut_pass=0, minT4=None, minz0=None)
def report(name, st):
    print('%-66s jumpers %7d  violations %d' % (name, st['n'], st['viol']))
    tys = sorted(st['types'].items())
    print('   (j,m) types: %s' % ', '.join('%s:%d' % (k, v) for k, v in tys))
    print('   controls (must be > 0): K1(0.76) %d  K2(D0>B^2/A) %d  K3(q1..qj>B) %d  K4(depth>=3) %d'
          % (st['K1'], st['K2'], st['K3'], st['K4']))
    print('   mutation (p0 := max prime of t): %d mutated, %d pass T1-T4 (must be < mutated)' % (st['mut'], st['mut_pass']))
    if st['minT4'] is not None: print('   min T4 slack (levels) %.3e ; min z0 = B - A %.3e' % (float(st['minT4']), float(st['minz0'])))
    for x in st['ex'][:3]: print('   EXAMPLE', x)
    sys.stdout.flush()

# ---------- primes ----------
def is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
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
SMALL = [p for p in range(2, 200) if is_prime(p)]

RUN = sys.argv[1:] or ['G1', 'G2', 'G3', 'G4', 'G5']
# ---------- set G1: all subsets of the first 17 primes, sizes 2..7, many (A, B) incl. B/A -> 1 ----------
st = new()
ABs = []
for A in [30, 64, 101, 210, 499, 1000, 2310, 5003, 12000, 40000, 99991, 300000]:
    for r in [Fr(1001, 1000), Fr(101, 100), Fr(21, 20), Fr(6, 5), Fr(3, 2), Fr(2), None, 'sq']:
        if r is None: B = Fr(A) ** 1 * 4
        elif r == 'sq': B = Fr(A) * int(A ** 0.5)
        else: B = Fr(A) * r
        if B > A: ABs.append((Fr(A), B))
for size in (range(2, 8) if 'G1' in RUN else []):
    for S in combinations(SMALL[:17], size):
        for (A, B) in ABs: check_one(list(S), A, B, Mul, st)
report('G1 integers: subsets 2..7 of first 17 primes x %d (A,B)' % len(ABs), st)

# ---------- set G2: constructed nested integer jumpers, B/A close to 1, deep nests, many gap-level primes ----------
st = new()
tries = 0
while 'G2' in RUN and tries < 60000:
    tries += 1
    A = random.choice([10**9, 10**12, 10**15, 10**18])
    delta = random.choice([Fr(1, 10**4), Fr(1, 1000), Fr(1, 100), Fr(1, 20), Fr(1, 4), Fr(1)])
    B = Fr(A) * (1 + delta)
    Ai, Bi = Fr(A), B
    ps = []
    depth = random.randint(1, 7)
    ok = True
    for i in range(depth):
        lo = float(B / A) + 1; hi = float(Ai) - 1
        if hi <= lo * 1.01: ok = i > 0; break
        # q near the top (balanced S2-like), mid, or near B/A
        u = random.random()
        if u < 0.3: x = hi * random.uniform(0.3, 0.999)
        elif u < 0.6: x = lo * random.uniform(1.01, 3)
        else: x = lo * (hi / lo) ** random.random()
        q = next_prime(x)
        if not (lo < q < hi) or q in ps: ok = i > 0; break
        ps.append(q); Ai, Bi = Ai / q, Bi / q
    if not ok or Bi <= 2: continue
    # gap-level primes just above B_j (m of them, clustered), plus t's primes <= B_j
    m = random.randint(1, 4)
    base = float(Bi)
    for _ in range(m):
        p = next_prime(base * random.uniform(1.0, 1.0 + random.choice([1e-6, 1e-3, 0.05, 0.5])) + 1)
        if p not in ps: ps.append(p)
    for _ in range(random.randint(0, 3)):
        hi = float(min(Bi, Ai))
        if hi < 3: break
        p = next_prime(random.uniform(2, hi))
        if p <= Bi and p not in ps: ps.append(p)
    # big primes above everything
    for _ in range(random.randint(0, 2)):
        p = next_prime(float(A) * random.uniform(1, 50))
        if p not in ps: ps.append(p)
    if len(ps) > 15: continue
    check_one(sorted(ps), Fr(A), B, Mul, st)
report('G2 integers: constructed nested jumpers, A ~ 1e9..1e18, B/A-1 in [1e-4, 1]', st)

# ---------- set G3: random integers, random primes < 5000, random (A, B) ----------
st = new()
PR = [p for p in range(2, 5000) if is_prime(p)]
for _ in range(30000 if 'G3' in RUN else 0):
    S = sorted(random.sample(PR[:random.choice([25, 100, 669])], random.randint(3, 11)))
    A = random.randint(20, 10**8); B = Fr(A) * (1 + Fr(random.randint(1, 10**6), 10**6) ** 3 * 3)
    check_one(S, Fr(A), B, Mul, st)
report('G3 integers: random subsets 3..11 of primes < 5000, random (A,B)', st)

# ---------- set G4: abstract exact levels, A = 1, z0 = B - A from 1e-6 to 0.9, deep nests, clustered gap primes ----------
st = new()
def R(lo, hi, den=10**9): return Fr(random.randint(int(lo * den), int(hi * den)), den)
for _ in range(10000 if 'G4' in RUN else 0):
    A = Fr(1); z0 = random.choice([Fr(1, 10**6), Fr(1, 10**5), Fr(1, 10**4), Fr(1, 1000), Fr(1, 100), R(0.001, 0.9)])
    B = A + z0
    lv = []; Ai, Bi = A, B; ok = True
    depth = random.randint(1, 10)
    for i in range(depth):
        lo, hi = z0, Ai
        if hi - lo < Fr(1, 10**7): break
        u = random.random()
        if u < 0.35: q = hi - (hi - lo) * R(0.000001, 0.3)
        elif u < 0.55: q = lo + (hi - lo) * R(0.000001, 0.05)
        else: q = lo + (hi - lo) * R(0.01, 0.99)
        if not (lo < q < hi) or q in lv: break
        lv.append(q); Ai, Bi = Ai - q, Bi - q
    if not lv or Bi <= 0: continue
    m = random.randint(1, 8)
    for _ in range(m):
        spread = random.choice([Fr(1, 10**9), Fr(1, 10**6), Fr(1, 1000), Bi / 3 if Bi > 0 else Fr(1, 1000)])
        p = Bi + R(0, 1) * spread + Fr(1, 10**12) * random.randint(1, 1000)
        if p not in lv: lv.append(p)
    for _ in range(random.randint(0, 4)):
        top = min(Bi, Ai)
        if top <= Fr(1, 10**8): break
        p = top * R(0.0001, 1)
        if p not in lv: lv.append(p)
    for _ in range(random.randint(0, 2)):
        p = R(0.0001, 2)
        if p not in lv: lv.append(p)
    lv = sorted(set(x for x in lv if x > 0))
    if len(lv) > 13: continue
    check_one(lv, A, B, Lev, st)
report('G4 levels: A = 1, z0 in [1e-6, 0.9], depth <= 10, m <= 8 gap primes', st)

# ---------- set G5: the extremal families named in TREE5/TREE6 (balanced S1, balanced S2, deep at B/A) ----------
st = new()
for _ in range(20000 if 'G5' in RUN else 0):
    A = Fr(1); z0 = R(0.000001, 0.3); B = A + z0; eta = R(0, 1) * Fr(1, 10**6) + Fr(1, 10**9)
    fam = random.randint(0, 2)
    if fam == 0:   # S1: P, q -> B/2
        lv = [B / 2 + eta, B / 2 + 2 * eta]
        if random.random() < 0.5: lv.append(min(A - B / 2, B - B / 2) * R(0.0001, 0.999))
    elif fam == 1:  # S2: t ~ 1, P1, P2 -> A/2, q -> B - A/2
        lv = [A / 2 - 2 * eta, A / 2 - eta, B - A / 2 + 3 * eta]
    else:          # deep: q's -> B/A, gap primes at B_j
        k_ = random.randint(2, 12); lv = []; Ai, Bi = A, B
        for i in range(k_):
            q = z0 + eta * (i + 1)
            if q >= Ai: break
            lv.append(q); Ai -= q; Bi -= q
        if Bi <= 0: continue
        lv += [Bi + eta * Fr(1, 3), Bi + eta * Fr(1, 2)]
    lv = sorted(set(x for x in lv if x > 0))
    if len(lv) > 16: continue
    check_one(lv, A, B, Lev, st)
report('G5 levels: extremal families (balanced S1, balanced S2, deep chains at B/A)', st)
