import sys, time
from sympy import primerange
Pmax=int(sys.argv[1]); cap=float(sys.argv[2])
sq = len(sys.argv)>3 and sys.argv[3]=="sq"
P=list(primerange(2,Pmax+1)); n=len(P)
L=1
for p in P: L*=p
U=L*L  # unit area
# per level lists
lev=[]
for i,M in enumerate(P):
    lst=[]
    for mask in range(1<<i):
        s=0; a=0
        for j in range(i):
            if mask>>j&1:
                s+=pow(P[j],-1,M); a+=U//(P[j]*M)
        if s%M==0: lst.append((a,mask))
    if sq and True:
        # square {M,M} adds area U/M^2 ; condition: M*? 1/M^2 term has M^2 denominators -> handle: skip squares (handled separately)
        pass
    lst.sort()
    lev.append(lst)
# maxsum[k]: total area of all pairs among first k primes
ms=[0]*(n+1)
for k in range(1,n+1):
    ms[k]=ms[k-1]+sum(U//(P[j]*P[k-1]) for j in range(k-1))
sols=[]; nodes=0; t0=time.time(); stop=False
def dfs(i,R,ch):
    global nodes,stop
    nodes+=1
    if nodes%200000==0 and time.time()-t0>cap: stop=True
    if stop: return
    if i<0:
        if R==0: sols.append(list(ch))
        return
    if R>ms[i+1]: return
    for a,mask in lev[i]:
        if a>R: break
        if R-a>ms[i]: continue
        ch.append((P[i],mask)); dfs(i-1,R-a,ch); ch.pop()
dfs(n-1,U,[])
print("Pmax",Pmax,"primes",n,"sols",len(sols),"nodes",nodes,"complete",not stop,"time",round(time.time()-t0,1))
for s in sols[:5]:
    print([(M,[P[j] for j in range(P.index(M)) if mask>>j&1]) for M,mask in s if mask])
