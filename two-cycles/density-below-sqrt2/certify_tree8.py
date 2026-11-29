"""certify_tree8.py -- exact-rational certificates for TREE8.md, Layer 0 (Theorem H0) and Layer 1 (Theorem H1).

Usage:  python3 -I -B certify_tree8.py 0 [c]     Layer 0 (refereed tools: Estermann-based Lemma 3 only)
        python3 -I -B certify_tree8.py 1 [c]     Layer 1 (adds LEMMA_C.md Lemma C for row J)

No floating point enters any decision: all quantities are Fractions; square roots enter only through rational
lower bounds r with r^2 <= (radicand), checked exactly. Floats are used only for printing.

LAYER 0 rows (PROOF.md Sec. 3-6), for every value of the class data:
  T        kappa <= 1/(2c)                                        saving 1/(2 kappa) >= c          (identity)
  W(X)     Count G, modulus in W_X                                 saving 1/(2 kappa) + A_X = c     (identity)
  JL-S1    Y jumper for W_X of type S1, X light for W_Y; mu := kappa_Y <= kappa + 2e1 (Fact L), three branches:
             B   mu >= B_X (Fact N): (2/3)(1/(2k) + (3/4)B_X) + (1/3)(f(B_X) - 4e1) >= c           [1-D box certificate]
             Aii mu <= A_X, mu + tau >= B_X (Fact N'): 1/(2k) + (3/4)B_X + z_X/2 >= c             [1-D box certificate]
             Ai  mu + tau <= A_X: max(1/(2k) + (3/4)B_X + tau/2, f(min(A_X - tau, 1/sqrt2)) - 2e1 - tau) >= c  [2-D]
             with f(mu) = 1/(2 mu) + mu
  JL-M2    Y of type j = 1, |Pi| >= 2, X light for W_Y: max(T', CJ) >= c                  [5-D box certificate]
  J-J2     Y of depth j >= 2 (any row J):  1/(2k) + (5/6)(k - 2e1) >= c                    [closed form]
  JJ       both jumpers: (1/2)(1/(2kV) + B_V) + (1/2)(1/(2kU) + (3/4)B_U) >= c             [closed form]
  LL       1/(2k) + k - 4e1 >= c                                                          [closed form]
  WIN, K1, D, H, L4 as in TREE7.
LAYER 1: rows T, W, J(X) with max(T', J^vdC) >= 1/(2k) + k - 4e1 for k <= 2 and T' for k in [2, 11]; LL; WIN; K1; K1c.
"""
from fractions import Fraction as F
import sys

layer = int(sys.argv[1]) if len(sys.argv) > 1 else 0
c = F(sys.argv[2]) if len(sys.argv) > 2 else (F(129099, 100000) if layer == 0 else F(141420, 100000))
e1 = F(1, 10 ** 6)
k = 1300000 if layer == 0 else 4500000
M, eta = 10, F(1, 10)
KMIN, KMAX = 1 / (2 * c), F(11)
SL = F(1, 10 ** 8)          # relaxation of every feasibility constraint in the box certificates (absorbs the o(1)'s)
ok_all = True

def line(name, val, ok, extra=''):
    global ok_all
    ok_all &= bool(ok)
    print('%-66s %+.9f  %s %s' % (name, float(val), 'OK' if ok else 'FAIL', extra))

def sqrt_lo(x, digits=12):
    """largest rational r = n/10^digits with r^2 <= x (exact)."""
    D = 10 ** digits
    lo, hi = 0, int(x * D * D) + D
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if F(mid * mid, D * D) <= x: lo = mid
        else: hi = mid
    return F(lo, D)

R2 = sqrt_lo(F(2)); R32 = sqrt_lo(F(3, 2)); R53 = sqrt_lo(F(5, 3)); RH = sqrt_lo(F(1, 2))   # rational lower bounds
assert R2 * R2 <= 2 and R32 * R32 <= F(3, 2) and R53 * R53 <= F(5, 3) and RH * RH <= F(1, 2)

