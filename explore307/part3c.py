# three disjoint prime sets P,Q from a pool, R = determined (any primes, any overlap): sigma_P*sigma_Q*sigma_R = target
import sys, json, time
from fractions import Fraction
from det import *

bound = int(sys.argv[1]); target = Fraction(sys.argv[2])
pool = [int(p) for p in primerange(2, bound)]
n = len(pool)
L, sums = subset_numerators(pool)
S = [None] * (1 << n)
for mask, s in sums:
    if s:
        g = gmpy2.gcd(s, L)
        S[mask] = (s // g, L // g)
t0 = time.time()
ln, ld = target.numerator, target.denominator
full = (1 << n) - 1
hits = []
cnt = 0
for mp in range(1, 1 << n):
    nP, dP = S[mp]
    comp = full ^ mp
    mq = comp
    while mq:
        if mq > mp or True:
            nQ, dQ = S[mq]
            A = mpz(ln) * dP * dQ          # sigma_R = target/(sP sQ) = ln*dP*dQ / (ld*nP*nQ)
            B = mpz(ld) * nP * nQ
            g = gmpy2.gcd(A, B)
            A //= g
            B //= g
            cnt += 1
            R = determine_Q(A, B)
            if R:
                hits.append((mp, mq, R))
        mq = (mq - 1) & comp
def els(mask):
    return [pool[i] for i in range(n) if mask >> i & 1]
res = []
for mp, mq, R in hits:
    P, Q = els(mp), els(mq)
    val = sum(Fraction(1, x) for x in P) * sum(Fraction(1, y) for y in Q) * sum(Fraction(e, r) for r, e in R)
    assert val == target
    res.append(dict(P=P, Q=Q, R=[r for r, _ in R], size=len(P) + len(Q) + len(R)))
res.sort(key=lambda r: (r['size'], max(r['P'] + r['Q'] + r['R'])))
print(json.dumps(dict(bound=bound, target=str(target), ordered_pairs=cnt, nhits=len(res), secs=round(time.time() - t0, 1), stats=stats, smallest=res[:4])))
