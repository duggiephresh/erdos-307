"""certify_tree4.py -- exact-rational certificate for TREE4.md (Theorems D1 and D2).
(Adapted from TREE3/certify_tree3.py: same band machinery; new c, k and the TREE4 inequality list.)

Layer D1 (Sigma* re-cut only; row 8b as TREE3):  c = 10976/10000.   Binding: LJ2 (row 8b, unchanged from TREE3).
Layer D2 (Sigma* re-cut AND row 8b's modulus replaced by the jump modulus of Lemma N):  c = 11123/10000.
           Binding: S3 / JJ (Lemma S' hypothesis and row 9), then SB1 (Sigma*, type S1) and LJ1.
Run:  nice -n 19 python3 -I -B certify_tree4.py D1 > certify_tree4_D1.out
                                   nice -n 19 python3 -I -B certify_tree4.py D2 > certify_tree4_D2.out

No floating point in any decision (fractions.Fraction throughout; floats only in printed decimals).
  1. Encloses the roots r1 < r2 of t^2 - 2ct + 1 by rationals R1 <= r1, R2 >= r2 (integer square roots).
  2. Generates every band [beta_j, beta_j + eps), beta_j = R1 - eps + j*eps, until beta_J + eps > R2.
     In each band the parameters of PROOF.md Sec. 5 (BASE Sec. 3 with c0 -> c), exact rationals.
  3. Checks, in EVERY band, every per-band inequality the proof uses (list in PROOF.md Sec. 7), exactly,
     and reports each minimum margin with the band where it is attained.
  4. Band-independent conditions (k, lambda, E, H-member step, T3, Lemma 4 ranges).
  5. Binding check: the binding inequality of the layer is re-evaluated at c + 1/10000 and must FAIL there.
     TREE3's SA (z0 - dmin - e1 > 0) is reported for information only (NOT used by TREE4).
  6. Sanity: locates reference profile E74 (W <= 1.274819) and reference profile A2 (W <= 1.385366) in the tree.
"""
from fractions import Fraction as F
from math import isqrt
import sys

LAYER = sys.argv[1] if len(sys.argv) > 1 else 'D2'
assert LAYER in ('D1', 'D2')
c = F(10976, 10000) if LAYER == 'D1' else F(11123, 10000)
c_next = c + F(1, 10000)
e1 = F(1, 10**5)       # epsilon_1 of Lemma 3
eps = F(1, 2 * 10**5)  # band width (eps = e1/2 so that eps/(2 beta^2) < e1 for beta >= 0.63)
k = 320000             # number of Estermann variables
M, eta = 10, F(1, 10)  # H-member step (BASE Sec. 4.1)

