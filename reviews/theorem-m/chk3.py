import numpy as np, math
from sympy import primerange
def run(Y,kap,chunk=4*10**6):
    P=list(primerange(Y+1,2*Y+1)); N=len(P); T=(2*Y)**3; m=1
    tabs=[(np.minimum(np.arange(p),p-np.arange(p))/p)**2 for p in P]
    cnt=0; minS_big=1e9
    for s in range(1,T+1,chunk):
        h=np.arange(s,min(s+chunk,T+1),dtype=np.int64); S=np.zeros(len(h))
        for p,t in zip(P,tabs): S+=t[h%p]
        cnt+=int((S<kap*N).sum())
        big=h>=2*Y
        if big.any(): minS_big=min(minS_big,S[big].min())
    b=1/12-kap-1/(12*Y*Y); C=2/(45*b*b)
    bound=2*math.exp(math.pi/4)*T*(C*m/N)**m
    print(f"Y={Y} N={N} T={T} kappa={kap}: bad={cnt} bound={bound:.4g} (bound/T={bound/T:.3f}) minS(h>=2Y)/N={minS_big/N:.4f} ok={cnt<=bound}",flush=True)
for Y in [30,50,100,200]: run(Y,1/24)
run(200,0.001); run(200,0.01)
