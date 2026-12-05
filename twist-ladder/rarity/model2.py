"""Refined random model R1: write m = s p, p = P+(m). a(m) <= C iff k := (a s + 1)/p is a
positive integer <= (C s + 1)/p with k in a fixed class kappa mod s^2 (kappa(p) = p^-1 (1 + s a(s) p^-1)).
Model kappa uniform on [1, s^2]:  P = min(1, floor((C s + 1)/p) / s^2).  Compare with uniform model."""
import numpy as np, math
z = np.load('/tmp/census_10000000.npz'); ms = z['ms']; a = z['a']; om = z['omega']; lp = z['lpf']
mf = ms.astype(np.float64); la = np.log(a.astype(np.float64)); lm = np.log(mf)
s = (ms // lp).astype(np.float64); p = lp.astype(np.float64)
for t in [0.25, 1/3, 0.5, 0.6]:
    C = np.floor(np.exp(t*lm) + 1e-9)
    R1 = np.minimum(1.0, np.floor((C*s + 1)/p) / s**2)
    U = C/(mf-1)
    hit = la <= t*lm + 1e-12
    out = []
    for X in [10**4, 10**5, 10**6, 10**7]:
        sel = ms <= X
        out.append(f"X=1e{int(math.log10(X))}: data {int(hit[sel].sum())} R1 {R1[sel].sum():.1f} U {U[sel].sum():.1f}")
    print(f"tau={t:.3f}  " + " | ".join(out))
    row = []
    for w in range(2, 7):
        q = om == w
        row.append(f"w{w}: {int(hit[q].sum())}/{R1[q].sum():.1f}")
    print("        by omega at 1e7 (data/R1):", " ".join(row))
