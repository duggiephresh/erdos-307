# Arithmetic checks for the outline of Theorem T (exponent bookkeeping only; not a proof).
import math
c=math.sqrt(2/3)
print("target sqrt(2/3)=",c)
# Case 5: min over y in (sqrt(3/8),12] of min(Count1,Count2) savings, y=alpha_k, mu_k in [(1-e)y, y/(1-e)]
for e in [1/12,0.02,0.001]:
    best=9
    for i in range(1,200001):
        y=math.sqrt(3/8)+i*(12-math.sqrt(3/8))/200000
        g=(y/3)*(1-2*e)
        s=min(1/(2*y)+g,(1-e)/(2*y)+g)
        assert 3*g < (1-e)*y  # window top below both k-th primes (margin e*y)
        best=min(best,s)
    print(f"eps={e}: Case5 min saving={best:.6f}, closed form sqrt(2(1-e)(1-2e)/3)={math.sqrt(2*(1-e)*(1-2*e)/3):.6f}")
print("Case3: 1/(2*sqrt(3/8))=",1/(2*math.sqrt(3/8)))
print("Case4 min saving A*sqrt(3/8), A=10:",10*math.sqrt(3/8))
# Case 4 hypothesis of Corollary 4 of CUBEFREE.md: d<=P^(A+1-eps) => d^(2eta) <= P^((A+1-eps)/(A+1)) < P
for A in [10,20]:
    eta=1/(2*A+2); eps=1/12
    k0=math.ceil(4/(eta*eps)); 
    print(f"A={A}: eta={eta:.4f}, exponent of P in d^(2eta)={(A+1-eps)/(A+1):.4f}<1, Cor4 k={k0}, log2(1/delta*)~{k0+math.log2((k0+2)/eta):.0f}")
# Case 5 forcing: omega(a_>) >= (L-(12A+1)S)/(12S) -> infinity since L/S = sqrt(L/log L)
for L in [1e4,1e6,1e10]:
    S=math.sqrt(L*math.log(L)); print(f"L={L:g}: L/S={L/S:.1f} (lower bound on omega(a_>) ~ (L/S-121)/12={(L/S-121)/12:.1f})")
