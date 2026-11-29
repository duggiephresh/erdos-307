"""brute_modulus.py -- brute-force test of Lemma N's combinatorial input (TREE4.md Sec. 3).

Claim N (for B^3 >= A^4).  Let n be squarefree with no divisor in [A, B], n_{<=B} >= A, typed by Lemma S' with data
(t, gap prime p0, q, and q' for type T).  Put the JUMP MODULUS
      d := t*q  (types S1, S2),      d := t*q'*q  (type T).
Then  (N1) d | n,  d < A,  n_{<p0} = t divides d  (so every prime of n below p0 divides d);
      (N2) log d + max(0, (1/2) log p0 - log t)  >  (3/4) log B            (type S1)
                                               >  log B - (1/4) log A     (types S2, T).
Exact test of (N2):  max(d^4, d^4 p0^2 / t^4) > B^3   (S1),   > B^4 / A   (S2, T).

Controls (each must FAIL somewhere, showing the test has teeth):
  C1  TREE3's modulus h = n_{<q} in place of d for type S1 (TREE3 attempt (ii)): (N2) with h fails.
  C2  the S1 bound sharpened to exponent 0.8 (log d + gain > 0.8 log B): fails (the 3/4 is sharp).
  C3  B^3 < A^4: Lemma S' typing itself fails on some instances (inherited control).
Part 1: genuine squarefree integers, exact Fractions (A, B rational).  Part 2: targeted integers (primes up to 3e6).
Part 3: abstract instances in exact rational LEVELS (sizes e^{x}, products = sums), clustered at the extremal points.
Run: nice -n 19 python3 -I -B brute_modulus.py > brute_modulus.out
"""
from fractions import Fraction as Fr
from itertools import combinations
import random, bisect, math, sys

# ---------------- generic Lemma S' typing (ops passed in, so integers and levels share one checker) ----------------
class Mul:
    one = Fr(1)
    @staticmethod
    def m(x, y): return x * y
    @staticmethod
    def d(x, y): return Fr(x) / Fr(y)
class Add:
    one = Fr(0)
    @staticmethod
    def m(x, y): return x + y
    @staticmethod
    def d(x, y): return Fr(x) - Fr(y)

def prod(G, xs):
    r = G.one
    for x in xs: r = G.m(r, x)
    return r

def classify(G, primes, A, B):
    """Return None if hypotheses fail; else dict with type and data, or {'type': 'FAIL...'} if Lemma S' fails."""
    divs = [G.one]
    for p in primes: divs += [G.m(d, p) for d in divs]
    if any(A <= d <= B for d in divs): return None
    small = [p for p in primes if p <= B]
    if prod(G, small) < A: return None
    pre = G.one; q = None
    for p in small:
        if G.m(pre, p) >= A: q = p; break
        pre = G.m(pre, p)
    h_pr = [p for p in primes if p < q]
    h = prod(G, h_pr)
    if not (h < A and q < A and G.m(h, q) > B and G.m(q, A) > B): return {'type': 'FAIL basic'}
    Bq, Aq = G.d(B, q), G.d(A, q)
    t1 = [p for p in h_pr if p <= Bq]; big = [p for p in h_pr if p > Bq]
    t = prod(G, t1)
    types = []
    if len(big) == 1 and t < Aq and Bq < big[0] < q:
        types.append(('S1', dict(t=t, tpr=t1, p0=big[0], q=q)))
    if len(big) == 2 and t < Aq and Bq < big[0] < big[1] < q:
        types.append(('S2', dict(t=t, tpr=t1, p0=big[0], q=q)))
    if len(h_pr) >= 2:
        qp, P = h_pr[-1], h_pr[-2]; rest = h_pr[:-2]; tt = prod(G, rest)
        Bqq, Aqq = G.d(B, G.m(q, qp)), G.d(A, G.m(q, qp))
        if B < G.m(A, qp) and G.m(qp, q) < A and Bqq < P < qp and tt < Aqq and all(p <= Bqq for p in rest):
            types.append(('T', dict(t=tt, tpr=rest, p0=P, q=q, qp=qp)))
    if len(types) != 1: return {'type': 'FAIL types=%s' % [x[0] for x in types]}
    ty, data = types[0]; data['type'] = ty; data['h'] = h; data['primes'] = primes
    return data

