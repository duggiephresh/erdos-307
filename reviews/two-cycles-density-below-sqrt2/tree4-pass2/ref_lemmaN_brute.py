"""ref_lemmaN_brute.py -- referee's own exact brute force for TREE4 Lemma N, (N1) and (N2).

Written from the statements in TREE4.md Sec. 3 and TREE3.md Sec. 3 (Lemma S'), not from brute_modulus.py.

Model.  A squarefree n is a set of distinct primes; every statement in Lemma S', (N1), (N2) is about products of primes of n
compared with real A, B, i.e. about sums of logarithms.  Two exact back-ends:
  * 'int'  : actual squarefree integers, A, B rational, all comparisons on exact integers/Fractions;
  * 'lev'  : abstract exact-rational log-levels (prime p <-> level l_p > 0, distinct), A, B levels a < b.
For each n we enumerate ALL maximal divisor-free windows (consecutive divisors s_i < s_{i+1}) and place (A, B) inside,
at the extreme corners (A just above s_i, B just below s_{i+1}: the hardest place for (N2)) and, in 'lev', also on the
boundary 3b = 4a exactly (the hardest place for Lemma S').

Per instance (B^3 >= A^4, no divisor in [A,B], n_{<=B} >= A):
  - own typing per Lemma S' (S1 / S2 / T / NONE), plus all inequalities listed in Lemma S' for that type;
  - jump modulus d = t*q (S1, S2) or t*q'*q (T), gap prime p0, t = n_{<p0};
  - (N1): d | n, d < A, n_{<p0} == t == d_{<p0} (this is X_{<=Z} = d_{<=Z} for EVERY Z < p0, stronger than needed);
  - (N2): log d + max(0, log p0/2 - log t) > 3/4 log B (S1),  > log B - 1/4 log A (S2, T)   (exact, via 4th powers / levels).
Controls (each must produce failures, showing the search has teeth):
  C1: windows with B^3 < A^4: Lemma S' typing must fail somewhere.
  C2: (N2) with 3/4 -> 4/5 (S1) and with A^{1/4} -> A^{1/5} (S2, T).
  C3: modulus d := t (jump prime(s) dropped).
  C4: modulus d := q (S1/S2) or q'q (T) (t dropped) in (N1).
  C5: modulus d := h = n_{<q} (TREE3's 8b modulus) in (N2) for S1.
"""
from fractions import Fraction as F
import itertools, random, sys, time

random.seed(20261129)

# ---------------------------------------------------------------- generic machinery on 'size' objects
# A backend provides: mul(list) -> size, lt/le comparisons on sizes, and helpers for N2.

class IntBackend:
    name = 'int'
    one = 1
    @staticmethod
    def prod(ps):
        r = 1
        for p in ps: r *= p
        return r
    @staticmethod
    def div(x, y): return F(x, y) if not isinstance(x, F) and not isinstance(y, F) else F(x) / F(y)
    # N2 tests, exact:  S1:  max(d, d*sqrt(p0)/t) > B^{3/4}  <=>  max(d^4, d^4 p0^2/t^4) > B^3
    @staticmethod
    def n2(d, p0, t, A, B, typ, num=3, den=4, ta=4):
        L4 = max(F(d) ** 4, F(d) ** 4 * F(p0) ** 2 / F(t) ** 4)
        if typ == 'S1':
            # L > B^{num/den}  <=> L^den > B^num   (with L4 = L^4; use den = 4 or 5 via L^{4*den/4})
            if den == 4: return L4 ** 1 > F(B) ** num, None
            # 4/5: L^5 > B^4  <=> L4^5 > B^16
            return L4 ** 5 > F(B) ** 16, None
        else:
            # L > B / A^{1/ta}  <=> L^ta * A > B^ta ; ta = 4 or 5
            if ta == 4: return L4 * F(A) > F(B) ** 4, None
            return L4 ** 5 * F(A) ** 4 > F(B) ** 20, None

class LevBackend:
    name = 'lev'
    one = F(0)
    @staticmethod
    def prod(ps): return sum(ps, F(0))
    @staticmethod
    def n2(d, p0, t, a, b, typ, num=3, den=4, ta=4):
        L = d + max(F(0), p0 / 2 - t)
        if typ == 'S1':
            rhs = F(num, den) * b
        else:
            rhs = b - a / ta
        return L > rhs, L - rhs

