"""Sanity check of lemS3.Smooth against EXHAUSTIVE weighted counts sum_{n<=t, sqfree, P+(n)<=y} e^{lam sigma(n)}.
Exact side: full sieve to N = 2*10^7 (float64 sums of the exact weights: a test, not a certificate)."""
import math, time, numpy as np, sys
import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import lemS3
N = 2 * 10 ** 7
T0 = time.time()
sig = np.zeros(N + 1); lpf = np.ones(N + 1, dtype=np.int64); sqf = np.ones(N + 1, dtype=bool); sqf[0] = False
for p in lemS3.sieve(N).tolist():   # all primes <= N (lemS3.PR stops at 10^7)
    sig[p::p] += 1.0 / p; lpf[p::p] = p
    if p * p <= N: sqf[p * p::p * p] = False
print(f"sieve {time.time()-T0:.0f}s", flush=True)
LAMS = [0.0, 3.0, 8.0, 15.0, 30.0]
cases = [(10 ** 6, 5), (10 ** 7, 5), (2 * 10 ** 7, 7), (10 ** 6, 8), (2 * 10 ** 7, 10), (5 * 10 ** 6, 12), (2 * 10 ** 7, 14), (2 * 10 ** 7, 17), (2 * 10 ** 7, 24)]
configs = [dict(ps=1000, Y0=10 ** 7), dict(ps=10, Y0=10 ** 7), dict(ps=10, Y0=1000), dict(ps=1000, Y0=2000), dict(ps=2, Y0=100)]
ok = 0; tot = 0; worst = 0
print(" t        y=2^s | config            | lam | exact          bound          ratio")
for (t, s) in cases:
    m = sqf[:t + 1] & (lpf[:t + 1] <= 2 ** s)
    for cfg in configs:
        Sm = lemS3.Smooth(s, LAMS, math.log(t) + 0.2, h=1.0 / 64, **cfg)
        b = Sm.lnF(math.log(t) * (1 + 1e-15))
        for l, lam in enumerate(LAMS):
            ex = float(np.exp(lam * sig[:t + 1][m]).sum())
            r = math.exp(b[l] - math.log(ex))
            tot += 1; ok += (r >= 1.0)
            if lam in (0.0, 15.0):
                print(f" {t:<9d} {s:3d} | ps={cfg['ps']:<4d} Y0={cfg['Y0']:<8d} | {lam:4.0f} | {ex:.6e}  {math.exp(b[l]):.6e}  {r:.4f}", flush=True)
print(f"\n{ok}/{tot} bounds hold (bound >= exact).  [{time.time()-T0:.0f}s]")
