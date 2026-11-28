# independent brute force (Python, sympy factoring, all sign patterns) for cross-checking cs2
import sys, itertools
from ring import Ring, check
name=sys.argv[1]; B=int(sys.argv[2]); PB=int(sys.argv[3]); k=int(sys.argv[4])
R=Ring(name); pool=R.primes_upto(B)
smooth=0; hits=0
for Qs in itertools.combinations(pool,k):
    for us in itertools.product(R.units, repeat=k-1):
        Q=[Qs[0]]+[R.mul(Qs[j+1],R.conj(us[j])) for j in range(k-1)]
        MQ=R.prod(Q); nQ=(0,0)
        for q in Q: nQ=R.add(nQ,R.divexact(MQ,q))
        if R.N(nQ)<2: continue
        fac,u=R.factor(nQ)
        if any(e>1 for e in fac.values()) or any(R.N(p)>PB for p in fac) or len(fac)<2: continue
        smooth+=1
        P0=list(fac)
        for vs in itertools.product(R.units, repeat=len(P0)):
            P=[R.mul(p,v) for p,v in zip(P0,vs)]
            if R.fmul(R.rsum(P),R.rsum(Q))==((1,0),1):
                hits+=1; print('HIT',P,Q,check(R,P,Q))
print('DONE',name,'pool',len(pool),'smooth',smooth,'hits',hits)
