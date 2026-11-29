"""ref_certify.py -- referee's independent exact certificate for TREE5 (Theorem E, c = 11324/10000).

Written from PROOF.md section 8 (the per-band definitions) without reusing certify_tree5.py code.
Per band with left end beta (the proof's parameters are evaluated at the band's left end, K at its right end):
  z_cut = min(beta, 1/(2c - beta)), w2 = z_cut - 2e1, w1 = c - 1/(2 beta) + e1, z0 = w2 - w1, K = 1/(2(beta + eps)), c' = c - K.
Part A: CONTINUOUS check.  Every inequality f(beta) is shown >= 0 (or > 0) for EVERY real beta in [r1 - 2 eps, r2] by adaptive
        bisection with exact rational monotone enclosures (K decreasing; z_cut, w2, w1, c' increasing in beta).  This covers any
        band grid whatsoever ("rigorous between grid points").
Part B: DISCRETE check on the referee's own band grid (own root enclosure by rational bisection), every band, exact.
Part C: binding check at c + 1e-4 and exact location of the ceiling (bisection in c on the discrete grid), plus the
        epsilon -> 0 closed form (2c - 1)^2 = 8/5.
Part D: item 4 identities (TREE4's S3, SB1, LJ1, JJ as multiples of 3w2 - 4w1), checked exactly at every band of the grid.
Usage: nice -n 19 python3 -I -B ref_certify.py [c*10^4]
"""
import sys
from fractions import Fraction as Fr

c = Fr(int(sys.argv[1]), 10000) if len(sys.argv) > 1 else Fr(11324, 10000)
e1 = Fr(1, 10**5); eps = Fr(1, 2 * 10**5)

def roots(c, prec=Fr(1, 10**18)):
    """rational lo1 <= r1 <= hi1, lo2 <= r2 <= hi2 for t^2 - 2ct + 1 = 0 by bisection (sign changes)."""
    f = lambda t: t * t - 2 * c * t + 1
    def bis(lo, hi):           # f(lo), f(hi) of opposite sign
        flo = f(lo)
        while hi - lo > prec:
            mid = (lo + hi) / 2
            if (f(mid) > 0) == (flo > 0): lo, flo = mid, f(mid)
            else: hi = mid
        return lo, hi
    l1, h1 = bis(Fr(1, 2), Fr(1)); l2, h2 = bis(Fr(1), Fr(2))
    assert f(l1) > 0 >= f(h1) or f(l1) >= 0 > f(h1)
    return l1, h1, l2, h2

def par(b, c):
    zc = min(b, 1 / (2 * c - b)); w2 = zc - 2 * e1; w1 = c - 1 / (2 * b) + e1
    K = 1 / (2 * (b + eps))
    return zc, w2, w1, K

# ---- inequalities: exact value at a point, and a rigorous lower bound on [lo, hi] ----
def point(b, c):
    zc, w2, w1, K = par(b, c); z0 = w2 - w1; cp = c - K
    return {
        'SB2': K + w2 - w1 / 4 - c,
        'L8': K + Fr(5, 6) * w2 - c,
        'JJp': K + Fr(7, 8) * w2 - c,
        'R5A0': 4 * cp - 2 * w2,
        'R5A': 2 * (w2 - cp) - e1 + 1 / (4 * cp - 2 * w2) - c if 4 * cp - 2 * w2 > 0 else None,
        'R5B': K + Fr(3, 4) * w2 + z0 / 2 - c,
        'IIIb': w2 + K - c,
        'IIa': w1 + K - c,
        'I1': z0 - 3 * e1,
        'ord': w2 - w1,
        'Fg': c - 1 / (2 * zc),
        'Fg2': 11 - (c - 1 / (2 * zc)),
        'F': b / 2 + 1 / (2 * zc) - c,
        'zc': b - zc,
        'mu_lo': w2 / 2 - Fr(3, 10),     # Lemma 4 level mu >= w2/2 must stay in a fixed compact range (>0.3)
        'mu_hi': Fr(9, 10) - w1,
    }
