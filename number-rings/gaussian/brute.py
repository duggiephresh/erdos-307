import sys, itertools
from fractions import Fraction as F
from ring import Ring
rn=sys.argv[1]; B=int(sys.argv[2]); K=int(sys.argv[3]); mode=sys.argv[4]
R=Ring(rn); pool=R.primes(B)
def inv(x):
    N=R.norm(x); c=R.conj(x); return (F(c[0],N),F(c[1],N))
vals={}
for k in range(1,K+1):
  for S in itertools.combinations(range(len(pool)),k):
    for ch in (itertools.product(R.units,repeat=k) if mode=='a' else [[(1,0)]*k]):
        a=b=F(0)
        for i,u in zip(S,ch):
            r=inv(R.mul(pool[i],u)); a+=r[0]; b+=r[1]
        vals.setdefault((a,b),[]).append((S,ch))
print(len(vals),'distinct sums')
hits=0
for (a,b),L in vals.items():
    if a==0 and b==0: continue
    # 1/(a+bw): 
    N=(a*a+b*b) if rn=='i' else (a*a-a*b+b*b)
    c=(a,b) if False else None
    # inverse = conj/N
    cj=(a,-b) if rn=='i' else (a-b,-b)
    t=(cj[0]/N,cj[1]/N)
    if t in vals:
        for S1,_ in L:
            for S2,_ in vals[t]:
                if not set(S1)&set(S2): hits+=1; print('HIT',S1,S2)
print('brute hits',hits)
