"""ref_lemmaU.py -- referee's independent exact brute force for TREE5 Lemma U (U0-U6, Remark (b)), with controls.

Written from PROOF.md section 3 only (the author's brute_univ.py was not read).
Two exact models:
  * INT: real squarefree integers n (products of distinct primes), A < B rationals; multiplicative, exact.
  * LEV: abstract "levels": n = a set of distinct positive integers (log-sizes), divisors = subset sums, a < b integers.
    Every claim of Lemma U is a statement about the ordered multiset of log p, so LEV is a strict generalisation of INT.
Construction implemented exactly as PROOF.md section 3:
  q_i = smallest prime of G_{i-1} with (G_{i-1})_{<=q_i} >= A_{i-1}; h_i = (G_{i-1})_{<q_i}; A_i = A_{i-1}/q_i, B_i = B_{i-1}/q_i;
  g_i = (h_i)_{<=B_i}; continue with G_i = g_i iff g_i >= A_i; else j = i, t = g_j, Pi = primes of h_j above B_j, d = t q_1..q_j.
Usage: nice -n 19 python3 -I -B ref_lemmaU.py [seed] [budget_seconds]
"""
import sys, random, time
from fractions import Fraction as Fr
from collections import Counter

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
BUDGET = float(sys.argv[2]) if len(sys.argv) > 2 else 240.0
rng = random.Random(seed)

# ---------------- generic machinery over an ordered "monoid" ----------------
class LEV:
    one = 0
    @staticmethod
    def mul(x, y): return x + y
    @staticmethod
    def div(x, y): return x - y
    @staticmethod
    def prod(xs): return sum(xs)
    @staticmethod
    def pw(x, k): return k * x
class INT:
    one = 1
    @staticmethod
    def mul(x, y): return x * y
    @staticmethod
    def div(x, y): return Fr(x) / y
    @staticmethod
    def prod(xs):
        r = 1
        for x in xs: r *= x
        return r
    @staticmethod
    def pw(x, k): return x ** k

def has_divisor_in(M, elems, lo, hi):
    """exists a sub-product of elems (all > M.one) in [lo, hi]?  exact, pruned at hi."""
    sums = {M.one}
    for e in sorted(elems):
        if e > hi: break
        new = set()
        for s in sums:
            v = M.mul(s, e)
            if v <= hi: new.add(v)
        sums |= new
    return any(lo <= s <= hi for s in sums)

def part_le(M, elems, y): return [e for e in elems if e <= y]
def part_lt(M, elems, y): return [e for e in elems if e < y]

def decompose(M, n, A, B, recurse=True):
    """Lemma U construction.  n: sorted list of distinct primes/levels.  Returns dict or raises AssertionError on U0 failure."""
    Ai, Bi = A, B
    G = list(n)
    qs, info = [], []
    while True:
        # q_i: smallest prime of G with G_{<=q} >= A_i
        acc = M.one; q = None
        for p in sorted(G):
            acc = M.mul(acc, p)
            if acc >= Ai: q = p; break
        assert q is not None, 'U0: q_i does not exist'
        h = part_lt(M, G, q)
        hv = M.prod(h)
        Bprev, Aprev = Bi, Ai
        Ai = M.div(Ai, q); Bi = M.div(Bi, q)
        g = part_le(M, h, Bi)
        gv = M.prod(g)
        info.append(dict(q=q, h=h, hv=hv, Aprev=Aprev, Bprev=Bprev, A=Ai, B=Bi, g=g, gv=gv))
        qs.append(q)
        if recurse and gv >= Ai:
            G = g
            continue
        break
    j = len(qs)
    last = info[-1]
    t = last['g']; tv = last['gv']
    Pi = sorted(p for p in last['h'] if p > last['B'])
    return dict(j=j, qs=qs, info=info, t=t, tv=tv, Pi=Pi, m=len(Pi), p0=(Pi[0] if Pi else None), d=M.mul(tv, M.prod(qs)))

