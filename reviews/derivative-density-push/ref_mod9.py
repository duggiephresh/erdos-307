# Compare step-1 vs step-2 local statistic at l=3 (mod 9) and l=5 (mod 25), conditioned on l not dividing the base.
import sys, numpy as np
X=int(float(sys.argv[1])); N=2*X+10
s=np.ones(N+1,bool); s[:2]=False
for i in range(2,int(N**.5)+1):
    if s[i]: s[i*i::i]=False
pr=np.nonzero(s)[0]; del s
D=np.zeros(N+1,np.int64); sf=np.ones(N+1,bool); r=int(N**.5)+1
for p in pr[pr<=r]:
    D[p::p]+=np.arange(1,N//p+1,dtype=np.int64); sf[p*p::p*p]=False
big=pr[pr>r]
for j in range(1,N//(r+1)+1):
    q=big[big<=N//j]
    if q.size==0: break
    D[q*j]+=j
n=np.arange(X+1); nsf=sf[:X+1]&(n>1); d1=D[:X+1]
S1=nsf&sf[d1]&(d1>1); d2=D[np.where(S1,d1,0)]
for l in (3,5):
    q=l*l
    a=nsf&(n%l!=0)&(d1>1); b=S1&(d1%l!=0)&(d2>0)
    print(f"X={X:.0e} l={l}: step1 P({q}|n'|n sqf, l!|n)={(d1[a]%q==0).mean():.5f}  step2 P({q}|n''|n,n' sqf, l!|n')={(d2[b]%q==0).mean():.5f}  model {1/q:.5f}")
# split step-2 statistic by history (3|n or not) and by n' mod 3; also mod-3 level
b=S1&(d1%3!=0)&(d2>0)
for name,c in (("3|n",n%3==0),("3!|n",n%3!=0)):
    for r3 in (1,2):
        sel=b&c&(d1%3==r3)
        print(f"  {name}, n'={r3} mod3: share {sel.sum()/b.sum():.3f}  P(3|n'')={(d2[sel]%3==0).mean():.4f} (1/3)  P(9|n'')={(d2[sel]%9==0).mean():.4f} (1/9)")
