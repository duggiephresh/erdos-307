"""ref_cert.py -- independent referee certificate for TREE8.md (written from the PROOF's statements, not from
certify_tree8.py).  Exact rationals (fractions.Fraction) in every decision; floats only for printing.

Usage:  python3 -I -B ref_cert.py 0 [c]      Layer 0   (default c = 129099/100000, e1 = 1e-6, k = 1300000)
        python3 -I -B ref_cert.py 1 [c]      Layer 1   (default c = 141420/100000, e1 = 1e-6, k = 4500000)

Method (Layer 0, rows JL-S1 and JL-M2).  Unlike the author's certificate, the S1 analysis is NOT split into the branches
B / Aii / Ai: both S1 and M2 are certified on the full variable set (kappa, mu, rho, pi, tau) with only the constraints that
the PROOF derives:
   Fact L   mu <= kappa + 2e1;    Fact N   mu <= A_X or mu >= B_X;    Fact N'  mu + tau <= A_X or mu + tau >= B_X;
   (U1) tau + rho <= A_X;  (U2) tau <= pi - z_X;  (U3) pi <= rho;  (U4) pi + rho >= B_X;  tau >= 0;  (M2) 2 pi + tau <= A_X;
   (each relaxed by SL = 1e-9, which absorbs the o(1)'s), and the two counts exactly as stated:
   T'  = K + rho + pi/2 + tau/2                          (Lemma T', sigma = rho since j = 1)
   CJ  = 1/(2 mu) + G,  S1: G = min(2 rho, zeta) - tau;  M2: G = max(G1, G2) with
         G1 = min(2 pi, zeta) - tau,   G2 = (pi - tau) + min(pi, rho - pi) + min(rho, zeta - rho)  only where rho <= zeta - GAP,
   zeta = mu - 2e1.  (CJ is capped at 1/(2mu) + (k-2)e1 >= c, so the cap is harmless; K1 is checked.)
 tau is eliminated EXACTLY: T' has slope +1/2 and CJ slope -1 in tau, so on a tau-interval [t_lo, t_hi]
   min_tau max(T', CJ) = max(T'(t_lo), CJ(t_hi), (2/3)T' + (1/3)CJ)     [the last is tau-free].
 The remaining 4-D (kappa, mu, rho, pi) is covered by an adaptive box certificate with valid lower bounds on every box.
Row J2: 1/(2k) + (5/6)(k - 2e1) >= c for all k (exact discriminant).  JJ, LL, WIN, K1 closed forms (exact).
Layer 1: row J value 1/(2k) + k - 4e1 (k <= 2), T' (k >= 2), LL, WIN by exact discriminants; K1, K1c.
"""
from fractions import Fraction as F
import sys, time

layer = int(sys.argv[1]) if len(sys.argv) > 1 else 0
c = F(sys.argv[2]) if len(sys.argv) > 2 else (F(129099, 100000) if layer == 0 else F(141420, 100000))
e1 = F(1, 10 ** 6)
k = 1300000 if layer == 0 else 4500000
SL = F(1, 10 ** 9)
GAP = F(1, 10 ** 9)
KMIN, KMAX = 1 / (2 * c), F(11)
ok_all = True


def rep(name, val, ok):
    global ok_all
    ok_all &= bool(ok)
    print('%-70s %+.3e  %s' % (name, float(val), 'OK' if ok else 'FAIL'))


def quad_nonneg(a, b, c0):
    """a x^2 - b x + c0 >= 0 for all real x>0 (a>0, b>0): iff b^2 <= 4 a c0.  Returns (ok, 4ac - b^2)."""
    d = 4 * a * c0 - b * b
    return d >= 0, d


