#!/usr/bin/env python3
"""Effective bound of WINDOW.md (Theorem E).  Run with /usr/bin/python3 (needs numpy, mpmath).

Evaluates the explicit inequality of WINDOW.md Theorem E:

  N(x) <= 2 * [ Psi*(x, z) + Psi*(X x, z) + x * SUM_{pairs (i,j)} B_ij ],     z = 2^t0,

  X      = sum of 1/p over the first k primes, k = max{k : p_1...p_k <= x}     (>= sigma(n), n <= x squarefree)
  B_ij   = (1+X)/D + 2 X K D^3 (2^-i + 2^-j),   D >= 1 an integer chosen per pair,
  K      = log(X x) / log(2 D^2),
  pairs  : t0 <= i <= floor(log2 x),  t0 <= j <= floor(log2(X x)),
  Psi*(y,z) <= y^a * exp( S(a,z) ),  0 < a < 1 (Rankin, squarefree z-smooth integers),
  S(a,z) <= sum_{p <= y0} p^-a + 1.01624 * (Ei((1-a) log z) - Ei((1-a) log y0))
            + y0^-a / log y0 * (1.01624 y0 - theta(y0))          (Rosser-Schoenfeld theta(t) < 1.01624 t),
  y0 = 10^7, sum and theta(y0) computed exactly.

Every quantity is an upper bound computed in floating point with log2 bookkeeping; pairs with |i-j| >= GAP are
bounded using h = 2^-min(i,j) (1 + 2^-GAP) (B is increasing in h for fixed D).
"""
import math, sys
import numpy as np
import mpmath as mp

mp.mp.dps = 30
Y0 = 10**7
GAP = 60
C_RS = 1.01624

def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

PR = primes_upto(Y0)
LNP = np.log(PR.astype(np.float64))
THETA_Y0 = float(LNP.sum())

def X_of(log10x):
    """max sigma(n) over squarefree n <= x: sum 1/p over first k primes with primorial <= x."""
    lnx = log10x * math.log(10)
    acc = 0.0; s = 0.0
    for p, lp in zip(PR.tolist(), LNP.tolist()):
        if acc + lp > lnx: break
        acc += lp; s += 1.0 / p
    return s

def S_upper(a, lnz):
    """upper bound for sum_{p <= z} p^-a  (ln z = lnz)."""
    if lnz <= math.log(Y0):
        m = LNP <= lnz
        return float(np.exp(-a * LNP[m]).sum())
    base = float(np.exp(-a * LNP).sum())
    b = 1.0 - a
    integ = float(mp.ei(b * lnz) - mp.ei(b * math.log(Y0)))
    corr = math.exp(-a * math.log(Y0)) / math.log(Y0) * (C_RS * Y0 - THETA_Y0)
    return base + C_RS * integ + corr

def log_psi_star(lny, lnz):
    """natural log of the Rankin upper bound for #{n <= y squarefree, P+(n) <= z}, minimised over a."""
    f = lambda a: a * lny + S_upper(a, lnz)
    lo, hi = 0.3, 0.999999
    for _ in range(70):
        m1 = lo + (hi - lo) / 3; m2 = hi - (hi - lo) / 3
        if f(m1) < f(m2): hi = m2
        else: lo = m1
    a = (lo + hi) / 2
    return min(f(a), lny), a        # trivial bound y also allowed

def int_D(logD2):
    """integer D >= 1 near 2^logD2, returned with its exact log2."""
    if logD2 <= 0: return 1, 0.0
    if logD2 < 50:
        D = max(1, int(2 ** logD2))
    else:
        e = int(math.floor(logD2)) - 50
        D = int(2 ** (logD2 - e)) << e
    return D, math.log2(D)

def log2_pair_bound(lnx, X, log2h):
    """log2 of min over integer D of (1+X)/D + 2 X K D^3 h, where log2 h is given."""
    lnXx = lnx + math.log(X)
    best = None
    # stationary point of (1+X)/D + 2XK D^3 h (K treated as fixed, then re-evaluated): D^4 = (1+X)/(6 X K h)
    K = lnXx / math.log(2.0)
    for _ in range(3):
        logDs = (math.log2(1 + X) - math.log2(6 * X * K) - log2h) / 4
        D, lD = int_D(logDs)
        K = lnXx / (math.log(2.0) + 2 * lD * math.log(2.0))
    for cand in (logDs - 1, logDs - 0.5, logDs, logDs + 0.5, logDs + 1):
        D, lD = int_D(cand)
        K = lnXx / (math.log(2.0) + 2 * lD * math.log(2.0))
        if K < 1: K = 1.0
        t1 = math.log2(1 + X) - lD
        t2 = math.log2(2 * X * K) + 3 * lD + log2h
        v = max(t1, t2) + math.log2(1 + 2 ** (-abs(t1 - t2)))
        if best is None or v < best: best = v
    return best

