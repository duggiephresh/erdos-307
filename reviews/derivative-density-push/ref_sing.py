# Mean of singular series S(m) over squarefree m <= M (natural and 1/m-weighted); 2-adic lemma check.
import numpy as np, math, sys
M=int(float(sys.argv[1])); N=4*M
spf=np.zeros(N+1,np.int64)
for i in range(2,int(N**.5)+1):
    if spf[i]==0:
        idx=np.arange(i*i,N+1,i); sel=spf[idx]==0; spf[idx[sel]]=i
z=np.nonzero(spf==0)[0]; spf[z]=z
def fac(k):
    s=set()
    while k>1:
        p=int(spf[k]); s.add(p); k//=p
    return s
C2=0.6601618158468696
tot=0; cnt=0; wt=0; wsum=0
lemma_bad=0; lemma_n=0
loc={2:0,3:0,5:0,7:0}
cps=[10**4,10**5,10**6,3*10**6,10**12]
for m in range(1,M+1):
    f=fac(m)
    if m>1 and len(f)!=sum(1 for _ in range(0)) and False: pass
    # squarefree test
    k=m; sqf=True
    for p in f:
        if (m//p)%p==0: sqf=False;break
    if not sqf: continue
    mp=sum(m//p for p in f) if m>1 else 0
    if m==1: mp=0
    g=f|(fac(mp) if mp>1 else set())
    if m==1: g=set()  # m=1: n=p prime, n'=1; excluded anyway
    if 2 in g:
        S=2*C2
        for l in g:
            if l>2: S*=(l-1)/(l-2)
    else: S=0.0
    if m==1: continue
    for l in (2,3,5,7): loc[l]+= (l in g)
    tot+=S; cnt+=1; wt+=S/m; wsum+=1/m
    if m%2==1 and m<200000:
        k=len(f); pred=(k+2*(k%2==0 and m%4==3))%4
        lemma_n+=1; lemma_bad+= (mp%4)!=pred
    if m>=cps[0]:
        cps.pop(0); print(f"M={m} mean S over sqfree m: {tot/cnt:.4f}  1/m-weighted: {wt/wsum:.4f}  zeta(2)={math.pi**2/6:.4f}",flush=True)
print(f"END M={M}: mean {tot/cnt:.4f} weighted {wt/wsum:.4f}; P(l|mm') ", {l:round(loc[l]/cnt,4) for l in loc}, "pred", {l:round(2/(l+1),4) for l in loc})
print("2-adic lemma: odd sqfree n<2e5 checked",lemma_n,"failures",lemma_bad)
