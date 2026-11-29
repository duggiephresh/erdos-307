"""Exact-rational interval certification of the numerical inequalities of
the draft of BASE.md over the WHOLE beta range, plus the savings the
proof needs but does not list (IIa, IIb-2, forced supply, III(b) fallback when V > U).

beta = lower end of the band [beta, beta+eps] containing beta_3.
Range: beta in [r1 - eps, r2], r1,2 = c0 -/+ sqrt(c0^2-1) (outer rational enclosures).
Every quantity is monotone in beta (stated per line), so on a box [lo,hi] we bound
each side by endpoint values; boxes are bisected until every inequality is certified.
"""
from fractions import Fraction as F
import math, sys

c0 = F(104, 100); eps = F(1, 10**4); e1 = F(1, 10**4)
# rational enclosure of the roots
s = F(math.sqrt(float(c0*c0-1))).limit_denominator(10**9)
while s*s > c0*c0-1: s -= F(1,10**9)
r1 = c0 - s - F(1,10**9)  # <= true lower root
s2 = s
while s2*s2 < c0*c0-1: s2 += F(1,10**9)
r2 = c0 + s2              # >= true upper root
LO, HI = r1 - eps, r2

def zcut(b):  # = 1/(2c0-b) inside range (checked below), increasing in b
    return min(b, 1/(2*c0-b))
def w2(b): return zcut(b) - 2*e1                 # increasing
def w1(b): return c0 - 1/(2*b) + e1              # increasing
def dmin_of(w): return max(e1, c0 - 1/(2*w) + e1)  # increasing in w

def f4_lower(w1lo, w1hi, w2lo, z0lo):
    # lower bound of min_{rho in [z0,w1]} min(rho, w2-rho) + max(0, 2rho-w1)
    # using superset range [z0lo, w1hi], w2 -> w2lo, w1 inside max -> w1hi.
    # piecewise linear in rho: min at endpoints/breakpoints.
    a, bnd = z0lo, w1hi
    cands = {a, bnd, w2lo/2, w1hi/2}
    best = None
    for r in cands:
        if a <= r <= bnd:
            v = min(r, w2lo - r) + max(F(0), 2*r - w1hi)
            best = v if best is None else min(best, v)
    return best

def check_box(lo, hi):
    """return dict of margins (lower bounds) on [lo,hi]."""
    W1lo, W1hi = w1(lo), w1(hi)
    W2lo, W2hi = w2(lo), w2(hi)
    Z0lo, Z0hi = W2lo - W1hi, W2hi - W1lo
    Dlo, Dhi = dmin_of(W1lo), dmin_of(W1hi)
    m = {}
    m['zcut_is_1/(2c0-b)'] = min(lo - 1/(2*c0-lo), hi - 1/(2*c0-hi))  # >=0 wanted (b>=zcut)
    m['I1 w2-w1>0'] = Z0lo
    m['I2 z0-0.0764-2(w1-z0)'] = Z0lo - F(764,10**4) - 2*(W1hi - Z0lo)
    m['I3a z0-0.0363-2dmin'] = Z0lo - F(363,10**4) - 2*Dhi
    m['I3b z0-0.0941-(w1-z0)-dmin'] = Z0lo - F(941,10**4) - (W1hi - Z0lo) - Dhi
    m['I4 (1/2b+f)-c0-0.0765'] = 1/(2*hi) + f4_lower(W1lo, W1hi, W2lo, Z0lo) - c0 - F(765,10**4)
    # savings the proof needs (unlisted in the claim's inequality list)
    m['IIa w1+1/(2(b+eps))-c0'] = W1lo + 1/(2*(hi+eps)) - c0
    m['IIb2 dmin+1/(2w1)-c0'] = min(Dlo + 1/(2*W1hi), Dhi + 1/(2*W1hi)) - c0  # dmin>=c0-1/(2w1)+e1
    m['forced b/2+1/(2zcut)-c0'] = lo/2 + (2*c0-hi)/2 - c0 if True else None
    m['IIIb w2+1/(2(b+eps))-c0'] = W2lo + 1/(2*(hi+eps)) - c0
    m['IIIb-fallback min(w2,2z0)+1/(2(b+eps))-c0'] = min(W2lo, 2*Z0lo) + 1/(2*(hi+eps)) - c0
    m['window z0>e1 (greedy/Lemma3 margins)'] = Z0lo - e1
    m['Lemma3 needs d<=e^S: w2+e1-1'] = -(W2hi + e1 - 1)   # >=0 iff hypothesis d<=e^S holds
    return m

def run():
    stack = [(LO, HI)]
    worst = {}
    fails = {}
    nbox = 0
    while stack:
        lo, hi = stack.pop()
        m = check_box(lo, hi); nbox += 1
        bad = [k for k, v in m.items() if v < 0 and not k.startswith('Lemma3') and not k.startswith('forced')]
        if bad and hi - lo > F(1, 10**6):
            mid = (lo+hi)/2; stack += [(lo, mid), (mid, hi)]; continue
        for k, v in m.items():
            if k not in worst or v < worst[k][0]: worst[k] = (v, lo, hi)
    return worst, nbox

if __name__ == '__main__':
    print('range beta in [%.7f, %.7f]' % (LO, HI))
    worst, n = run()
    print('boxes', n)
    for k, (v, lo, hi) in worst.items():
        print('%-45s min margin %+.6f  at beta in [%.6f,%.6f]  %s' % (k, float(v), float(lo), float(hi), 'OK' if v >= 0 else 'FAIL'))
    # forced-supply: exact identity when zcut=1/(2c0-b): b/2 + (2c0-b)/2 = c0 exactly (margin 0, o(1) only)
    # pointwise table
    print('\nbeta   w1      w2      z0      dmin    I4-margin  fallbackIIIb')
    for i in range(0, 11):
        b = LO + (HI-LO)*F(i,10)
        W1, W2 = w1(b), w2(b); Z0 = W2-W1; D = dmin_of(W1)
        print('%.4f %.4f %.4f %.4f %.4f %+.4f %+.4f' % (b, W1, W2, Z0, D,
              float(1/(2*b)+f4_lower(W1,W1,W2,Z0)-c0), float(min(W2,2*Z0)+1/(2*(b+eps))-c0)))
