#!/usr/bin/env python3
"""Check check of B1 Lemma 1' line count: Lambda={(s,t): s=Ct mod q} has index q for every C; for v in Lambda,
l_v(w)=tau*s_w - sigma*t_w lies in qZ for all w in Lambda; points (n1+n2, n1n2) of solutions lie on
<= 1+(2|tau|X1+|sigma|X1X2)/q lines.  Also: v/gcd(v) need NOT lie in Lambda (the earlier replay's error)."""
import math, itertools, sys
out=[]
def say(*a):
    s=" ".join(map(str,a)); print(s); out.append(s)
bad_det=bad_lines=0; prim_out=0; cases=0
for q in range(2,41):
    for C in range(q):
        g=math.gcd(C,q); qp=q//g
        # all short lattice vectors
        vecs=[(sg,tu) for sg in range(-2*q,2*q+1) for tu in range(-q,q+1) if (sg,tu)!=(0,0) and (sg-C*tu)%q==0]
        for (sg,tu) in vecs[::7]:
            # det check against a basis (q,0),(C,1)
            if (tu*q-sg*0)%q or (tu*C-sg*1)%q: bad_det+=1
            h=math.gcd(sg,tu)
            if h>1 and ((sg//h)-C*(tu//h))%q!=0: prim_out+=1
        for X1 in (5,13,30):
            for X2 in (1,3,X1):
                if X2>X1: continue
                pts={(n1+n2,n1*n2) for n1 in range(1,X1+1) for n2 in range(1,X2+1) if (C*n1*n2-n1-n2)%q==0}
                # Minkowski-type choice as in B1 regime 1 / 2
                T0=math.sqrt(q*X2/2)
                if T0>=qp: T0=qp-0.5
                S0=q/T0
                cand=[(sg,tu) for (sg,tu) in vecs if abs(sg)<=S0 and abs(tu)<=T0]
                if not cand: continue
                sg,tu=cand[0]; cases+=1
                lines={tu*s-sg*t for (s,t) in pts}
                if any(c%q for c in lines): bad_det+=1
                if len(lines)>1+(2*abs(tu)*X1+abs(sg)*X1*X2)/q+1e-9: bad_lines+=1
say("q<=40, all C: det(v,w) in qZ violations:",bad_det,"; line-count violations:",bad_lines,"over",cases,"cases")
say("non-primitive v in Lambda whose v/gcd is NOT in Lambda (sampled):",prim_out,"(so dividing by gcd is invalid, as B1 says)")
open(__file__.replace('.py','.out'),'w').write("\n".join(out)+"\n")