def check(M, n, A, B, D, stats):
    """check U0-U6 and Remark (b); return list of violated claims.  Also evaluate controls (stats)."""
    bad = []
    j, qs, info, t, tv, Pi, m, p0 = D['j'], D['qs'], D['info'], D['t'], D['tv'], D['Pi'], D['m'], D['p0']
    # U0
    for i, I in enumerate(info):
        if not (I['q'] < I['Aprev']): bad.append('U0 q<A')
        if not (I['hv'] < I['Aprev']): bad.append('U0 h<A')
        if not (M.mul(I['hv'], I['q']) > I['Bprev']): bad.append('U0 hq>B')
        if I['A'] <= I['gv'] <= I['B']: bad.append('U0 g in [A,B]')
        # (star): h_i has no divisor in [A_i, B_i]
        if has_divisor_in(M, I['h'], I['A'], I['B']): bad.append('U0 star')
    if m == 0: bad.append('U0 Pi empty'); return bad
    if info[-1]['gv'] >= info[-1]['A']: bad.append('U0 stop')
    S1 = (j == 1 and m == 1)
    dq = M.prod(qs)                       # d/t
    d = D['d']
    # U1
    if not (d < A): bad.append('U1 d<A')
    nset = set(n)
    if not (set(t) <= nset and set(qs) <= nset and not (set(t) & set(qs)) and len(set(qs)) == j): bad.append('U1 d|n')
    # U2
    below = [p for p in n if p < p0]
    if sorted(below) != sorted(t): bad.append('U2 n_{<p0}=t')
    if not (M.mul(tv, B) < M.mul(A, p0)): bad.append('U2 t<(A/B)p0')
    if not (M.mul(p0, A) > B): bad.append('U2 p0>B/A')
    # U3
    if not (all(qs[i] > qs[i + 1] for i in range(j - 1)) and p0 < qs[-1]): bad.append('U3 order')
    if not all(M.mul(q, A) > B for q in qs): bad.append('U3 q>B/A')
    # U4
    if not (M.mul(p0, dq) > B): bad.append('U4')
    # U5 (exact: 4 log(d/t) + 2 log p0 vs 3 log B  /  4 log B - log A)
    lhs = M.mul(M.pw(dq, 4), M.pw(p0, 2))
    if S1:
        if not (lhs > M.pw(B, 3)): bad.append('U5 S1')
    else:
        if not (M.mul(lhs, A) > M.pw(B, 4)): bad.append('U5 nonS1')
    # Remark (b): j >= 2 => log(d/t) + 1/2 log p0 > (2j+1)/(2j+2) log B
    if j >= 2:
        # (2j+2)(log dq + log p0 / 2) > (2j+1) log B  <=>  dq^(4j+4) p0^(2j+2) > B^(4j+2)
        if not (M.mul(M.pw(dq, 4 * j + 4), M.pw(p0, 2 * j + 2)) > M.pw(B, 4 * j + 2)): bad.append('RemB')
    # U6
    if S1:
        q = qs[0]; P = Pi[0]; h1 = info[0]['h']
        ok = (sorted(h1) == sorted(t + [P]) and M.mul(B, M.one) < M.mul(P, q) and P < q and M.mul(tv, q) < A
              and all(M.mul(p, q) <= B for p in t) and M.mul(q, q) > B)
        if not ok: bad.append('U6')
    # ---- controls (must fail somewhere) ----
    stats['ctl_n'] += 1
    if S1 and not (M.mul(lhs, A) > M.pw(B, 4)): stats['C1 nonS1 bound on S1'] += 1
    if not S1:
        # C2: log B - 0.2 log A  <=> lhs^5 * A^5 ... : 5*lhs_log > 20 log B - 4 log A  <=> lhs^5 A^4 > B^20
        if not (M.mul(M.pw(lhs, 5), M.pw(A, 4)) > M.pw(B, 20)): stats['C2 nonS1 with 0.2'] += 1
        # C5: log B - 0.24 log A  (sharpness of 1/4): 25*lhs > 100 log B - 24 log A
        if not (M.mul(M.pw(lhs, 25), M.pw(A, 24)) > M.pw(B, 100)): stats['C5 nonS1 with 0.24'] += 1
    if S1:
        # C4: 0.8 instead of 3/4: 5*lhs_log > 16 log B
        if not (M.pw(lhs, 5) > M.pw(B, 16)): stats['C4 S1 with 0.8'] += 1
    # C3: t := n_{<q_j}
    if sorted(p for p in n if p < qs[-1]) != sorted(t): stats['C3 t=n_{<q_j}'] += 1
    # C6: no recursion (stop at depth 1 always): U5 non-S1 bound for the resulting data
    if j >= 2:
        D1 = decompose(M, n, A, B, recurse=False)
        if D1['m'] == 0 or D1['d'] >= A:
            stats['C6 no-recursion breaks U0/U1'] += 1
        else:
            lhs1 = M.mul(M.pw(M.prod(D1['qs']), 4), M.pw(D1['p0'], 2))
            S1b = (D1['m'] == 1)
            okb = (lhs1 > M.pw(B, 3)) if S1b else (M.mul(lhs1, A) > M.pw(B, 4))
            u2 = sorted(p for p in n if p < D1['p0']) == sorted(D1['t'])
            if not okb or not u2: stats['C6 no-recursion breaks U2/U5'] += 1
    return bad

