"""Local steering gain G = N(S,T)/avg_T N(S,T) = N(S,T) * d / phi(d)^2 at the worst (S,T), per prime l,
and the cumulative product over the first primes (what 'd^{o(1)}' is worth for a smooth d).
Also re-verifies the l=3 a0+3x expansion used in REFEREE.md."""
import re, math, sympy as sp
a0,x,s,T=sp.symbols('a0 x sigma T')
W=lambda a,S: a*(a-S)**2-4*T
print("l=3 expansion residual:",sp.expand(W(a0+3*x,3*s)-W(a0,3*s)-9*x*(a0-3*s)*(a0-s)-27*x**2*(a0-2*s)-27*x**3))
mx={}
for line in open('tp_max.out'):
    m=re.match(r"d=\s*(\d+) max=\s*(\d+)",line)
    if m: mx.setdefault(int(m[1]),int(m[2]))
cum=1.0
for l in [p for p in range(2,114) if sp.isprime(p)]:
    G=mx[l]*l/(l-1)**2; cum*=G
    print(f"l={l:3d} maxN={mx[l]:4d} G_l={G:.3f} cumulative={cum:.3e}  log_d(cum) with d=primorial: {math.log(cum)/sum(math.log(q) for q in range(2,l+1) if sp.isprime(q)):.3f}")
