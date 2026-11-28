# Numerical checks for Lemma 1 and Lemma 2 of SUBEXP.md (first review).
import random, math
from sympy import factorint, primerange, isprime, randprime
random.seed(307)
def deriv(n):
    if n<=1: return 0
    return sum(e*n//p for p,e in factorint(n).items())
def sqf_deriv(primes):
    N=math.prod(primes); return sum(N//p for p in primes)
# (1) (lM)' == M mod l, any M
bad=0
for _ in range(20000):
    M=random.randint(1,10**8); l=random.choice(list(primerange(2,200)))
    if (deriv(l*M)-M)%l: bad+=1
print("(1) (lM)'=M mod l failures:",bad,"/20000")
# (2) algebraic equivalence: for squarefree b=m*u, a:=b', l | a, l !| b:
#   a == l*b (mod l^2)  <=>  sum p_i^{-1} == l - m'/m (mod l^2)
small=list(primerange(2,3000))
tested=0; mism=0; holds=0
for _ in range(40000):
    ps=random.sample(small,random.randint(3,7)); k=random.randint(1,len(ps)-1)
    mp, up = ps[:len(ps)-k], ps[len(ps)-k:]
    m=math.prod(mp); u=math.prod(up); b=m*u; a=sqf_deriv(ps)
    for l in factorint(a):
        if b%l==0: continue
        L=l*l; tested+=1
        lhs=(a-l*b)%L==0
        mpr=sqf_deriv(mp) if len(mp)>0 else 0
        rhs=(sum(pow(p,-1,L) for p in up) - (l - mpr*pow(m,-1,L)))%L==0
        holds+=lhs
        if lhs!=rhs: mism+=1
print("(2) l|a=b', l!|b cases:",tested," equivalence mismatches:",mism," (cond true in",holds,"cases)")
# (2b) l | a  =>  l !| m, l !| u in a 2-cycle: since gcd(a,b)=1. Check gcd(b,b') can be >1 in general (so
#      the claim really uses coprimality from the cycle, i.e. Lemma 1.1 of WINDOW.md):
g=sum(1 for _ in range(2000) if math.gcd(*(lambda ps:(math.prod(ps),sqf_deriv(ps)))(random.sample(small,4)))>1)
print("(2b) random squarefree b with gcd(b,b')>1:",g,"/2000 (expected 0: squarefree => gcd(b,b')=1)")
# (3) CRT class unique mod d^2, depends only on (m,d): count integer tuples check is Lemma 2 below.
# (4) Lemma 2 sanity: k=3 integer tuples n_i in (P,2P], (n_i,d)=1, sum n_i^{-1} == C mod d^2 vs prod P_i/d^2
def count_tuples(P,d,C):
    D=d*d; inv=[0]*D
    cnt=[0]*D
    for n in range(P+1,2*P+1):
        if math.gcd(n,d)==1: cnt[pow(n,-1,D)]+=1
    # convolution of 3 copies
    c2=[0]*D
    for x in range(D):
        if cnt[x]:
            for y in range(D):
                if cnt[y]: c2[(x+y)%D]+=cnt[x]*cnt[y]
    tot=0
    for x in range(D):
        if c2[x]: tot+=c2[x]*cnt[(C-x)%D]
    return tot
for (P,d) in [(200,6),(300,15),(400,21),(150,35),(500,10)]:
    D=d*d; worst=0
    for C in random.sample([c for c in range(D)],min(D,8)):
        M=count_tuples(P,d,C); worst=max(worst,M/(P**3/D))
    print(f"(4) P={P} d={d}: max M/(P^3/d^2) over 8 classes = {worst:.3f}")
# (5) Parseval claim: sum_c count_c^2 <= P + P^2/d^2 (count_c = #n in (P,2P], (n,d)=1, n^{-1}==c)
for (P,d) in [(1000,6),(1000,35),(5000,77),(200,30),(50,30)]:
    D=d*d; cnt=[0]*D
    for n in range(P+1,2*P+1):
        if math.gcd(n,d)==1: cnt[pow(n,-1,D)]+=1
    s=sum(c*c for c in cnt); print(f"(5) P={P} d={d}: sum count^2={s}  bound P+P^2/d^2={P+P*P/D:.1f}  ok={s<=P+P*P/D}")