def check(G, data, A, B):
    """Return (ok_N1, ok_N2, margin_N2 (float, in log units), ctrl1_fail, ctrl2_fail)."""
    ty, t, p0, q = data['type'], data['t'], data['p0'], data['q']
    d = G.m(t, q) if ty in ('S1', 'S2') else G.m(G.m(t, data['qp']), q)
    primes = data['primes']
    dpr = data['tpr'] + ([q] if ty != 'T' else [data['qp'], q])
    below = [p for p in primes if p < p0]
    ok1 = (d < A) and all(p in primes for p in dpr) and len(set(dpr)) == len(dpr) \
          and sorted(below) == sorted(data['tpr']) and prod(G, below) == t
    if G is Mul:
        D4 = Fr(d) ** 4; gainmax = max(D4, D4 * Fr(p0) ** 2 / Fr(t) ** 4)
        rhs = Fr(B) ** 3 if ty == 'S1' else Fr(B) ** 4 / Fr(A)
        ok2 = gainmax > rhs
        lg = lambda z: math.log(z)
        marg = (math.log(d) + max(0.0, 0.5 * math.log(p0) - math.log(t)) - (0.75 * math.log(B) if ty == 'S1' else math.log(B) - 0.25 * math.log(A))) / math.log(A)
        if ty == 'S1':
            h = data['h']; H4 = Fr(h) ** 4
            c1 = not (max(H4, H4 * Fr(p0) ** 2 / Fr(t) ** 4) > Fr(B) ** 3)
            # C2: exponent 0.8: 5*log d + 5*gain > 4 log B  <=>  max(d^5, d^5 p0^{5/2}/t^5) > B^4 ; test squared: max(d^10, d^10 p0^5/t^10) > B^8
            D10 = Fr(d) ** 10; c2 = not (max(D10, D10 * Fr(p0) ** 5 / Fr(t) ** 10) > Fr(B) ** 8)
        else: c1 = c2 = None
    else:
        lhs = d + max(Fr(0), p0 / 2 - t)
        rhs = Fr(3, 4) * B if ty == 'S1' else B - A / 4
        ok2 = lhs > rhs; marg = float((lhs - rhs) / A)
        if ty == 'S1':
            c1 = not (data['h'] + max(Fr(0), p0 / 2 - t) > Fr(3, 4) * B)
            c2 = not (lhs > Fr(4, 5) * B)
        else: c1 = c2 = None
    return ok1, ok2, marg, c1, c2

class Stats:
    def __init__(s): s.inst = 0; s.types = {}; s.v1 = 0; s.v2 = 0; s.minm = {}; s.c1 = 0; s.c2 = 0; s.fails = 0; s.ex = []
    def add(s, G, data, A, B):
        s.inst += 1; ty = data['type']; s.types[ty] = s.types.get(ty, 0) + 1
        if ty.startswith('FAIL'): s.fails += 1; return
        ok1, ok2, m, c1, c2 = check(G, data, A, B)
        s.v1 += (not ok1); s.v2 += (not ok2)
        if (not ok1 or not ok2) and len(s.ex) < 3: s.ex.append((A, B, data['primes'], ty))
        if ty not in s.minm or m < s.minm[ty]: s.minm[ty] = m
        s.c1 += bool(c1); s.c2 += bool(c2)
    def show(s, tag):
        print('  %s: %d instances; types %s' % (tag, s.inst, s.types))
        print('     N1 violations %d ; N2 violations %d ; min N2 margin (units of log A) %s' %
              (s.v1, s.v2, {k: round(v, 6) for k, v in s.minm.items()}))
        print('     Lemma S\' typing failures %d ; control C1 (h = n_<q, S1) fails %d ; control C2 (exponent 0.8, S1) fails %d' % (s.fails, s.c1, s.c2))
        for e in s.ex: print('     VIOLATION e.g.', e)

PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]

def part1(control):
    st = Stats(); random.seed(1 if not control else 2); grid = []
    for An in range(4, 400, 3):
        A = Fr(An)
        for num in range(101, 200, 2):
            B = A * Fr(num, 100)
            if (B ** 3 >= A ** 4) == control: continue
            grid.append((A, B))
    for (A, B) in random.sample(grid, min(len(grid), 120)):
        for kk in range(2, 7):
            for comb in combinations(PR[:16], kk):
                r = classify(Mul, [Fr(p) for p in comb], A, B)
                if r is not None: st.add(Mul, r, A, B)
    return st

