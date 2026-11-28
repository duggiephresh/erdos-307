# 2+2 extension of a base solution (P0,Q0):  P = P0+{f1,f2}, Q = Q0+{g1,g2}.
# Theory (REPORT.md Thm 3): f1+f2 = cQ^2 mu, g1+g2 = eta cP^2 mu, g1 g2 = -eps0 eta (eps0 f1 f2 + cP cQ mu);
# with kappa = eps0^2 eta = -1:  (z-w)(z+w) = T,  T = eta^2 cP^4 mu^2 + 4 eps0 eta cP cQ mu - cQ^4 mu^2,
# w = 2 f1 - cQ^2 mu,  z = g1 - g2.   Every candidate is re-verified from scratch by ring.check.
import sys, itertools, json
from ring import Ring, check

def divisors(R, T, cap=4000):
    fac, u = R.factor(T)
    items = list(fac.items())
    out = [(1, 0)]
    for p, e in items:
        new = []
        pk = (1, 0)
        pows = [(1, 0)]
        for _ in range(e): pk = R.mul(pk, p); pows.append(pk)
        for d in out:
            for q in pows: new.append(R.mul(d, q))
        out = new
        if len(out) > cap: return None
    return [R.mul(d, v) for d in out for v in R.units]

def base_data(R, P0, Q0):
    assert check(R, P0, Q0)
    cP, cQ = R.prod(P0), R.prod(Q0)
    A0 = R.rsum(P0)  # = nP0/cP, nP0 = eps0 cQ
    nP0 = R.divexact(R.mul(A0[0], cP), (A0[1], 0))
    eps0 = R.divexact(nP0, cQ)
    assert eps0 in R.units
    return cP, cQ, eps0

def extend(R, P0, Q0, mus, cap=4000, maxhits=10, dsmall=False):
    cP, cQ, eps0 = base_data(R, P0, Q0)
    e2 = R.mul(eps0, eps0)
    eta = next(u for u in R.units if R.mul(e2, u) == (-1, 0))
    cP2, cQ2 = R.mul(cP, cP), R.mul(cQ, cQ)
    hits = []; tried = 0
    for mu in mus:
        T = R.add(R.sub(R.mul(R.mul(eta, eta), R.mul(R.mul(cP2, cP2), R.mul(mu, mu))), R.mul(R.mul(cQ2, cQ2), R.mul(mu, mu))),
                  R.mul((4, 0), R.prod([eps0, eta, cP, cQ, mu])))
        if T == (0, 0): continue
        ds = R.units if dsmall else divisors(R, T, cap)
        if ds is None: continue
        for d in ds:
            e = R.divexact(T, d)
            w = R.divexact(R.sub(e, d), (2, 0)); z = R.divexact(R.add(e, d), (2, 0))
            if w is None or z is None: continue
            f1 = R.divexact(R.add(w, R.mul(cQ2, mu)), (2, 0))
            if f1 is None: continue
            f2 = R.sub(R.mul(cQ2, mu), f1)
            s = R.mul(R.mul(eta, cP2), mu)
            g1 = R.divexact(R.add(s, z), (2, 0)); g2 = R.divexact(R.sub(s, z), (2, 0))
            if g1 is None or g2 is None: continue
            tried += 1
            new = [f1, f2, g1, g2]
            if not all(R.isprime_elem(x) for x in new): continue
            P, Q = P0 + [f1, f2], Q0 + [g1, g2]
            if check(R, P, Q):
                hits.append((mu, P, Q))
                if len(hits) >= maxhits: return hits, tried
    return hits, tried

if __name__ == '__main__':
    pass
