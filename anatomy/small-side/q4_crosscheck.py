"""Second low band proof by omission sets. Also checks verify144.c flags from stdin."""
import sys
from fractions import Fraction as F
from itertools import combinations
from math import prod
ps=[x for x in range(2,1100) if x not in (3,5,7,71) and all(x%y for y in range(2,x))]
def mass(W):return sum(F(1,p) for p in W)
D=F(105,71)-F(1,10**40)
assert mass(ps[:94]+ps[98:144])<D
R=prod(ps[:98])
assert prod(ps[:95])**2>10**410
best=None
for i in range(4):
    mx=mass(ps[:140+i])-D
    ct=0
    for skip in combinations(ps[:98],i):
        if mass(skip)>mx: continue
        C=R//prod(skip)
        val=(-11025*pow(71*sum(C//p for p in ps[:98] if p not in skip),-1,C))%C
        assert val*C>10**410
        best=min(best or val*C,val*C)
        ct+=1
    print(i,ct)
print('minimum digits',len(str(best)))
flags=plants=parts=0
for line in sys.stdin:
    L=line.split()
    if L[0]=='DONE':
        plants+=int(L[-1]);parts+=1;continue
    assert L[0]=='E'
    W=list(map(int,L[3:]))
    assert len(W)==138
    r=F(105,71)-mass(W)
    assert r>F(1,2**104)
    # smallest integer x with 1/x strictly less than r
    x=max(W[-1]+1,int(1/r)+1)
    assert r-F(1,x)>=F(1,2**104)
    print('flag',x,'smallest positive gap',float(r-F(1,x)))
    flags+=1
if parts:assert (flags,plants,parts)==(2,1,4)
