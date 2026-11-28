# Independent certification of theta_U = inf V_U (two-cycles LATTICE.md section 0), written from the statement only.
# Method: natural interval extension (every occurrence of a variable bounded independently by monotonicity),
# exact rationals (fractions.Fraction), full domain (NO symmetry reduction), own reductions, own splitting rule.
# Usage: python indep_certify.py TARGET [part k of n]   (parts split the lb-range for parallel runs)
from fractions import Fraction as F
import sys, time
def s(v): return 1 / (2 * v)
TH = F(sys.argv[1])
part, nparts = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)

# --- exact point evaluation, coded directly from section 0 ---
def V(lb, tb, la, ta):
    A, B, A3, B3 = s(lb), s(la), s(tb), s(ta)
    xb = {'K': lb, 'P1': tb, 'P2': tb}; xa = {'K': la, 'P1': ta, 'P2': ta}
    def Cb(o, o2):
        cb, ca = s(xb[o]), s(xa[o2])
        if o == 'K': return (lb + 2 * cb + ca) / 3
        if o == 'P1': return (tb + 3 * cb + ca) / 4
        return min((2 * tb + 5 * cb + ca) / 6, (F(3, 2) * tb + 3 * cb + ca) / 4)
    def Ca(o2, o):
        ca, cb = s(xa[o2]), s(xb[o])
        if o2 == 'K': return (la + 2 * ca + cb) / 3
        if o2 == 'P1': return (ta + 3 * ca + cb) / 4
        return min((2 * ta + 5 * ca + cb) / 6, (F(3, 2) * ta + 3 * ca + cb) / 4)
    terms = [A, B, A + lb - la, B + la - lb, A3 + (tb - la) / 2, A3 + (2 * tb - la) / 4,
             B3 + (ta - lb) / 2, B3 + (2 * ta - lb) / 4]
    for o in ('K', 'P1', 'P2'):
        for o2 in ('K', 'P1', 'P2'):
            terms.append(min(Cb(o, o2), Ca(o2, o)))
    return max(terms)

# --- interval lower bound (natural extension; s decreasing, so s_lo = s(hi)) ---
def LOW(b):
    (l0, l1), (t0, t1), (m0, m1), (u0, u1) = b   # lb, tb, la, ta
    t0 = max(t0, l0); u0 = max(u0, m0)             # t >= lambda
    A, B, A3, B3 = s(l1), s(m1), s(t1), s(u1)
    best = max(A, B, A + l0 - m1, B + m0 - l1, A3 + (t0 - m1) / 2, A3 + (2 * t0 - m1) / 4,
               B3 + (u0 - l1) / 2, B3 + (2 * u0 - l1) / 4)
    cb = {'K': A, 'P1': A3, 'P2': A3}; ca = {'K': B, 'P1': B3, 'P2': B3}
    for o in ('K', 'P1', 'P2'):
        for o2 in ('K', 'P1', 'P2'):
            if o == 'K': X = (l0 + 2 * cb[o] + ca[o2]) / 3
            elif o == 'P1': X = (t0 + 3 * cb[o] + ca[o2]) / 4
            else: X = min((2 * t0 + 5 * cb[o] + ca[o2]) / 6, (F(3, 2) * t0 + 3 * cb[o] + ca[o2]) / 4)
            if X <= best: continue
            if o2 == 'K': Y = (m0 + 2 * ca[o2] + cb[o]) / 3
            elif o2 == 'P1': Y = (u0 + 3 * ca[o2] + cb[o]) / 4
            else: Y = min((2 * u0 + 5 * ca[o2] + cb[o]) / 6, (F(3, 2) * u0 + 3 * ca[o2] + cb[o]) / 4)
            best = max(best, min(X, Y))
    return best

# --- reductions (own), domain 0 < lambda <= t, unbounded ---
# (i) lambda <= LO := 1/(2 TH) gives a trivial term >= TH.  (ii) |lb - la| >= TH gives E3/E4 >= TH.
# (iii) both lambda >= 3 TH gives K/K >= TH (C_b(K;K) >= lb/3).  Hence min lambda < 3TH, max lambda < 4TH =: HI.
# (iv) t_b >= (4TH + HI)/2 with la < HI gives E6 = s(tb) + (2tb - la)/4 > TH.  So t < TOP := (4TH + HI)/2 = 4TH.
LO = F(1, 2) / TH; HI = 4 * TH; TOP = 4 * TH
assert (2 * TOP - HI) / 4 >= TH
lo_l = LO + (HI - LO) * part / nparts; hi_l = LO + (HI - LO) * (part + 1) / nparts
stack = [((lo_l, hi_l), (LO, TOP), (LO, HI), (LO, TOP))]
n = 0; t_start = time.time()
while stack:
    b = stack.pop()
    (l0, l1), (t0, t1), (m0, m1), (u0, u1) = b
    if t1 < l0 or u1 < m0: continue
    n += 1
    if LOW(b) >= TH: continue
    pl, pm = (l0 + l1) / 2, (m0 + m1) / 2; pt, pu = max((t0 + t1) / 2, pl), max((u0 + u1) / 2, pm)
    if pt <= t1 and pu <= u1 and V(pl, pt, pm, pu) < TH:
        print('FAIL: point below target', [float(x) for x in (pl, pt, pm, pu)]); sys.exit(1)
    # split by largest width (plain, unweighted; t width measured after clipping)
    ws = [l1 - l0, t1 - max(t0, l0), m1 - m0, u1 - max(u0, m0)]
    i = ws.index(max(ws))
    lo, hi = b[i]
    if i == 1: lo = max(lo, l0)
    if i == 3: lo = max(lo, m0)
    mid = (lo + hi) / 2
    for h in ((lo, mid), (mid, hi)):
        nb = list(b); nb[i] = h; stack.append(tuple(nb))
    if n % 200000 == 0: print('  ..', n, len(stack), '%.0fs' % (time.time() - t_start), flush=True)
print('CERTIFIED V_U >= %s on part %d/%d: %d boxes, %.0fs' % (TH, part, nparts, n, time.time() - t_start))
