# c1 = 0 mod p^2 (full-square shift landing in the s-part): spikes allowed only on u in a bounded set mod p
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
from local_check import *
for p in (7,11,13):
    q=p*p
    for (A,B,tau) in [(1,0,0),(3,5,2),(4,1,p)]:
        tab=phase_tab(p,A,B,tau); Phi=[Phi_sp(p,A,B,tau,tab,y) for y in range(q)]
        worst_gen=0; bad=set(); worst=0
        for c2 in range(1,q,3):
            vals=[abs(L(p,Phi,0,c2,u)) for u in range(q)]
            for u,v in enumerate(vals):
                if v>20*p: bad.add(u%p)
                elif v/p>worst_gen: worst_gen=v/p
            worst=max(worst,max(vals)/p**2)
        print(f"p={p} {(A,B,tau)} c1=0: residues u mod p with |L|>20p: {sorted(bad)}; max|L|/p^2={worst:.2f}; max over other u |L|/p={worst_gen:.2f}")
