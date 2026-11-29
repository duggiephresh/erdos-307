"""ref_check.py -- independent referee check of TREE1.md (written from scratch; does not import certify_tree.py).

Run: nice -n 19 python3 -I -B ref_check.py > ref_check.out

Part A: exact-rational recomputation of every band parameter and every inequality the referee derived as needed,
        using the referee's own list (derived from BASE.md + PROOF.md), including the exact (not conservative)
        beta/(beta+eps) conversion, and with root enclosures by rational bisection (different method from the author's).
Part B: continuous-beta robustness: on each band [beta_j, beta_j+eps] with the band's parameters FIXED at beta_j,
        the proof only needs the lower endpoint; we additionally check the strict inequalities with a continuous
        interval bound to show nothing hinges on the grid (each parameter is monotone in beta).
Part C: threshold of I2 in c (where min over beta of 3w2-5w1 hits 0), by exact bisection on c.
Part D: brute-force test of the combinatorial step 2 of Lemma 7.
"""
from fractions import Fraction as Fr
import random

c = Fr(419, 400); eps = Fr(1, 10**4); e1 = Fr(1, 10**4); k = 27202

def roots_enclose(c, tol=Fr(1, 10**13)):
    # r1 = smaller root of t^2-2ct+1; g(t)=t^2-2ct+1 >0 for t<r1, <0 on (r1,r2)
    g = lambda t: t * t - 2 * c * t + 1
    lo, hi = Fr(0), c          # g(0)=1>0, g(c)=1-c^2<0
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if g(mid) > 0: lo = mid
        else: hi = mid
    R1 = lo                     # g(R1)>0 => R1 < r1
    lo2, hi2 = c, 2 * c + 1     # g(c)<0, g(2c+1)>0
    while hi2 - lo2 > tol:
        mid = (lo2 + hi2) / 2
        if g(mid) < 0: lo2 = mid
        else: hi2 = mid
    R2 = hi2                    # g(R2)>=0 => R2 >= r2
    assert g(R1) > 0 and g(R2) >= 0
    return R1, R2

def P(b, c=c):
    zc = min(b, 1 / (2 * c - b))
    w2 = zc - 2 * e1
    w1 = c - 1 / (2 * b) + e1
    z0 = w2 - w1
    dmin = max(e1, c - 1 / (2 * w1) + e1)
    zeta = z0 - e1
    return dict(zc=zc, w2=w2, w1=w1, z0=z0, dmin=dmin, zeta=zeta)

R1, R2 = roots_enclose(c)
print('A. c =', c, ' R1 =', float(R1), ' R2 =', float(R2))
# bands: start at beta_0 = R1 - eps (author's convention), but with OUR R1 (slightly different rational)
bands = []
b = R1 - eps
while b < R2:
    bands.append(b); b += eps
print('   bands:', len(bands), ' covers [', float(bands[0]), ',', float(bands[-1] + eps), ') contains (r1,r2):',
      bands[0] <= R1 and bands[-1] + eps >= R2)