def log2_sum(vals):
    mx = max(vals)
    return mx + math.log2(sum(2 ** (v - mx) for v in vals))

def per_t_log2(lnx, X):
    """dict t -> log2 of the contribution of all pairs with min(i,j) = t (divided by x)."""
    Imax = int(math.floor(lnx / math.log(2)))
    Jmax = int(math.floor((lnx + math.log(X)) / math.log(2)))
    out = {}
    for t in range(1, max(Imax, Jmax) + 1):
        vals = []
        if t <= Imax and t <= Jmax:
            vals.append(log2_pair_bound(lnx, X, -t + 1.0))       # h = 2 * 2^-t
        for d in range(1, GAP):
            mult = (1 if (t <= Imax and t + d <= Jmax) else 0) + (1 if (t <= Jmax and t + d <= Imax) else 0)
            if mult:
                vals.append(math.log2(mult) + log2_pair_bound(lnx, X, -t + math.log2(1 + 2 ** -d)))
        mult = max(0, Jmax - (t + GAP) + 1) * (1 if t <= Imax else 0) + max(0, Imax - (t + GAP) + 1) * (1 if t <= Jmax else 0)
        if mult:
            vals.append(math.log2(mult) + log2_pair_bound(lnx, X, -t + math.log2(1 + 2 ** -GAP)))
        if vals: out[t] = log2_sum(vals)
    return out

_CACHE = {}
def pair_sum_log2(lnx, X, t0):
    """log2 of SUM_{pairs with min(i,j) >= t0} B_ij (divided by x)."""
    key = (lnx, X)
    if key not in _CACHE:
        pt = per_t_log2(lnx, X)
        ts = sorted(pt)
        suf = {}; acc = None
        for t in reversed(ts):
            acc = pt[t] if acc is None else max(acc, pt[t]) + math.log2(1 + 2 ** (-abs(acc - pt[t])))
            suf[t] = acc
        _CACHE[key] = suf
    return _CACHE[key][t0]

def total_log10(log10x, t0, X):
    lnx = log10x * math.log(10)
    lnz = t0 * math.log(2)
    lp1, a1 = log_psi_star(lnx, lnz)
    lp2, a2 = log_psi_star(lnx + math.log(X), lnz)
    ps = pair_sum_log2(lnx, X, t0)
    # N <= 2 (Psi1 + Psi2 + x 2^ps)
    terms_ln = [lp1, lp2, lnx + ps * math.log(2)]
    mx = max(terms_ln)
    tot_ln = math.log(2) + mx + math.log(sum(math.exp(v - mx) for v in terms_ln))
    return tot_ln / math.log(10), lp1 / math.log(10), lp2 / math.log(10), (lnx + ps * math.log(2)) / math.log(10), a1

def optimise(log10x):
    X = X_of(log10x)
    lnx = log10x * math.log(10)
    # coarse scan in t0 then refine
    guess = int(math.sqrt(2 * lnx * math.log(lnx)) / math.log(2))
    best = None
    for t0 in range(max(4, guess // 3), 3 * guess, max(1, guess // 40)):
        r = total_log10(log10x, t0, X)
        if best is None or r[0] < best[1][0]: best = (t0, r)
    t_c = best[0]
    step = max(1, guess // 40)
    for t0 in range(max(4, t_c - step), t_c + step + 1):
        r = total_log10(log10x, t0, X)
        if r[0] < best[1][0]: best = (t0, r)
    return X, best

if __name__ == "__main__":
    xs = [int(a) for a in sys.argv[1:]] or [100, 200, 500, 1000]
    print("Theorem E evaluated (all logs base 10).  N(x) <= 2[Psi*(x,z)+Psi*(Xx,z)+x*PairSum]")
    print(" log10 x |   X     | t0=log2 z | log10 Psi*(x,z) | log10 Psi*(Xx,z) | log10 x*PairSum | log10 N-bound | log10(N/x) | c_eff=-ln(N/x)/sqrt(L log L)")
    for k in xs:
        X, (t0, r) = optimise(k)
        tot, l1, l2, l3, a = r
        L = k * math.log(10)
        ceff = -(tot - k) * math.log(10) / math.sqrt(L * math.log(L))
        print(f" {k:7d} | {X:.4f} | {t0:9d} | {l1:15.3f} | {l2:16.3f} | {l3:15.3f} | {tot:13.3f} | {tot-k:10.3f} | {ceff:.4f}")
