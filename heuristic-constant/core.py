"""Common pieces for the deterministic computation of the #307 heuristic constant.

Measure nu (normalized):  each prime p independently goes to P with prob w/(1+2w), to Q with prob w/(1+2w),
to neither with prob 1/(1+2w), where w = w(p):
    model 'set' : w = 1/p      (the 1/(M0 N0) weight on ordered disjoint prime-set pairs, normalized)
    model 'B'   : w = 1/(p-1)  (Bonfioli prop:f1: P(p|a) = P(p|a') = 1/(p+1))
s = sum_P 1/p, s' = sum_Q 1/q, sigma = s + s', delta = s - s', r = s s' = (sigma^2 - delta^2)/4.
Target: f(r0) = density of r at r0 (r0 = 1 is the #307 constant), computed by exponential tilting in sigma.
"""
import numpy as np

PMAX = 10**7


def primes_upto(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0].astype(np.float64)


_P = None


def allprimes():
    global _P
    if _P is None:
        _P = primes_upto(PMAX)
    return _P


def weight(p, model):
    if model == 'set':
        return 1.0 / p
    if model == 'B':
        return 1.0 / (p - 1.0)
    raise ValueError(model)


def tilted_pi(p, a, model):
    """tilted probability of going to P (= to Q) for each prime, tilt e^{a*sigma}."""
    w = weight(p, model)
    # pi = x/(1+2x), x = w e^{a/p}; written to avoid overflow
    return 1.0 / (2.0 + np.exp(-a / p) / w)


def tail_tilt_correction(a, model):
    """analytic remainder for primes > PMAX: there pi ~ w(1+a/p) ~ 1/p.
    returns (d mean sigma, d logLambda, d var sigma, d var delta) using sum_{p>X} 1/p^2 ~ 1/(X ln X)."""
    X = PMAX
    s2 = 1.0 / (X * np.log(X))  # sum_{p>X} 1/p^2
    # mean sigma: sum 2 pi /p ~ 2 s2 ; logLambda: sum log((1+2w e^{a/p})/(1+2w)) ~ sum 2 w (a/p) ~ 2 a s2
    return 2 * s2, 2 * a * s2, 2 * s2 * 0 + 0.0, 0.0


def tilt_stats(a, model, plist=None):
    p = allprimes() if plist is None else plist
    pi = tilted_pi(p, a, model)
    mean_sigma = np.sum(2 * pi / p)
    w = weight(p, model)
    lx = np.log(2 * w) + a / p   # log(2 w e^{a/p})
    logLam = np.sum(np.logaddexp(0.0, lx) - np.log1p(2 * w))
    var_sigma = np.sum(2 * pi * (1 - 2 * pi) / p**2)
    var_delta = np.sum(2 * pi / p**2)
    if plist is None:
        dm, dl, _, _ = tail_tilt_correction(a, model)
        mean_sigma += dm
        logLam += dl
    return mean_sigma, logLam, var_sigma, var_delta


def solve_tilt(sigma0, model, plist=None):
    lo, hi = -50.0, 1.0
    while tilt_stats(hi, model, plist)[0] < sigma0:
        hi *= 2
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if tilt_stats(mid, model, plist)[0] < sigma0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


if __name__ == '__main__':
    for model in ('set', 'B'):
        a = solve_tilt(2.0, model)
        m, L, vs, vd = tilt_stats(a, model)
        print(model, 'a=%.6f mean=%.9f log10Lambda=%.6f sd_sigma=%.3e sd_delta=%.4f' % (a, m, L / np.log(10), vs**.5, vd**.5))
