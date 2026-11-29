"""Independent referee check (REVIEW2) of the parameter inequalities of BASE.md §3.
Exact rational interval arithmetic + bisection over the whole beta range; algebraic reductions where a margin is tiny.
Written from scratch (does not import or copy the author's / first referee's scripts)."""
from fractions import Fraction as F

c0 = F(26, 25); eps = F(1, 10**4); e1 = F(1, 10**4); k = 26602

# rigorous enclosure of sqrt(51)/25 = sqrt(c0^2-1)
def isqrt_frac(n, den=10**12):
    # returns lo, hi with lo^2 <= n <= hi^2
    import math
    lo = F(math.isqrt(int(n * den * den)), den)
    hi = lo + F(1, den)
    assert lo * lo <= n <= hi * hi
    return lo, hi
s_lo, s_hi = isqrt_frac(c0 * c0 - 1)
r1_lo, r1_hi = c0 - s_hi, c0 - s_lo        # true r1 in [r1_lo, r1_hi]
r2_lo, r2_hi = c0 + s_lo, c0 + s_hi
print("r1 in [%.10f, %.10f]   r2 in [%.10f, %.10f]" % (r1_lo, r1_hi, r2_lo, r2_hi))
print("NOTE: BASE §3 line 280 states r1 = 0.7542430...; true r1 = %.7f (0.7542430 is r1 - eps)" % float(r1_lo))
BLO, BHI = r1_lo - eps, r2_hi              # superset of the band range [r1-eps, r2]

def zc(b):  return min(b, 1 / (2 * c0 - b))          # increasing in b
def w2(b):  return zc(b) - 2 * e1                    # increasing
def w1(b):  return c0 - 1 / (2 * b) + e1             # increasing
def dmin_of_w1(w): return max(e1, c0 - 1 / (2 * w) + e1)   # increasing in w1

def box(lo, hi):
    """interval enclosures of the parameters on beta in [lo,hi]"""
    W2 = (w2(lo), w2(hi)); W1 = (w1(lo), w1(hi))
    Z0 = (W2[0] - W1[1], W2[1] - W1[0])
    D = (dmin_of_w1(W1[0]), dmin_of_w1(W1[1]))
    INV = (1 / (2 * (hi + eps)), 1 / (2 * (lo + eps)))     # 1/(2(beta+eps))
    INVB = (1 / (2 * hi), 1 / (2 * lo))                     # 1/(2 beta)
    return W2, W1, Z0, D, INV, INVB

# each check returns (lower bound, upper bound) of the quantity on the box; needed: lower bound > threshold
def q_I1(b):  W2, W1, Z0, D, INV, INVB = b; return Z0[0] - e1, Z0[1] - e1                     # z0 - e1 > 0
def q_I2(b):  W2, W1, Z0, D, INV, INVB = b; return 3*W2[0] - 5*W1[1], 3*W2[1] - 5*W1[0]       # 3w2-5w1 > 0 (needed: >0 strictly)
def q_I3a(b): W2, W1, Z0, D, INV, INVB = b; return Z0[0] - e1 - 2*D[1], Z0[1] - e1 - 2*D[0]   # z0-e1-2dmin >= 0
def q_I3b(b): W2, W1, Z0, D, INV, INVB = b; return (2*Z0[0] - W1[1] - D[1] - e1), (2*Z0[1] - W1[0] - D[0] - e1)  # z0-e1-(w1-z0)-dmin > 0
def q_IIIb(b):  W2, W1, Z0, D, INV, INVB = b; return min(W2[0], 2*Z0[0]) + INV[0] - c0, min(W2[1], 2*Z0[1]) + INV[1] - c0
def q_T(b):   W2, W1, Z0, D, INV, INVB = b; return None
def q_IIIc(b):
    """III(c)/(d) exponent: 1/(2(beta+eps)) + min_{rho in [z0,w1]} [min(rho, w2-rho) + max(0, 2rho-w1)] - c0.
    Computed WITHOUT using I2 / the closed form: lower bound of the piecewise-linear min over a superset rho-range
    [z0_lo, w1_hi], evaluated with interval coefficients at the candidate breakpoints."""
    W2, W1, Z0, D, INV, INVB = b
    lo_r, hi_r = Z0[0], W1[1]
    if lo_r > hi_r:
        return F(10), F(10)    # vacuous
    # f(rho) >= min(rho, w2lo - rho) + max(0, 2rho - w1hi): monotone lower envelope, piecewise linear in rho;
    cands = {lo_r, hi_r}
    for c in (W2[0] / 2, W1[1] / 2):
        if lo_r <= c <= hi_r: cands.add(c)
    f = lambda r: min(r, W2[0] - r) + max(F(0), 2 * r - W1[1])
    m = min(f(r) for r in cands)
    return m + INV[0] - c0, None

