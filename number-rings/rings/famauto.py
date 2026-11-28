# for a ring: try families mu = mu1 + mu0*x, delta unit; certify (integral class, irreducible norms, no fixed prime of product); scan
import sys, io, contextlib, itertools, time
from sympy import Poly, factor_list, primerange, isprime, expand, symbols
import family
from ring import Ring, check
x=family.x
name=sys.argv[1]; X=int(sys.argv[2]); want=int(sys.argv[3]); dmode=sys.argv[4] if len(sys.argv)>4 else 'unit'
P0,Q0={'w':([(-2,-3),(-3,-2),(1,-3)],[(1,2),(0,2),(4,7)]),'i':([(0,-3),(1,-2),(2,-1),(6,5)],[(1,1),(2,7),(6,11)]),
 'm2':([(1,-1),(-1,-1),(5,0),(5,-3)],[(0,1),(3,1),(-3,16)]),'d11':([(0,1),(1,1),(-1,2),(2,3)],[(1,-1),(7,1),(1,-5)]),
 'd7':([(0,1),(103,-88)],[(1,-1),(1,-2),(3,-2),(11,-4)])}[name]
R=Ring(name); found=0; t0=time.time()
for mu0 in [(1,0),(0,1),(1,1),(2,0),(2,1)]:
  for mu1 in itertools.product(range(-2,3),repeat=2):
    for d in R.units:
      with contextlib.redirect_stdout(io.StringIO()): new=family.run(name,P0,Q0,mu0,d,0,res_mod=8,mu1=mu1,dmode=dmode)
      if new is None: continue
      co=[([int(c) for c in Poly(8*el[0],x).all_coeffs()],[int(c) for c in Poly(8*el[1],x).all_coeffs()]) for el in new]
      def ev(c,v):
        r=0
        for a in c: r=r*v+a
        return r
      def els_at(v):
        out=[]
        for ca,cb in co:
          a,b=ev(ca,v),ev(cb,v)
          if a%8 or b%8: return None
          out.append((a//8,b//8))
        return out
      cls=[r for r in range(8) if els_at(r) is not None and els_at(r+8) is not None]
      if not cls: continue
      hits=[]
      for xv in range(1,X):
        for s in (xv,-xv):
          if s%8 not in cls: continue
          e=els_at(s)
          if all(isprime(R.N(v)) for v in e):
            hits.append((s,e,check(R,P0+e[:2],Q0+e[2:])))
        if len(hits)>=2: break
      if hits:
        # certify the class of the first hit
        r=hits[0][0]%8; y=symbols('y'); Ns=[]
        for el in new:
          a=expand(el[0].subs(x,8*y+r)); b=expand(el[1].subs(x,8*y+r)); Ns.append(Poly(expand(a*a+R.t*a*b+R.n*b*b),y))
        irr=all(len(factor_list(N.as_expr())[1])==1 and factor_list(N.as_expr())[1][0][1]==1 for N in Ns)
        pr=Ns[0]*Ns[1]*Ns[2]*Ns[3]
        fixed=[p for p in primerange(2,pr.degree()+2) if all(pr.eval(v)%p==0 for v in range(p))]
        print('FAMILY',name,'dmode',dmode,'mu0',mu0,'mu1',mu1,'delta',d,'class x=%d mod 8'%r,'irreducible',irr,'fixed primes',fixed)
        for el,nm in zip(new,['f1','f2','g1','g2']): print('  ',nm,el)
        for h in hits: print('  HIT x=%d verified=%s new=%s'%h)
        found+=1
        if found>=want: print('secs',round(time.time()-t0)); sys.exit()
print('secs',round(time.time()-t0),'found',found)
