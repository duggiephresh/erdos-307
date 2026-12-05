"""Exact census of a(m) for squarefree m <= X (numpy sieve + vectorised ext. Euclid).
a(m) = -(m')^{-1} mod m, m' = sum_{q|m} m/q.  Usage: python3 census.py X
Writes hits (a^3 <= m... and a^5 <= m^3) to hits13_X.txt in the current directory, counts to stdout."""
import sys, math, numpy as np
X = int(sys.argv[1])
N = X + 1
# smallest-prime sieve, squarefree flag, omega, m', largest prime
spf = np.zeros(N, dtype=np.int64)
sqf = np.ones(N, dtype=bool); sqf[0] = False
deriv = np.zeros(N, dtype=np.int64)
omega = np.zeros(N, dtype=np.int8)
lpf = np.ones(N, dtype=np.int64)
isp = np.ones(N, dtype=bool); isp[:2] = False
for p in range(2, int(N**0.5) + 1):
    if isp[p]:
        isp[p*p::p] = False
primes = np.nonzero(isp)[0]
idx = np.arange(N, dtype=np.int64)
for p in primes:
    p = int(p)
    if p * p < N:
        sqf[p*p::p*p] = False
    sl = slice(p, N, p)
    deriv[sl] += idx[sl] // p
    omega[sl] += 1
    lpf[sl] = p          # increasing p -> ends with largest
ms = np.nonzero(sqf & (omega >= 2))[0].astype(np.int64)   # composite squarefree
d = deriv[ms] % ms
# vectorised inverse of d mod m
a0, b0 = ms.copy(), d.copy(); x0 = np.zeros_like(ms); x1 = np.ones_like(ms)
r0, r1 = ms.copy(), d.copy()
while True:
    nz = r1 != 0
    if not nz.any(): break
    q = np.zeros_like(r0); q[nz] = r0[nz] // r1[nz]
    r0n = np.where(nz, r1, r0); r1n = np.where(nz, r0 - q*r1, 0)
    x0n = np.where(nz, x1, x0); x1n = np.where(nz, x0 - q*x1, x1)
    r0, r1, x0, x1 = r0n, r1n, x0n, x1n
assert (r0 == 1).all()
inv = x0 % ms
a = (-inv) % ms
# exact check on a sample
for m, av in zip(ms[:2000].tolist(), a[:2000].tolist()):
    s = 0
    from fractions import Fraction
    t = m; qs = []
    pp = 2
    while t > 1:
        if t % pp == 0: qs.append(pp); t //= pp
        else: pp += 1
    assert all((av * (m // q)) % q == q - 1 for q in qs), m
    assert all(not all((c*(m//q)) % q == q-1 for q in qs) for c in range(1, av)) if av < 50 else True
np.savez_compressed(f"/tmp/census_{X}.npz", ms=ms, a=a, omega=omega[ms], lpf=lpf[ms])
la = np.log(a.astype(np.float64)); lm = np.log(ms.astype(np.float64))
def count(num, den, Xc):
    # exact: a^den <= m^num, decided by float with an exact recheck near the boundary
    sel = ms <= Xc
    diff = den*la[sel] - num*lm[sel]
    sure = diff < -1e-9
    near = np.abs(diff) <= 1e-9
    c = int(sure.sum())
    for m, av in zip(ms[sel][near].tolist(), a[sel][near].tolist()):
        if av**den <= m**num: c += 1
    return c
taus = [(1,4),(1,3),(1,2),(3,5)]
print("X", [f"{n}/{d}" for n,d in taus])
Xs = [10**k for k in range(3, int(round(math.log10(X)))+1)]
for Xc in Xs:
    print(Xc, [count(n,d,Xc) for n,d in taus])
with open(f"hits13_{X}.txt","w") as f:
    sel = 3*la - lm < 1e-9
    for m, av, w, l in zip(ms[sel].tolist(), a[sel].tolist(), omega[ms][sel].tolist(), lpf[ms][sel].tolist()):
        if av**3 <= m: f.write(f"{m} {av} omega={w} P+={l}\n")
