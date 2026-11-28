# Check |K(u,v;q)| <= tau(q) q^{1/2} gcd(u,v,q)^{1/2} for all q<=Q, all u,v mod q (u coprime to q suffices for us; we test all).
import numpy as np, math, sys
Q=int(sys.argv[1]) if len(sys.argv)>1 else 300
def tau(n): return sum(1 for d in range(1,n+1) if n%d==0)
worst=0;worstq=None
for q in range(1,Q+1):
    xs=np.array([x for x in range(q) if math.gcd(x,q)==1])
    xb=np.array([pow(int(x),-1,q) if q>1 else 0 for x in xs])
    u=np.arange(q)[:,None]; 
    # K(u,v) = sum_x e((u xbar + v x)/q) ; compute as matrix: A[u,x]=e(u xbar/q), B[x,v]=e(v x/q)
    A=np.exp(2j*np.pi*np.outer(np.arange(q),xb)/q); B=np.exp(2j*np.pi*np.outer(xs,np.arange(q))/q)
    Ar,Ai=A.real.copy(),A.imag.copy(); Br,Bi=B.real.copy(),B.imag.copy(); K=np.hypot(np.einsum("ux,xv->uv",Ar,Br)-np.einsum("ux,xv->uv",Ai,Bi), np.einsum("ux,xv->uv",Ar,Bi)+np.einsum("ux,xv->uv",Ai,Br))
    g=np.gcd(np.gcd(np.arange(q)[:,None],np.arange(q)[None,:]),q)
    r=(K/(tau(q)*math.sqrt(q)*np.sqrt(g))).max()
    if r>worst: worst=r;worstq=q
    if r>1+1e-9: print("VIOLATION q=",q,"ratio",r)
print("Q=",Q,"max ratio",worst,"at q",worstq)
