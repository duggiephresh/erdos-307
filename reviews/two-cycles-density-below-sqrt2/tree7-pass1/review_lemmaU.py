"""review_lemmaU.py -- referee's own implementation of TREE5 Lemma U (from its written construction, multiplicative, exact
integers), checking the facts T1-T4 used by TREE7 Lemma T' on WIDE windows (B up to A^12) and on very narrow ones.

For each squarefree n (product of a subset of small primes) and each integer window 1 < A < B:
  jumper := n has no divisor in [A, B] (checked by enumerating ALL divisors) and n_{<=B} >= A.
  Then run the construction and check:
   (T1) D0 | n, D0 > B ; (T2) p0^2 < D0 ; (T3) d | n, d < A, n_{<p0} = t, every prime of d/t > p0, p0 > B/A (as p0*A > B);
   (T4) log(d/t) + 1/2 log p0 > 3/4 log D0, checked exactly as (d/t)^4 * p0^2 > D0^3.
  Controls: (C1) the same T4 with exponent 0.8: (d/t)^5 p0^(5/2) > D0^4 -> checked as (d/t)^10 p0^5 > D0^8; must fail somewhere.
            (C2) t := n_{<q_j} instead of the construction's t: T3's "n_{<p0} = t" must fail somewhere.
Run: nice -n 19 python3 -I -B review_lemmaU.py
"""
import itertools, random, sys
from math import prod

PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]

def decompose(ps, A, B):
    """ps: sorted list of primes of n. A, B: Fractions/ints (A_i, B_i become rationals). Returns dict or raises."""
    from fractions import Fraction as Fr
    Ai, Bi = Fr(A), Fr(B)
    G = list(ps)
    qs = []
    while True:
        # q_i := smallest prime of G with G_{<=q} >= A_i
        acc = 1; q = None
        for p in G:
            acc *= p
            if acc >= Ai: q = p; break
        assert q is not None, 'q_i does not exist'
        h = [p for p in G if p < q]
        qs.append(q)
        Ai, Bi = Ai / q, Bi / q
        g = [p for p in h if p <= Bi]
        if prod(g) >= Ai:
            G = g
            continue
        t = prod(g)
        Pi = [p for p in h if p > Bi]
        assert Pi, 'Pi empty'
        p0 = min(Pi)
        return dict(qs=qs, t=t, Pi=Pi, p0=p0, d=t * prod(qs), D0=p0 * prod(qs), h=h)

def divisors(ps):
    out = [1]
    for p in ps: out += [x * p for x in out]
    return out

def run(nlist, windows, stats):
    for ps in nlist:
        ps = sorted(ps); n = prod(ps); divs = sorted(divisors(ps))
        import bisect
        for (A, B) in windows:
            if not (1 < A < B): continue
            i = bisect.bisect_left(divs, A)
            if i < len(divs) and divs[i] <= B: continue          # has a divisor in [A, B]
            if prod(p for p in ps if p <= B) < A: continue          # light
            stats['jumpers'] += 1
            r = decompose(ps, A, B)
            t, p0, d, D0, qs = r['t'], r['p0'], r['d'], r['D0'], r['qs']
            okT1 = n % D0 == 0 and D0 > B
            okT2 = p0 * p0 < D0
            okT3 = (n % d == 0 and d < A and prod(p for p in ps if p < p0) == t
                    and all(q > p0 for q in qs) and p0 * A > B)
            dt = d // t
            okT4 = dt ** 4 * p0 ** 2 > D0 ** 3
            for nm, v in (('T1', okT1), ('T2', okT2), ('T3', okT3), ('T4', okT4)):
                if not v:
                    stats['viol'] += 1
                    if stats['viol'] < 10: print('VIOLATION', nm, ps, A, B, r)
            if not (dt ** 10 * p0 ** 5 > D0 ** 8): stats['C1fail'] += 1
            if prod(p for p in ps if p < qs[-1]) != t: stats['C2fail'] += 1
            stats['depth%d' % len(qs)] = stats.get('depth%d' % len(qs), 0) + 1

random.seed(20261129)
stats = dict(jumpers=0, viol=0, C1fail=0, C2fail=0)
# set 1: all subsets of size 3..7 of the first 14 primes, windows A = 2..300 (step), B = A^theta for theta in a grid up to 12
nl = [s for r in range(3, 8) for s in itertools.combinations(PR[:14], r)]
wins = []
for A in [2, 3, 5, 7, 10, 15, 22, 33, 50, 75, 110, 170, 260, 400, 600, 1000, 1500, 2500, 4000, 7000, 12000]:
    for th in [1.01, 1.05, 1.1, 1.2, 1.33, 1.5, 1.75, 2, 2.5, 3, 4, 6, 8, 12]:
        B = int(A ** th)
        if B > A: wins.append((A, B))
wins = sorted(set(wins))
nl = random.sample(nl, 2500)
run(nl, wins, stats)
print('set 1 (subsets of first 14 primes, %d windows incl. B = A^12):' % len(wins), stats)
s1 = dict(stats)
# set 2: random subsets of primes < 100 of size up to 10, random narrow and wide windows
stats = dict(jumpers=0, viol=0, C1fail=0, C2fail=0)
nl = [random.sample(PR, random.randint(3, 10)) for _ in range(1500)]
wins = []
for _ in range(60):
    A = random.randint(2, 10 ** 5)
    B = A + random.randint(1, max(1, A // random.choice([1, 3, 10, 100])))
    wins.append((A, B))
    wins.append((A, min(int(A ** random.uniform(1, 12)) + 1, 10 ** 30)))
run(nl, wins, stats)
print('set 2 (random subsets of primes < 100, random windows):', stats)
tot_v = s1['viol'] + stats['viol']
print('controls must fail somewhere: C1 (exponent 0.8) %d / %d ; C2 (t = n_{<q_j}) %d / %d' % (s1['C1fail'], stats['C1fail'], s1['C2fail'], stats['C2fail']))
print('RESULT', 'NO VIOLATIONS' if tot_v == 0 else 'VIOLATIONS %d' % tot_v)
