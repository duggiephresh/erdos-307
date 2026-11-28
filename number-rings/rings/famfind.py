# find (mu1, mu0, delta) families with integral elements on some class of x and no fixed prime divisor of norms
import sys, io, contextlib, itertools
from math import gcd
from sympy import Poly, isprime
import family
from ring import Ring, check
x=family.x
name=sys.argv[1]
P0,Q0={'w':([(-2,-3),(-3,-2),(1,-3)],[(1,2),(0,2),(4,7)]),'i':([(0,-3),(1,-2),(2,-1),(6,5)],[(1,1),(2,7),(6,11)]),
 'm2':([(1,-1),(-1,-1),(5,0),(5,-3)],[(0,1),(3,1),(-3,16)])}[name]
R=Ring(name); out=[]
for mu0 in [(1,0),(0,1),(1,1),(2,0),(0,2),(2,1),(1,2),(4,0)]:
  for mu1 in itertools.product(range(-2,3),repeat=2):
    for d in R.units:
      with contextlib.redirect_stdout(io.StringIO()): new=family.run(name,P0,Q0,mu0,d,0,res_mod=8,mu1=mu1)
      if new is None: continue
      co=[([int(c) for c in Poly(8*el[0],x).all_coeffs()],[int(c) for c in Poly(8*el[1],x).all_coeffs()]) for el in new]
      def ev(c,v):
        r=0
        for a in c: r=r*v+a
        return r
      for r in range(8):
        vals=[]
        okint=True
        for xv in range(r,r+8*60,8):
          els=[]
          for ca,cb in co:
            a,b=ev(ca,xv),ev(cb,xv)
            if a%8 or b%8: okint=False;break
            els.append((a//8,b//8))
          if not okint: break
          vals.append([R.N(e) for e in els])
        if not okint: continue
        g=[0]*4
        for v in vals:
          g=[gcd(g[i],v[i]) for i in range(4)]
        if all(gi==1 for gi in g):
          out.append((mu0,mu1,d,r)); print('FAMILY',mu0,mu1,d,'x=%d mod 8'%r,flush=True)
print('found',len(out))
