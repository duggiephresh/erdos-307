# usage: verify.py t n primefile < HIT lines ; exact check in Q(theta)
import sys
from fractions import Fraction as F
t,n=int(sys.argv[1]),int(sys.argv[2])
L=open(sys.argv[3]).read().split('\n'); K=int(L[0].split()[2]); els=[tuple(map(int,l.split())) for l in L[1:1+K]]
def mul(x,y):
    a,b=x;c,d=y; return (a*c-n*b*d, a*d+b*c+t*b*d)
def conj(x): return (x[0]+t*x[1],-x[1])
def inv(x):
    N=x[0]**2+t*x[0]*x[1]+n*x[1]**2; c=conj(x); return (F(c[0],N),F(c[1],N))
def S(sup,sg):
    s=[F(0),F(0)]; P=[]
    for i in range(K):
        if sup>>i&1:
            u=inv(els[i][:2]); sgn=-1 if sg>>i&1 else 1
            s[0]+=sgn*u[0]; s[1]+=sgn*u[1]; P.append((sgn,)+els[i][:2])
    return tuple(s),P
for line in sys.stdin:
    if not line.startswith('HIT'): continue
    sa,ga,sb,gb=[int(x,16) for x in line.split()[1:]]
    x,P=S(sa,ga); y,Q=S(sb,gb)
    pr=(x[0]*y[0]-n*x[1]*y[1], x[0]*y[1]+x[1]*y[0]+t*x[1]*y[1])
    ok = pr==(1,0) or pr==(-1,0)
    print('EXACT' if ok else 'false-positive', 'prod=',pr, 'P=',P,'Q=',Q)
