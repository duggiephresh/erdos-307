"""extremal_sigma.py -- Step A of TREE4: the extremal configurations of TREE3's Sigma* just above its ceiling,
checked for consistency with every Lemma 1 cutoff, and the savings of each attempted count there.

Exact rationals throughout (levels: a prime of level x has size e^{xS}; products = sums of levels; o(1) slack = TOL).
Run: nice -n 19 python3 -I -B extremal_sigma.py > extremal_sigma.out

Configurations (c = 10874/10000, the band containing beta = 1.116071; eta := (d_min - z0)/10 > 0 is the 'hair'):
  E1 (type S1):  t one prime, tau = w1 - rho - eta;  P: pi = (w2+e1)/2;  q: rho = (w2+e1)/2 + eta;  six mid primes in
                 (rho, rho+eta);  two big primes at level 1.  b: dense chain up to delta = pi - tau, then Supply/body at beta.
  E2 (type T, t = 1):  P: pi = z0 + e1 + 3 eta;  q': rho' = pi + eta/2;  q: rho = w1 - rho' - eta;  six mid primes in
                 (w2 + e1 - pi, w1);  two big primes.  b: dense chain up to delta = pi, then Supply/body at beta.
"""
from fractions import Fraction as F
from math import isqrt
from itertools import combinations

