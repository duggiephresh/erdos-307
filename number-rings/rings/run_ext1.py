from ring import Ring, check
from extend import extend, base_data
import itertools, time
# Z[w] smallest base and Z[i] base
cases = [('w', [(-2,-3),(-3,-2),(1,-3)], [(1,2),(0,2),(4,7)]),
         ('i', [(0,-3),(1,-2),(2,-1),(6,5)], [(1,1),(2,7),(6,11)])]
for name,P0,Q0 in cases:
    R = Ring(name)
    print(name, 'base ok', check(R,P0,Q0), base_data(R,P0,Q0)[2])
    mus = [(a,b) for a in range(-6,7) for b in range(-6,7) if (a,b)!=(0,0)]
    t=time.time()
    hits,tried = extend(R,P0,Q0,mus,maxhits=5)
    print(name,'tried',tried,'hits',len(hits),'secs',round(time.time()-t,1))
    for mu,P,Q in hits: print(' mu',mu,'P',P,'Q',Q, check(R,P,Q))
