import numpy as np, random, json
from part2 import *
rng = random.Random(5); m=20
for t in range(5):
    pool = rng.sample(PR[:50], 2*m); rng.shuffle(pool); U,V = pool[:m],pool[m:]
    r0=0.5
    best,f,N,cnt,W = trial(U,V,r0)
    # random sampling: 2e6 random subsets pairs
    nr=2_000_000
    iu=np.array([1.0/p for p in U]); iv=np.array([1.0/p for p in V])
    mu=rng.getrandbits(1)  # unused
    Mu=np.random.default_rng(t).integers(0,2,(nr,m)).astype(float); Mv=np.random.default_rng(t+99).integers(0,2,(nr,m)).astype(float)
    gaps=np.abs((Mu@iu)*(Mv@iv)-r0); rbest=gaps.min()
    # greedy/local search from the best random: flip single bits (1-flip, 2-flip) until no improvement
    a=Mu[gaps.argmin()].copy(); b=Mv[gaps.argmin()].copy(); cur=rbest
    imp=True
    while imp:
        imp=False
        for side in (0,1):
            vec=a if side==0 else b
            for i in range(m):
                vec[i]=1-vec[i]; g=abs((a@iu)*(b@iv)-r0)
                if g<cur: cur=g; imp=True
                else: vec[i]=1-vec[i]
    print(json.dumps(dict(pool=t,exact_best=best,random2e6_best=rbest,local_after_random=cur,N=N,Nf=N*f,pred_random_best=1/(2*(f/N)*nr),pred_exact=1/(2*f))))
