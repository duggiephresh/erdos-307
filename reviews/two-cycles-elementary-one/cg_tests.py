# Exhaustive tests of the composite Cilleruelo-Garaev bound (diagonal square) and the
# rectangle corollary, worst case over the shift A and over unit lambda.
import numpy as np, math, sys
from math import gcd

def units_mask(q):
    r = np.arange(q); g = np.gcd(r, q); return g == 1

def worst(q, X, Y):
    """max over A in Z/q and unit lambda of #{(x,y) in X x Y : (x-A)(y-A) = lambda mod q}"""
    um = units_mask(q); best = (0, None, None)
    X = np.asarray(X); Y = np.asarray(Y)
    for A in range(q):
        xs = (X - A) % q; ys = (Y - A) % q
        cx = np.bincount(xs, minlength=q); cy = np.bincount(ys, minlength=q)
        # product histogram mod q via residue pairs (q^2 work)
        nzx = np.nonzero(cx * um)[0]; nzy = np.nonzero(cy * um)[0]
        prod = (nzx[:, None] * nzy[None, :]) % q
        w = (cx[nzx][:, None] * cy[nzy][None, :])
        h = np.bincount(prod.ravel(), weights=w.ravel(), minlength=q)
        m = h.max()
        if m > best[0]:
            best = (int(m), A, int(h.argmax()))
    return best

def taumax(N):
    # crude: max tau(n) for n <= N is not computed; report log-scale bound exp(1.066 log N/loglog N)
    return math.exp(1.0660 * math.log(N) / math.log(math.log(N)))

rows = []
print("PART A: diagonal square (P,2P]^2")
print(f"{'q':>6} {'d':>4} {'P':>5} {'count':>6} {'P^1.5/q^.5+1':>12} {'ratio':>7} {'P^(4/3)q^(-1/3)':>14} {'trivial min(P,P^2/q+P)':>10}")
qs = []
for d in [6,8,9,10,12,14,15,16,18,20,21,22,24,25,27,30,32,35,36,40,42]:
    qs.append((d*d, d))
for q in [997, 1009, 1155, 1260, 2310, 2048]:
    qs.append((q, None))
maxratio = 0
for q, d in qs:
    for P in sorted(set([max(2, int(q**e)) for e in (0.3, 0.45, 0.6, 0.75, 0.9)] + [q//2])):
        X = np.arange(P+1, 2*P+1)
        c, A, lam = worst(q, X, X)
        ref = P**1.5 / q**0.5 + 1
        r = c / ref; maxratio = max(maxratio, r)
        claimed = 12 * P**1.5 / q**0.5 + 4
        print(f"{q:>6} {str(d):>4} {P:>5} {c:>6} {ref:>12.2f} {r:>7.2f} {P**(4/3)/q**(1/3):>14.2f}  claimed/tau={claimed:.1f}")
print("max ratio count/(P^1.5 q^-.5 + 1) =", round(maxratio, 3))
