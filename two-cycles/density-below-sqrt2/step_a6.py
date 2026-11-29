"""step_a6.py -- Stage A of TREE6: SB2's extremal configuration (the balanced S2 jumper) just above TREE5's ceiling,
with exact rational levels; Lemma 1 at every cutoff; the savings of every available count there, including Lemma T.
Also (Stage C, analysis only) TREE5 Sec. 11's LL configuration under the smoothness split of Lemma T.

Exact rationals: a prime of level x has size e^{xS}; products = sums; o(1) slack = TOL.
Run: nice -n 19 python3 -I -B step_a6.py > step_a6.out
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
def subset_sums(xs):
    out = {F(0)}
    for x in xs: out |= {s + x for s in out}
    return out
def chain(delta, lam0=TOL):
    """dense chain: each prime <= the product of the smaller ones (Lemma 7' with K = 1), total level delta"""
    ls = [lam0]; tot = lam0
    while tot + tot < delta: ls.append(tot); tot += tot
    ls.append(delta - tot); return sorted(ls)
def lemma1_all(a, b):
    """Lemma 1(ii) at the cutoff just below every prime: a_{<l} + b_{<l} >= l (levels; o(1) = TOL)"""
    worst = None
    for l in sorted(set(a) | set(b)):
        sl = sum(x for x in a if x < l) + sum(x for x in b if x < l) - l
        if worst is None or sl < worst[0]: worst = (sl, l)
    return worst[0] >= -TOL, worst
def chain_ok(n, m):
    """Lemma 7 hypothesis (consequence of Lemma 1): every prime r of n has r <= n_{<r} * m_{<r} (levels)"""
    return all(r <= sum(x for x in n if x < r) + sum(x for x in m if x < r) + TOL for r in n)
def no_div(xs, lo, hi): return not any(lo <= s <= hi for s in subset_sums(xs))
def decompose(lv, A, B):
    S = sorted(lv); Ai, Bi = A, B; qs = []
    while True:
        acc = F(0); q = None
        for p in S:
            acc += p
            if acc >= Ai: q = p; break
        h = [p for p in S if p < q]; qs.append(q); Ai -= q; Bi -= q
        g = [p for p in h if p <= Bi]
        if sum(g) < Ai: return qs, g, [p for p in h if p > Bi]
        S = g
def best_sym(primes, pi):
    """greedy divisor f of prod(primes below pi) towards pi/2; returns min(phi, pi - phi)"""
    acc = F(0)
    for x in sorted([x for x in primes if x < pi], reverse=True):
        if acc + x <= pi / 2: acc += x
    return min(acc, pi - acc)

def line(k_, v, c): print('    %-96s %.6f  (vs c: %+.6f)' % (k_, float(v), float(v - c)))

# ================= Stage A: SB2's extremal configuration ==================
for c in [F(11326, 10000), F(1145, 1000)]:
    R1, R2 = enclose(c)
    j = int((1 - (R1 - eps)) / eps); beta = R1 - eps + j * eps
    zc, w2, w1, z0 = params(beta, c); K = 1 / (2 * (beta + eps))
    print('=== c = %s = %.4f, band beta = %.7f: w1 = %.6f, w2 = %.6f, z0 = %.6f; TREE5 SB2 = K + w2 - w1/4 - c = %+.6f ===' %
          (c, float(c), float(beta), float(w1), float(w2), float(z0), float(K + w2 - w1 / 4 - c)))
    eta = F(1, 10**5)
    # X: balanced S2 jumper  t = 1, P1 < P2 -> A^{1/2}, q -> B / A^{1/2}
    P1 = w1 / 2 - 2 * eta; P2 = w1 / 2 - eta; q = w2 + e1 - P1 + eta
    Xsmall = [P1, P2, q]; Xbig = [F(1), F(1), F(11, 10)]
    X = sorted(Xsmall + Xbig)
    # Y light (row 8): dense chain below P1 at its Lemma-1 minimum (Cor. C' forces Y_{<P1} >= P1), variables just above B, body
    Ysmall = chain(P1 + eta); Ybig = [w2 + 3 * e1 + i * TOL for i in range(5)] + [beta] * 3 + [beta + F(1, 10)]
    Y = sorted(Ysmall + Ybig)
    qs, t, Pi = decompose(X, w1, w2)
    print('  X levels: P1 = %.6f, P2 = %.6f, q = %.6f, big primes 1, 1, 1.1' % (P1, P2, q))
    print('  X no divisor in [w1, w2+e1]: %s ; X_{<=B} >= A: %s ; Lemma U: j = %d, m = %d, t = %s, Pi = %s, q = %s'
          % (no_div(X, w1, w2 + e1), sum(x for x in X if x <= w2) >= w1, len(qs), len(Pi), [float(x) for x in t],
             [round(float(x), 6) for x in Pi], [round(float(x), 6) for x in qs]))
    print('  Y light: Y_{<=B} = %.6f < w1: %s' % (float(sum(Ysmall)), sum(Ysmall) < w1))
    ok, (sl, l) = lemma1_all(X, Y)
    print('  Lemma 1 at every cutoff: %s (tightest slack %+.2e at level %.6f); Lemma 7 chain condition X: %s, Y: %s'
          % (ok, float(sl), float(l), chain_ok(X, Y), chain_ok(Y, X)))
    tau = sum(t); rho = q; pi0 = P1; delta = sum(Ysmall)
    l0 = P1 + q                                   # D0 = p0 q
    lam = l0 + 2 * e1
    Np_tq = K + tau + rho + best_sym(Ysmall, pi0)
    Np_h = K + tau + P1 + P2 + best_sym(Ysmall, pi0)
    two_pin = K + delta + min(w2 - rho, rho) + min(rho - P2, P2) + min(P2 - P1, P1)
    Ti = K + l0
    Tii_exact = 1 / (2 * lam) + (Np_tq - K)
    Tii_guar = 1 / (2 * lam) + F(3, 4) * l0
    print('  savings (c needed):')
    line("TREE5 Lemma N' with d = tq (exact best pin on Y_{<P1})", Np_tq, c)
    line("TREE5 guaranteed bound SB2: K + w2 - w1/4", K + w2 - w1 / 4, c)
    line("Lemma N' with d~ = h = tP1P2 (TREE3 8b modulus, symmetric pin)", Np_h, c)
    line('row 8: count X, modulus v = Y_{<=B}, pins q@B, P2@Q, P1@P2 (multi-pin 8a)', two_pin, c)
    line('Lemma T case (i): Y has >= k primes above e^{lam S}, lam = l0 + 2e1 (l0 = level p0 q): K + l0', Ti, c)
    line("Lemma T case (ii): Y lam-smooth: 1/(2 lam) + [Lemma N' d = tq, exact]", Tii_exact, c)
    line('Lemma T case (ii) guaranteed for every jumper: 1/(2 lam) + 3 l0/4', Tii_guar, c)
    line('Lemma T at this configuration: min(case i, case ii)', min(Ti, Tii_exact), c)
    print()

# ======= Stage C (analysis): TREE5 Sec. 11's LL configuration at beta = 1 under the smoothness split =======
print('=== Stage C (analysis, not a proof): TREE5 Sec. 11 LL configuration, beta = 1, with the smoothness split ===')
for cc in [F(12071, 10000), F(121, 100)]:
    zc_ = 1 / (2 * cc - 1); w2_ = zc_ - 2 * e1; w1_ = cc - F(1, 2) + e1; K_ = 1 / (2 * (1 + eps))
    half = (w2_ + 2 * e1) / 2
    fa, fb = [], []; tot = F(0); lam_ = TOL; turn = 0
    while tot + lam_ <= w2_ + 2 * e1:
        (fa if turn == 0 else fb).append(lam_); tot += lam_; lam_ = tot; turn ^= 1
    da, db = half - sum(fa), half - sum(fb)
    if da > 0: fa.append(da)
    if db > 0: fb.append(db)
    ra = [w2_ + F(3, 2) * e1 + i * TOL for i in range(5)]
    a = fa + ra + [F(1)] * 3 + [F(11, 10)]
    b = fb + [zc_ + e1 + i * TOL for i in range(5)] + [F(1)] * 3 + [F(12, 10)]
    ok, (sl, l) = lemma1_all(a, b)
    print('  c = %s: w1 = %.6f, w2 = %.6f (z0 = %+.6f); Lemma 1 at every cutoff: %s' % (cc, float(w1_), float(w2_), float(w2_ - w1_), ok))
    print('    present shapes (TREE5 Sec. 11): <= K + w2 + 2e1 = %.6f  (%+.6f)' % (float(K_ + w2_ + 2 * e1), float(K_ + w2_ + 2 * e1 - cc)))
    th = zc_ + 2 * e1
    s1 = 1 / (2 * th) + sum(fa) + min(sum(fb), w2_ - sum(fb))
    print('    split at theta = z_cut + 2e1: here b has < k primes above theta (supply at z_cut + e1, 3 body primes),')
    print('      so the LL count of b (modulus f_a, pin f_b) gains: 1/(2 theta) + level f_a + pin = %.6f  (%+.6f)' % (float(s1), float(s1 - cc)))
    # the other branch: b has >= k primes above level 1 - e1 (body); count b with modulus r_a * a_{<=Z}, pin b_{<=Z} at Z
    budget = 1 - 2 * e1 - ra[0]
    best = None
    for Z in sorted(set(fa + fb)):
        aZ = sum(x for x in fa if x <= Z); bZ = sum(x for x in fb if x <= Z); zl = sum(x for x in fa + fb if x <= Z)
        if aZ <= budget:
            v = K_ + ra[0] + aZ + min(bZ, Z - bZ if False else bZ)
            v = K_ + ra[0] + aZ + min(bZ, max(F(0), zl - bZ))
            if best is None or v > best: best = v
    print('    other branch (b has >= k primes above level 1 - e1): count b, modulus r_a * a_{<=Z} (level <= 1 - 2e1), pin b_{<=Z}:')
    print('      best over cutoffs Z: %.6f  (%+.6f)' % (float(best), float(best - cc)))
print('  => this configuration is not an obstruction once the split is allowed; but at z0 <= 0 (A >= B) the tree itself')
print('     (windows W_a, W_b, Lemma U with A < B, I1) is undefined, so no certificate above (2c-1)^2 = 2 is claimed.')
