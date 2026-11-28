# Independent exact-ish check of E* for every case n=3..15 (the range NOT covered by the BnB) at 60 digits, and
# sympy-exact value at the reported minimum.
import sympy as sp
from mpmath import mp, mpf, sqrt
mp.dps=60
def f(x,y): return sqrt(mpf(x*x+y*y)/(x+y-2))
mn=None; cnt=0
for n in range(3,16):
    for b in range(0,n):
        for a in range(b+2,n-b):
            R=n-a-b
            pair=(a-1)*(b+1)*f(n-a+1,n-b-1)-(a*b*f(n-a,n-b) if b else 0)
            for t in range(1,R+1):
                phi=lambda s: s*f(n-s,n-t) if s else mpf(0)
                E=R*(phi(a-1)+phi(b+1)-phi(a)-phi(b))+pair; cnt+=1
                if mn is None or E<mn[0]: mn=(E,n,a,b,t)
print("n=3..15: cases",cnt,"min E* =",mp.nstr(mn[0],20),"at",mn[1:])
fs=lambda x,y: sp.sqrt(sp.Rational(x*x+y*y,x+y-2))
E=1*(1*fs(2,2)+1*fs(2,2)-2*fs(1,2))+fs(2,2)
print("exact E*(3,2,0,1) =",sp.nsimplify(sp.simplify(E)),"=",sp.N(E,20))
