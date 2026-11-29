"""certify_tree.py -- exact-rational certificate for Theorem A of TREE1.md (Layer A, c_A = 419/400 = 1.0475).

Run:  nice -n 19 python3 -I -B certify_tree.py > certify_tree.out

What it does (NO floating point anywhere in a decision; floats appear only in printed decimals):
  1. Encloses the roots r1 < r2 of t^2 - 2ct + 1 by rationals (integer square roots).
  2. Generates the finite list of cells of the case tree: every band [beta_j, beta_j + eps), j = 0..J,
     beta_j = R1 - eps + j*eps (R1 rational <= r1), covering (r1, r2); in each band the parameters
     z_cut, w2, w1, z0, d_min of BASE.md Sec. 3 (with c0 replaced by c), all exact rationals.
  3. Checks, in EVERY band, every inequality the proof uses (list in PROOF.md Sec. 4), exactly.
     Reports the minimum margin of each inequality and the band where it is attained (the binding cells).
  4. Checks the band-independent conditions (k, lambda, theta0, E, the H-member step, T3).
  5. Shows that the binding inequality I2 FAILS for c = 10477/10000 (so the tree cannot certify 1.0477).
  6. Locates a reference profile (value <= 1.385366) in the tree and checks consistency.
"""
from fractions import Fraction as F
from math import isqrt

c = F(419, 400)
eps = F(1, 10**4)      # band width
e1 = F(1, 10**4)       # epsilon_1 of Lemma 3
k = 27202              # number of Estermann variables
M, eta = 10, F(1, 10)  # H-member step (BASE Sec. 4.1)

