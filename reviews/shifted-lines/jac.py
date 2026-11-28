import sys
from sympy import factorint
from sympy.ntheory import jacobi_symbol
rows=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
chk=fail=0
for n,c in rows:
    f=factorint(n); b=1
    for q,e in f.items():
        if c%q: b*=q
    nb=n//b; two=2 if b%2==0 else 1; bo=b//two if two==2 else b
    if bo==1: continue
    A=sum(1 for q in factorint(bo) if q%4==3)
    chk+=1
    if (-1)**(A*(A-1)//2)!=jacobi_symbol((c*nb*two)%bo,bo): fail+=1
    for q in factorint(b):
        if (n//q - c)%q: print("congruence fail",n,c,q)
print("jacobi checked",chk,"fail",fail)
