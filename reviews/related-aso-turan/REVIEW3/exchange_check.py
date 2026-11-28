# Independent: (1) Delta formula vs direct Phi difference; (2) Robin Hood from every vector reaches Turan with every step Delta>0.
import itertools, random
from mpmath import mp, mpf, sqrt
mp.dps=50
def f(x,y): return sqrt(mpf(x*x+y*y)/(x+y-2))
def Phi(s):
    n=sum(s); return sum(s[i]*s[j]*f(n-s[i],n-s[j]) for i in range(len(s)) for j in range(i+1,len(s)) if s[i] and s[j])
def Delta_formula(s,ia,ib):
    n=sum(s); a,b=s[ia],s[ib]
    pair=(a-1)*(b+1)*f(n-a+1,n-b-1)-(a*b*f(n-a,n-b) if b else 0)
    tot=pair; R=n-a-b; Es=[]
    for c,t in enumerate(s):
        if c in (ia,ib) or t==0: continue
        phi=lambda x: x*f(n-x,n-t) if x else mpf(0)
        cr=phi(a-1)+phi(b+1)-phi(a)-phi(b); tot+=t*cr; Es.append((t,R*cr+pair))
    return tot,pair,Es,R
maxerr=0
for _ in range(3000):
    k=random.randint(2,7); s=[random.randint(0,12) for _ in range(k)]
    if sum(s)<3: continue
    ia=max(range(k),key=lambda i:s[i]); ib=min(range(k),key=lambda i:s[i])
    if s[ia]-s[ib]<2: continue
    s2=list(s); s2[ia]-=1; s2[ib]+=1
    d,pair,Es,R=Delta_formula(s,ia,ib)
    maxerr=max(maxerr,abs(d-(Phi(s2)-Phi(s))))
    if R: assert abs(d-sum(t*E for t,E in Es)/R)<mpf(10)**-40
print("max |Delta_formula - direct| over random vectors:",maxerr)
# Robin hood, exhaustive multisets, n<=14, k<=n+2 (k>#nonempty included)
mp.dps=30; minD=None; cnt=0
for n in range(3,15):
    for k in range(2,n+3):
        tur=sorted([n//k+(1 if i<n%k else 0) for i in range(k)])
        PT=Phi(tur)
        for s in itertools.combinations_with_replacement(range(n+1),k):
            if sum(s)!=n: continue
            s=list(s); steps=0
            while max(s)-min(s)>=2:
                ia=s.index(max(s)); ib=s.index(min(s))
                d,_,_,_=Delta_formula(s,ia,ib)
                assert d>0,(n,k,s)
                minD=d if minD is None or d<minD else minD
                s[ia]-=1; s[ib]+=1; steps+=1; assert steps<10*n*n
            assert sorted(s)==tur; cnt+=1
            if sorted(s)!=tur: raise
print("Robin Hood: all",cnt,"start vectors (n<=14, 2<=k<=n+2, zeros allowed) reach Turan; min step Delta =",minD)
