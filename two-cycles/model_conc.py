"""Numerics for SHARPER.md, Lemma M: concentration of the independent model
    Z = sum_{l in S, l <= V} X_l / l,   X_l ~ Bernoulli(1/(l-1)) independent,
at scale lam = 1/V, compared with
    P0 = prod_{l in S, l>=3} (1 - 1/(l-1))   (the atom at Z_min; Lemma M says Q ~ P0),
    1/log V, and the Kolmogorov-Rogozin quantity W^{-1/2}.
Monte Carlo: for each prime l, a Binomial(N, q_l) number of sample indices get +1/l.
Q(Z;lam) = max over windows [z, z+lam] of the empirical frequency.
Q_off = same but with the samples at the atom Z_min removed (intervals avoiding the atom).
Run: python3 -I model_conc.py   (needs numpy)
"""
import numpy as np, math, sys

rng = np.random.default_rng(307)

def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

def Qmax(v, lam):
    v = np.sort(v)
    j = np.searchsorted(v, v + lam * (1 + 1e-9), side='right')
    return (j - np.arange(len(v))).max() / len(v)

def run(V, N, excl):
    P = [int(l) for l in primes_upto(V) if l >= 3 and l not in excl]
    Z = np.full(N, 0.5 if 2 not in excl else 0.0)
    for l in P:
        if l <= 100:  # exact Bernoulli (index sampling with replacement would bias small l)
            Z[rng.random(N) < 1.0 / (l - 1)] += 1.0 / l
            continue
        k = rng.binomial(N, 1.0 / (l - 1))
        if k:
            idx = rng.integers(0, N, size=k)  # duplicates add once: hit prob 1-exp(-q), rel. bias <= q/2 <= 0.5%
            Z[idx] += 1.0 / l
    P0 = math.prod(1 - 1 / (l - 1) for l in P)
    W = sum(1 / (l - 1) for l in P)
    lam = 1.0 / V
    zmin = Z.min()
    q = Qmax(Z, lam)
    off = Z[Z > zmin + 1e-15]
    qoff = Qmax(off, lam) * len(off) / N
    patom = np.mean(Z <= zmin + 1e-15)
    return q, qoff, patom, P0, W

print("V  excluded  N  Q(Z;1/V)  Q_off_atom  Pr[atom]  P0  Q/P0  1/logV  W^-1/2")
for V, N in [(10**3, 2 * 10**7), (10**4, 2 * 10**7), (10**5, 2 * 10**7), (10**6, 10**7)]:
    for excl in [(), (3, 5, 7, 11, 13), (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)]:
        q, qoff, pa, P0, W = run(V, N, set(excl))
        print("%d %s %d %.5f %.5f %.5f %.5f %.3f %.5f %.4f" % (
            V, "none" if not excl else "3..%d" % max(excl), N, q, qoff, pa, P0, q / P0,
            1 / math.log(V), W ** -0.5))
        sys.stdout.flush()