checks = [("I1  z0 - e1 > 0", q_I1, 0), ("I2  3w2 - 5w1 > 0", q_I2, 0), ("I3a z0-e1-2dmin >= 0", q_I3a, 0),
          ("I3b z0-e1-(w1-z0)-dmin > 0", q_I3b, 0), ("IIIb' min(w2,2z0)+1/(2(b+eps))-c0 >= 0", q_IIIb, 0),
          ("III(c)/(d) 1/(2(b+eps))+min_rho f - c0 > 0", q_IIIc, 0)]

def certify(name, q, thr, lo=BLO, hi=BHI, maxdepth=40):
    stack = [(lo, hi, 0)]; nbox = 0; worst = None; worst_at = None; upper_min = None
    while stack:
        a, c, dpt = stack.pop(); nbox += 1
        v = q(box(a, c))
        if v[0] > thr:
            if worst is None or v[0] < worst: worst, worst_at = v[0], (a, c)
            continue
        if dpt >= maxdepth:
            print("  %s: NOT certified on [%.9f,%.9f] (lower %.3e)" % (name, a, c, float(v[0]))); return False
        m = (a + c) / 2; stack.append((a, m, dpt + 1)); stack.append((m, c, dpt + 1))
    print("%-48s certified > %s on [%.7f, %.7f]; %6d boxes; min certified lower bound %+.6f near beta=%.5f"
          % (name, thr, lo, hi, nbox, float(worst), float(worst_at[0])))
    return True

# pointwise true minima (fine scan, exact rationals) for reporting
def point(b):
    return dict(w1=w1(b), w2=w2(b), z0=w2(b) - w1(b), dmin=dmin_of_w1(w1(b)))

allok = True
for name, q, thr in checks:
    allok &= certify(name, q, thr)

# pointwise minima of each quantity on a fine rational grid (reporting only, not certification)
N = 20000
mins = {}
for i in range(N + 1):
    b = BLO + (BHI - BLO) * i / N
    p = point(b); W2, W1, Z0, D = p['w2'], p['w1'], p['z0'], p['dmin']
    vals = {"3w2-5w1": 3*W2 - 5*W1, "z0-e1-2dmin": Z0 - e1 - 2*D, "2z0-w1-dmin-e1": 2*Z0 - W1 - D - e1,
            "min(w2,2z0)+1/(2(b+eps))-c0": min(W2, 2*Z0) + 1/(2*(b+eps)) - c0, "z0-e1": Z0 - e1,
            "w1 - z0 (III(c) interval nonempty iff >0)": W1 - Z0, "w1/beta (theta0)": W1 / b}
    for kk, v in vals.items():
        if kk not in mins or v < mins[kk][0]: mins[kk] = (v, b)
maxtheta0 = max((w1(BLO + (BHI - BLO) * i / N) / (BLO + (BHI - BLO) * i / N)) for i in range(N + 1))
print("\nPointwise grid minima (reporting only):")
for kk, (v, b) in mins.items():
    print("  %-45s min %+.6f at beta=%.5f" % (kk, float(v), float(b)))
print("  max theta0 = w1/beta on grid: %.6f  (analytic max (c0+e1)^2/2 = %.6f at beta = 1/(c0+e1))" % (float(maxtheta0), float((c0+e1)**2/2)))

