# Independent exponent arithmetic for Merikoski (6.10)-(6.13) with a general bound
#   S << N^a (d1 d2)^b X^{c delta}   (Lemma 16: a=1/2,b=1/6,c=1/6;  B-process: a=b=2/7)
# Exponents of X are linear forms in (gamma, varpi, delta): vectors (const, g, w, d).
from fractions import Fraction as Fr
def V(c=0,g=0,w=0,d=0): return [Fr(c),Fr(g),Fr(w),Fr(d)]
def add(*xs): return [sum(x[i] for x in xs) for i in range(4)]
def sc(k,x): return [Fr(k)*t for t in x]
N=V(Fr(1,2),-1); M=V(Fr(1,2),1)
R=V(Fr(1,2),-2,-2,-2)       # upper end of (6.2) (Merikoski's convention)
Q=V(0,2,4,3)                # upper end of (6.2)
Rl=V(Fr(1,2),-2,-2,-2); Ql=Q
def constraint(a,b,c):
    W=add(sc(2,M),V(d=-2),sc(-2,R),sc(-2,Q))     # W = M^2 X^-2d /(R^2Q^2)
    U=W; Vv=add(Q,sc(-1,W),V(d=1))                # q0=1 branch: U<=W, V<=X^d Q/W
    L=add(N,sc(-1,R))
    dd=add(R,U,sc(2,Vv),sc(2,Q))                  # d1 d2 <= R U V^2 Q^2
    A=add(sc(a,N),sc(b,dd),V(d=c))                # per-sum bound
    Sig=add(Vv,Q,A)                               # count of (v1,v2,q2,s2) = V*Q (square roots of sizes)
    lhs=add(sc(Fr(1,2),N),sc(Fr(1,2),R),sc(Fr(1,2),U),L,sc(Fr(1,2),Sig))
    rhs=add(M,sc(2,N),sc(-1,Q),sc(Fr(-3,2),R))
    diff=add(lhs,sc(-1,rhs))                      # need diff < 0
    k=-1/diff[0]
    return [float(t*k) for t in diff[1:]]
print('Lemma 16 (a,b,c)=(1/2,1/6,1/6): coeffs of (gamma,varpi,delta) in  ... < 1 :',constraint(Fr(1,2),Fr(1,6),Fr(1,6)))
for c in [Fr(1,6),Fr(1,3),Fr(1,2)]:
    print('B-process (2/7,2/7), S-level delta loss X^{%s delta}:'%c,constraint(Fr(2,7),Fr(2,7),c))
# range condition and secondary term over the family, delta->0
def ratio_min(g,w):
    n=0.5-g; r=0.5-2*w-2*g; q=4*w+2*g; W=2*g-4*w; best=9
    import numpy as np
    for z in np.linspace(0,q,401):      # z = log q0^2
        if z<=q-W: U=W; Vv=q-z-W
        else: U=q-z; Vv=0
        q1=r+U+2*Vv+2*(q-z)               # modulus/b : r^2 u^2 v1^2 v2^2 q2^2 s2^2
        best=min(best,(n-z)/q1)
    return best
for (s,w) in [(1/20.31,1/703.4),(1/19.5,1/1040),(1/19.5,1/4000),((1-80/950)/18,1/950)]:
    print('sigma=%.5f varpi=1/%.0f  min log(N/b)/log q1 = %.4f  (need >= 5/9=0.5556)'%(s,1/w,ratio_min(s,w)),
          ' smallest-gamma end:',round(ratio_min(2*w,w),4))
# secondary term N^{1/2} E[Q1^{1/2}] vs lead A' inside Sigma (q0=1): E[Q1^{1/2}] << 1+(HVQ)^{1/2}/H
for (s,w) in [(1/20.31,1/703.4),((1-80/950)/18,1/950)]:
    import numpy as np
    worst=9
    for g in np.linspace(2*w,s,200):
        n=0.5-g; r=0.5-2*w-2*g; q=4*w+2*g; W=2*g-4*w; Vv=q-W; m=0.5+g; H=r+2*q-m
        lead=2/7*(n+r+W+2*Vv+2*q); sec=n/2+max(0,(Vv+q-H)/2)
        worst=min(worst,lead-sec)
    print('varpi=1/%.0f: min over gamma of [lead - secondary] exponent = %.4f (>0 needed)'%(1/w,worst))
w=1/950; print('at varpi=1/950: sigma_max = (1-80w)/18 =',(1-80*w)/18,' = 1/%.4f'%(18/(1-80*w)))
