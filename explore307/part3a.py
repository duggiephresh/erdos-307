# two prime sets, determined-Q search: product = lam (rational), optional signs / one extra composite on P side
import sys, json, time
from fractions import Fraction
from det import *

def run(pool, lam, signed=False, comps=None):
    t0 = time.time()
    L, sums = subset_numerators(pool, signed)
    ln, ld = lam.numerator, lam.denominator
    hits = []
    for c in (comps or [None]):
        for m, s in sums:
            if s == 0 and c is None:
                continue
            if c is None:
                num, den = s, L
            else:
                num, den = s * c + L, L * c
            g = gmpy2.gcd(num, den) or 1
            n = num // g
            d = den // g
            if n <= 0:
                continue
            A = mpz(ln) * d
            B = mpz(ld) * n
            g2 = gmpy2.gcd(A, B)
            A //= g2
            B //= g2
            Q = determine_Q(A, B, signed)
            if Q:
                Pel = [(pool[i], 1) for i in range(len(pool)) if m >> i & 1] + \
                      ([(pool[i], -1) for i in range(len(pool)) if m >> (i + 16) & 1] if signed else [])
                hits.append(dict(P=Pel, c=c, Q=Q))
    return hits, time.time() - t0

def check(h, lam):
    s = sum(Fraction(e, p) for p, e in h['P']) + (Fraction(1, h['c']) if h['c'] else 0)
    t = sum(Fraction(e, q) for q, e in h['Q'])
    return s * t == lam

if __name__ == '__main__':
    pool = [int(p) for p in primerange(2, int(sys.argv[1]))]
    lam = Fraction(sys.argv[2])
    signed = sys.argv[3] == '1'
    cmax = int(sys.argv[4])
    comps = ([1] if cmax < 0 else [c for c in range(4, cmax) if not gmpy2.is_prime(c)]) if cmax else None
    hits, dt = run(pool, lam, signed, comps)
    ok = [h for h in hits if check(h, lam)]
    key = lambda h: (len(h['P']) + len(h['Q']) + (1 if h['c'] else 0), max([p for p, _ in h['P']] + [q for q, _ in h['Q']]))
    for h in ok:
        h['disjoint'] = not ({p for p, _ in h['P']} & {q for q, _ in h['Q']})
    ok.sort(key=lambda h: (not h['disjoint'],) + key(h))
    print(json.dumps(dict(pool_max=pool[-1], npool=len(pool), lam=str(lam), signed=signed, cmax=cmax, nhits=len(ok), ndisjoint=sum(h['disjoint'] for h in ok),
                          secs=round(dt, 1), stats=stats, smallest=ok[:3])))
