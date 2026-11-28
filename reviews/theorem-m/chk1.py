import numpy as np, math
from sympy import primerange
# F1/F2
worst_l1=0; worst_var=0
for p in primerange(11,3000):
    a=np.arange(p); d=np.minimum(a,p-a)/p; X=d**2-(1/12-1/(12*p*p))
    assert abs(X.mean())<1e-13
    var=(X**2).mean(); f=(p*p-1)*(p*p-4)/(180*p**4)
    assert abs(var-f)<1e-12 and var<1/180
    c=np.fft.fft(X)/p
    assert abs(c[0])<1e-12
    worst_l1=max(worst_l1,np.abs(c).sum()); worst_var=max(worst_var,var*180)
print("F1/F2 ok; max l1",worst_l1,"(<=1/6=%.6f)"%(1/6),"max var*180",worst_var)
# constants
for Y in [10,30,300,1e9]:
    b=1/24-1/(12*Y*Y); print("Y",Y,"C",2/(45*b*b))
print("2e^{pi/4}",2*math.exp(math.pi/4),"pi^2/50",math.pi**2/50,"1-pi^2/12",1-math.pi**2/12)
print("W const",1600/3, 534/0.405)