# algebraic (exact) checks of the tiny-margin inequalities
print("\nAlgebraic checks:")
# IIa: w1 + 1/(2(b+eps)) - c0 = e1 - eps/(2 b (b+eps)); the subtracted term is decreasing in b, so the min is at BLO
v = e1 - eps / (2 * BLO * (BLO + eps)); print("  IIa/IIb-1: w1+1/(2(b+eps))-c0 = e1 - eps/(2b(b+eps)) >= %.4e > 0 (min at beta=BLO): %s" % (float(v), v > 0))
print("  IIb2 (Sigma_1): dmin + 1/(2w1) - c0 >= e1 = 1e-4 pointwise BY DEFINITION of dmin (table's +1.4e-5 is a box artefact)")
# F: on [r1,r2], zc = 1/(2c0-b) so b/2 + (2c0-b)/2 = c0 identically; below r1 zc = b and b/2+1/(2b) - c0 > 0
v = (r1_lo - eps) / 2 + 1 / (2 * (r1_lo - eps)) - c0
print("  F: identity c0 on [r1,r2]; first band beta in [r1-eps,r1): beta/2+1/(2beta)-c0 >= 0 (value at r1-eps: %.4e)" % float(v))
print("  F first band is in fact vacuous: its beta3 in [r1-eps, r1) is outside the open interval (r1,r2), so Case 1 handles it.")
print("  E: eps/(2 beta^2) <= %.4e < e1: %s" % (float(eps / (2 * BLO**2)), eps / (2 * BLO**2) < e1))
print("  T: max w1 = w1(BHI) = %.6f < min beta = %.6f: %s" % (float(w1(BHI)), float(BLO), w1(BHI) < BLO))
lam = w2(BHI) + e1
print("  Lemma 3 modulus exponent lambda = max(w2)+e1 <= %.7f" % float(lam))
print("  K1: (k-2) e1 = %s >= c0: %s ;  K2: k e1 = %s > 2*lambda = %.7f: %s" % (float((k-2)*e1), (k-2)*e1 >= c0, float(k*e1), float(2*lam), k*e1 > 2*lam))
# (H1) checks for each Lemma-3 application, as exponent inequalities (variables' lower level minus modulus level >= e1)
print("\n(H1) exponent gaps (variable level - modulus level, need >= e1), worst case over the range:")
def gapcheck(name, f):
    g = min(f(BLO + (BHI - BLO) * i / 2000) for i in range(2001)); print("  %-60s min gap %+.6f  %s" % (name, float(g), "OK" if g >= e1 else "FAIL"))
gapcheck("IIa: zc - (w2+e1)", lambda b: zc(b) - (w2(b) + e1))
gapcheck("Sigma1: z0 - (z0-e1)", lambda b: e1)
gapcheck("IIb-1: (w2+e1) - w2", lambda b: e1)
gapcheck("III(b) direct, mod u^2 (u<e^{w1 S}): zc - w1", lambda b: zc(b) - w1(b))
gapcheck("III(b) swap, mod v^2 (v<e^{w1 S}): (w2+e1) - w1", lambda b: w2(b) + e1 - w1(b))
gapcheck("III(c), mod v^2: (w2+e1) - w1", lambda b: w2(b) + e1 - w1(b))
gapcheck("III(d), mod u^2: zc - w1", lambda b: zc(b) - w1(b))
print("\nALL CERTIFIED:", allok)

# Second pass: certify the margins AS STATED in BASE §3 (not needed for the proof, only ">e1+o(1)" is needed)
print("\nSecond pass: the document's stated margins")
stated = [("I2  3w2-5w1 >= 0.0764", q_I2, F(764, 10**4)),
          ("I3a z0-2dmin >= 0.0363  [q has -e1, so thr 0.0362]", q_I3a, F(362, 10**4)),
          ("I3b z0-(w1-z0)-dmin >= 0.0941 [thr 0.0940 with -e1]", q_I3b, F(940, 10**4)),
          ("IIIb' >= 0.2273", q_IIIb, F(2273, 10**4)),
          ("III(c)/(d) >= 0.0764 (doc: c0+0.0764)", q_IIIc, F(764, 10**4))]
for name, q, thr in stated:
    certify(name, q, thr, maxdepth=48)
