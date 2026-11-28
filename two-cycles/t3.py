import math,time
from psirec import Smooth
from test_psirec import exact
for (x,y) in [(10**7,30),(10**9,100),(10**10,50),(10**10,2000)]:
    S=Smooth(math.log(y),[0.0],math.log(x)+1,0.005,math.log(min(y,1000)))
    print(x,y,exact(x,y), math.exp(S.lnF(math.log(x))[0]))
lnx=200*math.log(10)
for t0 in (60,99):
    t=time.time(); S=Smooth(t0*math.log(2),[0.0,5,10,20,40],lnx+1,0.01)
    r=S.lnF(lnx); print(t0,time.time()-t,[(r[i]-l)/math.log(10) for i,l in enumerate([0,5,10,20,40])])
