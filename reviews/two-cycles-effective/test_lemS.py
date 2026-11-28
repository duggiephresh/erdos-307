"""Exhaustive checks of Lemma S (weighted, all three branches: knapsack, kernel, large-prime partial summation)
for BOTH the independent implementation (lemS_ref) and the production psirec.Smooth (Y0 monkeypatched to reach the
large-prime branch at testable sizes)."""
import math, os, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'two-cycles'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lemS_ref import RefSmooth, primes
import psirec

N = 2 * 10 ** 7
t0 = time.time()
PR = primes(N)
sig = np.zeros(N + 1)
lpf = np.zeros(N + 1, dtype=np.int64)
sqf = np.ones(N + 1, dtype=bool); sqf[0] = False
for p in PR.tolist():
    sig[p::p] += 1.0 / p
    lpf[p::p] = p
    if p * p <= N:
        sqf[p * p::p * p] = False
lpf[1] = 1
print("sieve", round(time.time() - t0), "s", flush=True)

def exact(t, y, lam):
    n = int(t)
    m = sqf[1:n + 1] & (lpf[1:n + 1] <= y)
    return math.fsum(np.exp(lam * sig[1:n + 1][m]).tolist())

lams = [0.0, 3.0, 8.0, 15.0]
worst = {}
rows = []
for (t, y) in [(10**5, 30), (10**6, 100), (2*10**7, 50), (2*10**7, 300), (2*10**7, 3000), (2*10**7, 10**5),
               (2*10**7, 2*10**7), (10**6, 10**6)]:
    ex = [exact(t, y, l) for l in lams]
    lnt = math.log(t)
    for (ps, Y0) in [(1000, 10**7), (10, 10**7), (10, 1000), (1000, 2000), (2, 100)]:
        R = RefSmooth(math.log(y), lams, lnt + 1, 0.02, ps=min(ps, y), Y0=Y0)
        rb = np.exp(R.lnF(lnt))
        # the production Smooth with Y0 monkeypatched
        psirec.Y0 = Y0
        psirec.THETA_Y0 = math.fsum(psirec.LNP[psirec.PRF <= Y0].tolist())
        S = psirec.Smooth(math.log(y), lams, lnt + 1, 0.02, math.log(max(2, min(ps, y))))
        eb = np.exp(S.lnF(lnt))
        for l in range(len(lams)):
            okr = rb[l] >= ex[l]; oke = eb[l] >= ex[l]
            rows.append((t, y, ps, Y0, lams[l], ex[l], rb[l], eb[l], okr, oke))
            if not (okr and oke):
                print("FAIL", t, y, ps, Y0, lams[l], ex[l], rb[l], eb[l], flush=True)
psirec.Y0 = 10**7; psirec.THETA_Y0 = math.fsum(psirec.LNP.tolist())
print(f"{'t':>9} {'y':>9} {'ps':>5} {'Y0':>9} {'lam':>4} {'exact':>14} {'ref/exact':>9} {'prod/exact':>9}")
for r in rows:
    print(f"{r[0]:9.0e} {r[1]:9.0e} {r[2]:5d} {r[3]:9.0e} {r[4]:4.0f} {r[5]:14.6e} {r[6]/r[5]:9.4f} {r[7]/r[5]:9.4f}")
print("all ref ok:", all(r[8] for r in rows), " all prod ok:", all(r[9] for r in rows), " n =", len(rows))
print("max |ref-prod|/prod (same ps,Y0):", max(abs(r[6] - r[7]) / r[7] for r in rows))
