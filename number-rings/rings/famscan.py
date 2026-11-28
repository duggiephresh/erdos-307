# fast scan of one family: integer-coefficient evaluation, then full exact check of hits
import sys, time
from sympy import Poly, isprime, symbols
from ring import Ring, check
import family
x = family.x
name=sys.argv[1]; mu0=tuple(map(int,sys.argv[2].split(','))); delta=tuple(map(int,sys.argv[3].split(','))); X=int(sys.argv[4]); maxh=int(sys.argv[5]); mu1=tuple(map(int,sys.argv[6].split(',')))
P0,Q0={'w':([(-2,-3),(-3,-2),(1,-3)],[(1,2),(0,2),(4,7)]),'i':([(0,-3),(1,-2),(2,-1),(6,5)],[(1,1),(2,7),(6,11)])}[name]
R=Ring(name)
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): new=family.run(name,P0,Q0,mu0,delta,0,mu1=mu1)
co=[]
for el in new:
    pa=Poly(8*el[0],x); pb=Poly(8*el[1],x)
    co.append(([int(c) for c in pa.all_coeffs()],[int(c) for c in pb.all_coeffs()]))
def ev(c,v):
    r=0
    for a in c: r=r*v+a
    return r
t0=time.time(); hits=[]; cnt=0
for xv in range(0,X):
  for s in ((xv,-xv) if xv else (0,)):
    cnt+=1; ok=True; els=[]
    for ca,cb in co:
        a=ev(ca,s); b=ev(cb,s)
        if a%8 or b%8: ok=False;break
        e=(a//8,b//8); els.append(e)
        if not isprime(R.N(e)): ok=False;break
    if ok:
        v=check(R,P0+els[:2],Q0+els[2:]); hits.append((s,v))
        print('HIT x=%d verified=%s new=%s'%(s,v,els),flush=True)
        if len(hits)>=maxh: break
  if len(hits)>=maxh: break
print('DONE',name,mu0,delta,'xs',cnt,'hits',len(hits),'secs',round(time.time()-t0))