print('TREE8 certificate, LAYER %d ; c = %s = %.7f ; e1 = %s ; k = %d' % (layer, c, float(c), e1, k))
print('kappa range of rows W, J, LL: (1/(2c), 11] = (%.7f, 11]' % float(KMIN))
print()
print('--- common closed forms (exact) ---')
v = 2 - (c + 4 * e1) ** 2
line('LL  (c + 4e1)^2 <= 2              [row LL: 1/(2k) + k - 4e1 >= c]', v, v >= 0)
line('WIN (c + 4e1)^2 <  2              [z_X >= 2e1 for all k: (H1)s, Pi0 > 8XL]', v, v > 0)
v = (k - 2) * e1 - c
line('K1  (k-2)e1 - c >= 0              [Lemma 3 error terms, every Count G]', v, v >= 0)
line('D   2 - c > 0                     [row 0]', 2 - c, 2 - c > 0)
line('H   (M-eta)/6 - c >= 0            [row 1]', (M - eta) / 6 - c, (M - eta) / 6 - c >= 0)
line("H'  M - 4c > 0                    [row 1]", M - 4 * c, M - 4 * c > 0)
line("H'' M - 2c - eta >= 0             [row 1]", M - 2 * c - eta, M - 2 * c - eta >= 0)
line('H3  11 - 3c >= 0                  [row 1]', 11 - 3 * c, 11 - 3 * c >= 0)
line('L4  1/(2c) > 0                    [Lemma 4(a) on a compact range]', KMIN, KMIN > 0)
print()

def f(mu): return 1 / (2 * mu) + mu

