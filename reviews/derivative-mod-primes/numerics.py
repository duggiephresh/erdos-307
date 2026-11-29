"""Numerics: arithmetic derivative n' for n <= N, empirical means vs the formulas of derivative-mod-primes/NOTES.md."""
import sys, numpy as np
from fractions import Fraction as F
N = int(float(sys.argv[1]))
spf = np.zeros(N+1, dtype=np.int32)
lim = int(N**0.5)+1
for p in range(2, lim+1):
    if spf[p] == 0:
        s = spf[p*p::p]; s[s == 0] = p
idx = np.nonzero(spf[2:] == 0)[0] + 2; spf[idx] = idx
d = np.zeros(N+1, dtype=np.int64)  # d[0]=d[1]=0
lo = 2
while lo <= N:
    hi = min(2*lo, N+1); n = np.arange(lo, hi, dtype=np.int64); p = spf[lo:hi].astype(np.int64); q = n//p
    d[lo:hi] = d[q]*p + q; lo = hi
# spot check against brute force
def brute(n):
    s, m, p = 0, n, 2
    from sympy import factorint
    return sum(e*n//p for p, e in factorint(n).items()) if n > 1 else 0
import random
for n in [2,3,4,6,8,9,12,27,54,19683,3125]+[random.randrange(2,N+1) for _ in range(2000)]:
    assert d[n] == brute(n), n
n = np.arange(N+1, dtype=np.int64)
rng = slice(1, N+1)
def mean(mask): return mask[rng].sum()/N
print(f"N = {N:.0e}")
seqs = {
 'A369658 3!|n,3|n\'': ((n%3!=0)&(d%3==0), 2/9),
 'A369968 5!|n,5|n\'': ((n%5!=0)&(d%5==0), 4/25),
 'A360109 4!|n,4|n\'': ((n%4!=0)&(d%4==0), 1/8),
 'A353557 odd,Omega even (=2!|n,2|n\')': ((n%2!=0)&(d%2==0), 1/4),
 'A359430 3|n\'': ((d%3==0), 1/3),
 'A369967 5|n\'': ((d%5==0), 1/5),
 'A358680 2|n\'': ((d%2==0), 1/2),
 'A353494 4|n\'': ((d%4==0), 3/8),
 'A370118 9|n\'': ((d%9==0), 1/9),
}
for name,(mask,pred) in seqs.items():
    m = mean(mask); print(f"  {name:40s} emp {m:.6f}  pred {pred:.6f}  diff {m-pred:+.6f}")
def delta(l,k): return F(l-1, l**(k+2))*((l-1)*(1+k//l) + (1 if (k+1)%l else 0))
for l in (2,3,5):
    dd = d[2:].copy(); v = np.zeros(dd.size, dtype=np.int64); z = dd == 0
    alive = ~z
    while alive.any():
        sel = alive & (dd % l == 0); v[sel] += 1; dd[sel] //= l; alive = sel
    tot = sum(delta(l,k) for k in range(200))
    print(f"  l={l}: sum_k delta = {float(tot):.12f}; n'=0 count {z.sum()}")
    for k in range(0, 9):
        emp = (v == k).sum()/N; pr = float(delta(l,k))
        print(f"    k={k}: emp {emp:.6f}  pred {pr:.6f}  ratio {emp/pr if pr else float('nan'):.4f}")
# Theorem 1 direct: S(m) mod l^k equidistribution over l!|m
for l,k in ((3,1),(3,2),(5,1),(2,2),(2,3)):
    M = l**k; m = n[1:]; dm = d[1:]; sel = (m % l) != 0
    mm = m[sel] % M; inv = np.array([pow(int(x), -1, M) if x % l else 0 for x in range(M)], dtype=np.int64)
    S = (dm[sel] % M) * inv[mm] % M
    cnt = np.bincount(S, minlength=M)/N; pr = (1/M)*(1-1/l)
    print(f"  Thm1 l={l},k={k}: max |emp-pred|/pred = {np.max(np.abs(cnt-pr))/pr:.4f}; (log N)^(-l/(l-1)) = {np.log(N)**(-l/(l-1)):.4f}")