STRICT = {'R5A0', 'I1', 'ord', 'Fg', 'mu_lo', 'mu_hi'}

def lower(lo, hi, c):
    zl, w2l, w1l, Kl = par(lo, c); zh, w2h, w1h, Kh = par(hi, c)
    # K decreasing, w2 & w1 & zc increasing, c' = c - K increasing
    cpl, cph = c - Kl, c - Kh
    out = {
        'SB2': Kh + w2l - w1h / 4 - c,
        'L8': Kh + Fr(5, 6) * w2l - c,
        'JJp': Kh + Fr(7, 8) * w2l - c,
        'R5A0': 4 * cpl - 2 * w2h,
        'R5B': Kh + Fr(3, 4) * w2l + (w2l - w1h) / 2 - c,
        'IIIb': w2l + Kh - c,
        'IIa': e1 - eps / (2 * lo * (lo + eps)),        # exact form of w1 + K - c, decreasing denominator
        'I1': w2l - w1h - 3 * e1,
        'ord': w2l - w1h,
        'Fg': c - 1 / (2 * zl),
        'Fg2': 11 - c + 1 / (2 * zh),
        'mu_lo': w2l / 2 - Fr(3, 10),
        'mu_hi': Fr(9, 10) - w1h,
    }
    if out['R5A0'] > 0:
        out['R5A'] = 2 * w2l - 2 * cph - e1 + 1 / (4 * cph - 2 * w2l) - c
    else:
        out['R5A'] = None
    return out

def ok(name, v):
    if v is None: return False
    return v > 0 if name in STRICT else v >= 0

def continuous(c, lo0, hi0):
    """adaptive bisection on [lo0, hi0]; returns per-inequality worst certified lower bound and #intervals."""
    names = ['SB2', 'L8', 'JJp', 'R5A0', 'R5A', 'R5B', 'IIIb', 'IIa', 'I1', 'ord', 'Fg', 'Fg2', 'mu_lo', 'mu_hi']
    worst = {}
    stack = [(lo0, hi0)]
    nint = 0
    while stack:
        lo, hi = stack.pop()
        L = lower(lo, hi, c)
        if all(ok(n, L[n]) for n in names):
            nint += 1
            for n in names:
                if n not in worst or L[n] < worst[n][0]: worst[n] = (L[n], lo, hi)
            continue
        if hi - lo < Fr(1, 10**12):
            return False, (lo, hi, {n: L[n] for n in names if not ok(n, L[n])}), nint
        mid = (lo + hi) / 2
        stack += [(lo, mid), (mid, hi)]
    return True, worst, nint

