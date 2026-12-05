#!/usr/bin/env python3
"""Run the single chain of Theorem 1 (gap-ladder/NOTE.md, Section 4) for a few steps on real primes.
Python 3, standard library; about 20 seconds. Sanity check only, not a search, and not evidence for the exponent:
the goodness test asks for one prime in the upper half-window (the proof needs G/(4 log c) of them), the constant
is 1, and G_1 = sqrt(u) log u (the proof uses log^2 u). Exact big-int state (P, Q) with M, A, N, B, D; u = MB/D.
Step n: window G_n; family = primes x in (u + G_n/2, u + G_n]; child target u' = u x/(x - u).
G_1 = sqrt(u) log u (pointwise-RH size), then G_{n+1} = C * U_{n-1} log(U_n)^1.5 / G_n with U_{n-1} the CURRENT scale u (the counting rule).
We take the first family member whose child c has a prime in (c + G_{n+1}/2, c + G_{n+1}] ('good'),
and check: D' = D(x - u) exactly, u' = u + u^2/g exactly, child in [u + u^2/G, u + 2u^2/G],
sibling separation >= 2u^2/G^2 > G_{n+1}, and the measured exponents vs the model (1/2, 1/3, 2/5, 3/8, ...).
Also: fraction of a family's children with NO prime in a window of k*log(child), k = 1, 2, 3 (Cramer would give ~e^-k).
"""
import math, random
from fractions import Fraction

SMALL = [p for p in range(3, 3000) if all(p % q for q in range(2, int(p**0.5) + 1))]

def is_prp(n):
    if n < 2: return False
    for p in [2] + SMALL[:80]:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def nextprime(n):
    m = n + 1
    while not is_prp(m): m += 1
    return m

def lg(q):
    if isinstance(q, Fraction): return lg(q.numerator) - lg(q.denominator)
    s = q.bit_length()
    return math.log(q) if s < 1000 else math.log(q >> (s - 900)) + (s - 900) * math.log(2)

def tops(P):
    M = 1
    for p in P: M *= p
    return M, sum(M // p for p in P)

# clean start: greedy chain from P={3}, Q={2,5,7} until u > 10^15 (Section 1 of the note)
P, Q = [3], [2, 5, 7]
M, A = tops(P); N, B = tops(Q); D = M * N - A * B
while True:
    u = Fraction(M * B, D)
    if u > 10**15: break
    x = nextprime(max((M * B) // D, max(P + Q)))
    P.append(x); M, A, D = M * x, A * x + M, D * x - M * B
print(f"start: |P|={len(P)} |Q|={len(Q)} u~10^{lg(u)/math.log(10):.1f} tau=logD/logS={lg(D)/lg(M*N):.4f}")

random.seed(5)
C = 1.0
L0 = lg(u)
G = int(math.isqrt(int(u)) * lg(u))
Uprev = u
model = [Fraction(1, 2)]
rows = []
for step in range(1, 6):
    Lu = lg(u)
    lo = int(u + G // 2); hi = u + G
    # next window from the counting rule, using the child scale ~ u^2/G
    Lchild = 2 * Lu - math.log(G)
    Gn = int(C * math.exp(Lu - math.log(G)) * Lchild**1.5)   # G_{n+1} = U_{n-1} polylog / G_n, U_{n-1} = current u
    x = lo; sibs = []; chosen = None
    while chosen is None:
        x = nextprime(x)
        assert x <= hi, "family exhausted"
        if x in P or x in Q: continue
        g = x - u
        c = u * x / g
        assert c == u + u * u / g
        assert u + u * u / G <= c <= u + 2 * u * u / G
        sibs.append(c)
        q = nextprime(int(c + Gn // 2))
        if q <= c + Gn: chosen = x
    # separation of the first few siblings vs the next window
    xs = [chosen]; y = chosen
    for _ in range(5):
        y = nextprime(y); xs.append(y)
    cs = [u * t / (t - u) for t in xs]
    minsep = min(float(cs[i] - cs[i + 1]) for i in range(5))
    Dn = D * chosen - M * B
    assert Dn == D * (chosen - u) * 1 and Dn > 0
    M2, A2 = M * chosen, A * chosen + M
    assert Dn == M2 * N - A2 * B
    h = math.log(float(chosen - u)) / Lu
    rows.append((step, Lu / math.log(10), h, minsep / Gn, len(sibs)))
    print(f"step {step}: u~10^{Lu/math.log(10):.1f}  gap exponent log(x-u)/log u = {h:.4f}  "
          f"(model {float(model[-1]):.4f})  sibling sep / next window = {minsep/Gn:.3g}  tried {len(sibs)}")
    # model update for the printed comparison
    P.append(chosen); M, A, D = M2, A2, Dn
    Uprev = u
    u = Fraction(M * B, D)
    G = Gn
    hm = model[-1]; model.append((1 - hm) / (2 - hm))
    print(f"         tau=logD/logS = {lg(D)/lg(M*N):.4f}, digits(S) = {len(str(M*N))}")

# family check at the last-but-one scale: no prime within k*log(child), k=1,2,3
u0 = u
G = int(float(u0) ** 0.4)
x = int(u0 + G // 2); cnt = [0, 0, 0]; tot = 0
while tot < 300:
    x = nextprime(x)
    if x in P or x in Q: continue
    c = u0 * x / (x - u0); lc = lg(c); tot += 1
    q = nextprime(int(c))
    for k in (1, 2, 3):
        if q - c > k * lc: cnt[k - 1] += 1
print(f"family at u~10^{lg(u0)/math.log(10):.0f}: of 300 children, fraction with no prime within k*log c, k=1,2,3:",
      [round(t / tot, 3) for t in cnt], " (exp(-k):", [round(math.exp(-k), 3) for k in (1, 2, 3)], ")")
