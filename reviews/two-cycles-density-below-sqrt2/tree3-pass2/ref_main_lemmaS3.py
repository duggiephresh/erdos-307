"""ref_main_lemmaS3.py -- independent brute force for Lemma S' (TREE3.md Sec. 3).  Referee REVIEW_MAIN.

Exact arithmetic only in every decision (int / fractions.Fraction); floats only to pick candidate sizes.

For each instance (n, A, B) with n squarefree ("primes" = list of distinct values > 1), 1 < A < B:
  hypotheses: no divisor of n in [A, B];  n_{<=B} >= A.
  checked conclusions (the full statement of Lemma S', read off the statement, not the proof):
    q := smallest prime with n_{<=q} >= A, h := n_{<q}:  h < A, q < A, hq > B, q > B/A;
    exactly one of the three types holds (each type tested directly from its definition, by searching
    over all choices of P / (P1,P2) / (P,q') among the primes of h):
      S1: h = tP, B/q < P < q, t < A/q, all primes of t <= B/q;            plus q^2 > B
      S2: h = tP1P2, B/q < P1 < P2 < q, t < A/q, all primes of t <= B/q;   plus q > B/sqrt(A)  (q^2 A > B^2)
      T : h = tPq', B/A < q' < A/q, B/(qq') < P < q', t < A/(qq'), all primes of t <= B/(qq');
          plus q < A/q' < A^2/B
    gap prime p0 (P, P1, P): n_{<p0} = t, t < (A/B) p0, p0 > B/A.
Generators
  INT : genuine squarefree integers, primes found by deterministic Miller-Rabin near targeted sizes.
  ABS : abstract "primes" = distinct positive rationals (the lemma never uses primality), same targeting.
Windows: for each generated n, every gap (d_i, d_{i+1}) of its divisor list is used, with A, B chosen
  (a) at the extremes (A just above d_i, B as large as allowed), (b) at random inside, and
  (c) ON THE BOUNDARY B^3 = A^4 exactly (A = s^3, B = s^4, s rational).
Control: identical, but with B^3 < A^4 (so the lemma's hypothesis fails); failures are expected.
Run: nice -n 19 python3 -I -B ref_main_lemmaS3.py [seconds_per_worker] > ref_main_lemmaS3.out
"""
import sys, random, math, time
from fractions import Fraction as F
from multiprocessing import Pool

MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
def is_prime(n):
    if n < 2: return False
    for p in MR_BASES:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1: continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def next_prime(n):
    n = max(2, n)
    while not is_prime(n): n += 1
    return n

def prod(xs):
    r = 1
    for x in xs: r *= x
    return r

def divisors(ps):
    ds = [1]
    for p in ps: ds += [d * p for d in ds]
    return sorted(ds)

def check(ps, A, B):
    """ps: sorted distinct values > 1.  Returns None if hypotheses fail, else (type, ok, msg)."""
    small = [p for p in ps if p <= B]
    nB = prod(small)
    if nB < A: return None
    for d in divisors(small):          # divisors > B can't be in [A,B]; those of the <=B part suffice
        if A <= d <= B: return None
    # jump prime
    run = 1; q = None
    for p in ps:
        run *= p
        if run >= A: q = p; break
    hp = [p for p in ps if p < q]
    h = prod(hp)
    errs = []
    if not (h < A): errs.append('h<A')
    if not (q < A): errs.append('q<A')
    if not (h * q > B): errs.append('hq>B')
    if not (q * A > B): errs.append('q>B/A')
    types = []
    gaps = []
    # S1 / S2: the primes of h above B/q
    above = [p for p in hp if p * q > B]
    for m, name in ((1, 'S1'), (2, 'S2')):
        if len(above) == m:
            t = h / prod(above) if isinstance(h, F) else h // prod(above)
            tps = [p for p in hp if p * q <= B]
            if prod(tps) == t and t * q < A and all(p < q for p in above):
                types.append(name); gaps.append((above[0], t, name))
    # T: search all (P, q') pairs
    Tw = 0
    for i, P in enumerate(hp):
        for qq in hp[i + 1:]:
            if not (B < A * qq and qq * q < A): continue
            if not (P * q * qq > B and P < qq): continue
            tps = [p for p in hp if p != P and p != qq]
            t = prod(tps)
            if t * q * qq < A and all(p * q * qq <= B for p in tps):
                Tw += 1
                if Tw == 1: types.append('T'); gaps.append((P, t, 'T', qq))
    if len(types) != 1: errs.append('types=%s' % types)
    if len(types) == 1:
        ty = types[0]
        g = gaps[0]
        p0, t = g[0], g[1]
        if ty == 'S1' and not (q * q > B): errs.append('S1:q^2>B')
        if ty == 'S2' and not (q * q * A > B * B): errs.append('S2:q>B/sqrtA')
        if ty == 'T':
            qq = g[3]
            if not (q * qq < A and q * B < A * A): errs.append('T:q<A/q\'<A^2/B')
        if prod([p for p in ps if p < p0]) != t: errs.append('gap:n_<p0=t')
        if not (t * B < A * p0): errs.append('gap:t<(A/B)p0')
        if not (p0 * A > B): errs.append('gap:p0>B/A')
    return (types[0] if len(types) == 1 else 'none', not errs, errs)

