"""check_combos.py -- sanity (not part of the certificate): the four closed forms of TREE5 Sec. 6 against random exact
configurations of levels, in the binding band of c = 11324/10000 (beta = 1) and in a band far from it.
  L8 : S1 jumper X, light Y:  max( w2 - tau [two-pin], rho + pi/2 + tau/2 [Lemma N'] ) >= 5 w2/6
  JJ': X, Y both S1, p_X < p_Y, tau_X + tau_Y >= pi_X:  max( rho_X + pi_X/2 + tau_X/2, rho_Y + pi_Y/2 + tau_Y/2 ) >= 7 w2/8
  R5A: a S1 with t r < A (tau + mu < w1), mu >= rho:  N_r = K + mu + pi/2 + tau/2 >= c  or  Sigma = pi - tau - e1 + 1/(2mu) >= R5A value
  R5B: a S1 with t r > B (tau > z0):  K + rho + pi/2 + tau/2 >= K + 3w2/4 + z0/2
  U-nonS1: S2 (q, P1 < P2 < q, P1 > B/q, P1 + P2 < A - t) and depth 2 (q1 > q2 > p0 > B2 ...): rho_sum + pi0/2 >= w2 - w1/4
S1 region (levels): rho in [w2/2, w1], pi in [w2 - rho, rho], tau in [0, min(w1 - rho, pi - z0)].
Exact Fractions; prints the sample minimum of (max - bound), which must be >= 0.
"""
from fractions import Fraction as F
import random
random.seed(7)
e1 = F(1, 10**5); eps = F(1, 2 * 10**5)
c = F(11324, 10000)
def params(b):
    zc = min(b, 1 / (2 * c - b)); w2 = zc - 2 * e1; w1 = c - 1 / (2 * b) + e1
    return w2, w1, w2 - w1, 1 / (2 * (b + eps))
def U(lo, hi):
    if hi <= lo: return lo
    return lo + (hi - lo) * F(random.randint(0, 10**6), 10**6)
def s1(w2, w1, z0):
    for _ in range(100):
        rho = U(w2 / 2, w1); pi = U(w2 - rho, rho); top = min(w1 - rho, pi - z0)
        if top >= 0: return U(F(0), top), pi, rho
    return None
for beta in [F(1), F(9, 10), F(12, 10)]:
    w2, w1, z0, K = params(beta)
    cp = c - K
    m = {'L8': None, 'JJp': None, 'R5A': None, 'R5B': None, 'S2': None, 'D2': None}
    def upd(k, v):
        if m[k] is None or v < m[k]: m[k] = v
    for it in range(200000):
        x = s1(w2, w1, z0)
        if x is None: continue
        tau, pi, rho = x
        upd('L8', max(w2 - tau, rho + pi / 2 + tau / 2) - F(5, 6) * w2)
        # R5A / R5B
        mu = U(rho, w1)
        if tau + mu < w1:
            Nr = K + mu + pi / 2 + tau / 2
            Sg = pi - tau - e1 + 1 / (2 * mu)
            bound = 2 * (w2 - cp) - e1 + 1 / (4 * cp - 2 * w2)
            upd('R5A', (Nr - c) if Nr >= c else (Sg - bound))
        elif tau > z0:
            upd('R5B', (rho + pi / 2 + tau / 2) - (F(3, 4) * w2 + z0 / 2))
        # JJ': second S1 jumper Y with p_Y > p_X and tau_Y >= pi_X - tau_X
        y = s1(w2, w1, z0)
        if y is None: continue
        tY, pY, rY = y
        if pY <= pi: continue
        if tau + tY < pi: tY = pi - tau
        if tY > min(w1 - rY, pY - z0): continue
        upd('JJp', max(rho + pi / 2 + tau / 2, rY + pY / 2 + tY / 2) - F(7, 8) * w2)
    for it in range(200000):
        # S2: q, P1 < P2 < q, P1 > w2 - q, tau + P1 + P2 < w1 - ... (h = t P1 P2 < A), t q < A
        q = U(w2 / 2, w1); P1 = U(w2 - q, q); P2 = U(P1, q); tau = U(F(0), w1 - q)
        if tau + P1 + P2 < w1 and P1 > w2 - q and P2 < q:
            upd('S2', q + P1 / 2 - (w2 - w1 / 4))
        # depth 2: q1 > q2 > p0, q1, q2 > z0, q1 + q2 + tau < w1, p0 + q1 + q2 > w2
        q1 = U(z0, w1); q2 = U(z0, min(q1, w1 - q1)); p0 = U(w2 - q1 - q2, q2)
        if z0 < q2 < q1 and q1 + q2 < w1 and w2 - q1 - q2 < p0 < q2:
            upd('D2', q1 + q2 + p0 / 2 - (w2 - w1 / 4))
    print('beta = %s: w1 = %.6f w2 = %.6f z0 = %.6f' % (beta, float(w1), float(w2), float(z0)))
    for k, v in m.items(): print('   %-4s sample min of (max of counts - closed form) = %s' % (k, 'n/a' if v is None else '%+.6f' % float(v)))
