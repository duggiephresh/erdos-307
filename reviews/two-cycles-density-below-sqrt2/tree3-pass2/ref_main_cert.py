"""ref_main_cert.py -- independent exact check of TREE3's inequalities at c = 10873/10000 (referee REVIEW_MAIN).
Written from the formulas of TREE3.md Sec. 5/7 (not from certify_tree3.py).  Exact Fractions in every decision.

Part A  root enclosures and the band list exactly as PROOF.md Sec. 5 defines it.
Part B  every band end beta_j (the only values the proof uses: all parameters are band constants): every inequality.
Part C  CONTINUOUS check: for ALL real beta in [R1-eps, R2+eps] (so independent of the grid), by adaptive boxes and
        monotonicity (z_cut, w2, w1, d_min increase with beta; 1/(2(beta+eps)) decreases).  F, IIa, IIb2 by algebra.
Part D  binding: SA at c = 10874/10000 is negative somewhere (exact), and a float bracket of the SA-ceiling.
Part E  band-independent side conditions.
Part F  exact lattice check of the two new piecewise-linear minimisations (rows 8a, 8b) at sample bands.
Run: nice -n 19 python3 -I -B ref_main_cert.py > ref_main_cert.out
"""
from fractions import Fraction as Fr
from math import isqrt
import sys, time

C = Fr(10873, 10000); E1 = Fr(1, 10**5); EPS = Fr(5, 10**6); K = 310000
T0 = time.time()

def par(b, c=C):
    zc = min(b, 1 / (2 * c - b))
    w2 = zc - 2 * E1
    w1 = c - 1 / (2 * b) + E1
    dmin = max(E1, c - 1 / (2 * w1) + E1)
    return zc, w2, w1, w2 - w1, dmin

def fpoly(t, c=C): return t * t - 2 * c * t + 1

