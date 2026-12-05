# Arithmetic for the B-process Type II constraint (delta -> 0). Exponents are logs base X.
from fractions import Fraction as F
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
from typeII import linear   # the bookkeeping in typeII.py (redoes (6.11)-(6.13) with S << N^b q^a)

print("== constraint from S << N^b q^a ==")
for name,(a,b) in {"Lemma16 (a,b)=(1/6,1/2)":(F(1,6),F(1,2)),"BA2B (a,b)=(2/7,2/7)":(F(2,7),F(2,7))}.items():
    c0,cg,cw=linear(a,b); print(f"  {name}: {cg/(-c0)}*g + {cw/(-c0)}*w < 1")

# 1) the pair exponent: optimise S << N/m + N^{1/2} rho + N^{1/4} q^{1/4}(r2^{1/2}+s^{1/4}) + q^{1/2} s^{-1/4}
#    over rho*r2*s = q^{1/2} (exponents relative to q; N = q^nu); check closed form and range [5/9,3/4]
def best(nu, steps=400):
    # brute-force grid over log rho, log r2 (s determined); returns min max-exponent and argmin
    bestv=None
    for i in range(steps+1):
        lr=F(i,2*steps)               # log rho in [0,1/2]
        for j in range(steps+1-i):
            l2=F(j,2*steps); ls=F(1,2)-lr-l2
            if ls<0: continue
            H=1-nu
            if 2*lr>H or 2*l2>H: continue   # shifts must fit in the dual length
            terms=[nu-F(1,2), nu/2+lr, nu/4+F(1,4)+l2/2, nu/4+F(1,4)+ls/4, F(1,2)-ls/4]
            v=max(terms)
            if bestv is None or v<bestv[0]: bestv=(v,lr,l2,ls)
    return bestv
print("== optimisation check (q-exponent of the bound; closed form 2/7*(1+nu) on [5/9,3/4]) ==")
for nu in (F(5,9),F(3,5),F(5,8),F(2,3),F(7,10),F(3,4)):
    v,lr,l2,ls=best(nu,200)
    print(f"  nu={nu}: grid min={float(v):.4f}  closed={float(F(2,7)*(1+nu)):.4f}  Lemma16={float(nu/2+F(1,6)):.4f}  PV=0.5   (rho,r2,s)=({float(lr):.3f},{float(l2):.3f},{float(ls):.3f})")

# 2) the application: ratio log(N/q0^2)/log(q1) over the family must be >= 5/9 (>3/4 is fine: PV is then below the pair bound)
def fam(g,w):
    M=F(1,2)+g; N=F(1,2)-g; R=F(1,2)-2*w-2*g; Q=4*w+2*g; W=2*M-2*R-2*Q
    return M,N,R,Q,W
print("== range check in Merikoski's family (q0^2 = X^k) ==")
for s in (F(100,2031),F(1,20),F(2,39)):
    for wd in (703,800,1000):
        w=F(1,wd); M,N,R,Q,W=fam(s,w)
        worst=None
        for t in range(0,101):
            k=Q*t/100
            if k<=Q-W:   # branch q0^2 <= Q/W : U ~ W, V ~ Q/(q0^2 W)
                U=W; V=Q-k-W
            else:        # branch q0^2 > Q/W : U ~ Q/q0^2, V ~ 1
                U=Q-k; V=F(0)
            logq1 = R + k + U + 2*V + 2*(Q-k) - k     # d1 d2 / b with d1=r^2 q0^2 u^2 v^4, d2=(Q/q0^2)^2, b=q0^2
            ratio=(N-k)/logq1
            worst=ratio if worst is None or ratio<worst else worst
        print(f"  sigma=1/{float(1/s):.2f} w=1/{wd}: min ratio log(N/b)/log q1 = {float(worst):.4f}  (need >= 5/9 = 0.5556)")

# 3) secondary term N^{1/2} Q1^{1/2}: crude average of Q1^{1/2} over the h-family is <= X^{(VQ/H)/2};
#    compare its contribution with the lead term inside Sigma(r,u,q0,l,b1,b2) at q0=1
print("== secondary term vs lead term (q0=1, exponents) ==")
for s in (F(100,2031),F(1,20)):
    w=F(1,703); M,N,R,Q,W=fam(s,w); U=W; V=Q-W
    H=R+2*Q-M
    lead = F(2,7)*N + F(2,7)*(R+U+2*V+2*Q) + V + Q        # N^{2/7}(d1d2)^{2/7} * #(v1,v2,q2,s2)
    sec  = F(1,2)*N + (V+Q-H)/2 + V + Q                    # N^{1/2} * crude avg Q1^{1/2} * #(...)
    m2   = N - R + F(3,2)*V + F(3,2)*Q                     # Merikoski's 2nd term N V^{3/2}Q^{3/2}/R (unchanged)
    print(f"  sigma=1/{float(1/s):.2f}: lead {float(lead):.4f}  secondary {float(sec):.4f}  Merikoski-2nd {float(m2):.4f}")

print("== B-process varpi_max(sigma) = (1-18 sigma)/80 ; theta = 1/2+2 varpi ; tau=(2-theta)/(2+theta) ==")
def show(s,w,tag):
    th=F(1,2)+2*w; tau=(2-th)/(2+th)
    print(f"  {tag}: sigma=1/{float(1/s):.3f} varpi=1/{float(1/w):.1f} theta={float(th):.6f} tau={float(tau):.6f}")
show(F(100,2031),F(1,1400),"Li (current)  ")
show(F(100,2031),(1-19*F(100,2031))/90,"old max at Li's sigma")
for s in (F(100,2031),F(1,20),F(1,19.5) if False else F(2,39),F(1,19),F(1,18.5) if False else F(2,37)):
    show(s,(1-18*s)/80,"B-process max       ")
print("== sigma allowed by the B-process constraint for given varpi: sigma < (1-80 varpi)/18 ==")
for wd in (1400,1200,1000,900,800,703):
    w=F(1,wd); print(f"  varpi=1/{wd}: sigma < 1/{float(18/(1-80*w)):.3f}   (old: 1/{float(19/(1-90*w)):.3f})")
