"""Step 3b: larger prime powers, chunked exact enumeration, reduced S (scaling symmetry).
Reports max N, ratio N/l^e, argmax, and v_l(S^3-27T) at the argmax."""
import sys, time
import numpy as np
from math import gcd
def units(d): return np.array([x for x in range(d) if gcd(x,d)==1],dtype=np.int64)
def counts_for_S(d,U,S,chunk=2000):
    isU=np.zeros(d,dtype=bool); isU[U]=True
    tot=np.zeros(d,dtype=np.int64)
    for i in range(0,len(U),chunk):
        a=U[i:i+chunk,None]; b=U[None,:]
        c=(S-a-b)%d
        ok=isU[c]
        T=((a*b)%d*c)%d
        tot+=np.bincount(T[ok],minlength=d)
    return tot
def vl(x,l,e):
    x%=l**e
    if x==0: return e
    k=0
    while x%l==0: x//=l;k+=1
    return k
t0=time.time()
for l,e in [(2,11),(2,12),(3,8),(3,9),(5,5),(5,6),(7,4),(7,5),(11,3),(11,4),(13,3),(13,4),(17,3),(19,3),(23,3),(29,3),(31,3),(37,3),(43,2),(61,2),(67,2),(71,2)]:
    d=l**e; U=units(d)
    best=(-1,0,0)
    for S in [0]+[l**k for k in range(e)]:
        cnt=counts_for_S(d,U,S)
        T=int(np.argmax(cnt))
        if cnt[T]>best[0]: best=(int(cnt[T]),S,T)
    m,S,T=best
    print(f"l={l:3d} e={e} d={d:6d} max={m:7d} ratio={m/d:.4f} S={S} T={T} v(S^3-27T)={vl(S**3-27*T,l,e)} l%3={l%3}  t={time.time()-t0:.0f}s"); sys.stdout.flush()
