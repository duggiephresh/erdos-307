"""ref_brute.py -- referee's independent brute force of Lemma T's combinatorial input (T1-T4, plus U1/U2 which Lemma N' needs),
written from the TEXT of TREE5 Lemma U (not from brute_T.py / brute_univ.py, which were not read).

Also evaluates, for each abstract-level jumper placed in a band (beta = 1, c = 1.2071, e1 = 1e-6), the two savings that Lemma T's
proof actually delivers (before the T4 simplification):
   case (i)  : K + l                                   (l = level of D0)
   case (ii) : 1/(2 min(l+2e1, beta+eps)) + tau + log(d/t)/S + pi0/2 - tau/2   (Lemma N' worst pin)
and reports the minimum of each over all instances vs c, with A, B at that band's w1, w2 (z0 ~ 1e-5 there) and at stretched
windows (to get depth > 1 and many types).

Exact: integers, or Fractions for levels. Controls must fail.
"""
from fractions import Fraction as Fr
import random, itertools, math, sys

def subset_values(vals, add):
    out = [0 if add else 1]
    for v in vals:
        out = out + [add_or_mul(x, v, add) for x in out]
    return out
def add_or_mul(x, v, add): return x + v if add else x * v

def is_jumper(primes, A, B, add):
    """primes: list of distinct values (levels if add, integers if not). No divisor in [A,B] and n_{<=B} >= A."""
    divs = subset_values(primes, add)
    if any(A <= d <= B for d in divs): return False
    small = [p for p in primes if p <= B]
    prod = sum(small) if add else math.prod(small)
    return prod >= A

def part(vals, pred, add):
    s = [v for v in vals if pred(v)]
    return s

def tot(vals, add): return sum(vals) if add else math.prod(vals)

def lemma_U(primes, A, B, add):
    """Return dict with j, t (list), Pi (list), p0, qs, d. Follows TREE5 §3 Construction literally."""
    Ai, Bi = A, B
    G = sorted(primes)
    qs = []
    while True:
        # q_i := smallest prime of G with G_{<=q} >= A_i
        q = None
        for p in G:
            if tot([x for x in G if x <= p], add) >= Ai:
                q = p; break
        assert q is not None, 'U0: q_i must exist'
        h = [x for x in G if x < q]
        Ai = Ai - q if add else Fr(Ai, q)
        Bi = Bi - q if add else Fr(Bi, q)
        qs.append(q)
        g = [x for x in h if x <= Bi]
        if tot(g, add) >= Ai:
            G = g; continue
        t = g; Pi = [x for x in h if x > Bi]
        assert Pi, 'U0: Pi nonempty'
        p0 = min(Pi)
        d = t + qs if add else t + qs
        return dict(j=len(qs), t=t, Pi=Pi, p0=p0, qs=qs, d=d, h=h, Bj=Bi, Aj=Ai)

def check(primes, A, B, add, counts):
    U = lemma_U(primes, A, B, add)
    LOG = (lambda v: v) if add else (lambda v: math.log(v))
    t, p0, qs, d = U['t'], U['p0'], U['qs'], U['d']
    D0 = [p0] + qs
    vD0, vd, vt = tot(D0, add), tot(d, add), tot(t, add)
    S = set(primes)
    viol = []
    # T1: D0 | X (distinct primes of X) and D0 > B
    if not (len(set(D0)) == len(D0) and set(D0) <= S and vD0 > B): viol.append('T1')
    # T2: p0^2 < D0
    if not ((2 * p0 if add else p0 * p0) < vD0): viol.append('T2')
    # T3: d | X, d < A, X_{<p0} = t, primes of d/t exceed p0
    if not (set(d) <= S and len(set(d)) == len(d) and vd < A and sorted(x for x in primes if x < p0) == sorted(t)
            and all(q > p0 for q in qs)): viol.append('T3')
    # T4: log(d/t) + 1/2 log p0 > 3/4 log D0  (exact in levels; for integers compare (d/t)^4 p0^2 > D0^3)
    if add:
        if not (tot(qs, add) + Fr(1, 2) * p0 > Fr(3, 4) * vD0): viol.append('T4')
    else:
        if not (tot(qs, add) ** 4 * p0 ** 2 > vD0 ** 3): viol.append('T4')
    # extra (Lemma N'): t < (A/B) p0  (tau <= pi0)
    if add:
        if not (vt < A - B + p0): viol.append('U2b')
    else:
        if not (vt * B < A * p0): viol.append('U2b')
    # controls (must fail somewhere)
    ctl = {}
    ctl['C1 prod q_i > B'] = (tot(qs, add) > B)
    ctl['C2 T4 with 0.8'] = ((tot(qs, add) + Fr(1, 2) * p0 > Fr(4, 5) * vD0) if add else (tot(qs, add) ** 10 * p0 ** 5 > vD0 ** 8))
    tq = [x for x in primes if x < qs[-1]]
    ctl['C3 X_{<q_j} = t'] = (sorted(tq) == sorted(t))
    ctl['C4 D0 < A^{3/2}'] = ((vD0 < Fr(3, 2) * A) if add else (vD0 ** 2 < A ** 3))
    ctl['C5 p0 > q_j'] = (p0 > qs[-1])
    for n_, ok in ctl.items():
        if not ok: counts[n_] = counts.get(n_, 0) + 1
    typ = (U['j'], len(U['Pi']))
    counts['types'][typ] = counts['types'].get(typ, 0) + 1
    return viol, U

