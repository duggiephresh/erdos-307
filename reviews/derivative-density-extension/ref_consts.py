import numpy as np, math, mpmath
def primes_upto(N):
    s=np.ones(N+1,bool); s[:2]=False
    for i in range(2,math.isqrt(N)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0]
L=primes_upto(10**7).astype(float)
def prod(f): return float(np.exp(np.sum(np.log(f(L)))))
A=prod(lambda l:1-1/(l*(l-1))); F=prod(lambda l:1-2/l**2); c=prod(lambda l:1-2/l**2+1/l**3)
c2=6/math.pi**2*prod(lambda l:1-1/(l*(l+1)))
Cs=6/math.pi**2*prod(lambda l:1+2/((l+1)*(l*l-l-1)))
Hm=6/math.pi**2*prod(lambda l:(1-1/l)*(1+(l*(l-1)/(l*l-l-1))/l)/(1-1/l**2))  # mean of mu^2 h over all m
rho3=1-math.log(3)+float(mpmath.quad(lambda t: mpmath.log(t-1)/t,[2,3]))
print(f"Artin={A:.7f} FT=prod(1-2/l^2)={F:.7f} c={c:.7f} c via (6/pi^2)prod(1-1/(l(l+1)))={c2:.7f} A*C*={A*Cs:.7f}")
print(f"(a) FT*log2={F*math.log(2):.5f}; old A*6/pi^2*log2={A*6/math.pi**2*math.log(2):.5f}; check A*mean(mu^2 h)={A*Hm:.7f}")
print(f"(b) c*log2={c*math.log(2):.5f}; rho(3)={rho3:.6f} c(1-rho3)={c*(1-rho3):.5f} +6/pi^2 rho3={c*(1-rho3)+6/math.pi**2*rho3:.5f}; theta>1/2 upper c log2+(6/pi^2)(1-log2)={c*math.log(2)+6/math.pi**2*(1-math.log(2)):.4f}")
# empirical: mean over squarefree m<=M of h(mm'), h(m), and P(l | m m')
M=10**7
sq=np.ones(M+1,bool); sq[0]=False
P=primes_upto(M)
for q in P[P<=math.isqrt(M)]: sq[q*q::q*q]=False
der=np.zeros(M+1,np.int64)
for p in P: p=int(p); der[p::p]+=np.arange(1,M//p+1)
m=np.nonzero(sq)[0]; m=m[m>=2]; d=der[m]
g=np.gcd(m,d); print("gcd(m,m')==1 for all sqfree m:",bool((g==1).all()))
LM=int(d.max())+1
logH=np.zeros(LM+1)
for l in primes_upto(LM): l=int(l); logH[l::l]+=math.log(l*(l-1)/(l*l-l-1))
hm=np.exp(logH[m]); hmm=np.exp(logH[m]+logH[d])
print(f"M={M:.0e}: mean h(m)={hm.mean():.5f} (limit {Hm*math.pi**2/6:.5f}); mean h(mm')={hmm.mean():.5f} (limit C*/(6/pi^2)={Cs*math.pi**2/6:.5f}); min h(mm')/h(m)={np.min(hmm/hm):.4f}")
for l in [2,3,5,7,11]:
    print(f"  P(l|mm')  l={l}: {np.mean((m%l==0)|(d%l==0)):.5f} vs 2/(l+1)={2/(l+1):.5f}")
# non-multiplicativity of m -> h(m') : find coprime sqfree a,b with h((ab)') != h(a')h(b')
H=lambda r: math.exp(logH[r])
ex=[(a,b) for a in range(2,60) for b in range(a+1,60) if sq[a] and sq[b] and math.gcd(a,b)==1 and a*b<=M and abs(H(der[a*b])-H(der[a])*H(der[b]))>1e-9][:3]
print("m->h(m') not multiplicative, e.g.", [(a,b,int(der[a]),int(der[b]),int(der[a*b])) for a,b in ex])
