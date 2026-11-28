# (indicative, float): game value if every Lemma-C (Estermann/Kloosterman) option is dropped:
# no E3/E4 (free k-prime window) and no LP pair with a K side.  Not a certificate.
import random
from scipy.optimize import minimize
def s(v): return 1/(2*v)
def Vlat(z):
    lb, dtb, la, dta = z
    if lb <= .05 or la <= .05: return 10
    tb, ta = lb+abs(dtb), la+abs(dta)
    A,B,A3,B3 = s(lb),s(la),s(tb),s(ta)
    T = [A,B,A3+(tb-la)/2,A3+(2*tb-la)/4,B3+(ta-lb)/2,B3+(2*ta-lb)/4]
    def Cb(o,ca):
        if o=='P1': return (tb+3*A3+ca)/4
        return min((2*tb+5*A3+ca)/6,(1.5*tb+3*A3+ca)/4)
    def Ca(o,cb):
        if o=='P1': return (ta+3*B3+cb)/4
        return min((2*ta+5*B3+cb)/6,(1.5*ta+3*B3+cb)/4)
    for o in ('P1','P2'):
        for o2 in ('P1','P2'):
            T.append(min(Cb(o,B3),Ca(o2,A3)))
    return max(T)
random.seed(1); best=(9,None)
for _ in range(400):
    z0=[random.uniform(.6,3),random.uniform(0,1),random.uniform(.6,3),random.uniform(0,1)]
    r=minimize(Vlat,z0,method='Nelder-Mead',options={'xatol':1e-11,'fatol':1e-13,'maxiter':40000})
    if r.fun<best[0]: best=(r.fun,r.x)
print('lattice-only (no Lemma C) game value, float NM estimate: %.6f at'%best[0],[round(float(x),5) for x in best[1]])
