"""ref_lemmaS3.py -- referee's independent brute force for Lemma S' (TREE3.md Sec. 3).

Independent of the author's checker: every type is tested by searching ALL choices of the named primes among the
primes of h (not 'the largest two'), counting the matches, and checking the gap-prime conclusions
  n_{<p0} = t,  t*B < A*p0,  p0*A > B
plus h < A, q < A, hq > B, qA > B and the per-type side facts (S1: q^2 > B; S2: q^2 A > B^2; T: qB < A^2).

Two arithmetic models, both EXACT:
  INT : genuine squarefree integers, A, B rationals or integers (Fractions / ints); boundary B^3 = A^4 via A = m^3, B = m^4.
  ABS : abstract sizes; 'primes' are distinct positive integers (log-sizes), divisors = subset sums, a, b integers with
        3b >= 4a (boundary 3b = 4a hit whenever 3 | a).  Multiplicativity/order is all Lemma S' uses.
Controls (3b < 4a, B^3 < A^4) must produce failures.
Run: nice -n 19 python3 -I -B ref_lemmaS3.py > ref_lemmaS3.out
"""
import random, itertools, sys
from fractions import Fraction as Fr

# ---------------- generic checker over an ordered group (mul or add) ----------------
class Mul:
    one = 1
    @staticmethod
    def op(x, y): return x * y
    @staticmethod
    def div(x, y): return Fr(x, y) if not isinstance(x, Fr) and not isinstance(y, Fr) else Fr(x) / Fr(y)
class Add:
    one = 0
    @staticmethod
    def op(x, y): return x + y
    @staticmethod
    def div(x, y): return x - y

def prod(G, xs):
    r = G.one
    for x in xs: r = G.op(r, x)
    return r

def check(G, primes, A, B):
    """primes: distinct sizes (sorted). Returns None if hypotheses fail; else (status, type, detail)."""
    primes = sorted(primes)
    # no divisor in [A, B]
    divs = [G.one]
    for p in primes:
        divs += [G.op(d, p) for d in divs]
    if any(A <= d <= B for d in divs): return None
    small = [p for p in primes if p <= B]
    if prod(G, small) < A: return None
    pre = G.one; q = None
    for p in small:
        if G.op(pre, p) >= A: q = p; break
        pre = G.op(pre, p)
    hp = [p for p in primes if p < q]
    h = prod(G, hp)
    if not (h < A and q < A and G.op(h, q) > B and G.op(q, A) > B):
        return ('FAIL', 'S0', (hp, q))
    Bq = G.div(B, q); Aq = G.div(A, q)
    matches = []
    # S1: choose P
    for P in hp:
        rest = [p for p in hp if p != P]; t = prod(G, rest)
        if Bq < P < q and t < Aq and all(p <= Bq for p in rest):
            matches.append(('S1', P, t))
    # S2: choose P1 < P2
    for P1, P2 in itertools.combinations(hp, 2):
        rest = [p for p in hp if p not in (P1, P2)]; t = prod(G, rest)
        if Bq < P1 < P2 < q and t < Aq and all(p <= Bq for p in rest):
            matches.append(('S2', P1, t))
    # T: choose q' and P (P < q')
    for P, qq in itertools.permutations(hp, 2):
        if not P < qq: continue
        rest = [p for p in hp if p not in (P, qq)]; t = prod(G, rest)
        Bqq = G.div(B, G.op(q, qq)); Aqq = G.div(A, G.op(q, qq))
        if G.div(B, A) < qq < Aq and Bqq < P < qq and t < Aqq and all(p <= Bqq for p in rest):
            matches.append(('T', P, t))
    types = sorted(set(m[0] for m in matches))
    if len(types) != 1: return ('FAIL', 'types=%s' % types, (hp, q))
    if len(matches) != 1: return ('FAIL', 'choice not unique %s' % matches, (hp, q))
    ty, p0, t = matches[0]
    # gap prime conclusions
    below = prod(G, [p for p in primes if p < p0])
    if below != t: return ('FAIL', 'n_<p0 != t', (hp, q))
    if not (G.op(t, B) < G.op(A, p0)): return ('FAIL', 't >= (A/B)p0', (hp, q))
    if not (G.op(p0, A) > B): return ('FAIL', 'p0 <= B/A', (hp, q))
    if ty == 'S1' and not (G.op(q, q) > B): return ('FAIL', 'S1 q^2<=B', (hp, q))
    if ty == 'S2' and not (G.op(G.op(q, q), A) > G.op(B, B)): return ('FAIL', 'S2 q<=B/sqrtA', (hp, q))
    if ty == 'T' and not (G.op(q, B) < G.op(A, A)): return ('FAIL', 'T q>=A^2/B', (hp, q))
    # extra labels for coverage reporting
    lab = ty
    if any(p > q for p in small): lab += '+M'          # q not the largest small prime
    if G.op(G.op(B, B), B) == G.op(G.op(A, A), G.op(A, A)): lab += '@bd'   # exactly B^3 = A^4
    return ('OK', lab, None)

# ---------------- primes ----------------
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
def prime_in(lo, hi, rng):
    """random prime in (lo, hi) (lo, hi reals), or None"""
    lo_i = int(lo) + 1; hi_i = int(hi) - (1 if hi == int(hi) else 0)
    if hi_i < lo_i: return None
    for _ in range(60):
        x = rng.randint(lo_i, hi_i)
        for y in range(x, min(hi_i, x + 2000) + 1):
            if is_prime(y): return y
    return None
SMALLP = [p for p in range(2, 400) if is_prime(p)]

