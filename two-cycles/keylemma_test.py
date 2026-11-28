"""Numerical sanity check of the KEY LEMMA (two-cycles/NOTES.md, Lemma 2):
for squarefree m, the values sigma(m'p+m), p <= Y prime, p not dividing m,
are anti-concentrated, where sigma(N) = sum_{l | N} 1/l.

Outputs, per sampled m:
  hit  = fraction of p with sigma(m'p+m) in the cycle window J_m
         = [1/(sigma(m)+1/P+(m)), 1/sigma(m)]  (the exact 2-cycle window)
  Q(d) = max over intervals of length d of the fraction of p with sigma in it
  W    = sum_{3<=l<=V, l not | m m'} 1/(l-1), V = 1000 (the model's KR weight)
Run: nice -n 15 python3 -I keylemma_test.py
"""
import numpy as np, math, random, sys

Y = 10**6
MMAX = 10**4
random.seed(307)

def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]

P_small = primes_upto(200000)
isprime_t = np.zeros(Y + 1, dtype=bool); isprime_t[primes_upto(Y)] = True

def factor(n):
    f = []
    for p in P_small:
        if p * p > n: break
        if n % p == 0:
            f.append(int(p))
            while n % p == 0: n //= p
    if n > 1: f.append(n)
    return f

def sqfree(n):
    for p in P_small:
        if p * p > n: return True
        if n % (p * p) == 0: return False
    return True

def sig_of(fs): return sum(1.0 / q for q in fs)

def sigma_values(m, mp):
    t = np.arange(Y + 1, dtype=np.int64)
    N = mp * t + m
    rem = N.copy()
    sig = np.zeros(Y + 1)
    lim = int(math.isqrt(int(N[-1]))) + 1
    for l in P_small:
        if l > lim: break
        l = int(l)
        if mp % l == 0:
            continue  # l | m' => l never divides N (gcd(m,m')=1)
        c = (-m * pow(mp, -1, l)) % l
        idx = slice(c, Y + 1, l)
        sig[idx] += 1.0 / l
        sub = rem[idx] // l
        while True:
            mask = (sub % l == 0)
            if not mask.any(): break
            sub[mask] //= l
        rem[idx] = sub
    big = rem > 1
    sig[big] += 1.0 / rem[big]
    keep = isprime_t.copy()
    for q in factor(m): keep[q] = False
    keep[0] = keep[1] = False
    return sig[keep]

def Q(vals, d):
    v = np.sort(vals)
    j = np.searchsorted(v, v + d, side='right')
    return (j - np.arange(len(v))).max() / len(v)

def W(m, mp, V=1000):
    return sum(1.0 / (l - 1) for l in P_small if 3 <= l <= V and m % l and mp % l)

# sample: squarefree m <= 1e4 with >=2 prime factors; half with sigma(m) > 2/3 (the relevant ones)
cands = [m for m in range(6, MMAX + 1) if sqfree(m) and len(factor(m)) >= 2]
rel = [m for m in cands if sig_of(factor(m)) > 2 / 3]
samp = random.sample(rel, 60) + random.sample(cands, 40)
print(f"# Y={Y}; {len(cands)} squarefree composite m<=1e4, {len(rel)} with sigma(m)>2/3; sampled {len(samp)}")
print("m sigma(m) P+(m) |J_m| W hit Q(1e-1) Q(1e-2) Q(1e-3) Q(1e-4) Q(|J_m|)")
rows = []
for m in samp:
    fs = factor(m); s = sig_of(fs); mp = int(round(m * s)); P = max(fs)
    assert mp == sum(m // q for q in fs)
    vals = sigma_values(m, mp)
    lo, hi = 1 / (s + 1 / P), 1 / s
    hit = np.mean((vals >= lo) & (vals <= hi))
    r = (m, s, P, hi - lo, W(m, mp), hit, Q(vals, 1e-1), Q(vals, 1e-2), Q(vals, 1e-3), Q(vals, 1e-4), Q(vals, hi - lo))
    rows.append(r)
    print("%d %.4f %d %.2e %.3f %.5f %.4f %.4f %.5f %.5f %.5f" % r)
    sys.stdout.flush()
R = np.array([r[1:] for r in rows])
print("# max hit fraction %.5f ; mean %.5f" % (R[:, 4].max(), R[:, 4].mean()))
print("# max Q(1e-2) %.4f max Q(1e-3) %.5f max Q(1e-4) %.5f max Q(|J_m|) %.5f" % (R[:, 6].max(), R[:, 7].max(), R[:, 8].max(), R[:, 9].max()))
print("# KR-model reference W^{-1/2}: min W %.3f -> %.3f" % (R[:, 3].min(), R[:, 3].min() ** -0.5))
