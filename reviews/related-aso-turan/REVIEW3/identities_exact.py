# Exact symbolic check of G' and -G'' closed forms by treating q=sqrt(N), r=sqrt(D) as functions (chain rule), then
# reducing q^2->N, r^2->D: result must be identically 0 as a rational function.
import sympy as sp
s,tau,eps=sp.symbols('sigma tau epsilon')
q=sp.Function('q')(s); r=sp.Function('r')(s)
X=1-s; Y=1-tau; Np=X**2+Y**2; Dp=X+Y-2*eps
G=s*q/r
rules={sp.Derivative(q,s):sp.diff(Np,s)/(2*q), sp.Derivative(r,s):sp.diff(Dp,s)/(2*r)}
G1=sp.diff(G,s).subs(rules)
G2=sp.diff(G1,s).subs(rules).subs(rules)
Q=2*X*Dp-Np
cG1=(2*Np*Dp-s*Q)/(2*r**3*q)
SG=4*Np*Dp*Q-s*(4*Np*((Y-2*eps)**2+Y**2)-Q**2)
cG2=SG/(4*q**3*r**5)
Qs,Rs=sp.symbols('Qs Rs',positive=True)
def red(e):
    e=sp.together(e.subs({q:Qs,r:Rs}))
    num=sp.expand(sp.numer(e))
    num=sp.Poly(num,Qs,Rs)
    out=0
    for (i,j),cf in num.terms():
        out+=cf*(Np**(i//2))*Qs**(i%2)*(Dp**(j//2))*Rs**(j%2)
    return sp.simplify(sp.expand(out))
print("G' - closed form (exact):",red(G1-cG1))
print("-G'' - closed form (exact):",red(-G2-cG2))