print('REFEREE certificate, layer %d, c = %s = %.7f, e1 = %s, k = %d, SL = GAP = 1e-9' % (layer, c, float(c), e1, k))
rep('K1   (k-2)e1 - c >= 0', (k - 2) * e1 - c, (k - 2) * e1 >= c)
# LL: 1/(2k) + k - 4e1 >= c  <=>  k^2 - (c+4e1)k + 1/2 >= 0  for all k > 0
okLL, d = quad_nonneg(F(1), c + 4 * e1, F(1, 2))
rep('LL   1/(2k)+k-4e1 >= c  for all k   [disc 2-(c+4e1)^2, x4]', d, okLL)
# WIN: z_X = k + 1/(2k) - c - 2e1 >= 2e1, strict (fixed positive minimum)
rep('WIN  z_X - 2e1 > 0 for all k        [same discriminant, strict]', d, d > 0)

if layer == 1:
    rep('K1c  k e1 - c - 3 >= 0  (Lemma C error over D0 <= e^{3S})', k * e1 - c - 3, k * e1 >= c + 3)
    rep('J1   row J, kappa <= 2: 1/(2k)+k-4e1 >= c  (= LL discriminant)', d, okLL)
    # kappa >= 2: T' = 1/(2k) + (3/4)(k - 2e1) is increasing for k >= sqrt(2/3); value at 2
    v = F(1, 4) + F(3, 4) * (2 - 2 * e1) - c
    rep("J1'  row J, kappa >= 2: 1/4 + (3/4)(2-2e1) - c >= 0", v, v >= 0)
    # J^vdC needs, besides LL's inequality: lambda = 3 range (l < 3k/2 <= 3) and the (C1) margin: max(pi,l-pi/2)+3e1 <= k - e1
    # (pi < A_X = k - 2e1 - z_X <= k - 4e1 under WIN; l - pi/2 <= k - 4e1 by the branch condition)  -- symbolic, no numbers
    for cc in (c + F(1, 10 ** 5),):
        okb, db = quad_nonneg(F(1), cc + 4 * e1, F(1, 2))
        print('binding check: c = %.5f  LL/J1/WIN discriminant %+.3e (%s)' % (float(cc), float(db), 'ok' if okb else 'FAILS as expected'))
    print('RESULT:', 'ALL PASS' if ok_all else 'SOME FAIL')
    sys.exit(0 if ok_all else 1)

# ---------------- Layer 0 ----------------
# J2: 1/(2k) + (5/6)(k - 2e1) >= c  <=>  (5/6)k^2 - (c + (5/3)e1)k + 1/2 >= 0
okJ2, dJ2 = quad_nonneg(F(5, 6), c + F(5, 3) * e1, F(1, 2))
rep('J2   1/(2k)+(5/6)(k-2e1) >= c all k   [4ac-b^2 = 5/3-(c+5e1/3)^2]', dJ2, okJ2)
# JJ: (1/2)(1/(2kV)+kV-2e1) + (1/2)(1/(2kU)+(3/4)(kU-2e1)) >= c ; each term minimised independently
# sqrt lower bounds exact
def sqrt_lo(x, digits=15):
    D = 10 ** digits
    lo, hi = 0, int(x * D * D) + D
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if F(mid * mid, D * D) <= x: lo = mid
        else: hi = mid
    return F(lo, D)
vJJ = (sqrt_lo(F(2)) - 2 * e1) / 2 + (sqrt_lo(F(3, 2)) - F(3, 2) * e1) / 2 - c
rep('JJ   (sqrt2 - 2e1)/2 + (sqrt(3/2) - 1.5e1)/2 - c >= 0', vJJ, vJJ >= 0)


