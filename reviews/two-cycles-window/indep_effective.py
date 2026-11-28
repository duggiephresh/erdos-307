# Independent re-evaluation of Theorem E (WINDOW.md §6.3) for x = 10^K, brute force over all (i,j) pairs.
import math, sys
import numpy as np, mpmath as mp
K10 = int(sys.argv[1]); T0 = int(sys.argv[2])
lnx = K10*math.log(10)
Y0 = 10**7
s = np.ones(Y0+1, bool); s[:2]=False
for i in range(2, int(Y0**.5)+1):
    if s[i]: s[i*i::i]=False
pr = np.nonzero(s)[0]; lp = np.log(pr.astype(float))
# max theta(t)/t for t<=1e7 (attained at primes)
th = np.cumsum(lp); print("max theta(t)/t, t<=1e7:", (th/pr).max(), "at", pr[(th/pr).argmax()])
# X exactly
cum = np.cumsum(lp); k = int((cum <= lnx).sum()); X = float((1.0/pr[:k]).sum()); print("X =", X, "k =", k)
lnXx = lnx + math.log(X)
# pair sum, brute force; Delta chosen by scanning integers near continuous optimum, valid if 1<=D<2^i
I = int(lnx/math.log(2)); J = int(lnXx/math.log(2))
def B(D, i, j):
    Kk = max(1.0, lnXx/math.log(2*D*D))
    return (1+X)/D + 2*X*Kk*D**3*(2.0**-i + 2.0**-j)
tot = 0.0
for i in range(T0, I+1):
    for j in range(T0, J+1):
        h = 2.0**-i + 2.0**-j
        Kk = lnXx/math.log(2)
        for _ in range(4):
            D0 = ((1+X)/(6*X*Kk*h))**0.25
            Kk = max(1.0, lnXx/math.log(2*max(1,D0)**2))
        best = min(B(D, i, j) for D in {max(1,int(D0)+e) for e in (-1,0,1,2)} if D < 2**i)
        tot += best
lnpair = lnx + math.log(tot)
def S(a, lnz):
    if lnz <= math.log(Y0): return float(np.exp(-a*lp[lp<=lnz]).sum())
    b=1-a
    return float(np.exp(-a*lp).sum()) + 1.01624*float(mp.ei(b*lnz)-mp.ei(b*math.log(Y0))) + Y0**-a/math.log(Y0)*(1.01624*Y0-th[-1])
def psi(lny, lnz):
    return min(min(a*lny + S(a,lnz) for a in np.linspace(0.5,0.999,500)), lny)
lnz = T0*math.log(2)
p1 = psi(lnx, lnz); p2 = psi(lnXx, lnz)
terms=[p1,p2,lnpair]; m=max(terms)
N = math.log(2)+m+math.log(sum(math.exp(t-m) for t in terms))
L10=math.log(10)
print(f"x=1e{K10} t0={T0}: log10 Psi*(x)={p1/L10:.3f} Psi*(Xx)={p2/L10:.3f} x*pairsum={lnpair/L10:.3f} N-bound={N/L10:.3f}")