N = 3 * 10**6
sieve = bytearray([1]) * (N + 1); sieve[0] = sieve[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if sieve[i]: sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
PL = [i for i in range(N + 1) if sieve[i]]
def prime_near(y):
    j = bisect.bisect_left(PL, max(2, int(y))); j = min(len(PL) - 1, max(0, j + random.randint(-3, 3))); return PL[j]

def part2(control, trials=150000):
    st = Stats(); random.seed(11 if not control else 12)
    for _ in range(trials):
        A = random.randint(10**3, 10**9)
        r = random.uniform(4 / 3, 1.5) if not control else random.uniform(1.15, 4 / 3)
        B = int(A ** r)
        if B <= A or (B ** 3 >= A ** 4) == control: continue
        lA = math.log(A); b = math.log(B) / lA; lv = []
        for _ in range(random.randint(2, 6)):
            u = random.random()
            if u < 0.2: lv.append(0.5 + random.uniform(-0.04, 0.04))
            elif u < 0.35: lv.append(b / 2 + random.uniform(-0.03, 0.03))          # S1 extremal: P ~ q ~ sqrt(B)
            elif u < 0.45: lv.append(1 - b / 2 + random.uniform(-0.03, 0.03))      # t ~ A/sqrt(B)
            elif u < 0.6: lv.append(b / 3 + random.uniform(-0.04, 0.04))
            elif u < 0.7: lv.append((b - 1) + random.uniform(-0.04, 0.04))
            elif u < 0.8: lv.append(1 - random.uniform(0, 0.08))
            elif u < 0.9: lv.append(random.uniform(0.02, 0.3))
            else: lv.append(random.uniform(0.02, b * 1.2))
        ps = sorted(set(prime_near(math.exp(lA * x)) for x in lv if math.exp(lA * x) < N))
        if len(ps) < 2: continue
        res = classify(Mul, [Fr(p) for p in ps], Fr(A), Fr(B))
        if res is not None: st.add(Mul, res, Fr(A), Fr(B))
    return st

def part3(control, trials=200000):
    st = Stats(); random.seed(21 if not control else 22); D = 10**6
    for _ in range(trials):
        a = Fr(1)
        b = Fr(random.randint(int(4 / 3 * D) + 1, 2 * D), D) if not control else Fr(random.randint(int(1.05 * D), int(4 / 3 * D) - 1), D)
        lv = set()
        for _ in range(random.randint(2, 8)):
            u = random.random(); j = Fr(random.randint(-30000, 30000), D)
            if u < 0.18: x = b / 2 + j / 3                    # P, q near sqrt(B)
            elif u < 0.3: x = a - b / 2 + j / 3               # t near A/sqrt(B)
            elif u < 0.42: x = b - a + j                      # P near B/A
            elif u < 0.52: x = a - Fr(random.randint(0, 80000), D)   # q near A
            elif u < 0.64: x = b / 3 + j
            elif u < 0.74: x = a / 2 + j
            elif u < 0.84: x = b - a / 2 + j                  # q near B/sqrt(A)
            else: x = Fr(random.randint(1000, int(1.3 * D) * 2), D)
            if x > 0: lv.add(x)
        res = classify(Add, sorted(lv), a, b)
        if res is not None: st.add(Add, res, a, b)
    return st

if __name__ == '__main__':
    tot_bad = 0
    for control in (False, True):
        print('%s' % ('CONTROL  B^3 < A^4  (Lemma S\' typing must fail somewhere)' if control else 'MAIN  B^3 >= A^4  (expect N1, N2 violations = 0)'))
        for name, fn in (('part 1 integers (16 primes, 120 (A,B))', part1), ('part 2 targeted integers', part2), ('part 3 abstract exact levels', part3)):
            st = fn(control); st.show(name)
            if not control: tot_bad += st.v1 + st.v2 + st.fails
    print('\nRESULT: main-run violations (N1 + N2 + typing) = %d' % tot_bad)
    sys.exit(0 if tot_bad == 0 else 1)