def lb_box(bx, typ):
    """Valid lower bound of min over tau of max(T', CJ) on the 4-D box, or None if the box is infeasible."""
    k0, k1, m0, m1, r0, r1, p0, p1 = bx
    Klo = 1 / (2 * k1)
    Ahi = c - 1 / (2 * k1)
    Blo = k0 - 2 * e1
    zlo = k0 + 1 / (2 * k1) - c - 2 * e1
    # feasibility (necessary conditions, each relaxed by SL)
    if m0 > k1 + 2 * e1 + SL: return None                       # Fact L
    if m0 > Ahi + SL and m1 < Blo - SL: return None             # Fact N
    if p0 > r1 + SL: return None                                # (U3)
    if p1 + r1 < Blo - SL: return None                          # (U4)
    tmax = min(Ahi + SL - r0, p1 - zlo + SL)                    # (U1), (U2): upper bound of tau
    if typ == 'M2': tmax = min(tmax, Ahi + SL - 2 * p0)         # (M2)
    if tmax < 0: return None
    # lower bound for rho + pi/2
    X1 = max(r0 + p0 / 2, Blo - SL - p1 / 2, F(3, 4) * (Blo - SL) - SL / 4)
    imu = 1 / (2 * m1)
    zl = m0 - 2 * e1
    if typ == 'S1':
        Gf = min(max(2 * r0, Blo - 2 * SL), zl)                 # min(2 rho, zeta) >= ...
    else:
        G1f = min(2 * p0, zl)
        Gf = G1f
        if r1 <= zl - GAP:                                      # scheme 2 available on the whole box
            G2f = p0 + min(p0, r0 - p1) + min(r0, zl - r1)
            Gf = max(G1f, G2f)
    T0 = Klo + X1                       # T' without the tau term
    C0 = imu + Gf                       # CJ without the -tau term
    COMB = F(2, 3) * T0 + F(1, 3) * C0
    best = None
    # piece L: mu + tau <= A_X (+SL): tau in [0, min(tmax, A_X + SL - mu)]
    thL = min(tmax, Ahi + SL - m0)
    if thL >= 0:
        v = max(T0, C0 - thL, COMB)
        best = v
    # piece H: mu + tau >= B_X (-SL): tau in [max(0, B_X - SL - mu), tmax]
    tlH = max(F(0), Blo - SL - m1)
    if tlH <= tmax:
        v = max(T0 + tlH / 2, C0 - tmax, COMB)
        best = v if best is None else min(best, v)
    return best   # None if both pieces empty


def certify(typ, cc):
    stack = [(KMIN, KMAX, KMIN, KMAX + 2 * e1, F(0), cc, F(0), cc)]
    npass = ninf = 0; mn = None; argmn = None; fail = None
    while stack:
        bx = stack.pop()
        v = lb_box(bx, typ)
        if v is None:
            ninf += 1; continue
        if v >= cc:
            npass += 1
            if mn is None or v - cc < mn: mn = v - cc; argmn = bx
            continue
        w = [bx[2 * i + 1] - bx[2 * i] for i in range(4)]
        i = max(range(4), key=lambda j: w[j])
        if w[i] < F(1, 10 ** 11):
            fail = bx; break
        m = (bx[2 * i] + bx[2 * i + 1]) / 2
        a = list(bx); a[2 * i + 1] = m
        b = list(bx); b[2 * i] = m
        stack.append(tuple(a)); stack.append(tuple(b))
    return npass, ninf, mn, argmn, fail


for typ in ('S1', 'M2'):
    t0 = time.time()
    npass, ninf, mn, argmn, fail = certify(typ, c)
    if fail:
        rep('JL-%s 4-D box certificate FAIL at %s' % (typ, [round(float(x), 9) for x in fail]), 0, False)
    else:
        rep('JL-%s: %d passing + %d infeasible boxes (%.1fs); min margin at k~%.5f mu~%.5f' %
            (typ, npass, ninf, time.time() - t0, float(argmn[0]), float(argmn[2])), mn, True)

print('--- binding check: the same certificates at c + 1e-5 must FAIL somewhere ---')
cc = c + F(1, 10 ** 5)
okJ2b, dJ2b = quad_nonneg(F(5, 6), cc + F(5, 3) * e1, F(1, 2))
print('  J2 at c+1e-5: %s' % ('ok' if okJ2b else 'FAILS'))
for typ in ('S1', 'M2'):
    npass, ninf, mn, argmn, fail = certify(typ, cc)
    print('  JL-%s at c+1e-5: %s' % (typ, ('FAILS near k=%.6f mu=%.6f rho=%.6f pi=%.6f' % tuple(float(x) for x in fail[0::2])) if fail else 'passes'))
print('RESULT:', 'ALL PASS' if ok_all else 'SOME FAIL')
sys.exit(0 if ok_all else 1)
