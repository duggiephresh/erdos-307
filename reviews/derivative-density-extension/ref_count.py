# Independent referee count of S(X)=#{n<=X: mu^2(n)=mu^2(n')=1}.
# Method differs from full_count.py: chunked trial division by primes <= sqrt(X), leftover cofactor = one big prime.
import numpy as np, sys, math, time
X=int(float(sys.argv[1])); CH=10**7; t0=time.time()
def primes_upto(N):
    s=np.ones(N+1,bool); s[:2]=False
    for i in range(2,math.isqrt(N)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0]
P=primes_upto(math.isqrt(X)+1)
LMAX=2*X  # n' <= n*sum_{p|n}1/p < 2n for n<=1e9? checked below
sq=np.ones(LMAX+1,bool); sq[0]=False
for q in primes_upto(math.isqrt(LMAX)+1): sq[q*q::q*q]=False
checkpoints=[10**k for k in range(5,10) if 10**k<=X]+([3*10**8] if X>=3*10**8 else [])
checkpoints=sorted(set(checkpoints+[X]))
S=0; ell=[2,3,5,7]; cnt_l={l:0 for l in ell}; nsq=0; out=[]; maxratio=0
for A in range(1,X+1,CH):
    B=min(A+CH,X+1); n=np.arange(A,B,dtype=np.int64)
    cof=n.copy(); der=np.zeros_like(n); ok=np.ones(len(n),bool)
    for p in P:
        p=int(p); st=(-A)%p
        idx=np.arange(st,len(n),p)
        if len(idx)==0: continue
        der[idx]+=n[idx]//p; cof[idx]//=p
        bad=idx[cof[idx]%p==0]; ok[bad]=False
    big=cof>1; der[big]+=n[big]//cof[big]
    ok&=(n>=2)
    d=der[ok]; nn=n[ok]
    maxratio=max(maxratio,float((d/nn).max()))
    assert d.max()<=LMAX
    g=sq[d]
    # running totals at checkpoints inside chunk
    for C in checkpoints:
        if A<=C<B:
            sel=nn<=C; out.append((C,S+int(g[sel].sum()),nsq+int(sel.sum()),{l:cnt_l[l]+int((d[sel]%(l*l)==0).sum()) for l in ell}))
    S+=int(g.sum()); nsq+=len(nn)
    for l in ell: cnt_l[l]+=int((d%(l*l)==0).sum())
c=1.0
for l in primes_upto(10**7): c*=1-2/l**2+1/l**3
tail=sum(1.0 for _ in [])  # tail of product beyond 1e7: log c_tail ~ -2*sum_{l>1e7} 1/l^2 ~ -2/(1e7 ln 1e7)
c_t=c*math.exp(-2/(1e7*math.log(1e7)))
print(f"c(l<1e7)={c:.9f}  c with tail est={c_t:.9f}; max n'/n={maxratio:.4f}")
for C,s,ns,cl in out:
    print(f"X={C:.0e} S={s} S/X={s/C:.6f} (S/X-c)logX={(s/C-c_t)*math.log(C):+.4f} sqfree n={ns} " + " ".join(f"P({l}^2|n')={cl[l]/ns:.5f}/{1/(l*(l+1)):.5f}" for l in ell))
print("time",time.time()-t0)
