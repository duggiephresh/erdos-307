from fractions import Fraction as F
# exponents in X; delta->0. S <<  N^b q^a  replaces Lemma 16 lead term N^{1/2} q^{1/6}
def T1_minus_target(a,b,g,w):
    M=F(1,2)+g; N=F(1,2)-g; R=F(1,2)-2*w-2*g; Q=4*w+2*g; L=N-R; W=2*M-2*R-2*Q
    T1=(1+b)/2*N+(1+a)/2*R+L+(1+2*a)*Q-a/2*W
    tgt=M+2*N-Q-F(3,2)*R
    return T1-tgt
def linear(a,b):
    c0=T1_minus_target(a,b,F(0),F(0)); cg=T1_minus_target(a,b,F(1),F(0))-c0; cw=T1_minus_target(a,b,F(0),F(1))-c0
    return c0,cg,cw
for name,(a,b) in {"Lemma16 (1/6,2/3)":(F(1,6),F(1,2)),"pair (2/7,4/7)":(F(2,7),F(2,7)),"PV":(F(1,2),F(0)),"(1/14,11/14)":(F(1,14),F(10,14))}.items():
    c0,cg,cw=linear(a,b)
    # constraint c0+cg*g+cw*w<0 ; normalise
    print(name, "const",c0,"coef g",cg,"coef w",cw, " => %s*g + %s*w < 1"%(cg/(-c0),cw/(-c0)))
    s=1/20.31
    print("   w_max at sigma=1/20.31:", (1-float(cg/(-c0))*s)/float(cw/(-c0)))