# ---------- 1. root enclosures ----------
disc = c * c - 1                       # = 15561/160000
num, den = disc.numerator, disc.denominator
SC = 10**12
s_lo = F(isqrt(num * SC * SC // den), SC)          # floor(sqrt(disc)*SC)/SC
while s_lo * s_lo > disc: s_lo -= F(1, SC)
s_hi = s_lo + F(1, SC)
assert s_lo * s_lo <= disc <= s_hi * s_hi
R1 = c - s_hi            # R1 <= r1
R2 = c + s_hi            # R2 >= r2
assert R1 * R1 - 2 * c * R1 + 1 >= 0 and R2 * R2 - 2 * c * R2 + 1 >= 0
print('c = %s = %.6f ; r1 in [%.9f, %.9f], r2 in [%.9f, %.9f]' % (c, float(c), float(R1), float(c - s_lo), float(c + s_lo), float(R2)))

# ---------- 2. cells ----------
def params(b):
    zc = min(b, 1 / (2 * c - b))
    w2 = zc - 2 * e1
    w1 = c - 1 / (2 * b) + e1
    z0 = w2 - w1
    dmin = max(e1, c - 1 / (2 * w1) + e1)
    return zc, w2, w1, z0, dmin

bands = []
j = 0
while True:
    b = R1 - eps + j * eps
    bands.append(b)
    if b + eps > R2: break
    j += 1
J = len(bands)
print('bands: %d (beta from %.7f to %.7f), cover (r1, r2): %s' % (J, float(bands[0]), float(bands[-1]), bands[0] <= R1 and bands[-1] + eps > R2))

# ---------- 3. per-band inequalities ----------
# name -> (function(beta, params) -> margin, strict?)
def ineqs(b):
    zc, w2, w1, z0, dmin = params(b)
    zeta = z0 - e1
    out = {
        # Prop. F (forced supply, BASE 4.3): beta/2 + 1/(2 z_cut) >= c, and gamma = c - 1/(2 z_cut) in (0, 11]
        'F    beta/2+1/(2zc)-c >= 0': (b / 2 + 1 / (2 * zc) - c, False),
        'Fg   gamma=c-1/(2zc) > 0': (c - 1 / (2 * zc), True),
        'Fg2  11-gamma >= 0': (11 - (c - 1 / (2 * zc)), False),
        'pos  w1 > 0': (w1, True),
        'I1   z0-e1 > 0 (z0 > 3e1 for H2: z0-3e1)': (z0 - 3 * e1, True),
        'I2   3w2-5w1 > 0 [III(a) empty]': (3 * w2 - 5 * w1, True),
        'I2c  3w2-5w1+e1-eps/(2b^2) >= 0 [III(c),(d)]': (3 * w2 - 5 * w1 + e1 - eps / (2 * b * b), False),
        'IIa  w1+1/(2(b+eps))-c >= 0 [IIa, IIb-1]': (w1 + 1 / (2 * (b + eps)) - c, False),
        'IIb2 dmin+1/(2w1)-c >= 0 [Sigma1]': (dmin + 1 / (2 * w1) - c, False),
        'S1   1/(2w1)+min(zeta,2(zeta-(w1-z0)))-c >= 0 [Sigma2(i), new]': (1 / (2 * w1) + min(zeta, 2 * (zeta - (w1 - z0))) - c, False),
        'S2   2z0-w1-dmin-e1 > 0 [Sigma2(ii) empty, new; also gives w1-z0 < zeta]': (2 * z0 - w1 - dmin - e1, True),
        'IIIb w2+1/(2(b+eps))-c >= 0 [III(b), V<=U]': (w2 + 1 / (2 * (b + eps)) - c, False),
        "IIIb' min(w2,2z0)+1/(2(b+eps))-c >= 0 [III(b), V>U]": (min(w2, 2 * z0) + 1 / (2 * (b + eps)) - c, False),
        'T    beta-w1 > 0 [III(c),(d) theta-split]': (b - w1, True),
        'zc   z_cut <= beta': (b - zc, False),
        'ord  w1 < w2': (w2 - w1, True),
    }
    return out, (zc, w2, w1, z0, dmin)

mins = {}
fails = []
theta0max = F(0); w2max = None; w1min = None; w1max = None
for b in bands:
    out, (zc, w2, w1, z0, dmin) = ineqs(b)
    theta0max = max(theta0max, w1 / b)
    w2max = w2 if w2max is None else max(w2max, w2)
    w1min = w1 if w1min is None else min(w1min, w1)
    w1max = w1 if w1max is None else max(w1max, w1)
    for name, (m, strict) in out.items():
        ok = (m > 0) if strict else (m >= 0)
        if not ok: fails.append((name, b, m))
        if name not in mins or m < mins[name][0]: mins[name] = (m, b, strict)
print('\nper-band inequalities (exact, all %d bands):' % J)
for name, (m, b, strict) in mins.items():
    print('  %-70s min margin %+.7f at beta=%.5f  %s' % (name, float(m), float(b), 'OK' if ((m > 0) if strict else (m >= 0)) else 'FAIL'))
print('per-band failures:', len(fails))
for f in fails[:10]: print('   FAIL', f[0], float(f[1]), float(f[2]))

# ---------- 4. band-independent conditions ----------
print('\nband-independent conditions:')
lam = w2max + e1
chk = [
    ('K1  (k-2)e1 >= c', (k - 2) * e1 >= c, float((k - 2) * e1)),
    ('K2  k e1 > 2(w2max+e1)', k * e1 > 2 * (w2max + e1), float(2 * (w2max + e1))),
    ('lambda = w2max+e1 (largest modulus exponent) <= 2', lam <= 2, float(lam)),
    ('theta0max = max w1/beta < 1', theta0max < 1, float(theta0max)),
    ('E   eps/(2 beta^2) < e1 at smallest beta', eps / (2 * bands[0] ** 2) < e1, float(eps / (2 * bands[0] ** 2))),
    ('Lemma 4 smoothness levels t in [w1min, R2+eps] subset (0.36, 1.37)', F(36, 100) < w1min and R2 + eps < F(137, 100), (float(w1min), float(R2 + eps))),
    ('H step: M-3c >= c', M - 3 * c >= c, float(M - 3 * c)),
    ('H step: M-5c-eta >= c (Case 2(ii) count 2)', M - 5 * c - eta >= c, float(M - 5 * c - eta)),
    ('H step: 3c <= M+1 (windows <= e^{11S})', 3 * c <= M + 1, float(3 * c)),
    ('discard: 2 > c', 2 > c, None),
    ('T3 threshold 1/(2c) < R1-eps', 1 / (2 * c) < bands[0], float(1 / (2 * c))),
]
for name, ok, val in chk:
    print('  %-62s %s   %s' % (name, 'OK' if ok else 'FAIL', val))
allok = not fails and all(ok for _, ok, _ in chk)

# ---------- 5. the binding inequality fails just above ----------
c2 = F(10477, 10000)
b = F(1)
w2b = min(b, 1 / (2 * c2 - b)) - 2 * e1; w1b = c2 - 1 / (2 * b) + e1
print('\nbinding check: at c = %s, band beta = 1: 3w2-5w1 = %+.6f (negative => III(a) not empty, tree fails)' % (c2, float(3 * w2b - 5 * w1b)))

# ---------- 6. the reference profile ----------
# certify_W.py A2: sigma_a = 0.5825, sigma_b = 0.8535, tops at the body (k copies), a: 0.3098 + tail, b: 0.1343, 0.6325, 0.6613 + tail.
sa, sb = F(5825, 10000), F(8535, 10000)
jb = None
for idx, bb in enumerate(bands):
    if bb <= sb < bb + eps: jb = idx
bb = bands[jb]
zc, w2, w1, z0, dmin = params(bb)
print('\nreference profile A2: beta3(b) = 0.8535 lies in band j=%d [%.5f, %.5f); z_cut=%.5f, W_a=[w1, w2+e1]=[%.5f, %.5f]' % (jb, float(bb), float(bb + eps), float(zc), float(w1), float(w2 + e1)))
print('  b has k primes at 0.8535 > z_cut: Supply holds: %s' % (sb > zc))
print("  a's body prime 0.5825 is a divisor of a in W_a: %s  -> cell IIa (count b, modulus d=0.5825-prime)" % (w1 <= sa <= w2 + e1))
print('  certified saving of that cell: >= c = %.4f ; reference value of the profile <= 1.385366 ; consistent: %s' % (float(c), c <= F(1385366, 10**6)))

print('\nRESULT: all checks %s. Certified Layer-A constant c_A = %s = %.4f' % ('PASS' if allok else 'FAIL', c, float(c)))
binding = sorted(((m, n, bb) for n, (m, bb, s) in mins.items()), key=lambda t: t[0])[:4]
print('binding cells (smallest margins; F, zc, IIa, IIb2 are zero/near-zero BY DEFINITION of z_cut, w1, d_min -- the structural binding inequality is I2):')
for m, n, bb in binding: print('   %+.7f  %s  at beta=%.5f' % (float(m), n, float(bb)))
m, bb, _ = mins['I2   3w2-5w1 > 0 [III(a) empty]']
print('structural binding: I2 (III(a) emptiness / III(c),(d) values) margin %+.7f at beta=%.5f' % (float(m), float(bb)))
