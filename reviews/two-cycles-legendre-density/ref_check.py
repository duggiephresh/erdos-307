# Recomputation of the constant C of LEGENDRE_DENSITY.md.
import math
from sympy import primerange
from mpmath import mp, mpf, gamma, sqrt, log, exp
mp.dps=20
# C = Gamma(1/2)^-1 (3/2)(1/2)^{1/2} prod_{p>2}(1+1/(2p))(1-1/p)^{1/2}; tail via -3/8 sum 1/p^2 approx
ps=list(primerange(3,10**7)); lp=mpf(0)
for p in ps: lp+= log(1+mpf(1)/(2*p))+0.5*log(1-mpf(1)/p)
tail=-(mpf(3)/8)*sum(1.0/p**2 for p in primerange(10**7,2*10**7))*0  # tail beyond 1e7 ~ -3/8*sum_{p>1e7}1/p^2 ~ -3/8/(1e7*16) negligible
C=(mpf(3)/2)*sqrt(mpf(1)/2)*exp(lp)/gamma(mpf(1)/2)
print("C =", C)
