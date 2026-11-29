"""step_a.py -- Step A of TREE5: the extremal configurations of TREE4-SUBEXP's four vanishing inequalities (S3, SB1, LJ1, JJ),
just above the ceiling c* = 1/2 + sqrt(6)/4, written with exact rational levels, checked against Lemma 1 at every cutoff
(Lemma 7 and Corollary C' are consequences of Lemma 1 at the cutoffs p - 1), and the savings of every count there:
TREE4's count and the TREE5 counts (Lemma N' with the symmetric pin, N_r, Sigma with smoothness mu, two-pin).

Exact rationals: a prime of level x has size e^{xS}; products = sums; o(1) slack = TOL.
Run: nice -n 19 python3 -I -B step_a.py > step_a.out
"""
from fractions import Fraction as F
from math import isqrt

e1 = F(1, 10**5); eps = F(1, 2 * 10**5); TOL = F(1, 10**7)
def enclose(c):
    disc = c * c - 1; SC = 10**15
    s_lo = F(isqrt(disc.numerator * SC * SC // disc.denominator), SC)
    while s_lo * s_lo > disc: s_lo -= F(1, SC)
    return c - (s_lo + F(1, SC)), c + (s_lo + F(1, SC))
def params(b, c):
    zc = min(b, 1 / (2 * c - b)); w2 = zc - 2 * e1; w1 = c - 1 / (2 * b) + e1; z0 = w2 - w1
    return zc, w2, w1, z0

c = F(1113, 1000)                       # just above c* = 1.1123724
R1, R2 = enclose(c)
j = int((1 - (R1 - eps)) / eps)
beta = R1 - eps + j * eps               # the band containing beta = 1
zc, w2, w1, z0 = params(beta, c)
K = 1 / (2 * (beta + eps))
print('c = %s = %.4f (> c* = 1.1123724), band beta = %.7f: w1 = %.6f, w2 = %.6f, z0 = %.6f' % (c, float(c), float(beta), float(w1), float(w2), float(z0)))
print('  3w2 - 4w1 = %+.6f (< 0: B^3 < A^4 in this band; all four TREE4 inequalities fail)' % float(3 * w2 - 4 * w1))
print('  TREE4 values: S3 = %+.6f  SB1 = %+.6f  LJ1 = %+.6f  JJ = %+.6f' % (float(3 * w2 - 4 * w1), float(K + F(3, 4) * w2 - c),
      float(K + F(3, 2) * w2 - w1 - c), float(F(3, 2) * w2 - 2 * w1)))
print('  Why together: c = K + w1 - e1 + (tiny) by the definition of w1, so each is a positive multiple of 3w2 - 4w1 (+ O(e1)):')
print('     SB1 = (3w2-4w1)/4 + d, LJ1 = (3w2-4w1)/2 + d, JJ = (3w2-4w1)/2, S3 = 3w2-4w1, with d = K - c + w1 = %+.2e' % float(K - c + w1))
eta = F(1, 10**4)

def subset_sums(xs):
    out = {F(0)}
    for x in xs: out |= {s + x for s in out}
    return out
def chain(delta, lam0=TOL):
    ls = [lam0]; tot = lam0
    while tot + tot < delta: ls.append(tot); tot += tot
    ls.append(delta - tot); return sorted(ls)
def lemma1_all(a, b):
    allp = sorted(set(a) | set(b)); worst = None
    for l in allp:
        sl = sum(x for x in a if x < l) + sum(x for x in b if x < l) - l
        if worst is None or sl < worst[0]: worst = (sl, l)
    return worst[0] >= -TOL, worst
def no_div(xs, lo, hi):
    return not any(lo <= s <= hi for s in subset_sums(xs))

def decompose(lv, A, B):
    """Lemma U on abstract levels (A, B levels). returns (qs, t, Pi)"""
    lv = sorted(lv); S = lv; Ai, Bi = A, B; qs = []
    while True:
        acc = F(0); q = None
        for p in S:
            acc += p
            if acc >= Ai: q = p; break
        h = [p for p in S if p < q]; qs.append(q); Ai -= q; Bi -= q
        g = [p for p in h if p <= Bi]
        if sum(g) < Ai: return qs, g, [p for p in h if p > Bi]
        S = g

def sprime_type(lv, A, B):
    """TREE3 Lemma S' types on levels; returns the type or None (fits none)."""
    small = sorted(x for x in lv if x <= B); pre = F(0); q = None
    for x in small:
        if pre + x >= A: q = x; break
        pre += x
    h = sorted(x for x in lv if x < q); Bq = B - q; Aq = A - q
    above = [x for x in h if x > Bq]; t = [x for x in h if x <= Bq]
    if len(above) == 1 and sum(t) < Aq: return 'S1'
    if len(above) == 2 and sum(t) < Aq: return 'S2'
    if len(h) >= 2:
        qp, P = h[-1], h[-2]; tt = h[:-2]
        if B - A < qp < A - q and B - q - qp < P < qp and sum(tt) < A - q - qp and all(x <= B - q - qp for x in tt): return 'T'
    return None

def best_sym(primes, pi):
    """a divisor f of prod(primes below pi) chosen greedily towards pi/2; returns min(phi, pi - phi) (a lower bound for the
    best pin gain; for a complete chain it is within the chain resolution TOL of the optimum)"""
    acc = F(0)
    for x in sorted([x for x in primes if x < pi], reverse=True):
        if acc + x <= pi / 2: acc += x
    return min(acc, pi - acc)

def show(name, X_small, X_big, Y_small, Y_big, notes):
    print('\n=== %s ===' % name)
    X = sorted(X_small + X_big); Y = sorted(Y_small + Y_big)
    okX = no_div(X, w1, w2 + e1); print('  X: no divisor in [w1, w2+e1]: %s ; X_{<=B} >= A: %s' % (okX, sum(x for x in X if x <= w2) >= w1))
    qs, t, Pi = decompose(X, w1, w2)
    print("  Lemma U: depth j = %d, m = %d, jump primes %s, t = %s (level %.6f), Pi = %s ; Lemma S' type (TREE3): %s"
          % (len(qs), len(Pi), [round(float(x), 6) for x in qs], [round(float(x), 6) for x in t], float(sum(t)), [round(float(x), 6) for x in Pi], sprime_type(X, w1, w2)))
    ok, (sl, l) = lemma1_all(X, Y)
    print('  Lemma 1 at every cutoff: %s (tightest slack %+.2e at level %.6f)' % (ok, float(sl), float(l)))
    for k_, v in notes: print('    %-92s %.6f  (vs c: %+.6f)' % (k_, float(v), float(v - c)))
    return X, Y, qs, t, Pi

# ---------- configuration 1: SB1's extremal (a of type S1, t = 1, P = q = B^{1/2}) in row 5 ----------
pi = w2 / 2 + eta; rho = w2 / 2 + 2 * eta; tau = F(0)
mids = [w1 - eta * i for i in range(1, 6)]           # a's mid primes just below A (worst case for Sigma's smoothness)
b_small = chain(pi)                                  # b dense below P (Cor. C' forces b_{<P} >= pi - tau)
bdiv = b_small
show('SB1 extremal: a of type S1, tau = 0, P = q = B^(1/2) (row 5)', [pi, rho] + mids, [F(1), F(11, 10)], b_small, [beta] * 3 + [beta + F(1, 10)], [
    ('TREE4 Lemma N (f <= Pi^(1/2)): K + tau + rho + max(0, pi/2 - tau)', K + tau + rho + max(0, pi / 2 - tau)),
    ("Lemma N' (symmetric pin; exact best divisor): K + tau + rho + max_f min(phi, pi - phi)", K + tau + rho + best_sym(bdiv, pi)),
    ('N_r (modulus t*r, r = largest mid prime): K + tau + mu + best pin', K + tau + max(mids) + best_sym(bdiv, pi)),
    ('Sigma (count a, d\' = b_{<P}, smoothness mu = max mid): (pi - tau) + 1/(2 mu)', pi - tau + 1 / (2 * max(mids))),
    ("Lemma N' guaranteed for every consistent b: K + rho + pi/2 + tau/2", K + rho + pi / 2 + tau / 2),
])

# ---------- configuration 2: LJ1's extremal (X of type S1, tau = w1 - w2/2, P = q = B^{1/2}; Y light) in row 8 ----------
pi = w2 / 2 + eta; rho = w2 / 2 + 2 * eta; tau = w1 - rho - eta
Xs = [tau, pi, rho]
v = chain(max(pi - tau, tau) + eta)                   # Y light: v = Y_{<=B} at its Lemma-1 minimum (below t and below P)
vdiv = v
show('LJ1 extremal: X of type S1, tau = w1 - w2/2, P = q = B^(1/2), Y light (row 8)', Xs, [F(1), F(1), F(11, 10)], v, [w2 + 3 * e1 + eta * i for i in range(3)] + [beta] * 3, [
    ('TREE3 8a two-pin: K + w2 - tau (G >= w2 - tau; exact G at this point)', K + min(w2 - rho, rho) + min(rho - pi, pi) + sum(v)),
    ('TREE4 Lemma N: K + tau + rho + max(0, pi/2 - tau)', K + tau + rho + max(0, pi / 2 - tau)),
    ("Lemma N' (symmetric pin, exact best divisor): K + tau + rho + max_f min(phi, pi - phi)", K + tau + rho + best_sym(vdiv, pi)),
    ("Lemma N' guaranteed for every Lemma-1/7-consistent Y: K + rho + pi/2 + tau/2", K + rho + pi / 2 + tau / 2),
    ("TREE5 row 8 (S1) guaranteed: max(two-pin, Lemma N') >= K + 5w2/6", K + F(5, 6) * w2),
])

# ---------- configuration 3: JJ's extremal (both S1; TREE3's emptiness argument fails) in row 9 ----------
piX = w2 / 4 + eta; rhoX = F(3, 4) * w2; tauX = F(0)
piY = w2 / 2 + eta; rhoY = w2 / 2 + 2 * eta; tauY = piX + eta     # t_Y must supply Lemma 1 below P_X
tY = chain(tauY)
X = [piX, rhoX]; Y = tY + [piY, rhoY]
print('\n  [JJ] t_Y level %.6f: TREE3 needs t_Y > B/A (level %.6f) and t_Y < A/q_Y (level %.6f): interval nonempty: %s'
      % (float(tauY), float(z0), float(w1 - rhoY), z0 < tauY < w1 - rhoY))
Ydiv = [x for x in Y if x < piX]
Xdiv = [x for x in X if x < piY]
show('JJ extremal: X (tau=0, rho=3w2/4, pi=w2/4), Y (tau=w2/4, P=q=B^(1/2)), both S1 (row 9)', X, [F(1), F(1), F(11, 10)], Y, [F(1), F(1), F(12, 10)], [
    ("count Y, Lemma N' with X's modulus t_X q_X: K + tauX + rhoX + best pin on Y_{<P_X}", K + tauX + rhoX + best_sym(Ydiv, piX)),
    ("count X, Lemma N' with Y's modulus t_Y q_Y: K + tauY + rhoY + best pin on X_{<P_Y}", K + tauY + rhoY + best_sym(Xdiv, piY)),
    ("guaranteed: count Y: K + rhoX + piX/2 + tauX/2 ; count X: K + rhoY + piY/2 + tauY/2 (max)", max(K + rhoX + piX / 2 + tauX / 2, K + rhoY + piY / 2 + tauY / 2)),
    ('closed-form lower bound used in TREE5 (JJ\'): K + 7w2/8', K + F(7, 8) * w2),
])
print('  (the second jumper Y also checked: )')
qsY, tYY, PiY = decompose(sorted(Y + [F(1), F(1), F(12, 10)]), w1, w2)
rest = [piY, rhoY, F(1), F(1), F(12, 10)]       # Y's divisors are s + (a divisor of the chain t_Y, level in [0, tauY])
noY = not any(not (s + tauY < w1 or s > w2 + e1) for s in subset_sums(rest))
print('   Y: Lemma U depth %d, m = %d, no divisor in [w1, w2+e1] (chain divisors as the interval [0, tau_Y]): %s' % (len(qsY), len(PiY), noY))

# ---------- configuration 4: S3's extremal = new jumper types (Lemma S' fails), e.g. j=1,m=3 and depth-3 ----------
q = w1 - eta; P = [w2 - q + eta * i for i in (1, 2, 3)]
assert sum(P) < w1
b_small = chain(min(P))
bdiv = b_small
show("S3 boundary (a): j = 1, m = 3: q -> A, P1,P2,P3 -> B/q (exists iff 3(w2-w1) < w1, i.e. B^3 < A^4)", [q] + P, [F(1), F(11, 10)], b_small, [beta] * 3, [
    ("Lemma N' (modulus t*q, symmetric pin): K + rho + max_f min(phi, pi0 - phi)", K + q + best_sym(bdiv, min(P))),
    ('universal lower bound for non-S1 (SB2): K + w2 - w1/4', K + w2 - w1 / 4),
])
q1 = z0 + 4 * eta; q2 = z0 + 3 * eta; q3 = z0 + 2 * eta
Pd = w2 - q1 - q2 - q3 + eta
b_small = chain(Pd)
bdiv = b_small
show("S3 boundary (b): depth 3: q, q', q'' -> B/A (exists iff 3 z0 < w1, i.e. B^3 < A^4)", [q1, q2, q3, Pd], [F(1), F(11, 10)], b_small, [beta] * 3, [
    ("Lemma N' (modulus q q' q'', symmetric pin): K + (rho1+rho2+rho3) + max_f min(phi, pi0 - phi)", K + q1 + q2 + q3 + best_sym(bdiv, Pd)),
    ('universal lower bound for non-S1 (SB2): K + w2 - w1/4', K + w2 - w1 / 4),
])
print('\nSummary: at all four extremal configurations some TREE5 count saves > c; the four TREE4 inequalities vanish together because')
print('each is a multiple of 3w2 - 4w1 once c = K + w1 - e1 is substituted; SB1, LJ1, JJ share the balanced S1 jumper P = q = B^(1/2)')
print('(t = 1, resp. t = A/B^(1/2), which equals B/A exactly when B^3 = A^4); S3 is a different family (new jumper types).')

# ---------- the limit (2c-1)^2 = 2: the LL configuration at beta = 1 ----------
print('\n=== limit configuration for (2c-1)^2 -> 2 (row 7, both light), beta = 1 ===')
for cc in [F(12071, 10000), F(121, 100)]:
    zc_ = 1 / (2 * cc - 1); w2_ = zc_ - 2 * e1; w1_ = cc - F(1, 2) + e1; K_ = 1 / (2 * (1 + eps))
    half = (w2_ + 2 * e1) / 2          # total small mass w2 + 2e1 reaches the first prime above B (Lemma 1 there)
    # interleaved dense chains f_a, f_b with level(f_a) = level(f_b) = w2/2 and f_a f_b reaching every cutoff Z <= B
    fa, fb = [], []; tot = F(0); lam = TOL; turn = 0
    while tot + lam <= w2_ + 2 * e1:
        (fa if turn == 0 else fb).append(lam); tot += lam; lam = tot; turn ^= 1
    # top up both to exactly w2/2 with one prime each (each <= current prefix total: Lemma 7 / Lemma 1 hold)
    da, db = half - sum(fa), half - sum(fb)
    fa.append(da) if da > 0 else None; fb.append(db) if db > 0 else None
    a = fa + [w2_ + F(3, 2) * e1 + i * TOL for i in range(5)] + [F(1)] * 3 + [F(11, 10)]
    b = fb + [zc_ + e1 + i * TOL for i in range(5)] + [F(1)] * 3 + [F(12, 10)]
    ok, (sl, l) = lemma1_all(a, b)
    print('  c = %s: w1 = %.6f, w2 = %.6f (z0 = %+.6f); level f_a = %.6f, f_b = %.6f; Lemma 1 at every cutoff: %s (slack %+.1e)'
          % (cc, float(w1_), float(w2_), float(w2_ - w1_), float(sum(fa)), float(sum(fb)), ok, float(sl)))
    print('    every count of the present shapes: K + modulus + pins <= K + w2 + 2e1 = %.6f  vs c = %.6f  (%+.6f)'
          % (float(K_ + w2_ + 2 * e1), float(cc), float(K_ + w2_ + 2 * e1 - cc)))
    print('    (modulus | other small part: level <= %.6f, pins <= full counted small part %.6f; or modulus containing a prime'
          ' above B: level <= z_cut = w2 + 2e1 by (H1), and then no pin cutoff above the tiny primes)' % (float(half), float(half)))
