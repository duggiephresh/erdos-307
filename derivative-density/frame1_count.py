# Sanity numerics for Theorem 1 (squarefree values of the arithmetic derivative on squarefree n).
import numpy as np, sys, math
X=int(sys.argv[1]) if len(sys.argv)>1 else 10**7
L=4*X
sq=np.ones(L+1,bool); sq[0]=False
r=int(math.isqrt(L))
isp=np.ones(r+1,bool); isp[:2]=False
for i in range(2,int(r**0.5)+1):
    if isp[i]: isp[i*i::i]=False
for p in np.nonzero(isp)[0]: sq[p*p::p*p]=False
# primes up to X
pr=np.ones(X+1,bool); pr[:2]=False
for i in range(2,int(X**0.5)+1):
    if pr[i]: pr[i*i::i]=False
primes=np.nonzero(pr)[0]
der=np.zeros(X+1,np.int64); big=np.zeros(X+1,np.int64)
idx=np.arange(X+1,dtype=np.int64)
for p in primes:
    der[p::p]+=idx[p::p]//p; big[p::p]=p
n=idx[1:]; d=der[1:]
mask=sq[1:X+1]&(d>=1)
assert d.max()<=L
ok=mask & sq[d.clip(0,L)]
S=ok.sum(); print("X",X,"S/X",S/X, " sqfree n frac",mask.sum()/X)
A=np.prod([1-1/(l*(l-1)) for l in primes[:20000]])
pi=np.cumsum(pr)
for th in (0.55,0.6,0.7):
    sel=mask&(big[1:]>X**th)
    obs=(ok&sel).sum()
    # prediction: A * sum_m mu^2(m) h(m m') (pi(X/m)-pi(X^th))
    pred=0.0
    for m in range(1,int(X**(1-th))+1):
        if not sq[m]: continue
        mm=m*int(der[m]) if m>1 else 1
        t=mm if m>1 else 1
        h=1.0; k=2; 
        while k*k<=t:
            if t%k==0:
                h*=k*(k-1)/(k*k-k-1)
                while t%k==0: t//=k
            k+=1
        if t>1: h*=t*(t-1)/(t*t-t-1)
        if m==1: h=1.0   # n=p prime: n'=1 squarefree always (degenerate)
        pred+= (A*h if m>1 else 1.0)*(pi[X//m]-pi[int(X**th)])
    print(f"theta {th}: observed {obs}, predicted {pred:.0f}, ratio {obs/pred:.4f}, share of sel {obs/sel.sum():.4f}")
