# Sanity check of Lemma 2 (pointwise bound) and Lemma 3 (k-variable count) of SUBEXP.md, k=2,3.
# M(C) = #{(n_1..n_k): n_i in (P_i,2P_i], (n_i,d)=1, sum n_i^{-1} = C mod d^2}; compare max_C M(C) with the bound.
import numpy as np, math, itertools
def tau(n): return sum(1 for e in range(1,n+1) if n%e==0)
def omega(n): return sum(1 for p in range(2,n+1) if n%p==0 and all(p%r for r in range(2,int(p**.5)+1)))
cE=1.0
def hist(P,d):
    q=d*d; H=np.zeros(q)
    for n in range(P+1,2*P+1):
        if math.gcd(n,d)==1: H[pow(n,-1,q)]+=1
    return H
def S_all(H,q):  # S(h)=sum_c H[c] e(hc/q) for all h
    return np.fft.ifft(H)*q
def W(t,q): return 2*cE*tau(q)*math.sqrt(t)*(1+math.log(t))
out=[]
worst_pt=0; worst_M=0
for d in [6,10,15,21,30,35,42,66,105]:
    q=d*d; td=2**omega(d)
    for Ps in [(200,300),(1000,1500),(3000,2000),(200,300,250),(800,1000,1200),(2000,2500,3000)]:
        k=len(Ps); Hs=[hist(P,d) for P in Ps]
        # pointwise bound check
        for P,H in zip(Ps,Hs):
            S=np.abs(S_all(H,q))
            for h in range(q):
                q1=q//math.gcd(h,q); b=td*(P/q1+W(q1,q))
                worst_pt=max(worst_pt,S[h]/b)
        # exact M(C) by cyclic convolution
        F=np.ones(q,dtype=complex)
        for H in Hs: F*=np.fft.fft(H)
        M=np.rint(np.fft.ifft(F).real); Mmax=M.max()
        # Y: largest real Y>=1 with Y W_q(Y) <= min P (bisection); if none, Y=1 only covers h=0 -> use Y=1 if W(1)<=minP
        mP=min(Ps); lo,hi=1.0,float(q)
        if W(1,q)>mP: Y=None
        else:
            for _ in range(60):
                mid=(lo+hi)/2
                if mid*W(mid,q)<=mP: lo=mid
                else: hi=mid
            Y=lo
        if Y is None: out.append((d,Ps,int(Mmax),'Y n/a')); continue
        ck=sum(t**(1-k) for t in range(1,q+1) if q%t==0)
        main=ck*(2*td)**k*np.prod(Ps)/q
        err=td**(k-2)*np.prod([P/Y+W(q,q) for P in Ps[2:]])*(math.sqrt(Ps[0])+Ps[0]/d)*(math.sqrt(Ps[1])+Ps[1]/d)
        B=main+err; worst_M=max(worst_M,Mmax/B)
        out.append((d,Ps,int(Mmax),round(float(np.prod(Ps))/q,1),round(B,1),round(Mmax/B,4)))
for r in out: print(r)
print("max pointwise |S|/bound =",round(worst_pt,4)); print("max M/bound =",round(worst_M,4))
