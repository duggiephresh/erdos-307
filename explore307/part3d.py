# prime powers allowed: sets P, Q of distinct prime powers p^e (e>=1) from a pool, (sum 1/x over P)(sum 1/y over Q) = target.
# MITM via hash of numerators over L = lcm(pool): need a*b = target*L^2.
import sys, json, time
from fractions import Fraction
from math import gcd
from sympy import primerange, factorint

bound = int(sys.argv[1]); target = Fraction(sys.argv[2])
pool = [n for n in range(2, bound + 1) if len(factorint(n)) == 1]
L = 1
for n in pool:
    L = L * n // gcd(L, n)
terms = [L // n for n in pool]
m = len(pool)
t0 = time.time()
sums = [0]
for t in terms:
    sums = sums + [s + t for s in sums]
d = {}
for mask, s in enumerate(sums):
    if mask:
        d.setdefault(s, []).append(mask)
ln, ld = target.numerator, target.denominator
sols = []
for mask, a in enumerate(sums):
    if not mask:
        continue
    num = ln * L * L
    den = ld * a
    if num % den:
        continue
    b = num // den
    if b in d:
        for mq in d[b]:
            sols.append((mask, mq))
def els(mask):
    return [pool[i] for i in range(m) if mask >> i & 1]
out = []
for mp, mq in sols:
    P, Q = els(mp), els(mq)
    assert sum(Fraction(1, x) for x in P) * sum(Fraction(1, y) for y in Q) == target
    out.append(dict(P=P, Q=Q, disjoint=not (mp & mq), size=len(P) + len(Q), maxel=max(P + Q)))
dis = [o for o in out if o['disjoint']]
key = lambda o: (o['size'], o['maxel'])
print(json.dumps(dict(bound=bound, npool=m, target=str(target), nsol_ordered=len(out), ndisjoint=len(dis), secs=round(time.time() - t0, 1),
                      smallest_disjoint=sorted(dis, key=key)[:3], smallest_any=sorted(out, key=key)[:3])))