e1 = F(1, 10**5); eps = F(1, 2 * 10**5)
def enclose(c):
    disc = c * c - 1; SC = 10**15
    s_lo = F(isqrt(disc.numerator * SC * SC // disc.denominator), SC)
    while s_lo * s_lo > disc: s_lo -= F(1, SC)
    return c - (s_lo + F(1, SC)), c + (s_lo + F(1, SC))
def params(b, c):
    zc = min(b, 1 / (2 * c - b)); w2 = zc - 2 * e1; w1 = c - 1 / (2 * b) + e1; z0 = w2 - w1
    dmin = max(e1, c - 1 / (2 * w1) + e1)
    return zc, w2, w1, z0, dmin

c = F(10874, 10000)
R1, R2 = enclose(c)
j = int((F(1116071, 10**6) - (R1 - eps)) / eps)
beta = R1 - eps + j * eps
zc, w2, w1, z0, dmin = params(beta, c)
s_a = 1 / (2 * w1)              # Sigma* cofactor saving (a counted, A-smooth cofactor)
s_b = 1 / (2 * (beta + eps))    # b counted, (B)-smooth cofactor
eta = (dmin - z0) / 10
print('c = %s, band beta = %.6f: z_cut=%.6f w1=%.6f w2=%.6f z0=%.6f d_min=%.6f ; d_min - z0 = %+.6f (> 0: SA fails) ; eta = %.2e'
      % (c, float(beta), float(zc), float(w1), float(w2), float(z0), float(dmin), float(dmin - z0), float(eta)))
assert dmin - z0 > e1

def subset_sums(xs):
    out = {F(0)}
    for x in xs: out |= {s + x for s in out}
    return out
def chain(delta, lam0):
    """dense prefix: levels lam0, lam0, 2lam0, 4lam0, ... (each = sum of the previous), last one trimmed so total = delta."""
    ls = [lam0]; tot = lam0
    while tot + tot < delta: ls.append(tot); tot += tot
    ls.append(delta - tot); return sorted(ls)
TOL = F(1, 10**7)   # the chain's bottom resolution (stands for the e^{o(S)} slack / primes of level o(1))

def lemma1_all(a, b):
    """Lemma 1 (ii) at every cutoff below the largest prime: level(a_{<=Z}) + level(b_{<=Z}) >= level(Z) - TOL.
    Between prime levels the slack decreases with slope -1, so it suffices to test Z -> (each prime level)^-.
    Returns (ok, worst slack, cutoff)."""
    allp = sorted(set(a) | set(b)); top = max(allp); worst = None
    for l in allp:
        if l > top: continue
        sa = sum(x for x in a if x < l); sb = sum(x for x in b if x < l)
        sl = sa + sb - l
        if worst is None or sl < worst[0]: worst = (sl, l)
    return worst[0] >= -TOL, worst

def report(name, a_small, big_a, typ, data, b_small, extra_b):
    print('\n=== %s ===' % name)
    a_all = sorted(a_small + big_a); b_all = sorted(b_small + extra_b)
    # (1) a has no divisor in W_a = [w1, w2+e1]
    sums = subset_sums(a_all)
    bad = [s for s in sums if w1 <= s <= w2 + e1]
    print('  a: no divisor in W_a=[w1, w2+e1]: %s ; small primes of a (levels) = %s' % (not bad, [round(float(x), 6) for x in a_small]))
    # (2) Lemma S' type (with A = w1, B = w2)
    small = sorted(x for x in a_all if x <= w2); pre = F(0); q = None
    for x in small:
        if pre + x >= w1: q = x; break
        pre += x
    h = [x for x in a_all if x < q]
    print('  a jumps at q (level %.6f); h = a_{<q} levels %s, level(h) = %.6f < w1: %s, level(hq) = %.6f > w2: %s'
          % (float(q), [round(float(x), 6) for x in h], float(sum(h)), sum(h) < w1, float(sum(h) + q), sum(h) + q > w2))
    A_, B_ = w1, w2
    if typ.startswith('S1'):
        tt, P_ = h[:-1], h[-1]
        tcond = (len([x for x in h if x > B_ - q]) == 1 and B_ - q < P_ < q and sum(tt) < A_ - q and all(x <= B_ - q for x in tt))
    else:
        qp, P_, tt = h[-1], h[-2], h[:-2]
        tcond = (B_ - A_ < qp < A_ - q and B_ - q - qp < P_ < qp and sum(tt) < A_ - q - qp and all(x <= B_ - q - qp for x in tt))
    print('  Lemma S\' type: %s, its defining inequalities verified exactly: %s ; S3 (3w2 >= 4w1): %s' % (typ, tcond, 3 * w2 >= 4 * w1))
    assert tcond
    for k_, v in data.items(): print('     %s = %.6f' % (k_, float(v)))
    # (3) TREE3 Step 1 claim: some prime p <= q of a with level(p) - level(a_{<p}) >= d_min + e1
    gaps = [(x - sum(y for y in a_all if y < x), x) for x in a_all if x <= q]
    G = max(gaps)
    print('  largest prefix gap of a below q: %.6f at the prime of level %.6f ; TREE3 Step 1 needs >= d_min+e1 = %.6f: %s'
          % (float(G[0]), float(G[1]), float(dmin + e1), G[0] >= dmin + e1))
    print('     (window forces a gap >= z0 = %.6f; here gap - z0 = %+.2e, d_min + e1 - gap = %+.2e)' % (float(z0), float(G[0] - z0), float(dmin + e1 - G[0])))
    # (4) b has no divisor in D_Q = [d_min, rho - e1] (rho = level q)
    # b's divisors: subset sums of the chain lie in [0, delta]; any divisor using another prime of b has level >= min(extra_b)
    assert min(extra_b) > q - e1
    inwin = [sum(b_small)] if dmin <= sum(b_small) else []   # the largest chain divisor; all others are smaller
    print('  b: divisor in [d_min, level(q) - e1] = [%.6f, %.6f]: %s  (b small part total delta = %.6f, %d chain primes)'
          % (float(dmin), float(q - e1), bool(inwin), float(sum(b_small)), len(b_small)))
    # (5) Lemma 1 at every cutoff
    ok, (sl, l) = lemma1_all(a_all, b_all)
    print('  Lemma 1 at every cutoff (incl. Cor. C\', and Lemma 7 which is derived from it): %s ; tightest slack %+.2e at level %.6f (>= -TOL: the chain bottom = primes of level o(1))'
          % (ok, float(sl), float(l)))
    # (6) band sanity: b's third prime at beta; a's third prime <= beta
    print('  band: b third-largest level %.6f in [beta, beta+eps): %s ; a third-largest %.6f <= beta: %s'
          % (float(sorted(b_all)[-3]), beta <= sorted(b_all)[-3] < beta + eps, float(sorted(a_all)[-3]), sorted(a_all)[-3] <= beta))
    return a_all, b_all, q, h

def best_f(b_small, pi):
    """max over divisors f of b_{<=Pi} (Pi ~ the gap prime's box, level pi) of min(phi, pi - phi)"""
    # the chain is complete (each level <= sum of the smaller ones + TOL), so greedy reaches within TOL of any target <= total
    target = pi / 2; acc = F(0)
    for x in sorted([x for x in b_small if x < pi], reverse=True):
        if acc + x <= target: acc += x
    return min(acc, pi - acc)

def savings(lines):
    for name, val in lines:
        print('    %-88s %.6f   (vs c = %.4f: %+.4f)' % (name, float(val), float(c), float(val - c)))

# ---------------- E1: type S1 ----------------
rho = (w2 + e1) / 2 + eta; pi = (w2 + e1) / 2; tau = w1 - rho - eta
mids = [rho + i * eta / 10 for i in range(1, 7)]
delta = pi - tau
bsm = chain(delta, TOL)
a_all, b_all, q, h = report('E1: a of type S1 (t one prime)', [tau, pi, rho] + mids, [F(1), F(11, 10)], 'S1 (t, P, q)',
                            {'tau = level t': tau, 'pi = level P': pi, 'rho = level q': rho, 'pi - tau (gap at P)': pi - tau},
                            bsm, [beta, beta, beta, beta + F(1, 10), beta + F(2, 10)])
gf = best_f(bsm, pi)
print('  savings at E1 (levels; c is what is needed):')
savings([
    ('TREE3 Sigma* without its divisor: modulus b_{<P} (level delta) + 1/(2w1)', delta + s_a),
    ('(i)  + pin sigma(t) at cutoff Pi (modulus = all of b_{<=Pi}): delta + min(tau, pi-tau) + 1/(2w1)', delta + min(tau, pi - tau) + s_a),
    ('(i\') + pin P at cutoff Q (b_{<=Q} = b_{<P}): delta + min(pi, rho-pi) + 1/(2w1)', delta + min(pi, rho - pi) + s_a),
    ('(ii) count b, modulus h = tP (TREE3 8b choice), pin f | b_{<=Pi}: tau+pi + best gain + 1/(2(b+eps))', tau + pi + gf + s_b),
    ('(ii)+(iii) count b, modulus d = t*q (Lemma N), pin f | b_{<=Pi}: tau+rho + best gain + 1/(2(b+eps))', tau + rho + gf + s_b),
])
print('    best pin gain available: min(phi, pi - phi) = %.6f (pi/2 = %.6f)' % (float(gf), float(pi / 2)))

# ---------------- E2: type T, t = 1 ----------------
pi = z0 + e1 + 3 * eta; rhop = pi + eta / 2; rho = w1 - rhop - eta
mids = [w2 + e1 - pi + i * (w1 - (w2 + e1 - pi)) / 8 for i in range(1, 7)]
delta = pi
bsm = chain(delta, TOL)
a_all, b_all, q, h = report('E2: a of type T, t = 1', [pi, rhop, rho] + mids, [F(1), F(11, 10)], 'T (t = 1, P, q\', q)',
                            {'pi = level P (gap prime, gap = pi)': pi, "rho' = level q'": rhop, 'rho = level q': rho},
                            bsm, [beta, beta, beta, beta + F(1, 10), beta + F(2, 10)])
gf = best_f(bsm, pi)
print('  savings at E2:')
savings([
    ('TREE3 Sigma* without its divisor: modulus b_{<P} (level delta) + 1/(2w1)', delta + s_a),
    ('(i)  pin sigma(t): t = 1, gain 0', delta + s_a),
    ("(i') pin P at cutoff Q' (box of q'): gain min(pi, rho'-pi)", delta + min(pi, rhop - pi) + s_a),
    ("(i'') pin q' at cutoff Q: gain min(rho', rho-rho')", delta + min(rhop, rho - rhop) + s_a),
    ("(i''') both pins: gain (rho'-pi) + (rho-rho')", delta + (rhop - pi) + (rho - rhop) + s_a),
    ('(ii) count b, modulus h = P q\' (TREE3 8b), pin f | b_{<=Pi}', pi + rhop + gf + s_b),
    ('(ii)+(iii) count b, modulus d = q\' q (Lemma N, t = 1), pin f | b_{<=Pi}', rhop + rho + gf + s_b),
])
print("  note: in E2 rho - rho' can be pushed to 0 (rho' -> w1/2) at the cost of rho' - pi -> w1/2 - pi; the two pins together")
print('  give rho - pi >= w1/2 - d_min - e1 = %+.6f here (needed: d_min - delta).' % float(w1 / 2 - dmin - e1))
