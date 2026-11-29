"""ref_combos.py -- referee's sanity check (floating point, NOT part of any certificate) of TREE5 rows 5, 8, 9 (S1 branches).
Samples the feasible S1 region (rho >= w2/2, w2-rho <= pi <= rho, 0 <= tau <= min(w1-rho, pi-z0); row 5 adds mu in [rho, w1))
with heavy weight on the boundary, evaluates the counts the proof has in each region, and reports
min(best available count - c) and min(best - closed form).  Row 5 case A: tau+mu < w1 (N_q, N_r, Sigma_mu); case B: tau+mu > w2
(N_q, Sigma_mu).  Row 8: max(K+w2-tau, K+rho+pi/2+tau/2).  Row 9: X, Y S1 with pi_X < pi_Y, tau_X+tau_Y >= pi_X.
"""
import random
R = random.Random(5)
c, e1, eps = 1.1324, 1e-5, 5e-6
r1 = c - (c*c-1)**.5; r2 = c + (c*c-1)**.5
N = 60000
def par(b):
    zc = min(b, 1/(2*c-b)); w2 = zc-2*e1; w1 = c-1/(2*b)+e1
    return w2, w1, w2-w1, 1/(2*(b+eps))
def edge(lo, hi):
    u = R.random()
    if u < 0.25: return lo + min(hi-lo, R.expovariate(1/0.002))
    if u < 0.4: return hi - min(hi-lo, R.expovariate(1/0.002))
    return R.uniform(lo, hi)
def s1(w2, w1, z0):
    while True:
        rho = edge(w2/2, w1); lo = max(w2-rho, 0)
        if lo > rho: continue
        pi = edge(lo, rho); tm = min(w1-rho, pi-z0)
        if tm < 0: continue
        return rho, pi, edge(0, tm)
W = {k: 9 for k in ('R5A', 'R5B', 'L8', 'JJ')}; G = dict(W)
for i in range(107):
    b = r1 + 1e-4 + i*(r2-r1-2e-4)/106
    w2, w1, z0, K = par(b); cp = c-K
    clA = 2*(w2-cp)-e1+1/(4*cp-2*w2)
    for _ in range(N):
        rho, pi, tau = s1(w2, w1, z0)
        mu = edge(rho, w1)
        Nq = K+rho+pi/2+tau/2; Sg = pi-tau-e1+1/(2*mu)
        if tau+mu < w1:
            best = max(Nq, K+mu+pi/2+tau/2, Sg); W['R5A'] = min(W['R5A'], best-c); G['R5A'] = min(G['R5A'], best-min(c, clA))
        if tau+mu > w2:
            best = max(Nq, Sg); W['R5B'] = min(W['R5B'], best-c); G['R5B'] = min(G['R5B'], Nq-(K+.75*w2+z0/2))
        b8 = max(K+w2-tau, Nq); W['L8'] = min(W['L8'], b8-c); G['L8'] = min(G['L8'], b8-(K+5*w2/6))
        rX, pX, tX = rho, pi, tau; rY, pY, tY = s1(w2, w1, z0)
        if pX > pY: rX, pX, tX, rY, pY, tY = rY, pY, tY, rX, pX, tX
        if tX+tY >= pX:
            b9 = max(K+rX+pX/2+tX/2, K+rY+pY/2+tY/2); W['JJ'] = min(W['JJ'], b9-c); G['JJ'] = min(G['JJ'], b9-(K+7*w2/8))
for k in W: print('%-4s min(best available count - c) = %+.6f ; min(best - closed form) = %+.6f' % (k, W[k], G[k]))
print('(all should be >= 0; sampling, not a proof)')
