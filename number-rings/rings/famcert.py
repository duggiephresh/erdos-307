# certify a family: polynomials, integrality class, irreducibility of norms over Q, no fixed prime divisor of the product
import sys, io, contextlib
from sympy import Poly, factor_list, symbols, primerange, expand
import family
from ring import Ring
x=family.x
name=sys.argv[1]; mu0=tuple(map(int,sys.argv[2].split(','))); delta=tuple(map(int,sys.argv[3].split(','))); mu1=tuple(map(int,sys.argv[4].split(',')))
P0,Q0={'w':([(-2,-3),(-3,-2),(1,-3)],[(1,2),(0,2),(4,7)]),'i':([(0,-3),(1,-2),(2,-1),(6,5)],[(1,1),(2,7),(6,11)]),
 'm2':([(1,-1),(-1,-1),(5,0),(5,-3)],[(0,1),(3,1),(-3,16)])}[name]
R=Ring(name)
with contextlib.redirect_stdout(io.StringIO()): new=family.run(name,P0,Q0,mu0,delta,0,res_mod=8,mu1=mu1)
for nm,el in zip(['f1','f2','g1','g2'],new): print(nm,'=',el[0],' + (',el[1],')*theta')
# integral classes mod 8
cls=[r for r in range(8) if all(v.subs(x,r).is_integer for el in new for v in el)]
print('integral for x mod 8 in',cls)
for r in cls:
    y=symbols('y')
    Ns=[]
    for el in new:
        a=expand(el[0].subs(x,8*y+r)); b=expand(el[1].subs(x,8*y+r))
        Ns.append(Poly(expand(a*a+R.t*a*b+R.n*b*b),y))
    irr=[len(factor_list(N.as_expr())[1])==1 and factor_list(N.as_expr())[1][0][1]==1 for N in Ns]
    prod=Ns[0]*Ns[1]*Ns[2]*Ns[3]
    fixed=[p for p in primerange(2,prod.degree()+2) if all(prod.eval(v)%p==0 for v in range(p))]
    cont=[N.content() if hasattr(N,'content') else None for N in Ns]
    print(' class',r,'norms irreducible:',irr,'content:',[int(N.content()) for N in Ns],'fixed prime divisors of product:',fixed)
