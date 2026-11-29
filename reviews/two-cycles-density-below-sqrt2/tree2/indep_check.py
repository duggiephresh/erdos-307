"""indep_check.py -- referee's independent exact check of TREE2's per-band inequalities (written from PROOF.md Sec. 2-4,
not from certify_tree2.py). Exact Fractions in every decision.

Part 1: the band grid the proof actually uses: beta_j = R1 - eps + j*eps, R1 = c - s_hi with s_hi the 1e-15-grid upper
        enclosure of sqrt(c^2-1) (recomputed here by bisection on the 1e-15 grid, not isqrt), all j until beta_j+eps > R2.
        Evaluate STR, LJ, SA, JJ, IIa, IIb2, IIIb, I1, F, Fg, zc at every beta_j.
Part 2: grid-free robustness: on every box [lo, lo+eps] covering [R1-eps, R2+eps], a rigorous lower bound for STR, LJ, SA, JJ
        using monotonicity (w1 increasing; w2 = zc - 2e1 with zc = min(b, 1/(2c-b)) increasing; dmin increasing in w1).
Part 3: band-independent K1, K2, E, and the closed form of STR at beta = 1.
"""
from fractions import Fraction as F
import sys

c = F(10773, 10000); e1 = F(1, 10**5); eps = F(1, 2 * 10**5); k = 296000
D = c * c - 1
SC = 10**15
lo, hi = 0, 2 * SC          # integer bisection for s_lo = max{m/SC : (m/SC)^2 <= D}
while hi - lo > 1:
    mid = (lo + hi) // 2
    if F(mid, SC) ** 2 <= D: lo = mid
    else: hi = mid
s_lo = F(lo, SC); s_hi = F(lo + 1, SC)
assert s_lo ** 2 <= D < s_hi ** 2
R1, R2 = c - s_hi, c + s_hi
assert R1 ** 2 - 2 * c * R1 + 1 > 0 and R2 ** 2 - 2 * c * R2 + 1 > 0

def P(b):
    zc = min(b, 1 / (2 * c - b)); w2 = zc - 2 * e1; w1 = c - 1 / (2 * b) + e1; z0 = w2 - w1
    dmin = max(e1, c - 1 / (2 * w1) + e1)
    return zc, w2, w1, z0, dmin

def tests(b):
    zc, w2, w1, z0, dmin = P(b); s = 1 / (2 * (b + eps))
    return {
        'STR 2w2-3w1>=0': (2 * w2 - 3 * w1, False),
        'LJ s+2z0-c>=0': (s + 2 * z0 - c, False),
        'SA z0-dmin-e1>0': (z0 - dmin - e1, True),
        'JJ 3w2/2-2w1>0': (F(3, 2) * w2 - 2 * w1, True),
        'IIa w1+s-c>=0': (w1 + s - c, False),
        'IIb2 dmin+1/(2w1)-c>=0': (dmin + 1 / (2 * w1) - c, False),
        'IIIb w2+s-c>=0': (w2 + s - c, False),
        'I1 z0-3e1>0': (z0 - 3 * e1, True),
        'F b/2+1/(2zc)-c>=0': (b / 2 + 1 / (2 * zc) - c, False),
        'Fg 0<c-1/(2zc)<=11': (min(c - 1 / (2 * zc), 11 - (c - 1 / (2 * zc))), True),
        'zc<=b': (b - zc, False),
        'w1<b (q-range nonempty etc)': (b - w1, True),
    }

# Part 1
mins = {}; fails = 0; j = 0; n = 0; w2max = None
while True:
    b = R1 - eps + j * eps
    for name, (m, strict) in tests(b).items():
        if (m <= 0) if strict else (m < 0): fails += 1
        if name not in mins or m < mins[name][0]: mins[name] = (m, b)
    w2max = P(b)[1] if w2max is None else max(w2max, P(b)[1])
    n += 1
    if b + eps > R2: break
    j += 1
print('Part 1: %d band ends, R1 = %.15f, R2 = %.15f, failures %d' % (n, float(R1), float(R2), fails))
for name, (m, b) in mins.items():
    print('   %-28s min %+.9f at beta %.6f' % (name, float(m), float(b)))

# Part 2 (grid-free)
def lowerbounds(lo, hi):
    zl, w2l, w1l, _, _ = P(lo); zh, w2h, w1h, _, dmh = P(hi)
    s = 1 / (2 * (hi + eps))
    return {'STR': 2 * w2l - 3 * w1h, 'LJ': s + 2 * (w2l - w1h) - c, 'SA': (w2l - w1h) - dmh - e1,
            'JJ': F(3, 2) * w2l - 2 * w1h}
worst = {}; m2 = 0
b = R1 - eps
while b < R2 + eps:
    for kk, v in lowerbounds(b, b + eps).items():
        if kk not in worst or v < worst[kk][0]: worst[kk] = (v, b)
    b += eps; m2 += 1
print('Part 2 (every eps-box of [R1-eps, R2+eps], %d boxes): rigorous lower bounds' % m2)
for kk, (v, bb) in worst.items():
    print('   %-4s >= %+.9f (box at %.6f) %s' % (kk, float(v), float(bb), 'OK' if v > 0 else 'FAIL'))

# Part 3
lam = w2max + e1
print('Part 3: K1 (k-2)e1 = %s >= c: %s ; K2 k e1 = %s > 2(w2max+e1) = %.7f: %s ; lambda = %.7f'
      % (float((k - 2) * e1), (k - 2) * e1 >= c, float(k * e1), float(2 * lam), k * e1 > 2 * lam, float(lam)))
b0 = R1 - eps
print('   E: eps/(2 beta0^2) = %.3e < e1: %s ; first-band w1 = %.6f, last-band w1 = %.6f'
      % (float(eps / (2 * b0 * b0)), eps / (2 * b0 * b0) < e1, float(P(b0)[2]), float(P(R2)[2])))
s1 = F(3, 2) + 2 / (2 * c - 1) - 3 * c - 7 * e1
print('   STR at beta = 1 closed form 3/2 + 2/(2c-1) - 3c - 7e1 = %+.9f' % float(s1))
for cc in (F(10773, 10000), F(107735, 100000), F(10774, 10000)):
    print('   c = %s : (2c-1)^2 - 4/3 = %+.3e' % (cc, float((2 * cc - 1) ** 2 - F(4, 3))))
ok = fails == 0 and all(v > 0 for v, _ in worst.values())
print('RESULT:', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
