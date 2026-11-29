"""ref_cert.py -- referee's own exact check of TREE4's per-band inequalities, both modes (D1, D2).

Independent of certify_tree4.py (written from PROOF.md Sec. 7 only).

Two layers, all exact Fractions:
 (G) GRID: own root enclosure (scale 10^18, different from the author's 10^15), own band grid beta_j = R1 - eps + j*eps,
     every inequality evaluated exactly at every band end (this is what the proof uses: parameters are defined from beta_j,
     counts use beta_j <= beta_3 < beta_j + eps).
 (C) CONTINUOUS: every inequality, as a function of a real beta (parameters defined from beta itself, cofactor saving
     1/(2(beta+eps))), is shown > 0 / >= 0 on the WHOLE interval [R1 - eps, R2 + eps] by rigorous interval bounds:
     z_cut = min(beta, 1/(2c-beta)), w2, w1 are increasing in beta and s = 1/(2(beta+eps)) is decreasing, so on [lo, hi]
     each linear form  alpha*s + p*w2 + r*w1 + const  is bounded below by taking each term at its worst endpoint.
     Adaptive bisection (start width 1/1000) until the lower bound is positive.  Identities (F, zc, IIa) are treated
     analytically.  So the result does not depend on the grid at all.
 (B) BINDING: at c + 1/10000 some inequality must fail at an exact point; plus a float bisection for the true ceiling.
"""
from fractions import Fraction as F
from math import isqrt
import sys, time

e1 = F(1, 10**5); eps = F(1, 2 * 10**5); k = 320000

def ineq_list(mode):
    # name: (alpha on s, coeff on w2, coeff on w1, const-coeff on c, const, strict)
    # value = alpha*s + p*w2 + r*w1 - cc*c + const
    L = {
        'I1   z0-3e1>0':                 (0, 1, -1, 0, -3 * e1, True),
        'S3   3w2-4w1>=0':               (0, 3, -4, 0, 0, False),
        'JJ   3w2/2-2w1>0':              (0, F(3, 2), -2, 0, 0, True),
        'JJ2  2w2-5w1/2>0':              (0, 2, F(-5, 2), 0, 0, True),
        'JJ3  3w2-4w1>0':                (0, 3, -4, 0, 0, True),
        'LJ1  s+3w2/2-w1-c>=0':          (1, F(3, 2), -1, 1, 0, False),
        'SB1  s+3w2/4-c>=0':             (1, F(3, 4), 0, 1, 0, False),
        'SB2  s+w2-w1/4-c>=0':           (1, 1, F(-1, 4), 1, 0, False),
        'IIIb s+w2-c>=0':                (1, 1, 0, 1, 0, False),
        'Fg   c-1/(2zc)>0':              None,   # handled separately (monotone in zc)
    }
    if mode == 'D1':
        L['LJ2  s+5z0/2-c>=0'] = (1, F(5, 2), F(-5, 2), 1, 0, False)
    return L