def subset_vals(ps, prod):
    out = [prod([])]
    for p in ps:
        out += [prod([x, p]) if False else None for x in []]
    vals = {}
    for r in range(len(ps) + 1):
        for c in itertools.combinations(ps, r):
            vals[prod(list(c))] = c
    return vals

def typing(ps, A, B, be):
    """Own implementation of Lemma S'.  ps sorted increasing (primes or levels).  Returns dict or {'type':'NONE'}."""
    prod = be.prod
    lev = be.name == 'lev'
    def gt_ratio(x, y, z):   # x > y/z  (sizes)
        return (x > y - z) if lev else (x * z > y)
    def lt_ratio(x, y, z):   # x < y/z
        return (x < y - z) if lev else (x * z < y)
    # q: smallest prime with n_{<=q} >= A
    q = None
    for i, p in enumerate(ps):
        if prod(ps[:i + 1]) >= A:
            q = p; qi = i; break
    if q is None: return {'type': 'ERR-noq'}
    hset = ps[:qi]
    h = prod(hset)
    # Lemma S' (S0) facts
    s0 = (h < A) and (q < A) and (prod([h, q]) > B) and gt_ratio(q, B, A)
    if not s0: return {'type': 'NONE', 'why': 'S0'}
    Bp = (B - q) if lev else F(B) / q
    Ap = (A - q) if lev else F(A) / q
    g = [p for p in hset if p <= Bp]
    G = prod(g)
    big = [p for p in hset if p > Bp]
    if G < Ap:
        if len(big) == 1:
            P = big[0]; t = G
            ok = gt_ratio(P, B, q) and P < q and lt_ratio(t, A, q) and all(p <= Bp for p in g)
            return {'type': 'S1' if ok else 'NONE', 'why': 'S1ineq', 'q': q, 'p0': P, 't': t, 'tset': g, 'h': h,
                    'd': prod(g + [q]), 'dset': g + [q], 'jump': [q]}
        if len(big) == 2:
            P1, P2 = big; t = G
            ok = gt_ratio(P1, B, q) and P1 < P2 < q and lt_ratio(t, A, q)
            return {'type': 'S2' if ok else 'NONE', 'why': 'S2ineq', 'q': q, 'p0': P1, 't': t, 'tset': g, 'h': h,
                    'd': prod(g + [q]), 'dset': g + [q], 'jump': [q]}
        return {'type': 'NONE', 'why': 'm=%d' % len(big)}
    if G > Bp:
        qp = None
        for i, p in enumerate(g):
            if prod(g[:i + 1]) >= Ap:
                qp = p; qpi = i; break
        hp = g[:qpi]
        Bpp = (Bp - qp) if lev else Bp / qp
        App = (Ap - qp) if lev else Ap / qp
        gp = [p for p in hp if p <= Bpp]
        bigp = [p for p in hp if p > Bpp]
        Mp = [p for p in hset if p not in hp and p != qp]
        if prod(gp) < App and len(bigp) == 1 and not Mp:
            P = bigp[0]; t = prod(gp)
            qqp = prod([q, qp])
            ok = gt_ratio(qp, B, A) and lt_ratio(qp, A, q) and gt_ratio(P, B, qqp) and P < qp and lt_ratio(t, A, qqp)
            return {'type': 'T' if ok else 'NONE', 'why': 'Tineq', 'q': q, 'qp': qp, 'p0': P, 't': t, 'tset': gp, 'h': h,
                    'd': prod(gp + [qp, q]), 'dset': gp + [qp, q], 'jump': [qp, q]}
        return {'type': 'NONE', 'why': 'T-shape'}
    return {'type': 'ERR-divisor'}   # g in [A', B'] would give a divisor gq in [A,B]

