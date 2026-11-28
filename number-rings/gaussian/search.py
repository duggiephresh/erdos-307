# usage: search.py ring(i|w) mode(a|b) normbound K  [noinert]
import sys, itertools, time
from math import gcd
from sympy import primerange, factorint
from ring import Ring
rn,mode,B,K=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
noin=len(sys.argv)>5
R=Ring(rn); mul=R.mul; norm=R.norm
pool=R.primes(B,allow_inert=not noin)
PB=10**4  # P-side primes: norm <= PB
PRIM=1
for p in primerange(2,PB+1): PRIM*=p
fixedP={}
def classes_dividing(n,t):
    """Gaussian primes (canonical reps) dividing n, with squarefree check. returns list or None."""
    # smooth test on rational primes of t
    r=t; g=gcd(r,PRIM); g0=g
    while g>1:
        r//=g; g=gcd(r,g)
    if r!=1: return None
    res=[]; prod=(1,0)
    for p in sorted(factorint(g0)):
        for x in above(p):
            if R.divexact(n,x) is not None:
                res.append(R.canon(x)); prod=mul(prod,x)
        if len(res)>MAXP: return None
    if norm(prod)!=t: return None
    return res
cache={}
MAXP=7
abovec={}
def above(p):
    if p in abovec: return abovec[p]
    out=[];seen=set();m=int(p**.5)+2
    for a in range(0,m+1):
        for b in range(-m,m+1):
            x=(a,b);N=norm(x)
            if (N==p or (N==p*p and b==0 and a==p)) and R.is_prime(x):
                k=R.assoc_key(x)
                if k not in seen: seen.add(k);out.append(x)
    abovec[p]=out;return out

def cl(n,t):
    return classes_dividing(n,t)
def num_den(es):
    n,M=(0,0),(1,0)
    for e in es:
        n=mul(n,e); n=(n[0]+M[0],n[1]+M[1]); M=mul(M,e)
    return n,M
hits=[]; stats={'Q':0,'smooth':0}
def check(Qes,n,M):
    t=norm(n)
    if t<2: return
    Pc=cl(n,t)
    if Pc is None: return
    stats['smooth']+=1
    Qk={R.assoc_key(e) for e in Qes}
    if any(R.assoc_key(p) in Qk for p in Pc): return
    if mode=='b' and False: pass
    if mode=='a':
        us=R.units
        for ch in itertools.product(us,repeat=len(Pc)-1):
            es=[Pc[0]]+[mul(u,p) for u,p in zip(ch,Pc[1:])]
            nP,MP=num_den(es)
            # need nP*n == MP*M up to... exact equality; global unit on P absorbed by trying all
            lhs=mul(nP,n); rhs=mul(MP,M)
            for u in us:
                if mul(lhs,u)==rhs:
                    ui=[v for v in us if mul(u,v)==(1,0)][0]
                    hits.append((list(Qes),[mul(ui,e) for e in es])); report(hits[-1])
    else:
        nP,MP=num_den(Pc)
        if mul(nP,n)==mul(MP,M):
            hits.append((list(Qes),Pc)); report(hits[-1])
def report(h):
    Q,P=h
    # exact verify with Fractions
    from fractions import Fraction as F
    def S(es):
        re=im=F(0)
        for e in es:
            N=norm(e); c=R.conj(e); re+=F(c[0],N); im+=F(c[1],N)
        return re,im
    a=S(P); b=S(Q)
    if rn=='i': prod=(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    else: prod=(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
    print('HIT',rn,mode,'Q=',Q,'P=',P,'verified',prod==(1,0),flush=True)
t0=time.time()
def dfs(start,es,n,M,k):
    if es:
        stats['Q']+=1
        check(es,n,M)
    if k==K: return
    for i in range(start,len(pool)):
        p=pool[i]
        us=R.units if (mode=='a' and es) else [(1,0)]
        for u in us:
            e=mul(u,p)
            nn=mul(n,e); nn=(nn[0]+M[0],nn[1]+M[1]); MM=mul(M,e)
            dfs(i+1,es+[e],nn,MM,k+1)
dfs(0,[],(0,0),(1,0),0)
print('done',rn,mode,B,K,'pool',len(pool),stats,'hits',len(hits),'secs',round(time.time()-t0),flush=True)
