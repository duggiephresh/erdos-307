import sys, time, json
from ring import Ring, check
from extend import extend
name=sys.argv[1]; M=int(sys.argv[2]); tlim=float(sys.argv[3])
bases={'w':([(-2,-3),(-3,-2),(1,-3)],[(1,2),(0,2),(4,7)]),
       'i':([(0,-3),(1,-2),(2,-1),(6,5)],[(1,1),(2,7),(6,11)]),'m2':([(1,-1),(-1,-1),(5,0),(5,-3)],[(0,1),(3,1),(-3,16)]),'d11':([(0,1),(1,1),(-1,2),(2,3)],[(1,-1),(7,1),(1,-5)]),'d7':([(0,1),(103,-88)],[(1,-1),(1,-2),(3,-2),(11,-4)])}
P0,Q0=bases[name]; R=Ring(name)
mus=sorted([(a,b) for a in range(-M,M+1) for b in range(-M,M+1) if (a,b)!=(0,0)], key=lambda m:R.N(m))
t=time.time(); tot=0; nh=0
for k in range(0,len(mus),50):
    hits,tried=extend(R,P0,Q0,mus[k:k+50],maxhits=100)
    tot+=tried
    for mu,P,Q in hits:
        nh+=1; print('HIT',name,'mu',mu,'P',P,'Q',Q,'check',check(R,P,Q),flush=True)
    if time.time()-t>tlim: break
print('DONE',name,'mus',k+50,'tried',tot,'hits',nh,'secs',round(time.time()-t),flush=True)
