"""certify_tree7.py -- exact-rational certificate for TREE7.md (Theorem G).

Tree (TREE7.md Sec. 4): rows 0, 1 (discard; H members: Theorem V at theta = c), then for both members non-H and
every value of kappa_X = level of the k-th largest prime of X (a class datum, X in {a, b}):
  T      kappa_X <= 1/(2c)                                   trivial count of X                saving 1/(2 kappa)
  W(X)   Y has a divisor in W_X = [A_X, B_X]                 Count G, modulus d | Y            1/(2 kappa) + A_X = c
  J(X)   Y is a jumper w.r.t. W_X                            Lemma T' (Count G + Lemma U)      1/(2 kappa) + (3/4)(kappa - 2 e1)
  LL     both light                                          Count G with pin                  1/(2 kappa) + kappa - 4 e1
with A_X = c - 1/(2 kappa_X), B_X = kappa_X - 2 e1.  No band, no Prop. F, no w1/w2.
The per-kappa inequalities are certified on the WHOLE range kappa in [1/(2c), KMAX] by
  (a) closed forms (AM-GM, exact), and
  (b) an independent adaptive box certificate: on [k0, k1] every left side is bounded below by its value with
      1/(2 kappa) taken at k1 and the linear part at k0 (both monotone), bisecting until every box passes.
Run:  nice -n 19 python3 -I -B certify_tree7.py [c] > certify_tree7.out
No floating point in any decision (Fractions; floats only in printed decimals).
"""
from fractions import Fraction as F
import sys

c = F(sys.argv[1]) if len(sys.argv) > 1 else F(12247, 10000)
e1 = F(1, 10**5)
k = 130000
M, eta = 10, F(1, 10)          # H-member step (BASE Sec. 4.1, V_CHECK)
KMIN = 1 / (2 * c)             # below: row T
KMAX = F(11)                   # kappa <= level of P_3 < 10 + o(1) for non-H members (11 is a safe cap)
ok_all = True

def line(name, val, ok, extra=''):
    global ok_all
    ok_all &= ok
    print('%-62s %+.9f  %s %s' % (name, float(val), 'OK' if ok else 'FAIL', extra))

print('TREE7 certificate ; c = %s = %.7f ; e1 = %s ; k = %d' % (c, float(c), e1, k))
print('kappa range for rows W, J, LL: (1/(2c), KMAX] = (%.7f, %s]' % (float(KMIN), KMAX))
print()
print('--- (a) closed forms (exact) ---')
# J: min_kappa 1/(2kappa) + 3kappa/4 = sqrt(3/2) (AM-GM); need sqrt(3/2) - 3e1/2 >= c  <=>  (c + 3e1/2)^2 <= 3/2
v = F(3, 2) - (c + F(3, 2) * e1) ** 2
line("J   (c + 3e1/2)^2 <= 3/2          [Lemma T', rows J(a), J(b)]", v, v >= 0)
# LL: min 1/(2kappa) + kappa = sqrt 2; need sqrt2 - 4e1 >= c <=> (c + 4e1)^2 <= 2
v = 2 - (c + 4 * e1) ** 2
line("LL  (c + 4e1)^2 <= 2              [row LL]", v, v >= 0)
# WIN: z_X - e1 = kappa + 1/(2kappa) - c - 3e1 >= sqrt2 - c - 3e1 > 0  <=> (c + 3e1)^2 < 2
#      used for: H1 of Lemma T' (d < A_X <= B_X - e1), Pi_0 > p0/2 > B/(2A) > 8XL, window rows non-degenerate
v = 2 - (c + 3 * e1) ** 2
line("WIN (c + 3e1)^2 < 2               [z_X > e1: Lemma T' H1, Pi0>8XL]", v, v > 0)
v = (k - 2) * e1 - c
line("K1  (k-2)e1 - c >= 0              [Lemma 3 error terms]", v, v >= 0)
v = 2 - c
line("D   2 - c > 0                     [row 0, discard b <= x e^{-2S}]", v, v > 0)
v = (M - eta) / 6 - c
line("H   (M-eta)/6 - c >= 0            [row 1: M-5c-eta >= c]", v, v >= 0)
line("H'  M - 4c > 0                    [row 1, Case 3]", M - 4 * c, M - 4 * c > 0)
line("H'' M - 2c - eta >= 0             [row 1]", M - 2 * c - eta, M - 2 * c - eta >= 0)
line("H3  11 - 3c >= 0                  [row 1, SMOOTH Lemma 2 windows]", 11 - 3 * c, 11 - 3 * c >= 0)
line("L4  1/(2c) > 0 (Lemma 4 range [1/(2c), KMAX+1] compact)", KMIN, KMIN > 0)
print()

