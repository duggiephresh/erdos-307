"""Total generous-reading loss (Li's omega bounds as printed) at LI_VP, LI_SG, LI_EPS.
usage: total.py m [seed]   -> prints pieces and C, A, B, TOTAL with 1 s.e."""
import sys, time; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from li_sieve import *
m = int(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
R = 'generous'; out = {}; t0 = time.time()
for nm, f, d, kw in [('C1', f_C1, 2, dict(W=omega)), ('C2', f_C2, 3, dict(W=omega)),
                     ('C4', f_C4, 4, dict(W=omega)), ('A51', f_A51, 4, {}), ('A52', f_A52, 5, {}),
                     ('A53', f_A53, 6, {}), ('A54', f_A54, 8, dict(typo='printed')),
                     ('B51', f_B51, 4, {}), ('B52', f_B52, 5, {}), ('B53', f_B53, 6, {})]:
    mm = m + 4 if d == 2 else (m + 2 if nm.startswith('C') else m)
    if nm in ('A53', 'A54', 'B53'): mm = max(m - 2, 12)   # ~1e-6 terms
    out[nm] = rqmc(f, d, m=mm, seed=seed, R=R, **kw)
def comb(keys, signs):
    return (sum(s * out[k][0] for k, s in zip(keys, signs)), sum(out[k][1] ** 2 for k in keys) ** .5)
C = comb(['C1', 'C2', 'C4'], [1, -1, -1]); A = comb(['A51', 'A52', 'A53', 'A54'], [1, -1, 1, 1])
B = comb(['B51', 'B52', 'B53'], [1, -1, 1]); T = (C[0] + A[0] + B[0], (C[1]**2 + A[1]**2 + B[1]**2) ** .5)
print('VP=%.8f (1/%.1f) SG=%.8f (1/%.3f) EPS=%g a=%.5f bI=%.5f m=%d  %.0fs' % (VP, 1/VP, SG, 1/SG, EPS, a, bI, m, time.time()-t0))
print('  pieces ' + ' '.join('%s=%.6f' % (k, v[0]) for k, v in out.items()))
print('  C %.6f+-%.6f  A %.6f+-%.6f  B %.6f+-%.6f  TOTAL %.6f+-%.6f' % (*C, *A, *B, *T), flush=True)