if layer == 0:
    print('--- LAYER 0 closed forms ---')
    # J2: 1/(2k) + (5/6)(k - 2e1) >= sqrt(5/3) - (5/3) e1  (AM-GM: 2 sqrt(5/12) = sqrt(5/3))
    v = R53 - F(5, 3) * e1 - c
    line('J2  sqrt(5/3) - (5/3)e1 - c >= 0   [depth j >= 2, Lemma T\' alone]', v, v >= 0)
    # JJ: (1/2)(sqrt2 - 2e1) + (1/2)(sqrt(3/2) - (3/2)e1) >= c
    v = (R2 - 2 * e1) / 2 + (R32 - F(3, 2) * e1) / 2 - c
    line('JJ  (sqrt2 + sqrt(3/2))/2 - (7/4)e1 - c >= 0  [both jumpers]', v, v >= 0)
    print()

    print('--- LAYER 0, JL-S1 (Y of type S1, X light for W_Y): three branches by mu = kappa_Y (Facts L, N, N\') ---')
    def boxcert1(fn, name):
        """1-D adaptive box certificate of fn(k0, k1) >= c on (1/(2c), 11]; fn returns a lower bound or None (vacuous)."""
        stack = [(KMIN, KMAX)]; nb = 0; mn = None; arg = None
        while stack:
            k0, k1 = stack.pop()
            val = fn(k0, k1)
            if val is None or val >= c:
                nb += 1
                if val is not None and (mn is None or val - c < mn): mn = val - c; arg = k0
                continue
            if k1 - k0 < F(1, 10 ** 12):
                line('%s box FAIL at kappa in [%.12f, %.12f]' % (name, float(k0), float(k1)), val - c, False); return
            m = (k0 + k1) / 2; stack += [(m, k1), (k0, m)]
        line('%s: %d boxes, all PASS (min margin at kappa ~ %.6f)' % (name, nb, float(arg) if arg else 0), mn or 0, True)
    def fB_lo(B0):
        return f(B0) if B0 * B0 >= F(1, 2) else R2          # f increasing on [1/sqrt2, oo); global min sqrt2
    # (S1-B) mu in [B_X, kappa + 2e1]:  (2/3)(1/(2k) + (3/4)B_X) + (1/3)(f(B_X) - 4e1) >= c
    boxcert1(lambda k0, k1: F(2, 3) * (1 / (2 * k1) + F(3, 4) * (k0 - 2 * e1)) + F(1, 3) * (fB_lo(k0 - 2 * e1) - 4 * e1),
             'JL-S1-B   (mu >= B_X)')
    # (S1-Aii) mu <= A_X and mu + tau >= B_X:  tau >= z_X, T' >= 1/(2k) + (3/4)B_X + z_X/2  (vacuous if A_X <= 1/(2c))
    def s1aii(k0, k1):
        if c - 1 / (2 * k1) <= KMIN: return None
        return 1 / (2 * k1) + F(3, 4) * (k0 - 2 * e1) + (k0 + 1 / (2 * k1) - c - 2 * e1) / 2
    boxcert1(s1aii, 'JL-S1-Aii (mu <= A_X, mu + tau >= B_X)')
    # (S1-Ai) mu + tau <= A_X: 2-D box certificate in (kappa, tau) of max(T', CJ) >= c,
    #   T' >= 1/(2k) + (3/4)B_X + tau/2,  CJ >= f(min(A_X - tau, 1/sqrt2)) - 2e1 - tau  (empty if A_X - tau <= 1/(2c))
    stack = [(KMIN, KMAX, F(0), c)]; nb = 0; ne = 0; mn = None; fail = None
    while stack:
        k0, k1, t0, t1 = stack.pop()
        A1 = c - 1 / (2 * k1)
        mh = A1 - t0                                         # largest possible mu
        if mh <= KMIN: ne += 1; continue                     # no mu in (1/(2c), A_X - tau]
        T = 1 / (2 * k1) + F(3, 4) * (k0 - 2 * e1) + t0 / 2
        CJ = (f(mh) if mh * mh <= F(1, 2) else R2) - 2 * e1 - t1
        v = max(T, CJ)
        if v >= c:
            nb += 1
            if mn is None or v - c < mn: mn = v - c
            continue
        if k1 - k0 < F(1, 10 ** 9) and t1 - t0 < F(1, 10 ** 9): fail = (k0, k1, t0, t1); break
        if (k1 - k0) >= (t1 - t0):
            m = (k0 + k1) / 2; stack += [(m, k1, t0, t1), (k0, m, t0, t1)]
        else:
            m = (t0 + t1) / 2; stack += [(k0, k1, m, t1), (k0, k1, t0, m)]
    if fail: line('JL-S1-Ai box FAIL at %s' % [float(x) for x in fail], F(0), False)
    else: line('JL-S1-Ai  (mu + tau <= A_X): %d passing + %d empty boxes, all PASS' % (nb, ne), mn, True)
    print()

    print('--- LAYER 0, JL-M2 (j = 1, |Pi| >= 2): 5-D box certificate (kappa, mu, rho, pi, tau) ---')
    def m2_lb(bx):
        k0, k1, m0, m1, r0, r1, p0, p1, t0, t1 = bx
        K = 1 / (2 * k1); B0 = k0 - 2 * e1; A1 = c - 1 / (2 * k1)
        z0 = k0 + 1 / (2 * k1) - c - 2 * e1          # lower bound of z_X = B_X - A_X on the box
        # infeasible boxes (each constraint relaxed by SL)
        if p1 + r1 < B0 - SL: return None              # (U4) p0 q1 > B
        if p0 > r1 + SL: return None                   # (U3) p0 < q1
        if t0 + r0 > A1 + SL: return None              # (U1) t q1 < A
        if p1 - t0 < z0 - SL: return None              # (U2) t < (A/B) p0
        if 2 * p0 + t0 > A1 + SL: return None          # |Pi| >= 2: t P1 P2 <= h1 < A, P1 < P2
        if m0 > k1 + 2 * e1 + SL: return None          # Fact L (X light for W_Y)
        if m0 > A1 + SL and m1 < B0 - SL: return None  # Fact N (r_k(Y) not in W_X)
        T = K + max(F(3, 4) * B0, B0 - (A1 - t0) / 4, max(r0, B0 - p1) + p0 / 2) + t0 / 2
        zl, zh = m0 - 2 * e1, m1 - 2 * e1               # zeta = B_Y = mu - 2e1
        G = []
        if r0 <= zh + SL:                               # two pins possible (q1 <= Z)
            G.append((p0 - t1) + max(0, min(p0, r0 - p1)) + max(0, min(r0, zl - r1)))
        if r1 > zl - SL:                                # one pin possible (q1 > Z)
            G.append(min(2 * p0, zl) - t1)
        CJ = 1 / (2 * m1) + min(G)
        return max(T, CJ)
    top = F(13, 10)
    stack = [(KMIN, KMAX, KMIN, KMAX, F(0), top, F(0), top, F(0), top)]
    nb = 0; ninf = 0; fail = None; mn = None
    while stack:
        bx = stack.pop()
        v = m2_lb(bx)
        if v is None: ninf += 1; continue
        if v >= c:
            nb += 1
            if mn is None or v - c < mn: mn = v - c
            continue
        w = [bx[2 * i + 1] - bx[2 * i] for i in range(5)]
        i = max(range(5), key=lambda i: w[i])
        if w[i] < F(1, 10 ** 7): fail = bx; break
        m = (bx[2 * i] + bx[2 * i + 1]) / 2
        l1 = list(bx); l1[2 * i + 1] = m; l2 = list(bx); l2[2 * i] = m
        stack.append(tuple(l1)); stack.append(tuple(l2))
    if fail:
        line('JL-M2 box FAIL at %s' % [round(float(x), 6) for x in fail], F(0), False)
    else:
        line('JL-M2 %d passing boxes + %d infeasible boxes, all PASS' % (nb, ninf), mn, True)
    print()
    print('--- binding check (Layer 0): the three binding inequalities at c + 10^-5 and c + 10^-4 ---')
    for cc in (c + F(1, 10 ** 5), c + F(1, 10 ** 4)):
        vJ2 = R53 - F(5, 3) * e1 - cc
        kk = F(7746, 10000)
        vB = F(2, 3) * (1 / (2 * kk) + F(3, 4) * (kk - 2 * e1)) + F(1, 3) * (f(kk - 2 * e1) - 4 * e1) - cc
        vA = 1 / (2 * kk) + F(3, 4) * (kk - 2 * e1) + (kk + 1 / (2 * kk) - cc - 2 * e1) / 2 - cc
        print('  c = %.6f : J2 %+.2e  S1-B(k=0.7746) %+.2e  S1-Aii(k=0.7746) %+.2e' % (float(cc), float(vJ2), float(vB), float(vA)))
    print('ceiling of Layer 0 (e1 -> 0): sqrt(5/3) = 1.2909944, set simultaneously by J2 (depth >= 2: 1/(2k) + 5k/6),')
    print('  JL-S1-B ((2/3)T\' + (1/3)CJ at mu = kappa: 1/(2k) + 5k/6) and JL-S1-Aii ((3/2)/(2k) + 5k/4 >= 3c/2), all at')
    print('  kappa = sqrt(3/5) = 0.7745967.  Next: JL-M2 (> 1.30), JJ (sqrt2 + sqrt(3/2))/2 = 1.3194792, LL sqrt 2.')

