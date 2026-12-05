"""Check the density lemma (consecutive divisors of m have ratio <= j*a(m)+1, j = omega(m)),
the sharper step p_i <= ((j-i+1)c+1) P_{i-1}, and Theorem B's bound N(C;X) <= 2C sqrt(X(JC+1)) + sqrt(X(JC+1))."""
import math, itertools, numpy as np
def fac(n):
    f, p = [], 2
    while p*p <= n:
        if n % p == 0:
            f.append(p); n //= p
            if n % p == 0: return None
        p += 1
    if n > 1: f.append(n)
    return f
def a_of(m, f):
    return (-pow(sum(m//q for q in f) % m, -1, m)) % m
worst = 0.0; bad = badstep = cnt = 0
for m in range(6, 200001):
    f = fac(m)
    if not f or len(f) < 2: continue
    c = a_of(m, f); j = len(f); cnt += 1
    P = 1
    for i, q in enumerate(f, 1):
        if q > ((j-i+1)*c+1)*P: badstep += 1
        P *= q
    ds = sorted(math.prod(x) for r in range(j+1) for x in itertools.combinations(f, r))
    rmax = max(ds[k+1]/ds[k] for k in range(len(ds)-1))
    if rmax > j*c+1: bad += 1
    worst = max(worst, rmax/(j*c+1))
print(f"density lemma on {cnt} squarefree m<=2e5: violations {bad}, step violations {badstep}, max ratio/(jc+1) = {worst:.4f}")
z = np.load('/tmp/census_10000000.npz'); ms = z['ms']; A = z['a']
small = [(m, c) for m, c in zip(ms.tolist(), A.tolist()) if c**3 <= m]
bad = 0
for m, c in small:
    f = fac(m); j = len(f)
    ds = sorted(math.prod(x) for r in range(j+1) for x in itertools.combinations(f, r))
    if max(ds[k+1]/ds[k] for k in range(len(ds)-1)) > j*c+1: bad += 1
print(f"density lemma on the {len(small)} hits a^3<=m up to 1e7: violations {bad}")
X = 10**7; J = 8
for C in [1, 2, 10, 100, 1000]:
    N = int((A <= C).sum()); B = 2*C*math.sqrt(X*(J*C+1)) + math.sqrt(X*(J*C+1))
    print(f"C={C}: N(C;1e7)={N}  Theorem B bound={B:.3g}")
print("a(m)=1 up to 1e7:", [int(m) for m in ms[A == 1]])
