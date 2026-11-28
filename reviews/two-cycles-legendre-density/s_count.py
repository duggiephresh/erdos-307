# Independent brute count of S(X) = #{squarefree N<=X : (N/l | l)=1 for all odd l|N}
import sys
from sympy import factorint
from sympy.ntheory import legendre_symbol
X=int(sys.argv[1]); S=0
for N in range(1,X+1):
    f=factorint(N)
    if any(e>1 for e in f.values()): continue
    if all(legendre_symbol((N//l)%l,l)==1 for l in f if l>2): S+=1
print(X,S)
