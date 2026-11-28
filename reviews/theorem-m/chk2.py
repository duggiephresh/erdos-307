import numpy as np, math, sys
from sympy import primerange
def Xp(p):
    a=np.arange(p); d=np.minimum(a,p-a)/p; return d**2-(1/12-1/(12*p*p))
def indep_moment(P,k):
    # moments of sum of independent X_p, exact-ish in float via moment convolution
    mom=np.zeros(k+1); mom[0]=1
    for p in P:
        x=Xp(p); mp=np.array([(x**j).mean() for j in range(k+1)])
        new=np.zeros(k+1)
        for n in range(k+1):
            new[n]=sum(math.comb(n,j)*mom[j]*mp[n-j] for j in range(n+1))
        mom=new
    return mom[k]
def weighted(P,m,T,sharp=False,lo=-3,hi=4,chunk=10**7):
    tabs=[Xp(p) for p in P]
    num=0.0; den=0.0
    a,b=(1,int(T)) if sharp else (int(lo*T),int(hi*T))
    for s in range(a,b+1,chunk):
        h=np.arange(s,min(s+chunk,b+1),dtype=np.int64)
        Z=np.zeros(len(h))
        for p,t in zip(P,tabs): Z+=t[h%p]
        w=np.ones(len(h)) if sharp else np.exp(-math.pi*(h/T-0.5)**2)
        num+=(w*Z**(2*m)).sum(); den+=w.sum()
    return num/den
for Y,m in [(10,1),(10,2),(16,1),(16,2),(30,1),(50,1),(100,1)]:
    P=list(primerange(Y+1,2*Y+1)); N=len(P)
    T=(2*Y)**(2*m+1)
    if 7*T>4e8: print("skip",Y,m); continue
    ind=indep_moment(P,2*m); ew=weighted(P,m,T); es=weighted(P,m,T,sharp=True)
    bound=2*(2*m*N/45)**m
    print(f"Y={Y} N={N} m={m} T={T:.3g}: E_w={ew:.10g} E_ind={ind:.10g} rel.diff={(ew-ind)/ind:.2e} sharp={es:.6g} bound={bound:.4g}",flush=True)
    for f in [0.01,0.1]:
        Tt=T*f; print(f"   T*{f}: E_w={weighted(P,m,Tt):.8g} sharp={weighted(P,m,Tt,sharp=True):.6g}",flush=True)
