import sys, time, math, numpy as np
sys.path.insert(0, '.')
import lemS_exact as L
from mpmath import iv
N = 30_000_000
t0 = time.time()
sig = np.zeros(N + 1); sq = np.ones(N + 1, bool); lpf = np.zeros(N+1, np.int32)
pr = L.my_sieve(N)
for p in pr.tolist():
    sig[p::p] += 1.0 / p
    lpf[p::p] = p          # largest prime factor (ascending loop)
    if p * p <= N: sq[p*p::p*p] = False
print('sieve', time.time()-t0, flush=True)
for lam in (0.0, 8.0, 30.0):
    ker = L.Kernel(lam, 1200)
    base = L.Table(ker, 1150)
    br = L.Table(ker, 1150, s=24, base=base)
    w = np.where(sq, np.exp(lam * sig), 0.0); w[0] = 0
    for t in (10**4, 10**6, 2*10**7, 3*10**7):
        ex = w[1:t+1].sum()
        ex24 = w[1:t+1][lpf[1:t+1] <= 2**24].sum()
        b = math.exp(float(base.lnF_up(iv.log(t).b))); b24 = math.exp(float(br.lnF_up(iv.log(t).b)))
        print(f"lam={lam} t={t}: exact {ex:.6g} bound {b:.6g} ratio {b/ex:.4f} | y=2^24 exact {ex24:.6g} bound {b24:.6g} ratio {b24/ex24:.4f}", flush=True)
        assert b >= ex and b24 >= ex24
print('ALL OK', time.time()-t0)
