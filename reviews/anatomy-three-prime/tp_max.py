"""Step 3: exact max over (S, T in units) of N_d(S,T) = #{(a,b,c) in U_d^3 : a+b+c=S, abc=T}.
Own code. Full enumeration over all S for small d; for prime powers d = l^e uses the exact
scaling symmetry (a,b,c)->(k a,k b,k c), (S,T)->(kS,k^3 T), so S in {0, l^0, ..., l^(e-1)} suffices.
Also checks the reduced-S shortcut against full enumeration where both are run."""
import sys, time
import numpy as np
from math import gcd

def units(d): return np.array([x for x in range(d) if gcd(x,d)==1],dtype=np.int64)

def counts_for_S(d,U,S):
    # returns array over T (0..d-1) of N_d(S,T)
    a=U[:,None]; b=U[None,:]
    c=(S-a-b)%d
    ok=np.isin(c,U)
    T=(a*b%d)*c%d
    return np.bincount(T[ok].ravel(),minlength=d)

def maxN(d,Slist=None):
    U=units(d)
    if Slist is None: Slist=range(d)
    best=(-1,None,None)
    for S in Slist:
        cnt=counts_for_S(d,U,S)
        T=int(np.argmax(cnt)); m=int(cnt[T])
        if m>best[0]: best=(m,S,T)
    return best

def factor(d):
    f={};x=d;p=2
    while p*p<=x:
        while x%p==0: f[p]=f.get(p,0)+1; x//=p
        p+=1
    if x>1: f[x]=f.get(x,0)+1
    return f

def reducedS(d):
    f=factor(d)
    if len(f)!=1: return None
    (l,e),=f.items()
    return [0]+[l**k for k in range(e)]

t0=time.time()
print("# full enumeration, all S, all d <= 125 (d=1 trivial)")
full={}
for d in range(2,126):
    m,S,T=maxN(d)
    full[d]=m
    print(f"d={d:4d} max={m:5d} ratio={m/d:.4f} at S={S} T={T}")
sys.stdout.flush()
print("# check reduced-S shortcut == full for prime powers <=125")
for d in range(2,126):
    R=reducedS(d)
    if R: assert maxN(d,R)[0]==full[d],d
print("ok")
print("# multiplicativity: max_d == prod max over prime powers, d<=125")
badm=[]
for d in range(2,126):
    f=factor(d); pr=1
    for l,e in f.items(): pr*=full[l**e]
    if pr!=full[d]: badm.append((d,full[d],pr))
print("mismatches:",badm)
print("# larger prime powers (reduced S)")
for d in (128,256,512,1024,243,729,2187,343,625,121,1331,169,289,361,529,841):
    m,S,T=maxN(d,reducedS(d))
    print(f"d={d:5d} max={m:6d} ratio={m/d:.4f} at S={S} T={T}"); sys.stdout.flush()
print("# composites direct: 175, 245, 225, 135")
for d in (175,245,225,135):
    m,S,T=maxN(d); print(f"d={d} max={m} ratio={m/d:.4f}")
print("elapsed",round(time.time()-t0,1),"s")
