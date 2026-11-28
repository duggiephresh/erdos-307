#!/usr/bin/env python3
"""Numerical checks for LOCAL_CLASSES.md. (A) For squarefree m and primes p <= PMAX (p > P+(m)), N = m'p + m:
among p with l | N, the fraction with N' == m p (mod l) [i.e. N == l m p (mod l^2)] vs 1/l,
the predicted single class of p mod l^2, and Legendre fraction vs 1/2.
(B) Identity check: for squarefree n <= NMAX, N = n', every prime l || N:
    [n == N/l (mod l)]  <=>  [l | N' - n].
(C) Fraction of squarefree n <= NMAX (sigma(n) > 1, N squarefree, gcd(n,N)=1) whose N is 'valid'
    at every prime l <= 50 dividing N, against the model prod_l (1 - 1/l + 1/l^2) (density of
    per-n model prod_{l<=50, l not dividing n} (1 - (1/l)(1 - 1/l)): Pr[l | n'] ~ 1/l for l not dividing n,
    and given l | N, validity has probability 1/l.  (Primes of n never divide N.)"""
import sys, math, random
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10**6
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10**6
LIM = 12 * NMAX + 10

spf = list(range(LIM + 1))
for i in range(2, int(LIM ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, LIM + 1, i):
            if spf[j] == j:
                spf[j] = i

def fac(n):
    f = {}
    while n > 1:
        p = spf[n]; f[p] = f.get(p, 0) + 1; n //= p
    return f

def deriv_f(n, f):
    return sum(n // p * e for p, e in f.items())

def deriv(n):
    if n <= 1: return 0
    if n <= LIM: return deriv_f(n, fac(n))
    # trial division fallback
    m, f, d = n, {}, 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1; m //= d
        d += 1
    if m > 1: f[m] = f.get(m, 0) + 1
    return deriv_f(n, f)

def legendre(a, l):
    a %= l
    if a == 0: return 0
    return 1 if pow(a, (l - 1) // 2, l) == 1 else -1

primes = [p for p in range(2, PMAX + 1) if spf[p] == p] if PMAX <= LIM else None
LS = [2, 3, 5, 7, 11, 13]
byres = {l: [[] for _ in range(l)] for l in LS}
for p in primes:
    for l in LS: byres[l][p % l].append(p)

# (A)
random.seed(307)
cands = [m for m in range(6, 3000) if all(e == 1 for e in fac(m).values()) and len(fac(m)) >= 2]
ms = random.sample(cands, 300)
tot = {l: [0, 0, 0, 0] for l in LS}  # [#l|N, #valid, #legendre+1, #class-mismatch]
for m in ms:
    fm = fac(m); md = deriv_f(m, fm); Pm = max(fm)
    for l in LS:
        if m % l == 0 or md % l == 0:
            continue
        # predicted class of p mod l^2: (m' - l m) p == -m (mod l^2)
        L2 = l * l
        cls = (-m * pow((md - l * m) % L2, -1, L2)) % L2
        c = (-m * pow(md % l, -1, l)) % l
        for p in byres[l][c]:
            if p <= Pm or p == l: continue
            N = md * p + m
            assert N % l == 0
            tot[l][0] += 1
            valid = (N // l - m * p) % l == 0          # N/l == n (mod l), n = m p
            if valid: tot[l][1] += 1
            if legendre((m * p) * (N // l), l) == 1: tot[l][2] += 1
            if valid != (p % L2 == cls): tot[l][3] += 1
print("(A) class claim, 300 random squarefree m < 3000, primes p <= %d" % PMAX)
print(" l   #(l|N)     valid-frac  1/l      legendre-frac  class-mismatches")
for l in LS:
    a, v, g, x = tot[l]
    print(" %-3d %-10d %.5f     %.5f  %.5f        %d" % (l, a, v / a, 1 / l, g / a, x))

# (B) and (C)
mism = 0; checked = 0; predC = 0.0; nC = 0; nCvalid = 0
SMALL = [l for l in range(2, 51) if spf[l] == l]
for n in range(2, NMAX + 1):
    fn = fac(n)
    if any(e > 1 for e in fn.values()): continue
    N = deriv_f(n, fn)
    if N < 2 or N > LIM: continue
    fN = fac(N)
    Nd = deriv_f(N, fN)
    for l, e in fN.items():
        if e != 1: continue
        checked += 1
        lhs = (n - N // l) % l == 0
        rhs = (Nd - n) % l == 0
        if lhs != rhs: mism += 1
    if sum(1 / p for p in fn) > 1 and all(e == 1 for e in fN.values()) and math.gcd(n, N) == 1:
        nC += 1
        pr = 1.0
        for l in SMALL:
            if n % l: pr *= 1 - (1 / l) * (1 - 1 / l)
        predC += pr
        if all((n - N // l) % l == 0 for l in fN if l <= 50):
            nCvalid += 1
model = predC / max(nC, 1)
print("(B) identity [n==N/l mod l] <=> [l | N'-n] for l||N, squarefree n<=%d: %d checks, %d mismatches" % (NMAX, checked, mism))
print("(C) squarefree n<=%d, sigma(n)>1, N=n' squarefree, (n,N)=1: %d; valid at all l<=50 dividing N: %d (%.5f); per-n model avg prod_{l<=50, l not| n}(1-(1/l)(1-1/l)) = %.5f"
      % (NMAX, nC, nCvalid, nCvalid / max(nC, 1), model))
