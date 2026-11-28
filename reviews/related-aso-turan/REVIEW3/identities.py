# Independent re-derivation: scaling identity E* = n^{5/2}[(1-a-b)C+P], closed forms of G', -G'', -T', -T''.
import sympy as sp, random
from mpmath import mp, mpf, sqrt, diff
s,tau,eps,m,w=sp.symbols('sigma tau epsilon m w',positive=True)
X=1-s; Y=1-tau; D=X+Y-2*eps; N=X**2+Y**2; Q=2*X*D-N
G=s*sp.sqrt(N/D)
cG1=(2*N*D-s*Q)/(2*D**sp.Rational(3,2)*sp.sqrt(N))
SG=4*N*D*Q-s*(4*N*((Y-2*eps)**2+Y**2)-Q**2)
cG2=SG/(4*N**sp.Rational(3,2)*D**sp.Rational(5,2))
# compare squared-free: multiply out by D^{5/2} N^{3/2}*sqrt(N/D) structure; do it via substitution N=n2^2, D=d2^2 polynomials
r1=sp.simplify(sp.diff(G,s)-cG1); r2=sp.simplify(-sp.diff(G,s,2)-cG2)
print("G' closed form residual:",r1); print("-G'' closed form residual:",r2)
c=(1-m)**2; A=2/(2-2*m-2*eps)
T=(m+w)*(m-w)*sp.sqrt(((1-m-w)**2+(1-m+w)**2)/(2-2*m-2*eps))
cT1=w*sp.sqrt(A)*(3*w**2+2*c-m**2)/sp.sqrt(c+w**2)
cT2=sp.sqrt(A)*(6*w**4+9*c*w**2+c*(2*c-m**2))/(c+w**2)**sp.Rational(3,2)
print("-T' residual:",sp.simplify(-sp.diff(T,w)-cT1)); print("-T'' residual:",sp.simplify(-sp.diff(T,w,2)-cT2))
# high-precision numeric check of closed forms at random points (in case simplify is inconclusive)
mp.dps=50
fG=sp.lambdify((s,tau,eps),G,'mpmath'); fG1=sp.lambdify((s,tau,eps),cG1,'mpmath'); fG2=sp.lambdify((s,tau,eps),cG2,'mpmath')
fT=sp.lambdify((w,m,eps),T,'mpmath'); fT1=sp.lambdify((w,m,eps),cT1,'mpmath'); fT2=sp.lambdify((w,m,eps),cT2,'mpmath')
mx=0
for _ in range(200):
    sv=mpf(random.random())*0.9; tv=mpf(random.random())*(1-sv); ev=mpf(random.random())/16
    mx=max(mx,abs(diff(lambda x:fG(x,tv,ev),sv)-fG1(sv,tv,ev)),abs(-diff(lambda x:fG(x,tv,ev),sv,2)-fG2(sv,tv,ev)))
    mv=mpf(random.random())/2; wv=mpf(random.random())*mv
    mx=max(mx,abs(-diff(lambda x:fT(x,mv,ev),wv)-fT1(wv,mv,ev)),abs(-diff(lambda x:fT(x,mv,ev),wv,2)-fT2(wv,mv,ev)))
print("max numeric residual of 4 closed forms (200 pts, 50 dps):",mp.nstr(mx,5))
# scaling identity
def f(x,y): return sqrt(mpf(x*x+y*y)/(x+y-2))
mx=0
for _ in range(300):
    n=random.randint(3,3000); b=random.randint(0,max(0,(n-3)//2)); 
    if n-2*b-1<2: continue
    a=random.randint(b+2,n-b-1); t=random.randint(1,n-a-b)
    phi=lambda x: x*f(n-x,n-t) if x else mpf(0)
    E=(n-a-b)*(phi(a-1)+phi(b+1)-phi(a)-phi(b))+(a-1)*(b+1)*f(n-a+1,n-b-1)-(a*b*f(n-a,n-b) if b else 0)
    e=mpf(1)/n; al=a*e; be=b*e; tv=t*e; mm=(al+be)/2; d0=(al-be)/2-e
    Gf=lambda x: fG(x,tv,e)
    C=Gf(al-e)+Gf(be+e)-Gf(al)-Gf(be); P=fT(d0,mm,e)-fT(d0+e,mm,e)
    mx=max(mx,abs(E-mpf(n)**2.5*((1-al-be)*C+P))/abs(E))
print("max rel residual of scaling identity E*=n^5/2[(1-a-b)C+P]:",mp.nstr(mx,5))
