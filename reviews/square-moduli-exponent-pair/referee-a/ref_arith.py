# Referee's independent redo of (6.10)-(6.13) with S << N^{2/7} q1^{2/7}  (delta -> 0, exponents of X)
from fractions import Fraction as F
def fam(g,w):
    N=F(1,2)-g; M=1-N; R=F(1,2)-2*w-2*g; Q=4*w+2*g; W=2*M-2*R-2*Q; L=N-R
    return N,M,R,Q,W,L
def excess(a,b,g,w,branch=1):
    """log(Sigma_1-hat bound) - log(target MN^2/(Q R^{3/2})), first (lead) term only.
    branch1: q0=1, U=W, V=Q/W.  Bound = N^{1/2} * #r * #u * #l * [ #(v1,v2,q2,s2) * S ]^{1/2}
    #r=R/2, #u=U/2, #l=L, #(v,q)=V+Q (V=#v1*#v2 etc.), S = N^b (d1 d2)^a, d1d2 <= R U V^2 Q^2."""
    N,M,R,Q,W,L=fam(g,w)
    if branch==1: U=W; V=Q-W
    else: U=W; V=F(0)          # boundary of branch 2 (q0^2=Q/W): U~W? use Merikoski's form below instead
    lhs=N/2+R/2+U/2+L+(V+Q+b*N+a*(R+U+2*V+2*Q))/2
    return lhs-(M+2*N-Q-F(3,2)*R)
def lin(a,b):
    c0=excess(a,b,F(0),F(0)); cg=excess(a,b,F(1),F(0))-c0; cw=excess(a,b,F(0),F(1))-c0
    return cg/(-c0), cw/(-c0)
print("Lemma 16 (a,b)=(1/6,1/2):", lin(F(1,6),F(1,2)), " (expect 19, 90)")
print("B-process (a,b)=(2/7,2/7):     ", lin(F(2,7),F(2,7)))
s=F(100,2031)
cg,cw=lin(F(2,7),F(2,7)); wmax=(1-cg*s)/cw
print("sigma=1/20.31 -> varpi_max = 1/%.2f"%float(1/wmax), " theta=%.6f"%float(F(1,2)+2*wmax), " tau=%.6f"%float((2-(F(1,2)+2*wmax))/(2+F(1,2)+2*wmax)))
# monotone in gamma? excess at gamma in [2w, sigma] for the B-process bound, using min(B-process, PV) when ratio>3/4
w=wmax
worst=None
for i in range(0,201):
    g=2*w+(s-2*w)*F(i,200)
    N,M,R,Q,W,L=fam(g,w)
    lq=R+W+2*(Q-W)+2*Q
    ratio=N/lq
    e_new=excess(F(2,7),F(2,7),g,w)
    e_pv =excess(F(1,2),F(0),g,w)
    e=min(e_new,e_pv) if ratio>=F(3,4) else e_new
    if ratio<F(5,9): print("RANGE FAIL",float(g))
    worst=(e,g,ratio) if worst is None or e>worst[0] else worst
print("max over gamma of excess (should be 0 at gamma=sigma, <0 below): %.5f at gamma=%.5f ratio=%.4f"%(float(worst[0]),float(worst[1]),float(worst[2])))
# branch 2 ratio (W/Q)^{9/7}
N,M,R,Q,W,L=fam(s,w)
print("branch q0^2>Q/W: bracket ratio exponent (9/7)(W-Q) = %.4f (<=0)"%float(F(9,7)*(W-Q)))
# range over q0 (branch1: U=W,V=Q-W-x ; branch2: U=Q-x,V=0), length N-x, modulus R+U+2V+2(Q-x)
mn=None
for i in range(0,401):
    x=Q*F(i,400)
    if x<=Q-W: U=W; V=Q-W-x
    else: U=Q-x; V=F(0)
    r=(N-x)/(R+U+2*V+2*(Q-x)); mn=r if mn is None or r<mn else mn
print("min log(N/b)/log(d1d2/b) over q0: %.4f (need >= 5/9=0.5556, and P0/Q1 removal only raises it since ratio>1/2)"%float(mn))
# secondary term
H=R+2*Q-M; V=Q-W; U=W
lead=F(2,7)*N+F(2,7)*(R+U+2*V+2*Q)+V+Q
thr =M+2*N-Q-F(3,2)*R - (N/2+R/2+U/2+L) ; thr=2*thr   # what the bracket may be
sec_ref=N/2+(V+Q-H)/2+V+Q
sec_crude=N/2+(V+Q)/2+V+Q            # Cauchy-Schwarz: E[(Delta,(ru)^2)]^{1/2} <= (VQ)^{1/2}, other gcds X^eps
sec_triv_rest=sec_ref+(Q)/2           # refined r,u-part, TRIVIAL bound (q2 s2)^{1/2} on q2/s2-part
m2=N-R+F(3,2)*(V+Q)
print("bracket threshold %.4f | lead %.4f | secondary refined %.4f | secondary Cauchy-Schwarz crude %.4f | refined r + trivial q2/s2 %.4f | Merikoski 2nd %.4f"%tuple(float(t) for t in (thr,lead,sec_ref,sec_crude,sec_triv_rest,m2)))
print("H=%.4f r=%.4f u=%.4f q2=%.4f Y=HVQ=%.4f"%tuple(float(t) for t in (H,R/2,U/2,Q/2,H+V+Q)))
print("other constraints at (sigma,varpi_max): 10s+40w=%.4f"%float(10*s+40*w))
