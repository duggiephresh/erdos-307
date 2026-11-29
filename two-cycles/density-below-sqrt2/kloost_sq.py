# Check the only Kloosterman input SUBEXP Lemma 2 needs: q1 | d^2 (d squarefree), so q1 = prod of l and l^2;
# |K(c,t;l)| <= 2 sqrt(l) and |K(c,t;l^2)| <= 2 l for gcd(c,l)=1, all t.  Exact sums in floating point.
import cmath, math
def K(a,b,q):
    s=0
    for x in range(1,q):
        if math.gcd(x,q)==1:
            s+=cmath.exp(2j*math.pi*((a*pow(x,-1,q)+b*x)%q)/q)
    return abs(s)
def primes(n): return [p for p in range(2,n+1) if all(p%r for r in range(2,int(p**.5)+1))]
worst1=max((K(a,b,p)/(2*math.sqrt(p)),p,a,b) for p in primes(150) for a in range(1,p) for b in range(p))
print("prime l<=150: max |K|/(2 sqrt l) =",round(worst1[0],6),worst1[1:])
worst2=max((K(a,b,p*p)/(2*p),p,a,b) for p in primes(23) for a in range(1,p*p) if a%p for b in range(p*p))
print("l^2, l<=23: max |K|/(2 l) =",round(worst2[0],6),worst2[1:])
