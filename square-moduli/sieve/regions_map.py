import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
import numpy as np, warnings; warnings.filterwarnings('ignore')
from li_sieve import *
g = np.linspace(a, 0.5, 2001)
T1, T2 = np.meshgrid(g, g, indexing='ij'); T1=T1.ravel(); T2=T2.ravel()
okb = (T2 < np.minimum(T1, (1-T1)/2)); t1, t2 = T1[okb], T2[okb]
ii, A, B, C = classify(t1, t2, 'generous')
wt = 1/(t1*t2**2)
print('a=%.5f L=[%.5f,%.5f] U=[%.5f,%.5f] bI=%.5f' % (a, Llo, Lhi, Ulo, Uhi, bI))
for nm, M in [('II', ii), ('A', A), ('B', B), ('C', C)]:
    print(' %-2s frac(area)=%.4f frac(1/t1t2^2 mass)=%.4f t1[%.4f,%.4f] t2[%.4f,%.4f]' % (nm, M.mean(), (wt*M).sum()/wt.sum(), t1[M].min(), t1[M].max(), t2[M].min(), t2[M].max()))