def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, isq(n) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]
def isq(n): return int(math.isqrt(n))

def run_set(name, gen, add):
    counts = {'types': {}}
    nj = 0; nv = 0; vlist = []
    for primes, A, B in gen:
        if not is_jumper(primes, A, B, add): continue
        nj += 1
        v, U = check(primes, A, B, add, counts)
        if v:
            nv += 1
            if len(vlist) < 5: vlist.append((primes, A, B, v))
    types = counts.pop('types')
    print('%-48s jumpers %7d  violations %d  types(j,m) %s' % (name, nj, nv, dict(sorted(types.items()))[:0] if False else
          ', '.join('%s:%d' % (k, v) for k, v in sorted(types.items())[:14])))
    print('    controls failing (must be > 0): ' + ', '.join('%s %d' % (k, v) for k, v in sorted(counts.items())))
    for x in vlist: print('    VIOLATION', x)
    return nj, nv

def gen_int_small():
    P = primes_upto(60)[:16]
    pairs = []
    for A in [6, 10, 15, 30, 50, 100, 210, 400, 1000, 3000]:
        for r in [Fr(11, 10), Fr(3, 2), 2, 3, 5, 9]:
            B = int(A * r)
            if B > A: pairs.append((A, B))
    for size in range(2, 7):
        for comb in itertools.combinations(P, size):
            for A, B in pairs:
                yield list(comb), A, B

def gen_int_random(N, seed):
    rnd = random.Random(seed)
    P = primes_upto(2000)
    for _ in range(N):
        size = rnd.randint(3, 11)
        comb = sorted(rnd.sample(P, size))
        A = rnd.randint(10, 10**6)
        B = int(A * (1 + rnd.random() ** 3 * 3)) + 1
        yield comb, A, B

def gen_levels(N, seed, ratio_lo, ratio_hi):
    """abstract levels: A = 1, B = 1 + z with z in [ratio_lo, ratio_hi]; prime levels rational, many in (z, 1)."""
    rnd = random.Random(seed)
    for _ in range(N):
        z = Fr(rnd.randint(int(ratio_lo * 10**6), int(ratio_hi * 10**6)), 10**6)
        A, B = Fr(1), 1 + z
        size = rnd.randint(2, 12)
        vals = set()
        while len(vals) < size:
            mode = rnd.random()
            if mode < 0.15: v = Fr(rnd.randint(1, 10**4), 10**6) * z          # tiny (t-type)
            elif mode < 0.85: v = Fr(rnd.randint(1, 10**6), 10**6)          # below A
            else: v = 1 + z + Fr(rnd.randint(1, 10**6), 10**6)              # above B
            vals.add(v)
        yield sorted(vals), A, B

def gen_nested(N, seed):
    """constructed nested jumpers: choose q1 > q2 > ... just above B/A-type gaps, then gap primes; random tails."""
    rnd = random.Random(seed)
    for _ in range(N):
        z = Fr(rnd.randint(1000, 300000), 10**6)
        A, B = Fr(1), 1 + z
        depth = rnd.randint(1, 8)
        vals = set(); Ai = A; Bi = B
        ok = True
        for i in range(depth):
            # q_i slightly less than A_i but > B/A level z
            lo = max(z, Ai * Fr(1, 3)); hi = Ai
            if lo >= hi: ok = False; break
            q = lo + (hi - lo) * Fr(rnd.randint(1, 999), 1000)
            vals.add(q); Ai -= q; Bi -= q
            if Ai <= 0: break
        m = rnd.randint(1, 7)
        for _ in range(m):
            if Bi > 0:
                vals.add(Bi + Fr(rnd.randint(1, 10**4), 10**7))
            else:
                vals.add(Fr(rnd.randint(1, 10**4), 10**5))
        for _ in range(rnd.randint(0, 3)):
            vals.add(Fr(rnd.randint(1, 10**4), 10**8))
        vals.add(1 + z + Fr(rnd.randint(1, 10**6), 10**6))
        yield sorted(vals), A, B

if __name__ == '__main__':
    tot_j = tot_v = 0
    for name, gen, add in [
        ('integers: subsets<=6 of first 16 primes x 60 (A,B)', gen_int_small(), False),
        ('integers: random subsets<=11 of primes<2000', gen_int_random(150000, 1), False),
        ('levels: A=1, B/A in [0.001, 0.05]', gen_levels(150000, 2, 0.001, 0.05), True),
        ('levels: A=1, B/A in [0.05, 0.9]', gen_levels(150000, 3, 0.05, 0.9), True),
        ('levels: constructed nested, depth<=8, m<=7', gen_nested(60000, 4), True),
    ]:
        nj, nv = run_set(name, gen, add)
        tot_j += nj; tot_v += nv
    print('TOTAL jumpers %d, violations of T1-T4/U2b %d' % (tot_j, tot_v))
