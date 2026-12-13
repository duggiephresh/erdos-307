"""Step 2 checks: (i) root-count lemma for W(a)=a(a-S)^2-4T mod l^j, l>3;
(ii) l=2 and l=3 substitutions (sympy); (iii) the -3 residue law near the double root;
(iv) proved upper bound and empirical closed forms vs all maxima in tp_max.out / tp_max2.out."""
import re, sympy as sp, numpy as np
from math import gcd
a,S,T,x,m,s=sp.symbols('a S T x m sigma')
W=a*(a-S)**2-4*T
print("disc_a W =",sp.factor(sp.discriminant(W,a)),"; W' =",sp.factor(sp.diff(W,a)))
print("l=3, S=3sigma: W(sigma+3x) - [4(sigma^3-T)+27x^2(x-sigma)] =",
      sp.expand(W.subs({S:3*s,a:s+3*x})-(4*(s**3-T)+27*x**2*(x-s))))
print("l=2: W(S+2m) - 4(2m^3+S m^2-T) =",sp.expand(W.subs(a,S+2*m)-4*(2*m**3+S*m**2-T)))
print("double root at T=S^3/27: W =",sp.factor(W.subs(T,S**3/27)))

# (i) R(j) = #{a mod l^j : l^j | W(a)} <= l^{j/2}+1 (j even), 2 l^{(j-1)/2}+1 (j odd); all S (reduced by scaling), all unit T
def Rmax(l,j):
    q=l**j; A=np.arange(q,dtype=np.int64); best=0
    for Sv in [0]+[l**k for k in range(j)]:
        w=(A*((A-Sv)%q)%q*((A-Sv)%q))%q          # a(a-S)^2 mod q
        for Tv in range(1,q):
            if Tv%l==0: continue
            r=int(np.count_nonzero((w-4*Tv)%q==0)); best=max(best,r)
    return best
print("# root-count lemma")
for l,J in [(5,4),(7,3),(11,3),(13,2),(17,2)]:
    for j in range(1,J+1):
        r=Rmax(l,j); bd=(l**(j//2)+1) if j%2==0 else (2*l**((j-1)//2)+1)
        print(f"l={l} j={j} maxR={r} bound={bd} {'OK' if r<=bd else 'FAIL'}")

# (iii) -3 law: S=1, T=27^{-1} mod l^e (exact double root), a = 1/3 + l^k y, k>=1: is Delta/l^{2k} a QR mod l ?
print("# -3 residue law at the double root (S=1, T=1/27)")
for l in (5,7,11,13,17,19):
    e=6; q=l**e; Tv=pow(27,-1,q); a0=pow(3,-1,q); res=set()
    for k in (1,2):
        for y in range(1,l):
            av=(a0+l**k*y)%q
            D=((1-av)**2-4*Tv*pow(av,-1,q))%q
            v=0; DD=D
            while DD%l==0 and v<e: DD//=l; v+=1
            res.add((v==2*k, pow(DD%l,(l-1)//2,l)==1))
    print(f"l={l} (-3/l)={'+1' if pow(-3%l,(l-1)//2,l)==1 else '-1'}  (val==2k, Delta/l^2k is QR) seen: {sorted(res)}")

# (iv) bounds vs maxima
def proved(l,e): return l**e*((2-2/l)*(1+e//2)+2/l)
def guess(l,e):
    if l==2: return {1:1,2:4}.get(e,3*2**(e-1))
    if l==3: return {1:3,2:9,3:54,4:162}.get(e,3**(e+1))
    if e==1: return None
    if l%3==1: return ((l-1)*e-2)*l**(e-1)
    return 2*(l-1)*l if e==2 else (2*l-1)*l**(e-1)
rows=[]
for line in open('tp_max.out').read().splitlines():
    mm=re.match(r"d=\s*(\d+) max=\s*(\d+)",line)
    if mm: rows.append((int(mm[1]),int(mm[2])))
for line in open('tp_max2.out').read().splitlines():
    mm=re.match(r"l=\s*(\d+) e=(\d+) d=\s*(\d+) max=\s*(\d+)",line)
    if mm: rows.append((int(mm[3]),int(mm[4])))
def pp(d):
    for l in range(2,d+1):
        if d%l==0:
            e=0;y=d
            while y%l==0: y//=l;e+=1
            return (l,e) if y==1 else None
nb=ng=0; seen=set()
for d,mx in rows:
    if d in seen: continue
    seen.add(d); f=pp(d)
    if not f: continue
    l,e=f
    if l>3 and mx>proved(l,e): nb+=1; print("PROVED BOUND FAILS",d,mx)
    g=guess(l,e)
    if g is not None and g!=mx: ng+=1; print("closed form mismatch",d,mx,g)
    if l>3: print(f"d={d} l={l} e={e} max={mx} proved_bound={proved(l,e):.0f} ratio={mx/proved(l,e):.3f}")
print("proved-bound failures:",nb,"closed-form mismatches:",ng)