def enclose(c):
    disc = c * c - 1
    SC = 10**18
    s = F(isqrt(disc.numerator * SC * SC // disc.denominator), SC)
    while s * s > disc: s -= F(1, SC)
    while (s + F(1, SC)) ** 2 <= disc: s += F(1, SC)
    sh = s + F(1, SC)
    R1, R2 = c - sh, c + sh
    assert R1 * R1 - 2 * c * R1 + 1 > 0 and R2 * R2 - 2 * c * R2 + 1 > 0
    return R1, R2

def pars(b, c):
    zc = min(b, 1 / (2 * c - b))
    w2 = zc - 2 * e1
    w1 = c - 1 / (2 * b) + e1
    s = 1 / (2 * (b + eps))
    return zc, w2, w1, s

def val(t, s, w2, w1, c):
    a, p, r, cc, const, _ = t
    return a * s + p * w2 + r * w1 - cc * c + const

def lower(t, lo, hi, c):
    zl, w2l, w1l, sl_ = pars(lo, c)
    zh, w2h, w1h, sh_ = pars(hi, c)
    a, p, r, cc, const, _ = t
    s_part = a * (sh_ if a > 0 else sl_)      # s decreasing: min at hi if a>0
    w2_part = p * (w2l if p > 0 else w2h)
    w1_part = r * (w1l if r > 0 else w1h)
    return s_part + w2_part + w1_part - cc * c + const

def grid(mode, c):
    R1, R2 = enclose(c)
    L = ineq_list(mode)
    mins = {}
    j = 0; nb = 0
    extra = {'F': None, 'zc': None, 'IIa': None, 'Fg': None, 'Fg2': None}
    w2max = None
    while True:
        b = R1 - eps + j * eps
        zc, w2, w1, s = pars(b, c)
        w2max = w2 if w2max is None or w2 > w2max else w2max
        for n, t in L.items():
            if t is None: continue
            v = val(t, s, w2, w1, c)
            if n not in mins or v < mins[n][0]: mins[n] = (v, b)
        for n, v in (('F', b / 2 + 1 / (2 * zc) - c), ('zc', b - zc), ('IIa', w1 + s - c), ('Fg', c - 1 / (2 * zc)), ('Fg2', 11 - (c - 1 / (2 * zc)))):
            if extra[n] is None or v < extra[n][0]: extra[n] = (v, b)
        nb += 1
        if b + eps > R2: break
        j += 1
    return R1, R2, nb, mins, extra, w2max

def continuous(mode, c, R1, R2):
    L = ineq_list(mode)
    lo0, hi0 = R1 - eps, R2 + eps
    res = {}
    for n, t in L.items():
        if t is None: continue
        strict = t[5]
        stack = []
        W = F(1, 1000)
        x = lo0
        while x < hi0:
            stack.append((x, min(x + W, hi0))); x += W
        worst = None; nint = 0; ok = True
        while stack:
            lo, hi = stack.pop()
            lb = lower(t, lo, hi, c)
            nint += 1
            if lb > 0:
                if worst is None or lb < worst[0]: worst = (lb, lo, hi)
                continue
            if hi - lo < F(1, 10**9):
                ok = False; worst = (lb, lo, hi); break
            mid = (lo + hi) / 2
            stack.append((lo, mid)); stack.append((mid, hi))
        res[n] = (ok, worst, nint)
    return res

def binding_scan(mode, c):
    """Exact point evaluation on a fine beta grid near the suspected minima; returns failing inequalities."""
    L = ineq_list(mode)
    R1, R2 = enclose(c)
    fails = {}
    N = 4000
    for i in range(N + 1):
        b = R1 + (R2 - R1) * F(i, N)
        zc, w2, w1, s = pars(b, c)
        for n, t in L.items():
            if t is None: continue
            v = val(t, s, w2, w1, c)
            bad = (v <= 0) if t[5] else (v < 0)
            if bad and (n not in fails or v < fails[n][0]): fails[n] = (v, b)
    # also exactly at beta = 1 and neighbours
    for b in (F(1), F(1) - eps, F(1) + eps):
        zc, w2, w1, s = pars(b, c)
        for n, t in L.items():
            if t is None: continue
            v = val(t, s, w2, w1, c)
            bad = (v <= 0) if t[5] else (v < 0)
            if bad and (n not in fails or v < fails[n][0]): fails[n] = (v, b)
    return fails

def ceiling_float(mode):
    import math
    def worst(c):
        L = ineq_list(mode); m = 1e9
        R1 = c - math.sqrt(c * c - 1); R2 = c + math.sqrt(c * c - 1)
        for i in range(20001):
            b = R1 + (R2 - R1) * i / 20000
            zc = min(b, 1 / (2 * c - b)); w2 = zc - 2e-5; w1 = c - 1 / (2 * b) + 1e-5; s = 1 / (2 * (b + 5e-6))
            for n, t in L.items():
                if t is None: continue
                a, p, r, cc, const, _ = t
                m = min(m, float(a) * s + float(p) * w2 + float(r) * w1 - float(cc) * c + float(const))
        return m
    lo, hi = 1.09, 1.13
    if worst(lo) < 0: return None
    for _ in range(40):
        mid = (lo + hi) / 2
        if worst(mid) >= 0: lo = mid
        else: hi = mid
    return lo

if __name__ == '__main__':
    import math
    for mode, c in (('D1', F(10976, 10000)), ('D2', F(11123, 10000))):
        t0 = time.time()
        print('=' * 100)
        print('MODE %s, c = %s = %.6f' % (mode, c, float(c)))
        R1, R2, nb, mins, extra, w2max = grid(mode, c)
        print('(G) own grid: R1 = %.15f, R2 = %.15f, %d bands' % (float(R1), float(R2), nb))
        allok = True
        for n, (v, b) in sorted(mins.items(), key=lambda kv: kv[1][0]):
            strict = ineq_list(mode)[n][5]
            ok = v > 0 if strict else v >= 0
            allok &= ok
            print('    %-22s min %+.9e at beta = %.6f  %s' % (n, float(v), float(b), 'OK' if ok else 'FAIL'))
        for n, (v, b) in extra.items():
            ok = (v > 0) if n in ('Fg', 'IIa') else (v >= 0)
            allok &= ok
            print('    %-22s min %+.9e at beta = %.6f  %s' % (n, float(v), float(b), 'OK' if ok else 'FAIL'))
        print('    grid all OK:', allok, ' (%.1fs)' % (time.time() - t0))
        # band-independent
        lam = w2max + e1
        bi = [('K1 (k-2)e1 >= c', (k - 2) * e1 >= c), ('K2 k e1 > 2(w2max+e1)  [%.6f > %.6f]' % (float(k * e1), float(2 * lam)), k * e1 > 2 * lam),
              ('lambda <= 2', lam <= 2), ('E eps/(2 beta0^2) < e1', eps / (2 * (R1 - eps) ** 2) < e1),
              ('IIa identity eps1 - eps/(2b(b+eps)) > 0 at beta0', e1 - eps / (2 * (R1 - eps) * (R1 - eps + eps)) > 0),
              ('T3 1/(2c) < R1-eps', 1 / (2 * c) < R1 - eps), ('first band b0/2+1/(2b0) >= c', (R1 - eps) / 2 + 1 / (2 * (R1 - eps)) >= c),
              ('H: 10-3c >= c', 10 - 3 * c >= c), ('H: 10-5c-1/10 >= c+1/10 (ELEM form)', 10 - 5 * c - F(1, 10) >= c + F(1, 10)),
              ('H: 3c <= 11', 3 * c <= 11), ('H valid c <= 1.65', c <= F(165, 100)), ('ELEM: 1/(2c)-0.1 > 0', 1 / (2 * c) - F(1, 10) > 0),
              ('ELEM: 1/(2(1/(2c)-0.1)) > c', 1 / (2 * (1 / (2 * c) - F(1, 10))) > c), ('2 > c', 2 > c)]
        for n, ok in bi:
            allok &= ok
            print('    %-55s %s' % (n, 'OK' if ok else 'FAIL'))
        # (C) continuous
        t1 = time.time()
        res = continuous(mode, c, R1, R2)
        print('(C) continuous beta in [R1-eps, R2+eps], rigorous interval bounds:')
        for n, (ok, worst, nint) in res.items():
            allok &= ok
            print('    %-22s %s   smallest certified lower bound %+.3e on [%.7f, %.7f]  (%d intervals)'
                  % (n, 'OK' if ok else 'FAIL', float(worst[0]), float(worst[1]), float(worst[2]), nint))
        # identities, analytically: F = 0 for beta in (r1, r2) (z_cut = 1/(2c-beta) there), F = b/2+1/(2b)-c >= 0 outside;
        # IIa = e1 - eps/(2b(b+eps)) increasing in b; zc = b - min(b, .) >= 0; Fg = c - (2c-b)/2 = b/2 > 0 inside, c-1/(2b) outside.
        print('    F, zc, IIa, Fg, Fg2: identities / monotone in beta, checked analytically (see REVIEW.md)')
        print('    (%.1fs)' % (time.time() - t1))
        # (B) binding
        cn = c + F(1, 10000)
        fails = binding_scan(mode, cn)
        print('(B) at c + 1e-4 = %s: failing inequalities (exact point values):' % cn)
        for n, (v, b) in sorted(fails.items(), key=lambda kv: kv[1][0]):
            print('    FAIL %-22s %+.3e at beta = %.6f' % (n, float(v), float(b)))
        if not fails: print('    none found (!)')
        cf = ceiling_float(mode)
        print('    float ceiling of the inequality list (eps terms kept): %.7f' % cf)
        u = math.sqrt(10 / 7) if mode == 'D1' else math.sqrt(1.5)
        print('    closed form at beta=1 without eps terms: %.7f' % (0.5 + u / 2))
        print('RESULT %s: %s' % (mode, 'ALL PASS' if allok else 'FAIL'))