else:
    print('--- LAYER 1 ---')
    v = k * e1 - c - 3
    line('K1c k e1 - c - 3 >= 0             [Lemma C error, moduli D0 <= e^{3S}]', v, v >= 0)
    v = 2 - (c + 4 * e1) ** 2
    line('J1  (c + 4e1)^2 <= 2              [row J, kappa <= 2: max(T\', J^vdC)]', v, v >= 0)
    v = 1 / (2 * F(2)) + F(3, 4) * (2 - 2 * e1) - c
    line("J1' 1/4 + (3/4)(2 - 2e1) - c >= 0  [row J, kappa >= 2: T' (increasing in kappa)]", v, v >= 0)
    # box certificate of J1 on (1/(2c), 2] and LL on (1/(2c), 11] (independent of AM-GM)
    stack = [(KMIN, KMAX)]; nb = 0; mn = None; fail = None
    while stack:
        k0, k1 = stack.pop()
        s = 1 / (2 * k1)
        J = (s + k0 - 4 * e1 - c) if k0 < 2 else (s + F(3, 4) * (k0 - 2 * e1) - c)
        if k0 < 2 < k1: J = min(J, s + F(3, 4) * (2 - 2 * e1) - c)
        LL = s + k0 - 4 * e1 - c
        WIN = k0 + s - c - 4 * e1
        if J >= 0 and LL >= 0 and WIN > 0:
            nb += 1; mm = min(J, LL, WIN)
            if mn is None or mm < mn: mn = mm
            continue
        if k1 - k0 < F(1, 10 ** 10): fail = (k0, k1); break
        m = (k0 + k1) / 2; stack += [(m, k1), (k0, m)]
    line('J1/LL/WIN box certificate: %d boxes' % nb, mn if mn is not None else 0, fail is None,
         '' if fail is None else 'FAIL at %s' % [float(x) for x in fail])
    print()
    print('--- binding check (Layer 1) ---')
    for cc in (c + F(1, 10 ** 5), F(14143, 10000)):
        print('  c = %.5f : (c + 4e1)^2 - 2 = %+.3e (%s)' % (float(cc), float((cc + 4 * e1) ** 2 - 2),
              'FAIL' if (cc + 4 * e1) ** 2 > 2 else 'ok'))
    print('ceiling of Layer 1 (e1 -> 0): sqrt 2 = 1.4142136, where J1, LL and WIN coincide (kappa = 1/sqrt 2).')
print()
print('RESULT:', 'ALL PASS' if ok_all else 'SOME FAIL')
sys.exit(0 if ok_all else 1)
