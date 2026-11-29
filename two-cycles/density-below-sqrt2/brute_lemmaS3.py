"""brute_lemmaS3.py -- brute-force test of Lemma S' (TREE3.md Sec. 3).

Lemma S'.  1 < A < B, B^3 >= A^4.  n squarefree, no divisor in [A,B], n_{<=B} >= A.  q = smallest prime of n with
n_{<=q} >= A, h = n_{<q}.  Then h < A, q < A, hq > B, q > B/A, and exactly one of
  S1: h = t*P, P prime, B/q < P < q, t < A/q, all primes of t <= B/q;
  S2: h = t*P1*P2, primes B/q < P1 < P2 < q, t < A/q, all primes of t <= B/q  (then q > B/sqrt(A));
  T : h = t*P*q', primes B/A < q' < A/q, B/(q q') < P < q', t < A/(q q'), primes of t <= B/(q q')  (then q < A^2/B).
Part 1: genuine squarefree integers (exact rational A, B; comparisons with B via exact powers when B is irrational).
Part 2: abstract sizes (random real 'levels', primes distinct by construction).
Control: the same tests with B^3 < A^4 must produce violations (shows the test can fail).
Run: nice -n 19 python3 -I -B brute_lemmaS3.py > brute_lemmaS3.out
"""
from fractions import Fraction as Fr
from itertools import combinations
import random, math, sys

def classify(primes, A, B):
    """primes: sorted list of distinct 'sizes' (Fractions or floats) of the primes of n; A < B.
    Returns None if hypotheses fail, else (ok, type, info)."""
    # divisor check
    divs = [1]
    for p in primes:
        divs += [d * p for d in divs]
    if any(A <= d <= B for d in divs):
        return None
    small = [p for p in primes if p <= B]
    prod = 1
    for p in small: prod *= p
    if prod < A:
        return None
    pre = 1; q = None
    for p in small:
        if pre * p >= A:
            q = p; break
        pre *= p
    h_pr = [p for p in primes if p < q]
    h = 1
    for p in h_pr: h *= p
    basic = (h < A) and (q < A) and (h * q > B) and (q * A > B)
    if not basic:
        return (False, 'basic', (h_pr, q))
    Bq = B / q; Aq = A / q
    t1 = [p for p in h_pr if p <= Bq]; big = [p for p in h_pr if p > Bq]
    t = 1
    for p in t1: t *= p
    types = []
    if len(big) == 1 and t < Aq and Bq < big[0] < q:
        types.append('S1')
    if len(big) == 2 and t < Aq and Bq < big[0] < big[1] < q:
        types.append('S2')
    # T: q' = largest prime of h, P = second largest, t = rest
    if len(h_pr) >= 2:
        qp = h_pr[-1]; P = h_pr[-2]; tt = 1
        for p in h_pr[:-2]: tt *= p
        Bqq = B / (q * qp); Aqq = A / (q * qp)
        if (B < A * qp) and (qp * q < A) and (Bqq < P < qp) and (tt < Aqq) and all(p <= Bqq for p in h_pr[:-2]):
            types.append('T')
    if len(types) != 1:
        return (False, 'types=%s' % types, (h_pr, q))
    ty = types[0]
    # derived consequences
    if ty == 'S2' and not (q * q * A > B * B): return (False, 'S2 q>B/sqrtA', (h_pr, q))
    if ty == 'T' and not (q * B < A * A): return (False, 'T q<A^2/B', (h_pr, q))
    if ty == 'S1' and not (q * q > B): return (False, 'S1 q>sqrtB', (h_pr, q))
    return (True, ty, (h_pr, q))

PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]

def part1(control=False, maxk=6, npr=16):
    stats = {}; viol = []; inst = 0
    grid = []
    for An in range(4, 400, 3):
        A = Fr(An, 1)
        for num in range(101, 200, 2):  # ratio B/A in (1.01, 2.0)
            B = A * Fr(num, 100)
            ok34 = B ** 3 >= A ** 4
            if ok34 != (not control): continue
            if control and not (B * B < A ** 3): continue
            grid.append((A, B))
    random.seed(1 if not control else 2)
    sel = random.sample(grid, min(len(grid), 400))
    for (A, B) in sel:
        for kk in range(2, maxk + 1):
            for comb in combinations(PR[:npr], kk):
                r = classify(list(comb), A, B)
                if r is None: continue
                inst += 1
                ok, ty, info = r
                stats[ty] = stats.get(ty, 0) + 1
                if not ok: viol.append((A, B, comb, ty))
    return inst, stats, viol

def part2(control=False, N=200000):
    random.seed(7 if not control else 8)
    inst = 0; stats = {}; viol = []
    for _ in range(N):
        a = random.uniform(0.3, 1.0)
        if not control:
            r = random.uniform(4 / 3, 2.0) if random.random() < 0.5 else random.uniform(4 / 3, 1.5)
        else:
            r = random.uniform(1.05, 4 / 3 - 1e-9)
        b = a * r
        m = random.randint(2, 7)
        # levels: mixture of uniform and clustered near a/2, b/3, b-a, a
        lv = []
        for _ in range(m):
            u = random.random()
            if u < 0.3: lv.append(random.uniform(0.001, a))
            elif u < 0.5: lv.append(a / 2 + random.uniform(-0.05, 0.05) * a)
            elif u < 0.65: lv.append(b / 3 + random.uniform(-0.05, 0.05) * a)
            elif u < 0.8: lv.append((b - a) + random.uniform(-0.05, 0.05) * a)
            else: lv.append(random.uniform(0.001, b * 1.3))
        lv = sorted(set(x for x in lv if x > 0))
        S = 40.0
        primes = [math.exp(S * x) for x in lv]
        A = math.exp(S * a); B = math.exp(S * b)
        res = classify(primes, A, B)
        if res is None: continue
        inst += 1
        ok, ty, info = res
        stats[ty] = stats.get(ty, 0) + 1
        if not ok: viol.append((a, b, lv, ty))
    return inst, stats, viol

if __name__ == '__main__':
  for control in (False, True):
    tag = 'CONTROL (B^3 < A^4, expect violations)' if control else 'MAIN (B^3 >= A^4, expect none)'
    i1, s1, v1 = part1(control)
    print('%s\n  part 1 integers: %d instances; types %s; violations %d' % (tag, i1, s1, len(v1)))
    for v in v1[:3]: print('    e.g. A=%s B=%s n-primes=%s -> %s' % (v[0], v[1], v[2], v[3]))
    i2, s2, v2 = part2(control)
    print('  part 2 abstract: %d instances; types %s; violations %d' % (i2, s2, len(v2)))
    for v in v2[:3]: print('    e.g. a=%.4f b=%.4f levels=%s -> %s' % (v[0], v[1], [round(x, 4) for x in v[2]], v[3]))
