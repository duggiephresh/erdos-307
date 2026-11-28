# Incomplete Kloosterman-type sums S(h)=sum_{P<n<=2P,(n,d)=1} e(h nbar/d^2), q1=d^2/gcd(h,d^2).
# Compare max|S| with the claimed bound P/q1 + 2 sqrt(q1) tau(q1) log q1, and the variant with
# the extra factor 2^{omega(d/rad(q1))} needed when (n,d)=1 is not periodic mod q1.
import math, cmath, random
from sympy import divisor_count, primefactors
random.seed(1)
def run(d,P):
    D=d*d; ns=[n for n in range(P+1,2*P+1) if math.gcd(n,d)==1]
    inv=[pow(n,-1,D) for n in ns]
    worst=0; worst_extra=0; info=None
    for h in range(1,D):
        q1=D//math.gcd(h,D)
        if q1<4: continue
        S=abs(sum(cmath.exp(2j*math.pi*h*x/D) for x in inv))
        B=P/q1+2*math.sqrt(q1)*divisor_count(q1)*math.log(q1)
        extra=len(set(primefactors(d))-set(primefactors(q1)))
        r=S/B; worst=max(worst,r)
        # pure square-root ratio for large q1
        if q1>=D//4: worst_extra=max(worst_extra,S/math.sqrt(q1))
    return worst,worst_extra
for d,P in [(7*11,3000),(5*13,500),(2*3*5*7,2000),(11*13,10000),(6*35,300)]:
    w,we=run(d,P); print(f"d={d} P={P}: max |S|/claimed-bound={w:.3f}   max |S|/sqrt(q1) (q1>=d^2/4)={we:.2f}")
