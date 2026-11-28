"""Sanity probe (not a proof): exact min of S(h)=sum_p ||h/p||^2 over Y/2<=h<=T
for primes p in (Y,2Y], versus (a) the proved divisor floor and (b) the random-model
1/T-quantile of S (Monte Carlo with iid uniform ||.||)."""
import numpy as np, math, sys
from sympy import primerange
Y=int(sys.argv[1]); Tmax=int(float(sys.argv[2]))
P=np.array(list(primerange(Y+1,2*Y+1)),dtype=np.int64); N=len(P)
print(f"Y={Y} N={N} mean S=N/12={N/12:.2f}")
checkpoints=[10**k for k in range(3,30) if 10**k<=Tmax]
best=np.inf; bh=None; start=Y//2; ci=0; chunk=200000
rng=np.random.default_rng(1)
U=rng.random((2_000_000,N))-0.5; Srand=np.sort((U**2).sum(1)); del U
h0=start
while h0<=Tmax:
    h=np.arange(h0,min(h0+chunk,Tmax+1),dtype=np.int64)
    r=h[:,None]%P[None,:]; d=np.minimum(r,P-r)/P
    s=(d*d).sum(1); i=s.argmin()
    if s[i]<best: best=s[i]; bh=h[i]
    h0+=chunk
    while ci<len(checkpoints) and h0>checkpoints[ci]:
        T=checkpoints[ci]; L=math.log(T)
        q=Srand[int(len(Srand)/T)] if T<len(Srand) else float('nan')
        print(f" T=1e{int(math.log10(T))}: min S={best:.3f} at h={bh}; random-model 1/T quantile={q:.3f}; L={L:.1f}; divisor floor N/(4096 L^2)-type={N/(4096*L*L):.4f}")
        ci+=1
