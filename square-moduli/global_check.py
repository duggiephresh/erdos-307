# Toy check of the CRT factorisation of the dual: K(h) = sum_{x mod q1} F(x) e(hx/q1) = sqrt(q1) * prod_p Phi_p(h * inv(q1/p^2) mod p^2)
# with F(x)=e_{q1}(A/x + B/(x+tau)) on (x(x+tau),q1)=1, q1=(p1 p2)^2; and Poisson: S = (N/q1) sum_h psihat(hN/q1) K(h) with a sharp box (finite version).
import cmath, math, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from local_check import e, inv, phase_tab, Phi_sp
ps=(5,7); m=35; q1=m*m; A,B,tau=3,8,4
def F(x):
    if math.gcd(x*(x+tau),m)!=1: return 0
    return e(((A*inv(x,q1)+B*inv(x+tau,q1))%q1)/q1)
Ftab=[F(x) for x in range(q1)]
def K(h): return sum(Ftab[x]*e(h*x/q1) for x in range(q1))
loc={}
for p in ps:
    pp=p*p; t=inv(q1//pp,pp)
    # local phase is t*(A/x+B/(x+tau)) mod p^2 ; local dual Phi_p(y) at y = h*t ... with phase scaled by t:
    tab=phase_tab(p,(A*t)%pp,(B*t)%pp,tau)
    loc[p]=(t,tab)
worst=0
for h in range(0,q1,7):
    prod=1
    for p in ps:
        pp=p*p; t,tab=loc[p]
        prod*=Phi_sp(p,(A*t)%pp,(B*t)%pp,tau,tab,(h*t)%pp)
    worst=max(worst,abs(K(h)-m*prod))
print("max |K(h) - sqrt(q1) prod Phi_p(h t_p)| over sampled h:",worst)
print("max |K(h)|/sqrt(q1):",max(abs(K(h)) for h in range(q1))/m)