print('--- (b) box certificate on (1/(2c), KMAX] (independent of AM-GM) ---')
def box_ok(k0, k1):
    s_lo = 1 / (2 * k1)                      # 1/(2 kappa) >= 1/(2 k1) on the box
    J = s_lo + F(3, 4) * (k0 - 2 * e1) - c   # Lemma T' saving - c
    LL = s_lo + k0 - 4 * e1 - c              # LL saving - c
    WIN = k0 + s_lo - c - 3 * e1             # z_X - e1
    return J, LL, WIN
stack = [(KMIN, KMAX)]
nbox = 0; mins = {'J': None, 'LL': None, 'WIN': None}; argmin = {}
fail = None
while stack:
    k0, k1 = stack.pop()
    J, LL, WIN = box_ok(k0, k1)
    if J >= 0 and LL >= 0 and WIN > 0:
        nbox += 1
        for nm, val in (('J', J), ('LL', LL), ('WIN', WIN)):
            if mins[nm] is None or val < mins[nm]: mins[nm] = val; argmin[nm] = (k0, k1)
        continue
    if k1 - k0 < F(1, 10**9):
        fail = (k0, k1, J, LL, WIN); break
    m = (k0 + k1) / 2
    stack.append((m, k1)); stack.append((k0, m))
if fail:
    print('BOX FAIL at kappa in [%.9f, %.9f]: J %+.3e LL %+.3e WIN %+.3e' % tuple(float(x) for x in fail))
    ok_all = False
else:
    print('boxes: %d, all PASS' % nbox)
    for nm in ('J', 'LL', 'WIN'):
        a0, a1 = argmin[nm]
        print('  min box margin %-4s %+.3e  at kappa in [%.7f, %.7f]' % (nm, float(mins[nm]), float(a0), float(a1)))
print()

print('--- (c) point values at the extremal kappa (exact rationals near the minimisers) ---')
for nm, kap, f in (('J', F(8165, 10000), lambda K: 1 / (2 * K) + F(3, 4) * (K - 2 * e1) - c),
                   ('LL', F(7071, 10000), lambda K: 1 / (2 * K) + K - 4 * e1 - c),
                   ('WIN', F(7071, 10000), lambda K: K + 1 / (2 * K) - c - 3 * e1)):
    print('  %-4s at kappa = %s : %+.9f' % (nm, kap, float(f(kap))))
print()

print('--- (d) binding check: the same list at c + 10^-5 and at c = 1.2248 ---')
for cc in (c + F(1, 10**5), F(12248, 10000)):
    vJ = F(3, 2) - (cc + F(3, 2) * e1) ** 2
    vL = 2 - (cc + 4 * e1) ** 2
    vW = 2 - (cc + 3 * e1) ** 2
    print('  c = %.5f : J %+.3e (%s)  LL %+.3e  WIN %+.3e' % (float(cc), float(vJ), 'FAIL' if vJ < 0 else 'ok', float(vL), float(vW)))
print()
print('ceiling of this tree (e1 -> 0): sqrt(3/2) = 1.2247448714 (row J at kappa = sqrt(2/3) = 0.8164966);')
print('next: sqrt 2 = 1.4142136 (LL, WIN); then H members 1.65.')
print()
print('RESULT:', 'ALL PASS' if ok_all else 'SOME FAIL')
sys.exit(0 if ok_all else 1)
