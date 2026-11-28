# Exact arithmetic in Z[i] and Z[w]; elements are int pairs (a,b) = a+b*x.
from math import gcd, isqrt
from sympy import primerange, factorint
class Ring:
    def __init__(s,name):
        s.name=name
        if name=='i':
            s.mul=lambda x,y:(x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
            s.conj=lambda x:(x[0],-x[1]); s.norm=lambda x:x[0]*x[0]+x[1]*x[1]
            s.units=[(1,0),(0,1),(-1,0),(0,-1)]
        else: # omega^2=-1-omega
            s.mul=lambda x,y:(x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]-x[1]*y[1])
            s.conj=lambda x:(x[0]-x[1],-x[1]); s.norm=lambda x:x[0]*x[0]-x[0]*x[1]+x[1]*x[1]
            s.units=[(1,0),(0,1),(-1,-1),(-1,0),(0,-1),(1,1)]
    def divexact(s,x,y):
        c=s.mul(x,s.conj(y)); N=s.norm(y)
        if c[0]%N or c[1]%N: return None
        return (c[0]//N,c[1]//N)
    def assoc_key(s,x): return min(s.mul(x,u) for u in s.units)
    def canon(s,x):
        # fixed normalised associate: Z[i]: primary (a+bi=1 mod (1+i)^3) for odd, else (1,1); Z[w]: =2 mod 3 for p!=sqrt-3
        if s.name=='i':
            for u in s.units:
                y=s.mul(x,u)
                if s.norm(y)==2: return (1,1)
                if y[0]%2==1 and y[1]%2==0 and (y[0]+y[1])%4==1: return y
        else:
            if s.norm(x)==3: return (1,2) if s.norm((1,2))==3 else None
            for u in s.units:
                y=s.mul(x,u)
                if y[0]%3==2 and y[1]%3==0: return y
        return s.assoc_key(x)
    def primes(s,B,allow_inert=True):
        out={}
        R=isqrt(4*B)+2
        for a in range(-R,R+1):
            for b in range(-R,R+1):
                x=(a,b); N=s.norm(x)
                if N<2 or N>B: continue
                if s.is_prime(x):
                    k=s.assoc_key(x)
                    if k not in out: out[k]=s.canon(x)
        r=sorted(out.values(),key=lambda x:(s.norm(x),x))
        if not allow_inert: r=[x for x in r if not s.inert(x)]
        return r
    def inert(s,x):
        return x[1]==0 and s.norm(x)==x[0]**2 and abs(x[0])>=2 and s.name in 'iw' and not (s.name=='i' and abs(x[0])==2) and not (s.name=='w' and abs(x[0])==3)
    def is_prime(s,x):
        N=s.norm(x)
        from sympy import isprime
        if isprime(N): return True
        r=isqrt(N)
        if r*r==N and isprime(r):
            # rational prime p inert iff p=3 mod 4 (i) / p=2 mod 3 (w); x must be unit*p
            return any(s.mul((r,0),u)==x for u in s.units) and ((r%4==3) if s.name=='i' else (r%3==2))
        return False
