"""Generous reading: (i) exact omega everywhere instead of Li's w0/w1/max bounds;
(ii) totals.  Run with LI_EPS env var for epsilon sensitivity."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from li_sieve import *
m = int(sys.argv[1]); R = sys.argv[2] if len(sys.argv) > 2 else 'generous'
print('EPS', EPS, 'reading', R)
out = {}
for nm, f, d, kw in [
    ('C1', f_C1, 2, dict(W=omega)), ('C2', f_C2, 3, dict(W=omega)), ('C4', f_C4, 4, dict(W=omega)),
    ('A51', f_A51, 4, {}), ('A52', f_A52, 5, {}), ('A53', f_A53, 6, {}), ('A54', f_A54, 8, dict(typo='printed')),
    ('B51', f_B51, 4, {}), ('B52', f_B52, 5, {}), ('B53', f_B53, 6, {}),
    ('A51x', f_A51, 4, dict(W1=omega)), ('A52x', f_A52, 5, dict(W0=omega)),
    ('A53x', f_A53, 6, dict(W1=omega)), ('A54x', f_A54, 8, dict(Wm=omega, typo='printed')),
    ('B51x', f_B51, 4, dict(W1=omega, Wb=omega)), ('B52x', f_B52, 5, dict(W0=omega, Wb=omega)),
    ('B53x', f_B53, 6, dict(W1=omega, Wb=omega))]:
    mm = m + 4 if d == 2 else (m + 2 if nm.startswith('C') else m)
    out[nm] = rqmc(f, d, m=mm, seed=7, R=R, **kw)
    print('%-5s %.7f +- %.7f' % (nm, *out[nm]), flush=True)
def comb(keys, signs):
    v = sum(s * out[k][0] for k, s in zip(keys, signs)); e = sum(out[k][1] ** 2 for k in keys) ** .5
    return v, e
C = comb(['C1', 'C2', 'C4'], [1, -1, -1])
for tag, sx in [('Li bounds', ''), ('exact omega', 'x')]:
    A = comb(['A51'+sx, 'A52'+sx, 'A53'+sx, 'A54'+sx], [1, -1, 1, 1])
    B = comb(['B51'+sx, 'B52'+sx, 'B53'+sx], [1, -1, 1])
    T = (C[0] + A[0] + B[0], (C[1]**2 + A[1]**2 + B[1]**2) ** .5)
    print('%s: C %.6f+-%.6f  A %.6f+-%.6f  B %.6f+-%.6f  TOTAL %.6f+-%.6f' % (tag, *C, *A, *B, *T))
