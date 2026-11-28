import sys
def factorint(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f
def jacobi_symbol(a,n):
    a%=n; r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
from fractions import Fraction
from collections import Counter, defaultdict
rows=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
def vp(x,p):
    k=0
    while x%p==0: x//=p;k+=1
    return k
bad_val=0; bad_eq=0; bad_jac=0; bad_m8=0; nj=0; nm8=0
percount=Counter(); sqf=Counter(); shapes=Counter()
for n,c in rows:
    f=factorint(n)
    # valuation rule
    for l,e in f.items():
        vc=vp(abs(c),l)
        ok = (e%l!=0 and vc==e-1) or (e%l==0 and vc>=e)
        if not ok: bad_val+=1; print("VAL FAIL",n,c,f)
    a=1;b=1
    for l,e in f.items():
        if c%l==0: a*=l**e
        else:
            if e!=1: print("b not squarefree",n,c,f)
            b*=l
    # Eq*: L(b) = 1 - L(a) + c/(ab)
    La=sum(Fraction(e,l) for l,e in f.items() if c%l==0)
    Lb=sum(Fraction(1,l) for l in f if c%l!=0)
    if Lb!=1-La+Fraction(c,a*b): bad_eq+=1
    percount[c]+=1
    shapes[(c, a)]+=1
    # Jacobi law on odd part of b
    bo=b if b%2 else b//2
    A=sum(1 for l in f if c%l!=0 and l%4==3)
    if bo>1:
        nj+=1
        rhs=jacobi_symbol((c*a*(2 if b%2==0 else 1))%bo,bo)
        lhs=(-1)**(A*(A-1)//2)
        if lhs!=rhs: bad_jac+=1; print("JAC FAIL",n,c,f)
    # mod 8 law: n odd squarefree
    if n%2==1 and a==1:
        nm8+=1
        m=len(f); s=(-1)**A
        if (m-(1+(c-1)*n+2*A+s))%8: bad_m8+=1; print("M8 FAIL",n,c,f)
print("rows",len(rows),"val fails",bad_val,"eq fails",bad_eq,"jacobi checked",nj,"fails",bad_jac,"mod8 checked",nm8,"fails",bad_m8)
cs=sorted(percount)
none=[c for c in range(-300,301) if c!=0 and c not in percount]
print("c with no nontrivial sol <=N:",len(none)); print(none)
print("counts (c:count):"," ".join(f"{c}:{percount[c]}" for c in cs if percount[c]>=1 and abs(c)<=40))
print("max count", percount.most_common(8))
nonsq=[(n,c) for n,c in rows if any(e>1 for e in factorint(n).values())]
print("non-squarefree nontrivial:",len(nonsq), nonsq[:15])
print("c=3125 rows:",[r for r in rows if r[1]==3125])