def checks(b):
    p = P(b); zc, w2, w1, z0, dmin, zeta = p['zc'], p['w2'], p['w1'], p['z0'], p['dmin'], p['zeta']
    conv = 1 / (2 * b) - 1 / (2 * (b + eps))     # exact loss beta -> beta+eps
    y = {}
    # Prop F (row 3): the three exponents with gamma = c - 1/(2zc), y2 >= beta, y1+y2-ta >= beta
    gam = c - 1 / (2 * zc)
    y['F1 window 1/(2zc)+gamma-c>=0'] = (1 / (2 * zc) + gam - c, False)
    y['F2 1/(2zc)+beta/2-c>=0'] = (1 / (2 * zc) + b / 2 - c, False)
    y['F3 1/zc-c+beta-c>=0'] = (1 / zc - c + b - c, False)
    y['Fg gamma in (0,11]'] = (min(gam, 11 - gam), True)
    # window/descent structure
    y['I1 z0-3e1>0 (H2 in rows 5,6; W_b ratio)'] = (z0 - 3 * e1, True)
    y['ord w1<w2 and w1<zc'] = (min(w2 - w1, zc - w1), True)
    # rows 4,8 (IIa, IIb-1) with exact conversion
    y['IIa w1+1/(2(b+eps))-c>=0'] = (w1 + 1 / (2 * (b + eps)) - c, False)
    # row 5 (Sigma1)
    y['IIb2 dmin+1/(2w1)-c>=0'] = (dmin + 1 / (2 * w1) - c, False)
    y['dmin>0'] = (dmin, True)
    # row 6 (Sigma2'(i)): s >= 1/(2w1)+min(zeta, 2(zeta-(w1-z0)), 2.72)
    y['S1 row6 saving - c>=0'] = (1 / (2 * w1) + min(zeta, 2 * (zeta - (w1 - z0)), (k - 2) * e1) - c, False)
    # row 7 (Sigma2'(ii)): contradiction needs zeta - dmin - (w1 - z0) > 0
    y['S2 zeta-dmin-(w1-z0)>0'] = (zeta - dmin - (w1 - z0), True)
    # row 9 III(a): z0 > 2(w1-z0)
    y['I2 z0-2(w1-z0)>0'] = (z0 - 2 * (w1 - z0), True)
    # row 10 III(b)
    y['IIIb  w2+1/(2(b+eps))-c'] = (w2 + 1 / (2 * (b + eps)) - c, False)
    y["IIIb' min(w2,2z0)+1/(2(b+eps))-c"] = (min(w2, 2 * z0) + 1 / (2 * (b + eps)) - c, False)
    # rows 11,12 III(c),(d): s >= 1/(2(b+eps)) + min_rho[min(rho,w2-rho)+max(0,2rho-w1)]; rho in (z0,w1)
    # compute the inner min by breakpoints directly (not via the I4=I2 algebra)
    if z0 < w1:
        pts = [z0, w1, w2 / 2, w1 / 2]
        pts = [r for r in pts if z0 <= r <= w1]
        f = lambda r: min(r, w2 - r) + max(Fr(0), 2 * r - w1)
        inner = min(f(r) for r in pts)
        y['III(c,d) 1/(2(b+eps))+inner-c>=0'] = (1 / (2 * (b + eps)) + inner - c, False)
        y['III(c,d) inner = 3w2-4w1 (algebra)'] = (Fr(0) if inner == 3 * w2 - 4 * w1 else Fr(-1), False)
    y['T beta-w1>0 (theta0<1)'] = (b - w1, True)
    y['2.72 >= w1 (min(delta,2.72) step)'] = ((k - 2) * e1 - w1, False)
    return y, p

mins, fails = {}, []
th0 = Fr(0); w2max = None; w1min = None; tmax = None; tmin = None
for b in bands:
    y, p = checks(b)
    th0 = max(th0, p['w1'] / b)
    w2max = p['w2'] if w2max is None else max(w2max, p['w2'])
    w1min = p['w1'] if w1min is None else min(w1min, p['w1'])
    for n, (m, s) in y.items():
        if not ((m > 0) if s else (m >= 0)): fails.append((n, b, m))
        if n not in mins or m < mins[n][0]: mins[n] = (m, b)
for n, (m, b) in mins.items():
    print('   %-45s min %+.8f at beta=%.5f' % (n, float(m), float(b)))
print('   per-band failures:', len(fails))
for f_ in fails[:5]: print('     FAIL', f_[0], float(f_[1]), float(f_[2]))
print('   band-independent:')
print('     K1 (k-2)e1=%s >= c: %s' % (float((k - 2) * e1), (k - 2) * e1 >= c))
print('     K2 k e1=%s > 2(w2max+e1)=%.6f: %s' % (float(k * e1), float(2 * (w2max + e1)), k * e1 > 2 * (w2max + e1)))
print('     K2 with old k=26602: %s' % (26602 * e1 > 2 * (w2max + e1)))
print('     theta0max=%.6f (exact (c+e1)^2/2=%.6f) -> lambda range [%.4f,1]' % (float(th0), float((c + e1) ** 2 / 2), float(1 - th0)))
print('     E: max eps/(2b^2)=%.3e < e1: %s' % (float(eps / (2 * bands[0] ** 2)), eps / (2 * bands[0] ** 2) < e1))
print('     Lemma4 t-range [w1min, bmax+eps] = [%.5f, %.5f]' % (float(w1min), float(bands[-1] + eps)))
M, eta = 10, Fr(1, 10)
print('     H-step: M-3c=%s, M-5c-eta=%s, 3c<=11: %s' % (float(M - 3 * c), float(M - 5 * c - eta), 3 * c <= 11))