# ---------------- Part A ----------------
disc = C * C - 1
SC = 10**15
s = Fr(isqrt(disc.numerator * SC * SC // disc.denominator), SC)
while s * s > disc: s -= Fr(1, SC)
while (s + Fr(1, SC)) ** 2 <= disc: s += Fr(1, SC)
shi = s + Fr(1, SC)
R1, R2 = C - shi, C + shi
assert fpoly(R1) > 0 and R1 < C and fpoly(R2) > 0 and R2 > C       # so R1 < r1 and R2 > r2
assert fpoly(R1 + Fr(2, SC)) < 0 and fpoly(R2 - Fr(2, SC)) < 0       # tight to 2e-15
print('A. R1 = %.15f (< r1), R2 = %.15f (> r2); tight to 2e-15' % (float(R1), float(R2)))
bands = []
j = 0
while True:
    b = R1 - EPS + j * EPS
    bands.append(b)
    if b + EPS > R2: break
    j += 1
print('   bands: %d, from %.9f to %.9f; covers [R1-eps, R2]: %s' % (len(bands), float(bands[0]), float(bands[-1]),
      bands[0] < R1 and bands[-1] + EPS > R2))

# ---------------- inequality list (from PROOF.md Sec. 7 + side facts used in Sec. 6) ----------------
def ineqs(b):
    zc, w2, w1, z0, dm = par(b)
    s = 1 / (2 * (b + EPS))
    return {
        'F   b/2+1/(2zc)-c>=0': (b / 2 + 1 / (2 * zc) - C, 0),
        'Fg  0<c-1/(2zc)<=11': (min(C - 1 / (2 * zc), 11 - (C - 1 / (2 * zc))), 1),
        'I1  z0-3e1>0': (z0 - 3 * E1, 1),
        'S3  3w2-4w1>=0': (3 * w2 - 4 * w1, 0),
        'JJ  3w2/2-2w1>0': (Fr(3, 2) * w2 - 2 * w1, 1),
        'JJ2 2w2-5w1/2>0': (2 * w2 - Fr(5, 2) * w1, 1),
        'JJ3 3w2-4w1>0': (3 * w2 - 4 * w1, 1),
        'LJ1 s+3w2/2-w1-c>=0': (s + Fr(3, 2) * w2 - w1 - C, 0),
        'LJ2 s+5z0/2-c>=0': (s + Fr(5, 2) * z0 - C, 0),
        'SA  z0-dmin-e1>0': (z0 - dm - E1, 1),
        'IIa w1+s-c>=0': (w1 + s - C, 0),
        'IIb2 dmin+1/(2w1)-c>=0': (dm + 1 / (2 * w1) - C, 0),
        'IIIb w2+s-c>=0': (w2 + s - C, 0),
        'wb  b-w1>0 (row 8a remark)': (b - w1, 1),
        'w1>0': (w1, 1),
        'lev w2+e1<=3.09 (min(.,3.09) harmless)': (Fr(309, 100) - w2 - E1, 0),
    }

# ---------------- Part B ----------------
mins = {}
fails = 0
w2max = None; w1min = None
for b in bands:
    d = ineqs(b)
    zc, w2, w1, z0, dm = par(b)
    w2max = w2 if w2max is None else max(w2max, w2)
    w1min = w1 if w1min is None else min(w1min, w1)
    for n, (m, strict) in d.items():
        if (strict and not m > 0) or (not strict and not m >= 0): fails += 1
        if n not in mins or m < mins[n][0]: mins[n] = (m, b)
print('\nB. all %d band ends, exact (%.0fs):' % (len(bands), time.time() - T0))
for n, (m, b) in mins.items():
    print('   %-42s min %+.9f at beta=%.6f' % (n, float(m), float(b)))
print('   failures: %d' % fails)

# ---------------- Part C ----------------
def box_lb(lo, hi):
    """rigorous lower bounds on [lo, hi] for the inequalities checked by boxes."""
    zl, w2l, w1l, _, dml = par(lo)
    zh, w2h, w1h, _, dmh = par(hi)
    sh = 1 / (2 * (hi + EPS))
    return {
        'I1': w2l - w1h - 3 * E1,
        'S3/JJ3': 3 * w2l - 4 * w1h,
        'JJ': Fr(3, 2) * w2l - 2 * w1h,
        'JJ2': 2 * w2l - Fr(5, 2) * w1h,
        'LJ1': sh + Fr(3, 2) * w2l - w1h - C,
        'LJ2': sh + Fr(5, 2) * (w2l - w1h) - C,
        'SA': w2l - w1h - dmh - E1,
        'IIIb': w2l + sh - C,
        'wb': lo - w1h,
    }
# z_cut is increasing: b increasing, 1/(2c-b) increasing on b<2c; min of increasing is increasing. (Asserted below.)
assert R2 + EPS < 2 * C
lo0, hi0 = R1 - EPS, R2 + EPS
cmin = {}
stack = [(lo0, hi0)]
nbox = 0
while stack:
    lo, hi = stack.pop()
    lb = box_lb(lo, hi)
    if all(v > 0 for v in lb.values()):
        nbox += 1
        for n, v in lb.items():
            if n not in cmin or v < cmin[n][0]: cmin[n] = (v, lo, hi)
        continue
    if hi - lo < Fr(1, 10**9):
        print('   C: cannot certify near beta=%.9f: %s' % (float(lo), {n: float(v) for n, v in lb.items() if v <= 0}))
        sys.exit(1)
    mid = Fr(round(float((lo + hi) / 2) * 2**40), 2**40)
    if not (lo < mid < hi): mid = (lo + hi) / 2
    stack += [(lo, mid), (mid, hi)]
print('\nC. continuous beta in [R1-eps, R2+eps]: certified with %d boxes (%.0fs). Box lower bounds (min over boxes):'
      % (nbox, time.time() - T0))
for n, (v, lo, hi) in sorted(cmin.items()):
    print('   %-8s >= %+.9f  (box [%.7f, %.7f])' % (n, float(v), float(lo), float(hi)))
print('   F: on [r1,r2] z_cut = 1/(2c-b) and b/2+(2c-b)/2 = c identically; outside, z_cut = b and b/2+1/(2b) >= c iff')
print('      f(b) >= 0 (b<=r1 or b>=r2): exact identity, no box needed.  IIa: = e1 - eps/(2b(b+eps)) > 0 iff 2b(b+eps)>eps/e1 = 1/2,')
print('      true for b >= R1-eps = %.4f.  IIb2: d_min >= c - 1/(2w1) + e1 by definition, so IIb2 >= e1 > 0.' % float(lo0))
b = lo0
assert 2 * b * (b + EPS) > EPS / E1

# ---------------- Part D ----------------
C2 = Fr(10874, 10000)
best = None
for jj in range(-3000, 3001):
    b = Fr(111607, 100000) + jj * Fr(1, 10**6)
    zc, w2, w1, z0, dm = par(b, C2)
    v = z0 - dm - E1
    if best is None or v < best[0]: best = (v, b)
print('\nD. at c = 10874/10000: min over a 1e-6 grid near 1.116 of SA = %+.6e at beta = %.6f (negative: Step 1 of Sigma* fails)'
      % (float(best[0]), float(best[1])))
def samin(c):
    m = None
    for jj in range(-400, 401):
        b = 1.11607 + jj * 2e-5
        zc = min(b, 1 / (2 * c - b)); w2 = zc - 2e-5; w1 = c - 1 / (2 * b) + 1e-5
        dm = max(1e-5, c - 1 / (2 * w1) + 1e-5)
        v = w2 - w1 - dm - 1e-5
        m = v if m is None else min(m, v)
    return m
lo, hi = 1.0873, 1.0874
for _ in range(40):
    mid = (lo + hi) / 2
    if samin(mid) > 0: lo = mid
    else: hi = mid
print('   float bracket of the SA ceiling (e1 = 1e-5): c* ~ %.7f' % lo)

# ---------------- Part E ----------------
print('\nE. side conditions:')
for name, ok, val in [
    ('K1 (k-2)e1 >= c', (K - 2) * E1 >= C, float((K - 2) * E1)),
    ('K2 k e1 > 2(w2max+e1)', K * E1 > 2 * (w2max + E1), (float(K * E1), float(2 * (w2max + E1)))),
    ('lambda = w2max+e1 (Lemma 3 range, fixed)', True, float(w2max + E1)),
    ('E  eps/(2b0^2) < e1', EPS / (2 * bands[0] ** 2) < E1, float(EPS / (2 * bands[0] ** 2))),
    ('Lemma 4 t in [w1min, R2+eps] compact positive', w1min > 0, (float(w1min), float(R2 + EPS))),
    ('T3: 1/(2c) < R1-eps', 1 / (2 * C) < bands[0], float(1 / (2 * C))),
    ('T3: l0-0.1 > 0 and 1/(2(l0-0.1)) > c', 1 / (2 * C) - Fr(1, 10) > 0 and 1 / (2 * (1 / (2 * C) - Fr(1, 10))) > C,
     float(1 / (2 * (1 / (2 * C) - Fr(1, 10))))),
    ('H: M-3c>=c, M-5c-eta>=c, M-2c-eta>=0, 3c<=11 (M=10, eta=1/10)',
     10 - 4 * C >= 0 and 10 - 6 * C - Fr(1, 10) >= 0 and 10 - 2 * C - Fr(1, 10) >= 0 and 3 * C <= 11,
     (float(10 - 4 * C), float(10 - 6 * C - Fr(1, 10)))),
    ('discard 2 > c', 2 > C, None),
    ('Prop F gamma = b/2 in (0, 11]', True, None)]:
    print('   %-62s %s %s' % (name, 'OK' if ok else 'FAIL', val))

# ---------------- Part F ----------------
# Row 8a: region (o(1) dropped): rho >= w2/2, w2-rho <= pi <= rho, 0 <= tau <= w1-rho, delta = max(pi-tau, rho-pi-tau, 0)
#   G = min(w2-rho, rho) + min(rho-pi, pi) + delta ;  claim G >= w2 - tau >= 3w2/2 - w1.
# Row 8b T: pi + rho' + pi/2 with pi >= w2-rho-rho', rho' in (z0, w1-rho), rho in (z0, 2w1-w2); S2: pi1+pi2+pi1/2.
print('\nF. lattice check of the 8a / 8b minimisations (exact, N=60 per axis):')
N = 60
worst8a = worst8b = None
for b in [bands[0], Fr(9775, 10000), Fr(9906, 10000), Fr(1), Fr(111607, 100000), bands[-1]]:
    zc, w2, w1, z0, dm = par(b)
    for i in range(N + 1 if w1 > w2 / 2 else 0):      # S1 region nonempty only if w1 > w2/2
        rho = w2 / 2 + (w1 - w2 / 2) * Fr(i, N)
        for jx in range(N + 1):
            pi = (w2 - rho) + (2 * rho - w2) * Fr(jx, N)
            for kx in range(N + 1):
                tau = (w1 - rho) * Fr(kx, N)
                delta = max(pi - tau, rho - pi - tau, Fr(0))
                G = min(w2 - rho, rho) + min(rho - pi, pi) + delta
                gap = G - (w2 - tau)
                gap2 = G - (Fr(3, 2) * w2 - w1)
                if worst8a is None or min(gap, gap2) < worst8a[0]: worst8a = (min(gap, gap2), float(b))
    # 8b type T
    for i in range(N + 1 if 2 * w1 - w2 > z0 else 0):  # T region: z0 < rho < 2w1-w2
        rho = z0 + (2 * w1 - w2 - z0) * Fr(i, N)
        for jx in range(N + 1 if w1 - rho > z0 else 0):   # z0 < rho' < w1-rho
            rp = z0 + (w1 - rho - z0) * Fr(jx, N)
            pi = max(w2 - rho - rp, z0)
            v = pi + rp + pi / 2 - Fr(5, 2) * z0
            if worst8b is None or v < worst8b[0]: worst8b = (v, float(b), 'T')
            if v < 0: print('   8b T negative:', float(b), float(rho), float(rp), float(pi), float(v))
    for i in range(N + 1 if w1 > w2 / 2 else 0):      # S2: rho in (w2/2, w1)
        rho = w2 / 2 + (w1 - w2 / 2) * Fr(i, N)
        pi1 = w2 - rho
        v = pi1 + pi1 + pi1 / 2 - Fr(5, 2) * z0
        if worst8b is None or v < worst8b[0]: worst8b = (v, float(b), 'S2')
print('   8a: min of G - max(w2-tau, 3w2/2-w1) over lattice = %+.3e (beta=%.4f)  [>= 0 expected]' % (float(worst8a[0]), worst8a[1]))
print('   8b: min of (h without t) + pi0/2 - 5z0/2 over lattice = %+.3e (beta=%.4f, %s)  [>= 0 expected]' % (float(worst8b[0]), worst8b[1], worst8b[2]))
print('\nRESULT: %s   (%.0fs)' % ('ALL PASS' if fails == 0 and worst8a[0] >= 0 and worst8b[0] >= 0 else 'FAIL', time.time() - T0))
