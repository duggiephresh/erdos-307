"""Numerical checks of every identity/bound in NOTES.md. python3 check.py (needs /tmp/census_10000000.npz from census.py)."""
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
    d = sum(m//q for q in f) % m
    return (-pow(d, -1, m)) % m
def divisors(f):
    for r in range(len(f)+1):
        for c in itertools.combinations(f, r):
            yield math.prod(c), c
# 1. divisor lemma: d | m, t = m/d  =>  a(m) t == a(d) (mod d)   [d>1]
bad = cnt = 0
for m in range(6, 20001):
    f = fac(m)
    if not f or len(f) < 2: continue
    c = a_of(m, f)
    for d, df in divisors(f):
        if d == 1: continue
        cnt += 1
        ad = a_of(d, list(df)) if len(df) > 1 else d - 1
        if (c*(m//d) - ad) % d or math.gcd(c, d) != 1: bad += 1
print("1 divisor lemma: pairs", cnt, "failures", bad)
# 2. hyperbola: q,q' | m, e = m/(qq'), A = c e: qq' | A(q+q')+1, (lam q - A)(lam q' - A) = A^2 + lam
bad = cnt = 0
for m in range(6, 100001):
    f = fac(m)
    if not f or len(f) < 2: continue
    c = a_of(m, f)
    for q, qq in itertools.combinations(f, 2):
        cnt += 1; A = c*(m//(q*qq)); num = A*(q+qq)+1
        if num % (q*qq): bad += 1; continue
        lam = num//(q*qq)
        if (lam*q-A)*(lam*qq-A) != A*A+lam or lam*q <= A: bad += 1
print("2 hyperbola: pairs", cnt, "failures", bad)
# 3. Fact P: p = P+(m) <= c s + 1 ; generalized W: every proper divisor e: P-(m/e) <= (c*omega(m/e)+1) e ; P-(m) <= c*omega+1
bad = [0, 0, 0]; cnt = 0
for m in range(6, 100001):
    f = fac(m)
    if not f or len(f) < 2: continue
    c = a_of(m, f); p = f[-1]; s = m//p; cnt += 1
    if p > c*s + 1: bad[0] += 1
    if f[0] > c*len(f) + 1: bad[2] += 1
    for e, ef in divisors(f):
        if e == m: continue
        rest = [q for q in f if q not in ef]
        if rest[0] > (c*len(rest)+1)*e: bad[1] += 1
print("3 Fact P / gen. W / P- bound: m", cnt, "failures", bad)
# 4. structure lemma: every squarefree m in (X/2, X] is in (I) P+ >= X^a/2... use exact statement:
#   (I) P+(m) > X^(1-a)/2 ... we test the three regions used in the proof with alpha = (2 - tau)/5
z = np.load('/tmp/census_10000000.npz'); ms = z['ms']; A = z['a']
X = 10**7
for tau in [0.0, 0.25, 1/3]:
    al = (2 - tau)/5
    lo, hi = X**al, X**(1-al)
    reg = {"I": 0, "II": 0, "III": 0, "none": 0}; hits = {"I": 0, "II": 0, "III": 0}
    lam_max = 0
    for m, c in zip(ms.tolist(), A.tolist()):
        if m <= X//2: continue
        f = fac(m)
        if f[-1] >= lo: r = "I"
        else:
            P = 1; r = None
            for i, q in enumerate(f):
                if P*q >= lo:
                    if P*q <= hi: r = "II"
                    else:
                        w = m // (P*q); wf = f[i+1:]
                        if len(wf) == 1 and P < lo and q > X**(1-2*al) and P*q > hi: r = "III"
                    break
                P *= q
            if r is None: r = "none"
        reg[r] += 1
        if c <= m**tau + 1e-9 and r != "none":
            hits[r] += 1
    print(f"4 tau={tau:.3f} alpha={al:.3f}: regions over (X/2,X] {reg}; hits a<=m^tau by region {hits}")