# ---------- 1. root enclosures ----------
def enclose(c):
    disc = c * c - 1
    num, den = disc.numerator, disc.denominator
    SC = 10**15
    s_lo = F(isqrt(num * SC * SC // den), SC)
    while s_lo * s_lo > disc: s_lo -= F(1, SC)
    s_hi = s_lo + F(1, SC)
    assert s_lo * s_lo <= disc <= s_hi * s_hi
    R1, R2 = c - s_hi, c + s_hi
    assert R1 * R1 - 2 * c * R1 + 1 >= 0 and R2 * R2 - 2 * c * R2 + 1 >= 0 and R1 < 1 < R2
    return R1, R2, s_lo, s_hi
R1, R2, s_lo, s_hi = enclose(c)
print('LAYER %s ; c = %s = %.6f ; e1 = %s ; eps = %s ; k = %d' % (LAYER, c, float(c), e1, eps, k))
print('r1 in [%.12f, %.12f], r2 in [%.12f, %.12f]' % (float(R1), float(c - s_lo), float(c + s_lo), float(R2)))

# ---------- 2. parameters ----------
def params(b, c=c):
    zc = min(b, 1 / (2 * c - b))
    w2 = zc - 2 * e1
    w1 = c - 1 / (2 * b) + e1
    z0 = w2 - w1
    dmin = max(e1, c - 1 / (2 * w1) + e1)
    return zc, w2, w1, z0, dmin

# ---------- 3. per-band inequalities ----------
def ineqs(b, c=c):
    zc, w2, w1, z0, dmin = params(b, c)
    s = 1 / (2 * (b + eps))          # cofactor saving 1/(2(beta+eps)) of every count of a (B)-smooth cofactor
    d = {
        'F    beta/2+1/(2zc)-c >= 0              [Prop F, forced supply]': (b / 2 + 1 / (2 * zc) - c, False),
        'Fg   gamma=c-1/(2zc) > 0                [Prop F]': (c - 1 / (2 * zc), True),
        'Fg2  11-gamma >= 0                      [Prop F]': (11 - (c - 1 / (2 * zc)), False),
        'zc   beta-z_cut >= 0                    [Prop F, Supply]': (b - zc, False),
        'pos  w1 > 0': (w1, True),
        'I1   z0-3e1 > 0                         [windows, (H2), Pi0 > 8XL]': (z0 - 3 * e1, True),
        'S3   3w2-4w1 >= 0  (B^3 >= A^4)         [Lemma S\' hypothesis, exact]': (3 * w2 - 4 * w1, False),
        'JJ   3w2/2-2w1 > 0                       [row 9 empty: Y of type S1]': (F(3, 2) * w2 - 2 * w1, True),
        'JJ2  2w2-5w1/2 > 0                       [row 9 empty: Y of type S2]': (2 * w2 - F(5, 2) * w1, True),
        'JJ3  3w2-4w1 > 0                         [row 9 empty: Y of type T]': (3 * w2 - 4 * w1, True),
        'LJ1  1/(2(b+eps))+3w2/2-w1-c >= 0        [row 8a: X type S1, X-count]': (s + F(3, 2) * w2 - w1 - c, False),
        'SB1  1/(2(b+eps))+3w2/4-c >= 0           [row 5 Sigma*, a of type S1: Lemma N]': (s + F(3, 4) * w2 - c, False),
        'SB2  1/(2(b+eps))+w2-w1/4-c >= 0         [row 5 Sigma*, a of type S2/T: Lemma N%s]' % ('' if LAYER == 'D1' else '; row 8b'): (s + w2 - w1 / 4 - c, False),
        'IIa  w1+1/(2(b+eps))-c >= 0             [IIa, IIb-1]': (w1 + s - c, False),
        'IIIb w2+1/(2(b+eps))-c >= 0             [row 7 LL count]': (w2 + s - c, False),
        'ord  w2-w1 > 0': (w2 - w1, True),
        'info SA(TREE3) z0-dmin-e1  [NOT used; informational]': (z0 - dmin - e1, None),
    }
    if LAYER == 'D1':
        d['LJ2  1/(2(b+eps))+5z0/2-c >= 0           [row 8b: X type S2/T, Y-count, modulus h (TREE3)]'] = (s + F(5, 2) * z0 - c, False)
    return d, (zc, w2, w1, z0, dmin)

bands = []
j = 0
while True:
    b = R1 - eps + j * eps
    bands.append(b)
    if b + eps > R2: break
    j += 1
J = len(bands)
print('bands: %d (beta from %.8f to %.8f); cover [R1-eps, R2) which contains (r1, r2): %s'
      % (J, float(bands[0]), float(bands[-1]), bands[0] <= R1 and bands[-1] + eps > R2))

mins = {}; fails = []
w2max = w1min = w1max = None
for b in bands:
    out, (zc, w2, w1, z0, dmin) = ineqs(b)
    w2max = w2 if w2max is None else max(w2max, w2)
    w1min = w1 if w1min is None else min(w1min, w1)
    w1max = w1 if w1max is None else max(w1max, w1)
    for name, (m, strict) in out.items():
        ok = True if strict is None else ((m > 0) if strict else (m >= 0))
        if not ok: fails.append((name, b, m))
        if name not in mins or m < mins[name][0]: mins[name] = (m, b, strict)
print('\nper-band inequalities (exact, all %d bands):' % J)
for name, (m, b, strict) in mins.items():
    print('  %-72s min %+.9f at beta=%.6f  %s' % (name, float(m), float(b), ('info' if strict is None else ('OK' if ((m > 0) if strict else (m >= 0)) else 'FAIL'))))
print('per-band failures:', len(fails))
for f in fails[:10]: print('   FAIL', f[0], float(f[1]), float(f[2]))

# ---------- 4. band-independent conditions ----------
print('\nband-independent conditions:')
lam = w2max + e1
chk = [
    ('K1  (k-2)e1 >= c   (refereed SUBEXP Lemma 3)', (k - 2) * e1 >= c, float((k - 2) * e1)),
    ('K2  k e1 > 2(w2max+e1)   (claim version of Lemma 3)', k * e1 > 2 * (w2max + e1), (float(k * e1), float(2 * (w2max + e1)))),
    ('lambda = w2max+e1 (largest modulus exponent) <= 2', lam <= 2, float(lam)),
    ('E   eps/(2 beta^2) < e1 at smallest beta', eps / (2 * bands[0] ** 2) < e1, float(eps / (2 * bands[0] ** 2))),
    ('Lemma 4 levels t in {beta+eps, z_cut} subset [R1-eps, R2+eps] subset [0.6, 1.7]', F(6, 10) < bands[0] and R2 + eps < F(17, 10), (float(bands[0]), float(R2 + eps))),
    ('V_CHECK: l0-0.1 > 0, l0 = 1/(2c) (T3 / Lemma 0 range)', 1 / (2 * c) - F(1, 10) > 0, float(1 / (2 * c) - F(1, 10))),
    ('V_CHECK: s(l0-0.1) = 1/(2(l0-0.1)) > c (T3)', 1 / (2 * (1 / (2 * c) - F(1, 10))) > c, float(1 / (2 * (1 / (2 * c) - F(1, 10))))),
    ('V_CHECK: Case 3: M-4c > 0', M - 4 * c > 0, float(M - 4 * c)),
    ('H cases valid for c <= 1.65 (V_CHECK l.30)', c <= F(165, 100), None),
    ('H step: M-3c >= c', M - 3 * c >= c, float(M - 3 * c)),
    ('H step: M-5c-eta >= c (Case 2(ii) count 2)', M - 5 * c - eta >= c, float(M - 5 * c - eta)),
    ('H step: M-2c-eta >= 0 (Case 2(i) range nonempty)', M - 2 * c - eta >= 0, float(M - 2 * c - eta)),
    ('H step: 3c <= M+1 (windows <= e^{11S})', 3 * c <= M + 1, float(3 * c)),
    ('discard: 2 > c', 2 > c, None),
    ('T3 threshold 1/(2c) < R1-eps', 1 / (2 * c) < bands[0], float(1 / (2 * c))),
    ('first band beta0/2+1/(2beta0) >= c (z_cut = beta there)', bands[0] / 2 + 1 / (2 * bands[0]) >= c, float(bands[0] / 2 + 1 / (2 * bands[0]) - c)),
]
for name, ok, val in chk:
    print('  %-62s %s   %s' % (name, 'OK' if ok else 'FAIL', val))
allok = not fails and all(ok for _, ok, _ in chk)

# ---------- 5. binding check ----------
print('\nbinding check at c + 1/10000 = %s (every band; the layer must FAIL there):' % c_next)
R1b, R2b, _, _ = enclose(c_next)
fails_next = {}
jj = 0
while True:
    bb = R1b - eps + jj * eps
    out2, _ = ineqs(bb, c_next)
    for name, (m, strict) in out2.items():
        if strict is None: continue
        ok = (m > 0) if strict else (m >= 0)
        if name.startswith(('F ', 'zc', 'IIa')): continue   # zero/near-zero by definition, not structural
        if not ok and (name not in fails_next or m < fails_next[name][0]): fails_next[name] = (m, bb)
    if bb + eps > R2b: break
    jj += 1
for name, (m, bb) in sorted(fails_next.items(), key=lambda t: t[1][0]):
    print('  FAILS at c+1e-4: %-70s min %+.3e at beta = %.6f' % (name.strip(), float(m), float(bb)))
print('  ceiling of this layer lies in [%s, %s)' % (c, c_next) if fails_next else '  (no failure at c+1e-4: ceiling is higher)')
ms = mins['info SA(TREE3) z0-dmin-e1  [NOT used; informational]']
print('  TREE3 SA z0-dmin-e1 at c = %s: min %+.4f at beta = %.4f (negative: TREE3 Sigma* Step 1 unavailable; TREE4 does not use it)' % (c, float(ms[0]), float(ms[1])))

# ---------- 6. sanity: reference profiles ----------
def band_of(x):
    jj = (x - bands[0]) // eps
    jj = int(jj)
    assert bands[jj] <= x < bands[jj] + eps
    return bands[jj]
def subsets(ps):
    out = {F(0)}
    for p in ps: out |= {s + p for s in out}
    return out
def halving_tail(t0, owner, J=12):
    tl = [t0 / 2**j for j in range(1, J + 1)]
    ta = [x for i, x in enumerate(tl) if (i + owner) % 2 == 0]; tb = [x for i, x in enumerate(tl) if (i + owner) % 2 == 1]
    return ta, tb, t0 / 2**J

def locate(name, sa, A, sb, B, Wval, resid):
    """sa, sb: body levels (k-th largest prime; tops at the body); A, B: small primes.  The member with the larger
    third-prime level is b (ties: both labellings are checked).  Returns the tree case and its certified saving."""
    print('\n%s (W <= %s):' % (name, Wval))
    labellings = [(sa, A, sb, B)] if sa < sb else ([(sb, B, sa, A)] if sb < sa else [(sa, A, sb, B), (sb, B, sa, A)])
    for (Sa, As, Sb, Bs) in labellings:
        beta = band_of(Sb)
        zc, w2, w1, z0, dmin = params(beta)
        print('  labelling: sigma_a=%.4f sigma_b=%.4f; band beta=%.6f; z_cut=%.5f w1=%.5f w2=%.5f z0=%.5f' %
              (Sa, Sb, float(beta), float(zc), float(w1), float(w2), float(z0)))
        assert Sb > zc, 'Supply should hold (b body above z_cut)'
        # divisors of a below its body (small part), plus body primes themselves (level Sa) and Sa + small
        sA = subsets(As); sB = subsets(Bs)
        divA = sA | {Sa + x for x in sA}
        divB = sB | {Sb + x for x in sB}
        if any(w1 <= x <= w2 + e1 for x in divA):
            case = 'IIa (count b, modulus d | a in W_a)'; sav = w1 + 1 / (2 * (beta + eps))
        elif Sa <= w2 + e1:
            case = 'Sigma* (a has < k primes above w2+e1): Lemma N'; sav = min(F(3, 4) * w2, w2 - w1 / 4) + 1 / (2 * (beta + eps))
        elif any(w1 <= x <= w2 for x in divB):
            case = 'IIb-1 (count a, modulus d | b in W_b)'; sav = w1 + 1 / (2 * (beta + eps))
        else:
            case = 'III'; sav = None
        print('  -> case %s ; certified saving >= %.6f ; W-value bound %s ; consistent (saving <= W): %s'
              % (case, float(sav), Wval, sav is not None and sav <= Wval))

ta, tb, r = halving_tail(F(1, 25), 1)
locate('reference profile E74', F(3793, 5000), ta + [F(3023, 10000), F(4563, 10000)], F(3793, 5000), tb + [F(399, 10000), F(48, 625), F(1567, 10000)],
       F(1274819, 10**6), r)
ta, tb, r = halving_tail(F(1786, 10000), 1, J=8)
locate('reference profile A2', F(5825, 10000), ta + [F(3098, 10000)], F(8535, 10000), tb + [F(1343, 10000), F(6325, 10000), F(6613, 10000)],
       F(1385366, 10**6), r)

print('\nRESULT (layer %s): all checks %s. Certified constant c = %s = %.4f' % (LAYER, 'PASS' if allok else 'FAIL', c, float(c)))
order = sorted(((m, n, bb) for n, (m, bb, st) in mins.items() if st is not None), key=lambda t: t[0])[:7]
print('smallest margins (F, zc, IIa are zero/near-zero BY DEFINITION of z_cut, w1; the rest are structural):')
for m, n, bb in order: print('   %+.9f  %s  at beta=%.6f' % (float(m), n.strip(), float(bb)))
sys.exit(0 if allok else 1)
