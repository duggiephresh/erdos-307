import sys, random
from fractions import Fraction
from sympy import factorint, primerange, prime, isprime
from math import prod, gcd
def der(n):
    if n<=1: return 0
    return sum(n//p*e for p,e in factorint(n).items())
# mass corollary
odd=list(primerange(3,100))
print("sum 1/q first 8 odd primes:", float(sum(Fraction(1,q) for q in odd[:8])), "9:", float(sum(Fraction(1,q) for q in odd[:9])))
print("prod first 9 odd primes:", prod(odd[:9]))
# Theorem E
ps=list(primerange(2,400)); s=Fraction(0); t=0
for p in ps:
    s+=Fraction(1,p); t+=1
    if s>2: break
print("t=",t,"p=",p,"primorial=%.4e"%prod(ps[:t]), "sum=",float(s))
# 172871510
n=172871510; print(n, factorint(n), der(n)-n)
# data file
rows=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
print("rows",len(rows))
bad=0; trivbad=0; formbad=0; nsq=0
for n,c in rows:
    f=factorint(n)
    if der(n)-n!=c: bad+=1
    if any(e>=p for p,e in f.items()): trivbad+=1
    rad=prod(f); 
    if n!=rad*gcd(n,abs(c)): formbad+=1
    if any(e>1 for e in f.values()): nsq+=1
    for l,e in f.items():
        vc=0; cc=abs(c)
        while cc%l==0: cc//=l; vc+=1
        if e!=vc+1 or e>l-1: formbad+=1
    if n%2==1:
        Om=sum(f.values())
        if (Om-(c+1))%2: print("PARITY FAIL",n,c)
print("deriv mismatches",bad,"trivial among listed",trivbad,"form fails",formbad,"nonsqf",nsq)
print("c>0:",sum(1 for r in rows if r[1]>0),"c<0:",sum(1 for r in rows if r[1]<0))
print("E_1:",[n for n,c in rows if c==1]); print("E_-1:",[n for n,c in rows if c==-1])
print("c=3125:",[n for n,c in rows if c==3125])
