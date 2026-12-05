"""Validate integrator on Merikoski's printed S3 deficiency 0.71153 and S2 values."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
import numpy as np, warnings; warnings.filterwarnings('ignore')
from scipy.stats import qmc
from buchstab import omega
sg, vp = 1/19.5, 1/4000
a = sg - 2*vp
def inJ(x): return (x >= .5-sg) & (x <= .5+sg) & ~((x > .5-2*vp) & (x < .5+2*vp))
def f3(u):
    t1 = a + u[:,0]*(0.5-a); t2 = a + u[:,1]*(t1-a)
    w = (0.5-a)*(t1-a)
    ok = (t1+t2 > .5-2*vp) & (t1+2*t2 < 1) & ~inJ(t1) & ~inJ(t1+t2)
    return np.where(ok, w*omega((1-t1-t2)/t2)/(t1*t2**2), 0)
al = 1/8+sg/2-5*vp/2
def f2(u):
    t1 = a + u[:,0]*(0.5-a); t2 = a + u[:,1]*(t1-a); w=(0.5-a)*(t1-a)
    ok = (t1+t2 <= .5-sg) & (t2 > al) & (t1+2*t2 > .5+sg)
    return np.where(ok, w/((1-t1-t2)*t1*t2), 0)
for nm, f in [('S3 f3 (0.71153)', f3), ('S2 f2 (0.155)', f2)]:
    e = [f(qmc.Sobol(2, seed=r).random(2**20)).mean() for r in range(8)]
    print(nm, np.mean(e), np.std(e)/np.sqrt(8))
