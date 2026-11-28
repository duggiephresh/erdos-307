from ring import Ring
from extend import base_data, divisors
R=Ring('w'); P0=[(-2,-3),(-3,-2),(1,-3)]; Q0=[(1,2),(0,2),(4,7)]
cP,cQ,eps0=base_data(R,P0,Q0)
e2=R.mul(eps0,eps0); eta=next(u for u in R.units if R.mul(e2,u)==(-1,0))
cP2,cQ2=R.mul(cP,cP),R.mul(cQ,cQ)
ok=bad=0
for mu in [(a,b) for a in range(-4,5) for b in range(-4,5) if (a,b)!=(0,0)]:
  T=R.add(R.sub(R.mul(R.mul(eta,eta),R.mul(R.mul(cP2,cP2),R.mul(mu,mu))),R.mul(R.mul(cQ2,cQ2),R.mul(mu,mu))),R.mul((4,0),R.prod([eps0,eta,cP,cQ,mu])))
  for d in divisors(R,T):
    e=R.divexact(T,d); w=R.divexact(R.sub(e,d),(2,0)); z=R.divexact(R.add(e,d),(2,0))
    if w is None or z is None: continue
    f1=R.divexact(R.add(w,R.mul(cQ2,mu)),(2,0))
    if f1 is None: continue
    f2=R.sub(R.mul(cQ2,mu),f1); s=R.mul(R.mul(eta,cP2),mu)
    g1=R.divexact(R.add(s,z),(2,0)); g2=R.divexact(R.sub(s,z),(2,0))
    if g1 is None or g2 is None or (0,0) in (f1,f2,g1,g2): continue
    v=R.fmul(R.rsum(P0+[f1,f2]),R.rsum(Q0+[g1,g2]))
    if v==((1,0),1): ok+=1
    else: bad+=1
print('identity ok',ok,'bad',bad)