def check_instance(ps, A, B, be, stats, ctrl_only=False):
    prod = be.prod
    lev = be.name == 'lev'
    ty = typing(ps, A, B, be)
    T = ty['type']
    if ctrl_only:
        return T
    stats.setdefault('types', {}).setdefault(T, 0)
    stats['types'][T] += 1
    if T not in ('S1', 'S2', 'T'):
        stats.setdefault('S_viol', []).append((ps, A, B, ty.get('why')))
        return T
    d, p0, t = ty['d'], ty['p0'], ty['t']
    dset, tset = ty['dset'], ty['tset']
    # (N1)
    below = [p for p in ps if p < p0]
    n1 = set(dset) <= set(ps) and d < A and sorted(below) == sorted(tset) and sorted(p for p in dset if p < p0) == sorted(tset)
    if not n1: stats.setdefault('N1_viol', []).append((ps, A, B, T))
    # (N2)
    ok, marg = be.n2(d, p0, t, A, B, T)
    if not ok: stats.setdefault('N2_viol', []).append((ps, A, B, T))
    if lev:
        unit = A  # report margins in units of log A
        mm = marg / unit
        key = 'minN2_' + T
        if key not in stats or mm < stats[key][0]: stats[key] = (mm, ps, A, B)
    else:
        import math
        L = math.log(d) + max(0.0, math.log(p0) / 2 - math.log(t))
        rhs = 0.75 * math.log(B) if T == 'S1' else math.log(B) - 0.25 * math.log(A)
        mm = (L - rhs) / math.log(A)
        key = 'minN2_' + T
        if key not in stats or mm < stats[key][0]: stats[key] = (mm, ps, float(A), float(B))
    # controls
    c2 = be.n2(d, p0, t, A, B, T, num=4, den=5, ta=5)[0]
    if not c2: stats['C2'] = stats.get('C2', 0) + 1
    c3 = be.n2(t, p0, t, A, B, T)[0]
    if not c3: stats['C3'] = stats.get('C3', 0) + 1
    jset = ty['jump']
    if sorted(p for p in jset if p < p0) != sorted(tset): stats['C4'] = stats.get('C4', 0) + 1
    if T == 'S1':
        h = ty['h']
        c5 = be.n2(h, p0, t, A, B, T)[0]
        if not c5: stats['C5'] = stats.get('C5', 0) + 1
    return T

def windows(ps, be):
    """All maximal divisor-free windows (s_i, s_{i+1}) of n."""
    prod = be.prod
    vals = sorted(set(prod(list(c)) for r in range(len(ps) + 1) for c in itertools.combinations(ps, r)))
    return vals

def run_set(label, gen, be, n_lev_boundary=True, max_items=None):
    stats = {}
    ctrl = {'C1_tested': 0, 'C1_fail': 0}
    t0 = time.time()
    cnt = 0
    for ps in gen:
        ps = sorted(ps)
        vals = windows(ps, be)
        lev = be.name == 'lev'
        for i in range(len(vals) - 1):
            lo, hi = vals[i], vals[i + 1]
            cands = []
            if lev:
                delta = F(1, 10**9)
                a, b = lo + delta, hi - delta
                if a < b:
                    cands.append((a, b))
                    # boundary 3b = 4a, with a > lo
                    a2 = F(3, 4) * b
                    if a2 > lo and a2 < b: cands.append((a2, b))
                    b2 = F(4, 3) * a
                    if b2 < hi: cands.append((a, b2))
            else:
                if lo == 1: continue
                a, b = F(lo) + F(1, 1000), F(hi) - F(1, 1000)
                if a < b: cands.append((a, b))
            for (A, B) in cands:
                if A <= (0 if lev else 1): continue
                nB = be.prod([p for p in ps if p <= B])
                if nB < A: continue
                hyp = (3 * B >= 4 * A) if lev else (B ** 3 >= A ** 4)
                if hyp:
                    check_instance(ps, A, B, be, stats)
                    cnt += 1
                else:
                    T = check_instance(ps, A, B, be, None, ctrl_only=True)
                    ctrl['C1_tested'] += 1
                    if T not in ('S1', 'S2', 'T'): ctrl['C1_fail'] += 1
        if max_items and cnt >= max_items: break
    dt = time.time() - t0
    print('\n== %s [%s] : %d instances (B^3>=A^4), %.1fs' % (label, be.name, cnt, dt))
    print('   types:', stats.get('types'))
    for k in ('S_viol', 'N1_viol', 'N2_viol'):
        v = stats.get(k, [])
        print('   %-8s %d' % (k, len(v)), ('e.g. %s' % (v[0],) if v else ''))
    for T in ('S1', 'S2', 'T'):
        key = 'minN2_' + T
        if key in stats: print('   min N2 margin %s (log A units): %.6g   at %s' % (T, float(stats[key][0]), str(stats[key][1:])[:160]))
    print('   controls: C1 (B^3<A^4) typing fails %d / %d ; C2 (4/5, A^{1/5}) fails %d ; C3 (d=t) fails %d ; C4 (t dropped, N1) fails %d ; C5 (h, S1) fails %d'
          % (ctrl['C1_fail'], ctrl['C1_tested'], stats.get('C2', 0), stats.get('C3', 0), stats.get('C4', 0), stats.get('C5', 0)))
    return stats, ctrl

# ---------------------------------------------------------------- generators
def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]

