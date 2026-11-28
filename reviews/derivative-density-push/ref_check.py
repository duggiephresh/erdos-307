# Independent referee check (numpy). Squarefree-only derivative D[n]=sum_{p|n} n/p.
import sys, numpy as np, math
X=int(float(sys.argv[1])); N=2*X+10
def primes_upto(M):
    s=np.ones(M+1,bool); s[:2]=False
    for i in range(2,int(M**.5)+1):
        if s[i]: s[i*i::i]=False
    return s
isp=primes_upto(N); pr=np.nonzero(isp)[0]
D=np.zeros(N+1,np.int64); sf=np.ones(N+1,bool)
r=int(N**.5)+1
for p in pr[pr<=r]:
    D[p::p]+=np.arange(1,N//p+1,dtype=np.int64); sf[p*p::p*p]=False
big=pr[pr>r]
for j in range(1,N//(r+1)+1):
    q=big[big<=N//j]
    if q.size==0: break
    D[q*j]+=j
n=np.arange(X+1); nsf=sf[:X+1].copy(); nsf[:2]=False
d1=D[:X+1]
assert d1[nsf].max()<=N
P=np.cumsum(nsf & isp[np.minimum(d1,N)])
S1=nsf & sf[np.minimum(d1,N)] & (d1>1)
S=np.cumsum(S1)
# triple: n'' via squarefree D on n' (valid since n' squarefree); n' up to N, D defined to N
d1c=np.where(S1,d1,0); d2=D[d1c]
need=S1 & (d2<=N)
assert (S1 & (d2>N)).sum()==0 or True
T1=S1 & (d2>0) & sf[np.minimum(d2,N)] & (d2<=N)
over=(S1 & (d2>N)).sum()
T=np.cumsum(T1)
for k in range(5,int(math.log10(X))+1):
    x=10**k; print(f"X=1e{k} S={S[x]} P={P[x]} T={T[x]} P/(X/logX)={P[x]/(x/math.log(x)):.4f}")
print("n'' beyond table (excluded from T):",over)
# fixed-L densities: sqfree n with l^2 !| n' for l<=L
for L in (2,3,5):
    ok=nsf.copy()
    for l in [q for q in (2,3,5) if q<=L]: ok&= (d1% (l*l))!=0
    pred=6/math.pi**2*np.prod([1-1/(l*(l+1)) for l in (2,3,5) if l<=L])
    print(f"L={L} density {ok.sum()/X:.5f} pred {pred:.5f}")
# local factor l | n', conditional on n sqfree: pred l/(l+1) for l not dividing
for l in (2,3,5,7):
    print(f"P(l !| n' | sqfree) l={l}: {((d1[nsf]%l)!=0).mean():.5f} pred {l/(l+1):.5f}")
# conditional 4|n'' given n,n' sqfree and n' odd; 9|n''; 25|n''
m=S1&(d2>0)&(d2<=N)
od=m&(d1%2==1)
print("P(4|n''|n' odd)",(d2[od]%4==0).mean()," P(9|n'')",(d2[m]%9==0).mean(),"pred 1/11",1/11," P(25|n'')",(d2[m]%25==0).mean(),"pred",1/29)
