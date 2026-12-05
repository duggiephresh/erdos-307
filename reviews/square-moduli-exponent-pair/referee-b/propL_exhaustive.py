# Exhaustive over shift classes (c1,c2) mod p, p∤c1c2, lifted by random multiples of p, for several phases incl. adversarial;
# also counts #V_u directly (the curve point count) and compares with 4*D^3.
import numpy as np, random, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
from propL_check import F,Phi_all,fprime_mod_p,fprime_const,Lmax
random.seed(7)
def Vcount(p,A,B,tau,c1,c2):
    adm=[x for x in range(p) if x%p and (x+tau)%p]
    fib={}
    for x in adm: fib.setdefault(fprime_mod_p(p,A,B,tau,x),[]).append(x)
    cnt=[0]*p
    for lam in range(p):
        for x1 in fib.get(lam,[]):
            for x2 in fib.get((lam-c1)%p,[]):
                for x3 in fib.get((lam-c2)%p,[]):
                    for x4 in fib.get((lam-c1-c2)%p,[]):
                        cnt[(-(x1-x2-x3+x4))%p]+=1
    return max(cnt)
for p in [13,17,19,23,29,31]:
    q=p*p
    phases=[(random.randrange(q),random.randrange(q),random.randrange(1,q)) for _ in range(2)]
    a=random.randrange(1,q); phases+=[(a,a,random.randrange(1,q)),(a,-a+p,random.randrange(1,q)),(a,random.randrange(1,q),p)]
    for A,B,tau in phases:
        A%=q;B%=q;tau%=q
        if fprime_const(p,A,B,tau): continue
        Ph=Phi_all(p,F(p,A,B,tau)); worst=0;worstV=0
        for c1 in range(1,p):
            for c2 in range(1,p):
                C1=(c1+p*random.randrange(p))%q; C2=(c2+p*random.randrange(p))%q
                worst=max(worst,Lmax(p,Ph,C1,C2).max()/p)
                if p<=19: worstV=max(worstV,Vcount(p,A,B,tau,c1,c2))
        print(p,(A,B,tau),'max_u,c |L|/p = %.3f'%worst, 'max #V_u =',worstV if p<=19 else 'n/a','(bound 256)')
