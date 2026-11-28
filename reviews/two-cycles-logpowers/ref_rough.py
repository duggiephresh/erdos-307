"""Referee check (independent code): Phi(X,z)=#{n<=X: P^-(n)>z} and
Theta(X;z,y)=#{n<=X: every prime factor in (z,y]} (n=1 counted), against A=X*prod_{p<=z}(1-1/p)."""
import numpy as np, math
N = 10**7
s = np.ones(N + 1, dtype=bool); s[:2] = False
for i in range(2, int(N**.5) + 1):
    if s[i]: s[i*i::i] = False
primes = np.nonzero(s)[0]
lpf = np.ones(N + 1, dtype=np.int32)          # largest prime factor (1 for n=1)
for p in primes: lpf[p::p] = p
spf = np.full(N + 1, N + 1, dtype=np.int64)   # smallest prime factor (inf for n=1)
for p in primes[::-1]: spf[p::p] = p
for X in (10**6, 10**7):
    for z in (10, 100, 1000, 10**4):
        A = X * math.prod(1 - 1/p for p in primes[primes <= z])
        phi = int(np.count_nonzero(spf[1:X+1] > z))
        row = [f"X={X:.0e} z={z:>5} Phi={phi:>8} Phi/A={phi/A:.3f}"]
        for y in (10**4, 10**5, 10**6):
            th = int(np.count_nonzero((spf[1:X+1] > z) & (lpf[1:X+1] <= y)))
            row.append(f"Th(y={y:.0e})={th}")
        print("  ".join(row))
