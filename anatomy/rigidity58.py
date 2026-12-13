"""Rigidity of bipartite presentations through rank 58 (NOTE-4.md section 5.5): the finite inequalities of the vector bound.
For n = 2..58 (first n primes as the smallest possible lengths) every vector v with v^2 <= b (b the largest length in its support)
is +-e_n, or the norm-2 equality case. Then the explicit rank-59 vector of norm 1059 < 1061 is checked.
Run: python3 -I rigidity58.py > rigidity58.out   (seconds; standard library)
"""
from fractions import Fraction as F
from heapq import heapreplace
from math import isqrt
primes=[p for p in range(2,282) if all(p%d for d in range(2,isqrt(p)+1))]
def certify(n):
    p=primes[:n]
    s=sum(F(1,b) for b in p)
    assert s<2
    # A counterexample of norm <= b has k^2 <= 2/(2-s).
    kmax=isqrt(2//(2-s))
    if n==1:return
    t=s-F(1,p[-1])
    # W(l) >= l^2/t. For l > 3kt/(2-t), W(l) > l^2/2+kl+1/2.
    # (k^2-1)b >= k^2/2 if k>=2..
    bound=3*t/(2-t)
    h=[(b,b) for b in p[:-1]]
    w=0
    for l in range(1,int(kmax*bound)+1):
        cost,b=h[0]
        heapreplace(h,(cost+2*b,b))
        w+=cost
        for k in range(1,kmax+1):
            excess=w+(k*k-1)*p[-1]-(l+k)**2//2
            assert excess>0 or (excess==0 and l==k==1),(n,l,k,excess)
    print(n,kmax,int(kmax*bound))
if __name__=='__main__':
    for n in range(1,59):certify(n)
    print('rank 59 reciprocal sum > 2:',sum(F(1,p) for p in primes[:59])>2)
    # Sharp failure of the vector bound in rank 59.
    h=[(p,p) for p in primes[:58]]
    a={p:0 for p in primes[:58]}
    for _ in range(432):
        cost,b=h[0];heapreplace(h,(cost+2*b,b));a[b]+=1
    a[1061]=1
    P={2,3,7,41}
    assert sum(F(1,p) for p in a)<2
    X=sum(a[p] for p in P)
    Y=sum(a.values())-X
    norm=sum(p*v*v for p,v in a.items())-2*X*Y
    assert (X,Y,norm)==(216,217,1059)
    print('rank 59 counterexample:',X,Y,norm)