def main():
    l1, h1, l2, h2 = roots(c)
    print('c = %s = %.6f ; r1 in [%.15f, %.15f] ; r2 in [%.15f, %.15f]' % (c, float(c), float(l1), float(h1), float(l2), float(h2)))
    # The proof's bands start at R1 - eps with R1 <= r1 (author: R1 = c - s_hi) and end once beta + eps > R2 >= r2.
    # So every band left end lies in [R1 - eps, R2]  subset  [r1 - 2 eps, r2 + 1e-15].  Cover [l1 - 2 eps, h2 + 1e-12].
    LO, HI = l1 - 2 * eps, h2 + Fr(1, 10**12)
    good, worst, nint = continuous(c, LO, HI)
    print('\nPART A (continuous, every real beta in [%.9f, %.9f]): %s, %d certified intervals' % (float(LO), float(HI), 'PASS' if good else 'FAIL', nint))
    if good:
        for n, (v, lo, hi) in sorted(worst.items(), key=lambda t: t[1][0]):
            print('   %-6s certified lower bound >= %+.9f  (worst interval [%.6f, %.6f])' % (n, float(v), float(lo), float(hi)))
    else:
        print('   failure:', worst)
    # F and zc: identities; F needs beta <= r1 where z_cut = beta.  Check exactly on the grid below.
    # ---- PART B: discrete, own grid ----
    R1 = l1; R2 = h2
    bands = []
    j = 0
    while True:
        b = R1 - eps + j * eps; bands.append(b)
        if b + eps > R2: break
        j += 1
    mins = {}; nfail = 0
    for b in bands:
        P = point(b, c)
        for n, v in P.items():
            if not ok(n, v) and not (n in ('F', 'zc') and v == 0):
                nfail += 1
            if v is not None and (n not in mins or v < mins[n][0]): mins[n] = (v, b)
    print('\nPART B (own grid: %d bands, beta_0 = %.12f, last = %.12f): failures %d' % (len(bands), float(bands[0]), float(bands[-1]), nfail))
    for n, (v, b) in sorted(mins.items(), key=lambda t: t[1][0]):
        print('   %-6s min %+.9f at beta = %.6f' % (n, float(v), float(b)))
    # ---- PART D: identities on the grid ----
    bad = 0
    for b in bands:
        zc, w2, w1, K = par(b, c)
        dd = e1 - eps / (2 * b * (b + eps))
        S3 = 3 * w2 - 4 * w1
        if (K + Fr(3, 4) * w2 - c) != S3 / 4 + dd: bad += 1
        if (K + Fr(3, 2) * w2 - w1 - c) != S3 / 2 + dd: bad += 1
        if (Fr(3, 2) * w2 - 2 * w1) != S3 / 2: bad += 1
        if (K - c) != -w1 + dd: bad += 1
    print('\nPART D (item 4 identities SB1 = S3/4 + d, LJ1 = S3/2 + d, JJ = S3/2, K - c = -w1 + d; d = e1 - eps/(2b(b+eps))), exact at every band: %d mismatches' % bad)
    # ---- PART C: binding and ceiling ----
    def grid_min_SB2(cc):
        a1, b1, a2, b2 = roots(cc, Fr(1, 10**15))
        m = None; j = 0
        # SB2 is minimal near beta = 1: scan the bands within +-0.01 of 1, exact
        start = int((Fr(99, 100) - (a1 - eps)) / eps)
        for j in range(start, start + int(Fr(2, 100) / eps)):
            b = a1 - eps + j * eps
            zc, w2, w1, K = par(b, cc)
            v = K + w2 - w1 / 4 - cc
            if m is None or v < m[0]: m = (v, b)
        return m
    m0 = grid_min_SB2(c); m1 = grid_min_SB2(c + Fr(1, 10000))
    print('\nPART C: SB2 min near beta=1 at c: %+.4e (beta %.6f); at c+1e-4: %+.4e (beta %.6f) -> %s' % (
        float(m0[0]), float(m0[1]), float(m1[0]), float(m1[1]), 'fails above, as claimed' if m1[0] < 0 <= m0[0] else 'UNEXPECTED'))
    lo, hi = c, c + Fr(1, 10000)
    for _ in range(14):
        mid = (lo + hi) / 2
        if grid_min_SB2(mid)[0] >= 0: lo = mid
        else: hi = mid
    print('   ceiling of SB2 with the epsilons (grid): c in [%.9f, %.9f]; eps->0 closed form 1/2 + sqrt(10)/5 = %.9f' % (
        float(lo), float(hi), 0.5 + 10 ** 0.5 / 5))
    # closed form at eps -> 0, beta = 1: K = 1/2, w2 = 1/s, w1 = s/2 with s = 2c - 1: SB2 = 1/2 + 1/s - s/8 - (1+s)/2 = 1/s - 5s/8
    s2 = Fr(8, 5)
    print('   at eps->0, beta=1: SB2 = 1/s - 5s/8 (s = 2c - 1) vanishes iff s^2 = 8/5: check 1/s - 5s/8 = (8 - 5 s^2)/(8 s) -> 8 - 5*(8/5) = %s' % (8 - 5 * s2))
    allok = good and nfail == 0 and bad == 0 and m0[0] >= 0
    print('\nRESULT: %s' % ('ALL PASS' if allok else 'FAIL'))
    return 0 if allok else 1

if __name__ == '__main__':
    sys.exit(main())