# ---------------- INT model: targeted generator ----------------
def int_instances(rng, control, n_trials):
    out = []
    for _ in range(n_trials):
        mode = rng.random()
        if mode < 0.25:  # exact boundary (or control: B^3 slightly below A^4)
            m = rng.randint(6, 120)
            A, B = m ** 3, m ** 4
            if control: B = B - rng.randint(1, max(1, B // 50))
        else:
            A = rng.randint(10 ** 3, 10 ** 13)
            r = rng.uniform(4 / 3, 1.62) if not control else rng.uniform(1.1, 4 / 3)
            B = int(A ** r) + rng.randint(0, 5)
        if B <= A: continue
        if (B ** 3 >= A ** 4) == control: continue
        # build a candidate n aimed at a type
        tgt = rng.choice(['S1', 'S2', 'T', 'rand'])
        ps = set()
        try:
            if tgt == 'S1':
                q = prime_in(max(B ** 0.5, B / A), A, rng); P = prime_in(B / q, q, rng)
                ps |= {q, P}; tmax_p = B / q; tmax = A / q
            elif tgt == 'S2':
                q = prime_in(max(B / A ** 0.5, B / A), A, rng); P1 = prime_in(B / q, min(q, A ** 0.5), rng)
                P2 = prime_in(P1, min(q, A / P1), rng); ps |= {q, P1, P2}; tmax_p = B / q; tmax = A / (q * 1.0)
            elif tgt == 'T':
                q = prime_in(B / A, A * A / B, rng); qq = prime_in(B / A, min(A / q, q), rng)
                P = prime_in(B / (q * qq), qq, rng); ps |= {q, qq, P}; tmax_p = B / (q * qq); tmax = A / (q * qq)
            else:
                tmax_p = A; tmax = A
                for _ in range(rng.randint(2, 6)):
                    x = prime_in(1, min(B, 10 ** 9), rng)
                    if x: ps.add(x)
        except TypeError:
            continue
        if None in ps: continue
        # many small primes for t (respecting the targeted bounds loosely, sometimes violating them)
        t = 1
        for p in rng.sample(SMALLP, rng.randint(0, 8)):
            if p < tmax_p * (1.5 if rng.random() < 0.2 else 1) and t * p < tmax * (2 if rng.random() < 0.2 else 1):
                ps.add(p); t *= p
        # extras: a prime in (q, A) (q not largest small prime), primes above B
        if rng.random() < 0.4:
            x = prime_in(A ** 0.5, A, rng)
            if x: ps.add(x)
        for _ in range(rng.randint(0, 2)):
            x = prime_in(B, 3 * B, rng)
            if x: ps.add(x)
        if len(ps) > 15: continue
        out.append((sorted(ps), Fr(A), Fr(B)))
    return out

# ---------------- ABS model ----------------
def abs_exhaustive(control, amax):
    """all a <= amax, all b with 3b>=4a (control: 3b<4a) and b < 2a, all sets of distinct sizes in [1, b] of size <= 5"""
    res = []
    for a in range(3, amax + 1):
        bs = [b for b in range(a + 1, 2 * a) if ((3 * b >= 4 * a) != control)]
        for b in bs:
            for k in range(1, 6):
                for comb in itertools.combinations(range(1, b + 1), k):
                    res.append((comb, a, b))
    return res

def abs_random(rng, control, n):
    out = []
    for _ in range(n):
        a = rng.randint(30, 3000)
        if not control:
            b = rng.randint(-(-4 * a // 3), int(1.6 * a))
        else:
            b = rng.randint(a + 1, -(-4 * a // 3) - 1)
        if rng.random() < 0.15 and not control:
            a -= a % 3; b = 4 * a // 3          # exact boundary
        z = b - a
        centres = [z, a - z, 2 * a - b, b // 2, a // 2, b // 3, a, 1]
        m = rng.randint(2, 8); s = set()
        for _ in range(m):
            if rng.random() < 0.7:
                cc = rng.choice(centres); s.add(max(1, cc + rng.randint(-max(1, a // 25), max(1, a // 25))))
            else:
                s.add(rng.randint(1, b))
        for _ in range(rng.randint(0, 5)): s.add(rng.randint(1, max(1, z // 3)))   # many small primes
        out.append((sorted(s), a, b))
    return out

def run(tag, G, insts):
    stats = {}; fails = []; n = 0
    for ps, A, B in insts:
        r = check(G, ps, A, B)
        if r is None: continue
        n += 1
        st, lab, det = r
        key = lab if st == 'OK' else 'FAIL:' + lab.split(' ')[0]
        stats[key] = stats.get(key, 0) + 1
        if st != 'OK' and len(fails) < 3: fails.append((ps, A, B, lab))
    nf = sum(v for k, v in stats.items() if k.startswith('FAIL'))
    print('%s: %d instances satisfying the hypotheses; failures %d' % (tag, n, nf))
    for k in sorted(stats): print('    %-14s %d' % (k, stats[k]))
    for f in fails: print('    e.g. sizes=%s A=%s B=%s -> %s' % (f[0], f[1], f[2], f[3]))
    sys.stdout.flush()
    return nf

if __name__ == '__main__':
    rng = random.Random(20261129)
    tot_main = 0
    tot_main += run('INT  main (B^3 >= A^4)', Mul, int_instances(rng, False, 60000))
    run('INT  control (B^3 < A^4)', Mul, int_instances(rng, True, 60000))
    tot_main += run('ABS  exhaustive a<=12, |set|<=5, main (3b >= 4a)', Add, abs_exhaustive(False, 12))
    run('ABS  exhaustive a<=12, |set|<=5, control (3b < 4a)', Add, abs_exhaustive(True, 12))
    tot_main += run('ABS  random a<=3000, main', Add, abs_random(rng, False, 150000))
    run('ABS  random a<=3000, control', Add, abs_random(rng, True, 150000))
    print('TOTAL main-run failures: %d' % tot_main)
