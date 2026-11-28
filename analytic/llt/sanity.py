# Numerical sanity checks for PROOF.md (not proof).
import math, random
from sympy import primerange, primepi
pi=math.pi
print("J1 const 3*sqrt(pi)*8^2.5/(32*pi) =", 3*math.sqrt(pi)*8**2.5/(32*pi))
print("8192/pi^2 =", 8192/pi**2, " sqrt(2pi)*4.79 =", math.sqrt(2*pi)*4.79)
print("(-log cos 1 - 1/2) =", -math.log(math.cos(1))-0.5, "<= 1/8")
# log cos x <= -x^2/2 and |cos pi y| <= exp(-pi^2/2 ||y||^2) on a grid
ok=all(abs(math.cos(pi*y))<=math.exp(-pi**2/2*min(y%1,1-y%1)**2)+1e-15 for y in [i/1e4 for i in range(-20000,20001)])
print("cos bound on grid:",ok)
# N >= Y/(2 log Y)
for Y in [200,1000,10**4,10**5,10**6,10**7]:
    N=int(primepi(2*Y)-primepi(Y)); print("Y",Y,"N",N,"Y/(2logY)",round(Y/(2*math.log(Y))))
# threshold Y0 and delta0
def ok3(Y): return math.log(2*Y)**3 <= Y/(1662*math.log(Y))
lo=10**6
while not ok3(lo): lo=int(lo*1.05)
print("smallest Y (5% grid) with log(2Y)^3<=Y/(1662 logY):", f"{lo:.3e}")
for Y in [10**9,10**12,10**20,10**30]:
    L=(Y/(1662*math.log(Y)))**(1/3); N=Y/math.log(Y)
    l10d0=(math.log(2*N)-L)/math.log(10)
    sig=math.sqrt(N/(16*Y*Y))  # lower-ish
    print(f"Y=1e{round(math.log10(Y))}: log(2Omega)max={L:.1f}, log10 delta0~{l10d0:.1f}, log10 sigma~{math.log10(sig):.1f}, "
          f"log10 2^-N~{-N*math.log10(2):.3e}, log10 1/M (half the primes, ~Y/2 nats) ~{-Y/2/math.log(10):.3e}")
# Lemma D check: bad primes vs bound for random h
Y=3000; P=list(primerange(Y+1,2*Y+1)); N=len(P)
random.seed(1); worst=0
for K in [2,4,8,16]:
    V=Y**K; L=math.log(2*V); eta=1/(32*L)
    for _ in range(200):
        h=random.randint(Y//2, V)  # exact integer arithmetic (floats lose h/p mod 1 for large h)
        bad=sum(1 for p in P if min(h%p,p-h%p)<eta*p)
        bound=(4*eta*Y+3)*L/math.log(Y)
        worst=max(worst,bad/bound)
# adversarial h: CRT-free construction h = product of primes in P (many bad primes with r=0)
import math as _m
for K in [2,4,8,16]:
    V=Y**K; L=_m.log(2*V); eta=1/(32*L)
    h=1
    for p in P[:K-1]: h*=p   # h < V, divisible by K-1 primes of P
    bad=sum(1 for p in P if min(h%p,p-h%p)<eta*p); bound=(4*eta*Y+3)*L/_m.log(Y)
    worst=max(worst,bad/bound); print(" adversarial K",K,"bad",bad,"bound",round(bound,1))
print("Lemma D: N",N,"max observed bad/bound =",round(worst,4))
# small exact LLT check: Y=60, exact distribution vs Gaussian at window delta
Y=60; P=list(primerange(Y+1,2*Y+1)); N=len(P)
from fractions import Fraction
import numpy as np
# convolve on fine grid
step=1e-6; mu=sum(0.5/p for p in P); s2=sum(0.25/p/p for p in P)
grid={0:1.0}
for p in P:
    k=round(1/p/step); new={}
    for x,w in grid.items():
        new[x]=new.get(x,0)+w/2; new[x+k]=new.get(x+k,0)+w/2
    grid=new
xs=np.array(sorted(grid)); ws=np.array([grid[x] for x in xs]); xs=xs*step
for delta in [2e-3,5e-4,1e-4]:
    t=mu-delta/2; pr=ws[(xs>=t)&(xs<t+delta)].sum()
    g=delta/math.sqrt(2*pi*s2)
    print(f"Y=60 N={N} delta={delta}: P={pr:.5f}, Gaussian {g:.5f}, ratio {pr/g:.4f}")
