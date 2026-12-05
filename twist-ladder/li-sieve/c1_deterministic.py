"""Deterministic cross-check of the 2-D integrals (C1, and the masses of II/A/B/C):
for each t1 the t2-line is cut at every breakpoint of every linear condition and omega kink,
and each piece is integrated by 20-point Gauss-Legendre; outer t1 by composite GL on panels."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from li_sieve import *
x20, w20 = np.polynomial.legendre.leggauss(20)
def inner(t1):
    bp = [a, t1, (1 - t1) / 2, Llo, Lhi, Llo - t1, Lhi - t1, Ulo - t1, Uhi - t1,
          (UlI - t1) / 2, UlI - t1, bI, 1 - t1 - Llo, bI / 2, (bI - t1) / 2, bI - t1]
    for c0 in (0, 1):
        for k in (1, 2):
            bp.append((Llo - c0 * t1) / k)
    bp += [(1 - t1) / (k + 1) for k in range(1, 25)]
    lo, hi = a, min(t1, (1 - t1) / 2)
    if hi <= lo: return dict(II=0, A=0, B=0, C=0)
    bp = np.unique(np.clip(np.array(bp), lo, hi))
    res = dict(II=0.0, A=0.0, B=0.0, C=0.0)
    for l, h in zip(bp[:-1], bp[1:]):
        if h - l < 1e-15: continue
        t2 = (h - l) / 2 * x20 + (h + l) / 2
        T1 = np.full_like(t2, t1)
        ii, A, B, C = classify(T1, t2, 'generous')
        val = (h - l) / 2 * w20 * omega((1 - t1 - t2) / t2) / (t1 * t2 ** 2)
        for nm, M in (('II', ii), ('A', A), ('B', B), ('C', C)):
            res[nm] += val[M].sum()
    return res
# outer: panels with t1 breakpoints included
tb = sorted(set([a, 0.5, Llo, Lhi, 1 - 2 * a, 1 / 3, 1 - UlI, UlI - 2 * a, Llo - a, bI]
               + list(np.linspace(a, 0.5, int(sys.argv[1]) if len(sys.argv) > 1 else 2000))))
tb = [t for t in tb if a <= t <= 0.5]
tot = dict(II=0.0, A=0.0, B=0.0, C=0.0)
xo, wo = np.polynomial.legendre.leggauss(8)
for l, h in zip(tb[:-1], tb[1:]):
    for xi, wi in zip(xo, wo):
        t1 = (h - l) / 2 * xi + (h + l) / 2
        r = inner(t1)
        for k in tot: tot[k] += (h - l) / 2 * wi * r[k]
print({k: round(v, 8) for k, v in tot.items()})