def anchors(r):
    # exponents x (log p / log A) near the critical sizes of Lemma S' for B = A^r
    return [r - 1, 1, r / 2, r / 3, 2 - r, (r - 1) / 2, r - 0.5, (r - 1) * 2, 1 - (r - 1) / 2,
            (2 - r) / 2, 0.5, r]

def gen_ps(rng, mode, A0, r):
    k = rng.randint(3, 8)
    xs = []
    an = anchors(r)
    for _ in range(k):
        u = rng.random()
        if u < 0.6:
            x = rng.choice(an) * (1 + rng.choice([1e-2, 1e-3, 1e-5, 0.05]) * rng.uniform(-1, 1))
        elif u < 0.85:
            x = rng.uniform(0.02, r)
        else:
            x = rng.uniform(0.0, 0.3)
        xs.append(max(x, 0.0))
    lA = math.log(A0)
    ps = set()
    for x in xs:
        v = math.exp(x * lA)
        if mode == 'INT':
            ps.add(next_prime(max(2, int(v))))
        else:
            ps.add(F(max(v, 1.0001)).limit_denominator(1 << 20))
    ps = sorted(p for p in ps if p > 1)
    return ps

def windows(rng, ps, control):
    """yield (A, B) windows around divisor gaps, satisfying B^3 >= A^4 (main) or B^3 < A^4 (control)."""
    ds = divisors(ps)
    out = []
    for lo, hi in zip(ds, ds[1:]):
        if lo < 2: continue
        if hi > 10**250: break
        lo, hi = F(lo), F(hi)
        cands = []
        Amin = lo * (1 + F(1, 10**9))
        for A in (Amin, lo + (hi - lo) * F(rng.randint(1, 999), 1000) / 3):
            if not (A < hi): continue
            Bmax = hi * (1 - F(1, 10**9))
            for B in (Bmax, A + (Bmax - A) * F(rng.randint(1, 999), 1000)):
                if B <= A: continue
                ok = B ** 3 >= A ** 4
                if ok != (not control): continue
                cands.append((A, B))
        if not control:
            # exact boundary B^3 = A^4: A = s^3, B = s^4 with lo < s^3, s^4 < hi
            sf = float(lo) ** (1 / 3) * (1 + 1e-12)
            s = F(sf).limit_denominator(10**12)
            while s ** 3 <= lo: s *= (1 + F(1, 10**12))
            if s ** 4 < hi: cands.append((s ** 3, s ** 4))
            s2 = F(float(hi) ** 0.25 * (1 - 1e-12)).limit_denominator(10**12)
            while s2 ** 4 >= hi: s2 *= (1 - F(1, 10**12))
            if s2 ** 3 > lo and s2 > 1: cands.append((s2 ** 3, s2 ** 4))
        else:
            # control: B just below A^{4/3}
            A = Amin
            B = F(float(A) ** (4 / 3) * (1 - 1e-9)).limit_denominator(10**6)
            if A < B < hi and B ** 3 < A ** 4: cands.append((A, B))
        out += cands
    return out

def worker(args):
    seed, mode, control, secs = args
    rng = random.Random(seed)
    t0 = time.time()
    stats = {'inst': 0, 'S1': 0, 'S2': 0, 'T': 0, 'none': 0, 'viol': 0, 'boundary': 0, 'viol_r>1.30': 0, 'inst_r>1.30': 0}
    examples = []
    while time.time() - t0 < secs:
        A0 = 10 ** rng.uniform(6, 11) if mode == 'INT' else 10 ** rng.uniform(4, 30)
        r = rng.uniform(4 / 3, 1.5) if not control else rng.uniform(1.05, 4 / 3)
        if rng.random() < 0.15 and not control: r = 4 / 3
        ps = gen_ps(rng, mode, A0, r)
        if len(ps) < 2: continue
        for A, B in windows(rng, ps, control):
            res = check(ps, A, B)
            if res is None: continue
            ty, ok, errs = res
            stats['inst'] += 1
            stats[ty] += 1
            if B ** 3 == A ** 4: stats['boundary'] += 1
            rr = math.log(B) / math.log(A)          # float, statistics only
            if rr > 1.30: stats['inst_r>1.30'] += 1
            if rr > 1.30 and not ok: stats['viol_r>1.30'] += 1
            if not ok:
                stats['viol'] += 1
                if len(examples) < 3: examples.append((ps, A, B, errs))
    return stats, examples

if __name__ == '__main__':
    secs = float(sys.argv[1]) if len(sys.argv) > 1 else 60
    jobs = []
    for mode in ('INT', 'ABS'):
        for control in (False, True):
            for s in range(2):
                jobs.append((1000 * len(jobs) + 7, mode, control, secs))
    with Pool(4) as pool:
        res = pool.map(worker, jobs)
    agg = {}
    for (seed, mode, control, _), (st, ex) in zip(jobs, res):
        key = (mode, 'CONTROL B^3<A^4' if control else 'MAIN B^3>=A^4')
        a = agg.setdefault(key, [dict((k, 0) for k in st), []])
        for k, v in st.items(): a[0][k] += v
        a[1] += ex
    for key, (st, ex) in sorted(agg.items()):
        print(key, st)
        for e in ex[:2]:
            ps, A, B, errs = e
            print('   example:', [str(p) for p in ps], 'A=%s B=%s' % (A, B) if len(str(A)) < 60 else 'A~%.6g B~%.6g' % (float(A), float(B)), errs)
