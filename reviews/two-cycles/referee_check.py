"""Independent referee check of the Key Lemma (pattern-vs-model + concentration).
For squarefree m: N_p = m'p+m over primes p in (z,Y]. (1) pattern E_p of primes l<=V (l not| mm')
vs product model mu(E) with q_l=1/(l-1): max ratio A(E)/(pi*mu(E)) over patterns with enough mass.
(2) Concentration Q(sigma(N_p); delta) vs model Q(Z; delta) (Monte Carlo) and C/sqrt(W)."""
import numpy as np, math, random, collections
from sympy import primerange, factorint
rng=np.random.default_rng(307); random.seed(307)
Y=3*10**6; V=60
P=np.array(list(primerange(2,Y+1)),dtype=np.int64)
def sig(n): return sum(1.0/int(q) for q in factorint(n))
def deriv_sqfree(m):
    return sum(m//int(q) for q in factorint(m))
def Qc(v,d):
    v=np.sort(v); j=np.searchsorted(v,v+d,side='right'); return (j-np.arange(len(v))).max()/len(v)
ms=[6,30,210,2310,1001,4199,30030,9699690,77,3*5*7*11*13*17]
smallp=list(primerange(2,V+1))
print("m  sigma(m)  W(V)  maxratio(A/mu)  Qprime(1/V) Qmodel(1/V) Qprime(1e-3) Qmodel(1e-3) 1/sqrtW")
for m in ms:
    mp=deriv_sqfree(m); fm=set(map(int,factorint(m))); fmp=set(map(int,factorint(mp)))
    S=[l for l in smallp if l not in fm and l not in fmp]
    q={l:1.0/(l-1) for l in S}
    ps=P[(P>V)]; ps=np.array([p for p in ps if m%p])
    N=mp*ps+m
    # patterns
    pat=collections.Counter()
    sle=np.zeros(len(ps))
    masks=[]
    for l in S:
        mk=(N%l==0); masks.append(mk); sle+=mk/l
    keys=np.zeros(len(ps),dtype=object)
    code=np.zeros(len(ps),dtype=np.int64)
    for i,mk in enumerate(masks): code|=(mk.astype(np.int64)<<i)
    cnt=collections.Counter(code.tolist()); n=len(ps); best=0
    for c,a in cnt.items():
        mu=1.0
        for i,l in enumerate(S):
            mu*= q[l] if (c>>i)&1 else (1-q[l])
        if mu*n>=50: best=max(best,a/(n*mu))
    # model sample
    X=np.zeros(200000)
    for l in S: X+=(rng.random(200000)<q[l])/l
    W=sum(q[l] for l in S if l>=3)
    # full sigma on a subsample of primes (factorint) for concentration
    sub=ps[rng.choice(len(ps),min(20000,len(ps)),replace=False)]
    sv=np.array([sig(int(mp*p+m)) for p in sub])
    print(m, round(sum(1/x for x in fm),3), round(W,2), round(best,3),
          round(Qc(sle,1/V),3), round(Qc(X,1/V),3), round(Qc(sv,1e-3),3), round(Qc(X,1e-3),3), round(W**-0.5,3), flush=True)
