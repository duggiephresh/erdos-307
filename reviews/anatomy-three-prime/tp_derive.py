"""Step 1: derive the integrality conditions for 'append three residues to P, Q fixed'.
Exact integer arithmetic. Checks:
 (a) symbolic: closing identity  D | N^2+MB, p=(N^2+MB)/D, q=(Ap+M)/N  => D' = 0
 (b) symbolic: D_child and N^2 + M'B in terms of s,t,h,a,b,c
 (c) exhaustive mod d on small real cores: {d|D_child and d|N^2+M'B} == {a+b+c=S, abc=T}
"""
import itertools, random
from math import gcd, prod
from fractions import Fraction
import sympy as sp

# (a) closing identity
M,N,A,B,p,q=sp.symbols('M N A B p q')
D=M*N-A*B
Dp=(M*p)*(N*q)-(A*p+M)*(B*q+N)
print("D' - (D p q - A N p - M B q - M N) =", sp.expand(Dp-(D*p*q-A*N*p-M*B*q-M*N)))
pv=(N**2+M*B)/D
qv=(A*pv+M)/N
print("D' at forced (p,q) =", sp.simplify(Dp.subs({p:pv,q:qv})))
print("q*D*N - N(AN+M^2) =", sp.simplify(sp.expand((A*pv+M)*D - N*(A*N+M**2))))
# necessity: closed state needs A'=N', B'=M' (gcd(A',M')=1 and gcd(B',N')=1) -> p D = N^2+MB
print("from Ap+M=Nq, Bq+N=Mp:", sp.factor(sp.expand(sp.solve([A*p+M-N*q,B*q+N-M*p],[p,q])[p]*D)))

# (b) child after appending u,v,w to P
u,v,w=sp.symbols('u v w')
Mc=M*u*v*w; Ac=A*u*v*w+M*(v*w+u*w+u*v)
Dc=Mc*N-Ac*B
s,t,h=A/M,B/N,M/N
a_,b_,c_=1/u,1/v,1/w
print("D_child - M'N(1-(s+a+b+c)t) =", sp.simplify(Dc-Mc*N*(1-(s+a_+b_+c_)*t)))
print("N^2+M'B - N^2(1+h t uvw) =", sp.simplify(N**2+Mc*B-N**2*(1+h*t*u*v*w)))

# (c) exhaustive on real small cores
def primes(n): return [x for x in range(2,n) if all(x%y for y in range(2,int(x**.5)+1))]
PR=primes(60)
random.seed(1)
cores=[]
while len(cores)<12:
    k=random.randint(1,3); l=random.randint(1,3)
    sel=random.sample(PR,k+l); P,Q=sel[:k],sel[k:]
    cores.append((P,Q))
bad=0; tested=0
for P,Q in cores:
    Mv=prod(P); Nv=prod(Q)
    Av=sum(Mv//x for x in P); Bv=sum(Nv//x for x in Q)
    for d in (5,7,9,8,25,11,13,27,35,49):
        if gcd(Mv*Nv,d)!=1: continue
        U=[x for x in range(1,d) if gcd(x,d)==1]
        tunit = gcd(Bv,d)==1
        sinv=lambda x: pow(x,-1,d)
        sm=Av*sinv(Mv)%d; tm=Bv*sinv(Nv)%d; hm=Mv*sinv(Nv)%d
        for x,y,z in itertools.product(U,repeat=3):
            Mc_=Mv*x*y*z; Ac_=Av*x*y*z+Mv*(y*z+x*z+x*y)
            Dc_=Mc_*Nv-Ac_*Bv; num=Nv*Nv+Mc_*Bv
            lhs=(Dc_%d==0) and (num%d==0)
            if tunit:
                S=(sinv(tm)-sm)%d; T=(-hm*tm)%d
                a1,b1,c1=sinv(x),sinv(y),sinv(z)
                rhs=((a1+b1+c1-S)%d==0) and ((a1*b1*c1-T)%d==0)
            else:
                rhs=False
            tested+=1
            if lhs!=rhs: bad+=1
print("exhaustive mod-d equivalence tests:",tested,"mismatches:",bad)
# t nonunit mod l: d | D_child impossible?  D_child = M'N - A'B, l | B => D_child = M'N mod l, unit.
