# usage: gen.py t n cap  -> prints: p r k  then k lines "a b norm"
import sys
from sympy import isprime, sqrt_mod, primerange
t,n,cap=map(int,sys.argv[1:4])
disc=t*t-4*n
els=[]
for q in primerange(2,cap+1):
    sols=[]
    R=int(cap**0.5*2)+3
    for b in range(-R,R+1):
        for a in range(-3*R,3*R+1):
            if a*a+t*a*b+n*b*b==q: sols.append((a,b))
    # up to sign: keep canonical (a,b)>(-a,-b)
    seen=set()
    for (a,b) in sols:
        c=max((a,b),(-a,-b))
        if c not in seen: seen.add(c); els.append((c[0],c[1],q))
    if not sols and q*q<=cap: els.append((q,0,q*q))
els.sort(key=lambda e:(e[2],e[0],e[1]))
p=(1<<61)
while True:
    p-=1
    if isprime(p) and sqrt_mod(disc%p,p) is not None: break
s=sqrt_mod(disc%p,p); r=((t+s)*pow(2,-1,p))%p
assert (r*r-t*r+n)%p==0
print(p,r,len(els))
for e in els: print(*e)
