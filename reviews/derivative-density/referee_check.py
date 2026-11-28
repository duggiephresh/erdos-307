# Independent referee check of Theorem 1 (direct enumeration n = m*p, p = P+(n) > X^theta, m>1 only).
import numpy as np, sys, math
X=int(float(sys.argv[1])); THS=(0.55,0.6,0.7)
ART=0.3739558136192023
def sieve(N):
    s=np.ones(N+1,bool); s[:2]=False
    for i in range(2,math.isqrt(N)+1):
        if s[i]: s[i*i::i]=False
    return s
mmax=int(X**(1-min(THS)))+1
small=np.nonzero(sieve(mmax+10))[0]
def fac(m):
    f=[];t=m
    for q in small:
        if q*q>t: break
        if t%q==0:
            f.append(int(q)); t//=q
            if t%q==0: return None
    if t>1: f.append(t)
    return f
ms=[]
for m in range(2,mmax+1):
    f=fac(m)
    if f is None: continue
    md=sum(m//q for q in f)
    ms.append((m,md))
L=max(md*(X//m)+m for m,md in ms)+1
sq=np.ones(L+1,bool); sq[0]=False
for q in np.nonzero(sieve(math.isqrt(L)+1))[0]:
    sq[q*q::q*q]=False
primes=np.nonzero(sieve(X))[0].astype(np.int64)
def pi(x): return int(np.searchsorted(primes,x,side='right'))
def h(r):
    v=1.0;t=r;k=2
    while k*k<=t:
        if t%k==0:
            v*=k*(k-1)/(k*k-k-1)
            while t%k==0: t//=k
        k+=1
    if t>1: v*=t*(t-1)/(t*t-t-1)
    return v
print("X",X,"sieve L",L)
for th in THS:
    Y=X**th; obs=0; pred=0.0; base=0; pred_h1=0.0
    lo=np.searchsorted(primes,Y,side='right')
    for m,md in ms:
        if m> X**(1-th): break
        hi=np.searchsorted(primes,X//m,side='right')
        if hi<=lo: continue
        p=primes[lo:hi]
        z=md*p+m
        obs+=int(sq[z].sum()); base+=hi-lo
        pred+=ART*h(m*md)*(hi-lo); pred_h1+=ART*(hi-lo)
    print(f"theta {th}: m>1 observed {obs}  predicted {pred:.1f}  diff {obs-pred:+.1f}  rel {(obs-pred)/pred:+.2e}  "
          f"base(#sqfree n, P+>X^th, m>1) {base}  obs/X {obs/X:.4f}  h=1 lower bnd/X {pred_h1/X:.4f}")
