# Full count S(X) = #{n<=X : mu^2(n)=mu^2(n')=1}, vs (a) conjectured limit c = prod(1-2/l^2+1/l^3),
# (b) the "Theorem-1 formula extended to all theta": M(X) = #primes + sum_{n sqfree composite} A*h(m m'), m = n/P+(n).
import numpy as np, sys, math, time
X=int(float(sys.argv[1])); t0=time.time()
ART=0.3739558136192023
def sieve(N):
    s=np.ones(N+1,bool); s[:2]=False
    for i in range(2,math.isqrt(N)+1):
        if s[i]: s[i*i::i]=False
    return s
isp=sieve(X); primes=np.nonzero(isp)[0]
sqf=np.ones(X+1,bool); sqf[0]=False
for q in primes[primes<=math.isqrt(X)]: sqf[q*q::q*q]=False
der=np.zeros(X+1,np.int64); lpf=np.zeros(X+1,np.int32)
for p in primes:
    p=int(p); k=X//p
    der[p::p]+=np.arange(1,k+1,dtype=np.int64)   # n/p for p|n  (= n' on squarefree n)
    lpf[p::p]=p
print("sieved",time.time()-t0,flush=True)
idx=np.nonzero(sqf)[0]; idx=idx[idx>=2]
d=der[idx]; L=int(d.max())+1
sq2=np.ones(L+1,bool); sq2[0]=False
for q in np.nonzero(sieve(math.isqrt(L)+1))[0]: sq2[q*q::q*q]=False
good=sq2[d]
# h-weights: logH[r] = sum_{l|r} log(l(l-1)/(l^2-l-1))
L2=max(L,X)+1
logH=np.zeros(L2+1,np.float64)
for l in np.nonzero(sieve(L2))[0]:
    l=int(l); logH[l::l]+=math.log(l*(l-1)/(l*l-l-1))
m=idx//lpf[idx]; comp=m>1
mm=m[comp]; w=np.exp(logH[mm]+logH[der[mm]])*ART
print("weights",time.time()-t0,flush=True)
c=1.0
for l in np.nonzero(sieve(10**6))[0]: c*=1-2/l**2+1/l**3
c*= math.exp(-2*sum(1.0/k**2 for k in range(10**6+1,10**6+1)))  # tail <2e-6, ignored
print(f"c = prod(1-2/l^2+1/l^3) [l<1e6] = {c:.6f}")
for Y in [10**5,10**6,10**7,3*10**7,10**8,3*10**8,10**9]:
    if Y>X: break
    sel=idx<=Y; S=int(good[sel].sum()); nsq=int(sel.sum())
    selc=idx[comp]<=Y; Sc=int(good[comp][selc].sum()); Mc=float(w[selc].sum()); npr=int(sel.sum()-selc.sum())
    print(f"Y={Y:.0e}: S={S} S/Y={S/Y:.5f} (S-c*Y)*logY/Y={(S/Y-c)*math.log(Y):+.4f} | composite: obs {Sc} pred {Mc:.0f} rel {(Sc-Mc)/Mc:+.2e} | primes {npr} | frac of sqfree {S/nsq:.4f}")
# local densities among squarefree n<=X (composite) of l^2 | n'
for l in [2,3,5,7]:
    for Y in [10**6,10**7,X]:
        sel=idx<=Y
        print(f"l={l} Y={Y:.0e}: P(l^2|n')={np.mean(d[sel]%(l*l)==0):.5f}  limit 1/(l(l+1))={1/(l*(l+1)):.5f}")
# P+ strata
pp=lpf[idx].astype(np.float64)
u=np.log(pp)/math.log(X)
for a,b in [(0,1/4),(1/4,11/36),(11/36,1/3),(1/3,1/2),(1/2,1.01)]:
    s=(u>=a)&(u<b)&(idx>=2)
    sc=s[comp]; wc=float(w[sc].sum()); oc=int(good[comp][sc].sum())
    print(f"P+ in [X^{a:.3f},X^{b:.3f}): n={int(s.sum())} frac n' sqfree={good[s].mean():.4f} | composite obs {oc} pred {wc:.0f} rel {(oc-wc)/max(wc,1):+.2e}")
print("done",time.time()-t0)