PR = primes_upto(200000)

def gen_int_exhaustive():
    base = PR[:15]
    for r in range(2, 8):
        for c in itertools.combinations(base, r):
            yield list(c)

def gen_int_random(N):
    # random squarefree integers built at several scales, aimed at S2/T shapes
    import bisect
    def rp(lo, hi):
        i, j = bisect.bisect_left(PR, lo), bisect.bisect_right(PR, hi)
        if i >= j: return PR[min(i, len(PR) - 1)]   # next prime above lo
        return PR[random.randrange(i, j)]
    for _ in range(N):
        mode = random.random()
        ps = set()
        if mode < 0.35:     # T-like: P < q' < q, small t, extra large primes
            base = random.choice([10, 30, 100, 300])
            ps |= {rp(2, 7) for _ in range(random.randint(0, 2))}
            P = rp(base, 2 * base); qp = rp(P + 1, int(P * random.uniform(1.0, 1.6)) + 2); q = rp(qp + 1, int(qp * random.uniform(1.0, 3)) + 3)
            ps |= {P, qp, q}
            ps |= {rp(q * 5, q * 400) for _ in range(random.randint(1, 3))}
        elif mode < 0.7:    # S2-like
            base = random.choice([10, 30, 100, 300])
            ps |= {rp(2, 5) for _ in range(random.randint(0, 2))}
            P1 = rp(base, 2 * base); P2 = rp(P1 + 1, int(P1 * 1.3) + 3); q = rp(P2 + 1, int(P2 * random.uniform(1.0, 2.5)) + 3)
            ps |= {P1, P2, q}
            ps |= {rp(q * 3, q * 300) for _ in range(random.randint(1, 3))}
        else:               # S1 near P ~ q ~ sqrt(B)
            base = random.choice([30, 100, 1000, 10000])
            ps |= {rp(2, 11) for _ in range(random.randint(0, 3))}
            P = rp(base, 2 * base); q = rp(P + 1, int(P * random.uniform(1.0, 1.5)) + 3)
            ps |= {P, q}
            ps |= {rp(q * 2, q * 100) for _ in range(random.randint(1, 3))}
        ps.discard(None)
        if len(ps) >= 3: yield sorted(ps)

def gen_lev_random(N):
    """Abstract exact levels, clustered at the S1/S2/T extremal points plus generic noise."""
    D = 10**6
    def r(lo, hi): return F(random.randint(int(lo * D), int(hi * D)), D)
    for _ in range(N):
        a = r(0.3, 0.8)              # target A level (only used to place primes; windows enumerated afterwards)
        b = F(4, 3) * a + r(0, 0.3) * random.choice([0, 0, 1])
        mode = random.random()
        ps = set()
        tlev = r(0, 0.15) * random.choice([0, 1])
        nt = random.randint(0, 3)
        for _ in range(nt): ps.add(r(0.001, max(0.002, float(tlev) + 0.002)))
        if mode < 0.3:   # S1 extremal: P, q -> b/2
            P = b / 2 + r(-0.02, 0.02); q = P + r(0.0001, 0.03); ps |= {P, q}
        elif mode < 0.55:   # S2 extremal: q ~ b - a/2, P1 ~ P2 ~ b - q
            q = b - a / 2 + r(-0.01, 0.03); P1 = b - q + r(0.0001, 0.02); P2 = P1 + r(0.0001, 0.02); ps |= {P1, P2, q}
        elif mode < 0.8:    # T extremal: P, q' ~ b - a, q ~ 2a - b
            P = b - a + r(0.0001, 0.03); qp = P + r(0.0001, 0.03); q = a - qp - r(0.0, 0.03); ps |= {P, qp, q}
        else:               # generic
            for _ in range(random.randint(2, 6)): ps.add(r(0.01, 1.0))
        for _ in range(random.randint(1, 3)): ps.add(b + r(0.01, 0.6))
        ps = {p for p in ps if p > 0}
        if len(ps) >= 3 and len(ps) <= 11: yield sorted(ps)

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('all', 'int'):
        run_set('integers: all subsets (2..7 primes) of the first 15 primes, every maximal window', gen_int_exhaustive(), IntBackend)
        run_set('integers: targeted random (S1/S2/T shapes, primes <= 2e5), every maximal window', gen_int_random(6000), IntBackend)
    if which in ('all', 'lev'):
        run_set('abstract exact levels: clustered at extremal points, every maximal window, corners + 3b=4a boundary', gen_lev_random(12000), LevBackend)
