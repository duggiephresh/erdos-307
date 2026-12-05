"""Random-model prediction vs census. Model: a(m) uniform on [1,m) (equivalently on units),
so P(a(m) <= m^tau) = floor(m^tau)/(m-1) ~ m^(tau-1). Predicted N_tau(X) = sum over composite
squarefree m <= X. Closed form ~ (6/pi^2) X^tau / tau. Also counts by omega."""
import numpy as np, math
z = np.load('/tmp/census_10000000.npz'); ms = z['ms']; a = z['a']; om = z['omega']; lp = z['lpf']
mf = ms.astype(np.float64); la = np.log(a.astype(np.float64)); lm = np.log(mf)
taus = [0.25, 1/3, 0.5, 0.6]
print("%-9s %-6s %8s %10s %10s %6s" % ("X", "tau", "data", "model", "closed", "ratio"))
for k in range(3, 8):
    X = 10**k; sel = ms <= X
    for t in taus:
        data = int((la[sel] <= t*lm[sel] + 1e-12).sum())
        model = float((np.floor(np.exp(t*lm[sel]) + 1e-9) / (mf[sel]-1)).sum())
        closed = 6/math.pi**2 * X**t / t
        print("%-9d %-6.3f %8d %10.1f %10.1f %6.2f" % (X, t, data, model, closed, data/model))
X = 10**7
print("\nby omega at X=1e7 (data / model):")
for t in taus:
    row = []
    for w in range(2, 8):
        s = om == w
        d = int((la[s] <= t*lm[s] + 1e-12).sum())
        mo = float((np.floor(np.exp(t*lm[s]) + 1e-9)/(mf[s]-1)).sum())
        row.append(f"w{w}:{d}/{mo:.1f}")
    print(f"tau={t:.3f}", " ".join(row))
# largest-prime position for hits below 1/3
s = la <= lm/3 + 1e-12
lpf = lp[s].astype(float); m3 = mf[s]
print("\nhits a<=m^(1/3), X=1e7:", int(s.sum()), " with P+ >= sqrt(m):", int((lpf**2 >= m3).sum()),
      " P+ in [m^(1/3), m^(1/2)):", int(((lpf**3 >= m3) & (lpf**2 < m3)).sum()), " P+ < m^(1/3):", int((lpf**3 < m3).sum()))