def is_jumper(M, n, A, B):
    small = part_le(M, n, B)
    if M.prod(small) < A: return False
    return not has_divisor_in(M, small, A, B)

# ---------------- generators ----------------
def primes_upto(N):
    s = bytearray([1]) * (N + 1); s[0] = s[1] = 0
    for i in range(2, int(N ** .5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(N + 1) if s[i]]
PR = primes_upto(200000)

def gen_int_exhaustive():
    """all subsets (size <= 6) of the first 15 primes, against a grid of (A, B)."""
    from itertools import combinations
    P15 = PR[:15]
    AB = []
    for A in [Fr(x) for x in (30, 60, 100, 210, 500, 1000, 2310, 5000, 10**4, 3 * 10**4, 10**5)]:
        for e in (Fr(1, 20), Fr(1, 10), Fr(1, 6), Fr(1, 4), Fr(1, 3), Fr(1, 2), Fr(2, 3), Fr(9, 10)):
            # B = A^(1+e) approximately (rational)
            Bf = float(A) ** (1 + float(e))
            AB.append((A, Fr(Bf).limit_denominator(1000)))
    for r in range(1, 7):
        for S in combinations(P15, r):
            n = list(S)
            for A, B in AB:
                if A < B and is_jumper(INT, n, A, B):
                    yield ('INT-exh', INT, n, A, B)

def gen_int_random():
    while True:
        A = Fr(rng.randint(30, 10**7))
        e = rng.choice([0.03, 0.06, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.7, 0.9])
        B = Fr(float(A) ** (1 + e * rng.uniform(0.8, 1.2))).limit_denominator(97)
        if not (A < B): continue
        Bf = float(B); Af = float(A)
        z = Bf / Af
        # sample primes near structurally interesting sizes
        cands = set()
        for _ in range(rng.randint(3, 10)):
            mode = rng.random()
            if mode < 0.25: x = rng.uniform(2, max(3, min(z, 2000)))           # tiny / chain
            elif mode < 0.45: x = z * rng.uniform(1, 3)                      # near B/A
            elif mode < 0.6: x = Af ** rng.uniform(0.3, 0.55)               # near sqrt A
            elif mode < 0.75: x = Bf ** rng.uniform(0.45, 0.55)             # near sqrt B
            elif mode < 0.9: x = Af * rng.uniform(0.3, 1.0)                 # just below A
            else: x = Bf * rng.uniform(1.0, 5.0)                            # above B
            x = int(x)
            if x < 2: continue
            # nearest prime from table (or skip if too large)
            import bisect
            k = bisect.bisect_left(PR, x)
            if k < len(PR): cands.add(PR[k])
        n = sorted(cands)
        if len(n) >= 2 and is_jumper(INT, n, A, B):
            yield ('INT-rand', INT, n, A, B)

def gen_lev_random(a_scale=10**6):
    """abstract levels.  a = 1 (scaled), b in (1, 2); elements clustered at critical fractions."""
    while True:
        a = a_scale
        delta = rng.choice([0.02, 0.05, 0.08, 0.1, 0.125, 0.15, 0.2, 0.25, 0.3, 0.33, 0.4, 0.5, 0.6, 0.8, 0.95])
        b = int(a * (1 + delta * rng.uniform(0.9, 1.1)))
        z = b - a
        targets = [z, 2 * z, 3 * z, a // 2, a // 3, a // 4, b // 2, b // 3, b // 4, a - z, a - 2 * z, b - a // 2,
                   (b - z) // 2, a, int(0.9 * a), z // 2, z // 3]
        S = set()
        for _ in range(rng.randint(3, 11)):
            if rng.random() < 0.7:
                x = rng.choice(targets) + rng.randint(-a // 200, a // 200)
            else:
                x = rng.randint(1, b + a // 2)
            if x > 0: S.add(x)
        for _ in range(rng.randint(0, 2)): S.add(rng.randint(b + 1, 3 * b))
        n = sorted(S)
        if is_jumper(LEV, n, a, b): yield ('LEV-rand', LEV, n, a, b)

def gen_lev_nested(a_scale=10**6):
    """constructed deep jumpers: small B/A so depth up to ~10; random q's descending above z, then t, Pi."""
    while True:
        a = a_scale
        delta = rng.choice([0.03, 0.05, 0.07, 0.1, 0.12, 0.15, 0.2, 0.25])
        b = int(a * (1 + delta)); z = b - a
        J = rng.randint(1, max(1, int(a / z) - 1))
        ai, bi = a, b
        n = []
        prev = b
        ok = True
        for i in range(J):
            lo, hi = z + 1, min(ai - 1, prev - 1)
            if lo >= hi: ok = False; break
            # bias q toward ai (keeps room) or toward z
            u = rng.random()
            q = hi - int((hi - lo) * u ** rng.choice([1, 2, 4, 8]))
            q = max(lo, min(hi, q))
            n.append(q); prev = q
            ai -= q; bi -= q
            if ai <= z: break
        if not ok or ai <= 0: continue
        # final level: Pi primes above b_j, below prev; t small (< a_j), primes <= b_j
        m = rng.choice([1, 1, 2, 2, 3, 4, 5, 6, 7])
        lo = max(bi + 1, 1)
        hi = prev - 1
        if lo >= hi: continue
        Pis = set()
        for _ in range(m):
            Pis.add(rng.randint(lo, min(hi, lo + rng.choice([1, z // 4 + 1, z + 1, a // 2]))))
        tv_budget = max(0, ai - 1)
        t = set()
        while tv_budget > 0 and rng.random() < 0.7:
            x = rng.randint(1, max(1, min(tv_budget, bi)))
            if x in Pis or x in n: break
            t.add(x); tv_budget -= x
        extra = set()
        for _ in range(rng.randint(0, 3)):
            extra.add(rng.randint(1, 2 * b))
        nn = sorted(set(n) | Pis | t | extra)
        if len(nn) > 18: continue
        if is_jumper(LEV, nn, a, b): yield ('LEV-nest', LEV, nn, a, b)

def gen_lev_sharp(a_scale=10**6):
    """near the two sharp points of (U5): S1 at P, q -> B^{1/2}; S2 at q -> B/A^{1/2}, P1, P2 -> A^{1/2}, t -> 1."""
    while True:
        a = a_scale
        delta = rng.uniform(0.05, 0.49)
        b = int(a * (1 + delta)); z = b - a
        if rng.random() < 0.5:
            e = rng.randint(1, a // 1000)
            q = b // 2 + e; P = b - q + rng.randint(1, a // 1000)
            if not P < q: continue
            tv = rng.randint(0, max(0, a - q - 1))
            t = []
            if tv > 0 and tv <= b - q: t = [tv]
            n = sorted(set([q, P] + t + [rng.randint(b + 1, 2 * b)]))
        else:
            e1, e2, e3 = (rng.randint(1, a // 2000) for _ in range(3))
            P1 = a // 2 - e1 - e2; P2 = a // 2 - e1
            q = b - P1 + e3
            if not (P1 < P2 < q < a): continue
            n = sorted(set([P1, P2, q, rng.randint(b + 1, 2 * b)]))
        if is_jumper(LEV, n, a, b): yield ('LEV-sharp', LEV, n, a, b)

def gen_lev_deep(a_scale=10**7):
    """deep nested jumpers: B/A tiny relative to A, q_i just above B/A, so the depth can reach ~1/delta."""
    while True:
        a = a_scale
        J = rng.randint(3, 14)
        z = int(a / (J + rng.uniform(0.6, 2.5)))
        b = a + z
        qs = sorted({z + rng.randint(1, max(2, z // rng.choice([2, 4, 8, 16, 64]))) for _ in range(J)}, reverse=True)
        if sum(qs) >= a: continue
        aJ = a - sum(qs); bJ = aJ + z
        lo, hi = bJ + 1, qs[-1] - 1
        if lo >= hi: continue
        m = rng.choice([1, 1, 2, 2, 3, 4])
        Pis = {rng.randint(lo, hi) for _ in range(m)}
        t = set()
        budget = aJ - 1
        while budget > 0 and rng.random() < 0.6:
            x = rng.randint(1, max(1, min(budget, bJ)))
            t.add(x); budget -= x
        extra = {rng.randint(1, 2 * b) for _ in range(rng.randint(0, 2))}
        nn = sorted(set(qs) | Pis | t | extra)
        if len(nn) > 20: continue
        if is_jumper(LEV, nn, a, b): yield ('LEV-deep', LEV, nn, a, b)

# ---------------- driver ----------------
def run():
    t0 = time.time()
    stats = Counter()
    types = {}
    viol = Counter(); examples = {}
    def handle(tag, M, n, A, B):
        D = decompose(M, n, A, B)
        bad = check(M, n, A, B, D, stats)
        key = (D['j'], D['m'])
        types.setdefault(tag, Counter())[key] += 1
        stats['jumpers ' + tag] += 1
        for x in bad:
            viol[(tag, x)] += 1
            examples.setdefault((tag, x), (n, A, B))
    # exhaustive INT
    for tag, M, n, A, B in gen_int_exhaustive():
        handle(tag, M, n, A, B)
    print('INT exhaustive done: %d jumpers, %.0fs' % (stats['jumpers INT-exh'], time.time() - t0), flush=True)
    gens = [(gen_int_random(), 1), (gen_lev_random(), 1), (gen_lev_nested(), 2), (gen_lev_sharp(), 0.5), (gen_lev_deep(), 3)]
    rem = BUDGET - (time.time() - t0); W = sum(w for _, w in gens)
    for g, w in gens:
        ts = time.time()
        while time.time() - ts < rem * w / W:
            tag, M, n, A, B = next(g)
            handle(tag, M, n, A, B)
    print('\nseed %d, total %.0fs' % (seed, time.time() - t0))
    for tag, C in types.items():
        print('%-10s jumpers %7d  types (j,m): %s' % (tag, sum(C.values()), dict(sorted(C.items()))))
    print('\nVIOLATIONS of U0-U6 / Remark (b):', sum(viol.values()))
    for k, v in viol.items(): print('  ', k, v, 'e.g.', examples[k])
    print('\nCONTROLS (each should be > 0, i.e. the test can fail):')
    for k in sorted(stats):
        if k.startswith('C'): print('   %-40s %d' % (k, stats[k]))
    maxdepth = max(j for C in types.values() for (j, m) in C)
    maxm = max(m for C in types.values() for (j, m) in C)
    print('max depth j = %d, max m = %d' % (maxdepth, maxm))
    return 0 if not viol else 1

if __name__ == '__main__':
    sys.exit(run())
