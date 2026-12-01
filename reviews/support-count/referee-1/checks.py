"""Referee 1 checks (the GRH note and the support count of its §1). One thread. A-C are finite checks; D evaluates a proved explicit bound."""
import math
from itertools import product
def primes(n):
    s=bytearray([1])*(n+1); s[0:2]=b"\0\0"
    for i in range(2,math.isqrt(n)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def jac(a,n):
    a%=n; r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in(3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
def rank(P,k):
    cols=[2]+P[k+1:]; piv={}
    for l in P[1:k+1]:
        r=sum(1<<i for i,c in enumerate(cols) if jac(c,l)==-1)
        while r:
            h=r.bit_length()
            if h not in piv: piv[h]=r; break
            r^=piv[h]
    return len(piv)
# A. Independent recomputation (Jacobi symbols) of rank_check, and monotonicity in k.
for y,z in ((200,79),(500,223),(1000,431),(2000,881),(5000,2251)):
    P=primes(y); k=P.index(z); more=[rank(P,j)==j for j in range(k+1,len(P)//2+1)]
    print(f"A. y={y}: full rank at z={z}: {rank(P,k)==k}; any full rank at larger k (<= pi/2): {any(more)}")
P=primes(1000); fl=[rank(P,k)==k for k in range(1,len(P)//2+3)]
print("A. y=1000: full rank is monotone in k:",all(fl[i] or not fl[i+1] for i in range(len(fl)-1)))
# B. (H) by direct Jacobi test agrees with full row rank, for small L.
ok=True
for y in (20,30,40,60):
    P=primes(y)
    for k in range(1,min(8,len(P)-1)):
        L=P[1:k+1]; C=[2]+P[k+1:]
        H=all(any(jac(c,math.prod(l for l,b in zip(L,bits) if b))==-1 for c in C) for bits in product((0,1),repeat=k) if any(bits))
        ok&=(H==(rank(P,k)==k))
print("B. (H) <=> full row rank on all small cases:",ok)
# C. Balance dichotomy, brute force over ALL disjoint pairs satisfying only |theta(P)-theta(Q)| <= log X.
P=primes(31); n=len(P); lg=[math.log(p) for p in P]; T=sum(lg); lX=math.log(sum(1/p for p in P)); c=f=0
for s in product((0,1,2),repeat=n):
    a=sum(l for l,t in zip(lg,s) if t==1); b=sum(l for l,t in zip(lg,s) if t==2)
    if abs(a-b)<=lX+1e-12:
        c+=1
        if not(a<=T/3+1e-12 or T-a-b<=T/3+lX+1e-12): f+=1
print(f"C. primes <= 31: {c} balanced pairs, dichotomy failures: {f}")
# D. Unconditional bound: #solutions <= 3*#{S : theta(S) <= theta(y)/3 + log X}.
print("D. log(bound/2^pi(y)); exact Hoeffding and Chernoff forms of the unconditional bound; y/log y for scale")
for e in range(2,9):
    y=10**e; P=primes(y); n=len(P); lg=[math.log(p) for p in P]; T=sum(lg); lX=math.log(sum(1/p for p in P))
    gap=T/6-lX; hoef=math.log(3)-2*max(gap,0)**2/sum(t*t for t in lg)
    def ch(mu):
        lam=mu/math.log(y); return math.log(3)+lam*(T/3+lX)+sum(math.log1p(math.exp(-lam*t)) for t in lg)-n*math.log(2)
    c=min(ch(mu) for mu in ((0.75,) if e>=7 else (0.6,0.7,0.75,0.8,0.9)))
    print(f"   y=1e{e}: pi={n}, Hoeffding {hoef:.4g}, Chernoff {c:.4g}, y/log y={y/math.log(y):.4g}, sqrt(y)/log y={math.sqrt(y)/math.log(y):.4g}")
print("   limit constants: 1/18 =",1/18,"; log2*(1-H2(1/3)) =",math.log(2)-(math.log(3)-2/3*math.log(2)),"; base 3/2^(2/3) =",3/2**(2/3))
