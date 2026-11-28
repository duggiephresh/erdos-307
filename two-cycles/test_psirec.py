import math, time, numpy as np
from psirec import F_table, lookup, PR
# exact squarefree y-smooth counts by DFS for small cases
def exact(x, y):
    ps=[int(p) for p in PR if p<=y]
    def rec(i, cur):
        c=1
        for j in range(i, len(ps)):
            if cur*ps[j]>x: break
            c+=rec(j+1, cur*ps[j])
        return c
    return rec(0,1)
for (x,y) in [(10**7,30),(10**9,100),(10**10,50),(10**8,1000)]:
    t=time.time(); e=exact(x,y)
    for h in (0.02,0.005):
        LG=F_table(math.log(y),[0.0],math.log(x)+1,h); b=math.exp(lookup(LG,h,math.log(x))[0])
        print(x,y,'exact',e,'h',h,'bound',round(b),'ratio',round(b/e,3))
