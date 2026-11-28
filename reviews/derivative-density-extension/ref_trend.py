import numpy as np, math, mpmath
def primes_upto(N):
    s=np.ones(N+1,bool); s[:2]=False
    for i in range(2,math.isqrt(N)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0]
mpmath.mp.dps=30
lc=mpmath.mpf(0)
for l in primes_upto(10**6): l=mpmath.mpf(int(l)); lc+=mpmath.log(1-2/l**2+1/l**3)
lc+= -2/(mpmath.mpf(10)**6*mpmath.log(10**6))
print("c (mp, tail est) =", mpmath.nstr(mpmath.exp(lc),10))
M=10**7
sq=np.ones(M+1,bool); sq[0]=False
P=primes_upto(M)
for q in P[P<=math.isqrt(M)]: sq[q*q::q*q]=False
der=np.zeros(M+1,np.int64)
for p in P: p=int(p); der[p::p]+=np.arange(1,M//p+1)
m=np.nonzero(sq)[0]; m=m[m>=2]; d=der[m]
LM=int(d.max())+1
logH=np.zeros(LM+1)
for l in primes_upto(LM): l=int(l); logH[l::l]+=math.log(l*(l-1)/(l*l-l-1))
hmm=np.exp(logH[m]+logH[d])
for K in [10**4,10**5,10**6,10**7]:
    s=m<=K; a=(m%2==0)|(d%2==0); b=(m%3==0)|(d%3==0)
    print(f"M={K:.0e} mean h(mm')={hmm[s].mean():.5f}  P(2&3|mm')={np.mean((a&b)[s]):.5f} vs {2/3*1/2:.5f}; P(3|mm' | 2 odd-case)")