# ---------- Part B: continuous robustness for strict inequalities using monotone bounds ----------
# Within band j the proof fixes the parameters at beta_j, so this is extra. We instead check the worst case over the
# CONTINUOUS family beta in [beta_j, beta_j+eps] with parameters recomputed at each beta (i.e. no reliance on the grid).
# z_cut, w2 increasing in beta on [r1, r2]? 1/(2c-beta) increasing; w1 increasing; so z0 = w2 - w1 has bounded variation;
# use endpoint bounds: f(lo-param, hi-param).
print('\nB. continuous-beta interval bound (parameters vary inside each band; extra robustness, not needed by proof)')
worst = {}
for b in bands:
    lo, hi = P(b), P(b + eps)
    # I2 = 3w2 - 5w1 >= 3 w2(lo) - 5 w1(hi)
    I2 = 3 * lo['w2'] - 5 * hi['w1']
    # S2 = 2z0 - w1 - dmin - e1 = 2w2 - 3w1 - dmin - e1 ; dmin increasing in w1 -> worst at hi w1
    S2 = 2 * lo['w2'] - 3 * hi['w1'] - hi['dmin'] - e1
    for n, v in (('I2', I2), ('S2', S2)):
        if n not in worst or v < worst[n][0]: worst[n] = (v, b)
for n, (v, b) in worst.items(): print('   %s interval lower bound min %+.7f at beta=%.5f  %s' % (n, float(v), float(b), 'OK' if v > 0 else 'FAIL'))

# ---------- Part C: c-threshold of I2 ----------
def minI2(cc):
    r1, r2 = roots_enclose(cc, Fr(1, 10**9))
    best = None; b = r1 - eps
    while b < r2:
        p = P(b, cc); v = 3 * p['w2'] - 5 * p['w1']
        best = v if best is None else min(best, v); b += eps
    return best
lo_c, hi_c = Fr(10475, 10000), Fr(10480, 10000)
for _ in range(14):
    mid = (lo_c + hi_c) / 2
    if minI2(mid) > 0: lo_c = mid
    else: hi_c = mid
print('\nC. I2 (band grid eps=1e-4) stays positive up to c in [%.7f, %.7f]' % (float(lo_c), float(hi_c)))

# ---------- Part D: Lemma 7 step 2 (combinatorics) ----------
random.seed(1)
bad = 0; trials = 0
for _ in range(4000):
    K = random.choice([2, 3, 5, 10, 37, 100])
    primes = []; prod = 1
    t = random.randint(2, 7)
    cand = 2
    while len(primes) < t:
        cand += random.randint(1, 3 * prod * K)
        if cand <= K * prod:
            primes.append(cand); prod *= cand
        else:
            # force within the step-1 bound
            cand = random.randint(cand if cand <= K * prod else prod + 1, K * prod) if prod + 1 <= K * prod else K * prod
            primes.append(cand); prod *= cand
    # need distinct increasing coprime "primes": use them as abstract weights; divisors = subset products
    if len(set(primes)) < len(primes) or sorted(primes) != primes: continue
    divs = {1}
    for p in primes: divs |= {d * p for d in divs}
    ds = sorted(divs)
    trials += 1
    # step-2 hypothesis: p_j <= K * prod(p_<j), and subset products distinct (genuine primes give that); skip collisions
    if len(ds) != 2 ** len(primes): continue
    if any(ds[i + 1] > K * ds[i] for i in range(len(ds) - 1)): bad += 1
print('\nD. Lemma 7 step 2 random test: %d valid trials, %d violations' % (trials, bad))
# exhaustive small: actual primes, all subsets of first primes <= 60 sorted, any K
from itertools import combinations
pr = [p for p in range(2, 60) if all(p % q for q in range(2, int(p ** .5) + 1))]
viol = 0; cnt = 0
for t in range(1, 5):
    for S in combinations(pr, t):
        # minimal K satisfying step 1 for this set
        Kmin = Fr(S[0]); prod = 1
        for p in S:
            Kmin = max(Kmin, Fr(p, prod)); prod *= p
        divs = {1}
        for p in S: divs |= {d * p for d in divs}
        ds = sorted(divs)
        ratio = max(Fr(ds[i + 1], ds[i]) for i in range(len(ds) - 1))
        cnt += 1
        if ratio > Kmin: viol += 1
print('   exhaustive (subsets of primes<60, size<=4, K = minimal step-1 constant): %d sets, %d violations' % (cnt, viol))
