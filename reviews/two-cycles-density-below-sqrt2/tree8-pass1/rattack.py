"""rattack.py -- referee's adversarial search (floats; ANALYSIS, not proof) over the constraint regions of rows JL (S1, M2)
using the proof's own per-class quantities (T' with its full credit rho+pi/2+tau/2, CJ with the best available gain)
and Lemma-1-forced lower bounds only.  eps1 -> 0.  Goal: find a feasible point with max(T', CJ) < sqrt(5/3) (S1) or
< 1.30 (M2), or confirm the minima.  Random restarts + coordinate shrink search.
"""
import random, math
random.seed(3)
c = 1.29099
def feas_and_val(x, typ):
    kap, mu, rho, pi, tau = x
    if kap <= 1/(2*c) or mu <= 1/(2*c): return None
    K = 1/(2*kap); A = c - K; B = kap; z = B - A
    if not (pi < rho and pi + rho > B and tau >= 0 and tau + rho < A and pi - tau > z): return None
    if typ == 'M2' and not (2*pi + tau < A): return None
    if mu > kap: return None                                   # Fact L (eps1 -> 0)
    if A < mu < B: return None                                 # Fact N
    if typ == 'S1' and A < mu + tau < B: return None           # Fact N'
    T = K + rho + pi/2 + tau/2
    zeta = mu
    G = min(2*pi, zeta) - tau                                  # G1
    if rho <= zeta:
        G = max(G, (pi - tau) + min(pi, rho - pi) + min(rho, zeta - rho))
    if typ == 'S1':
        G = max(G, min(2*rho, zeta) - tau)
    CJ = 1/(2*mu) + G
    return max(T, CJ)
for typ, target in (('S1', math.sqrt(5/3)), ('M2', 1.30)):
    best = (9, None)
    tries = 0
    while tries < 3000:
        kap = random.uniform(0.6, 1.0); A = c - 1/(2*kap); B = kap
        mu = random.choice([random.uniform(B, kap), random.uniform(0.39, A)])
        x = [kap, mu, random.uniform(B/2, A), random.uniform(0, A/2), random.uniform(0, 0.3)]
        v = feas_and_val(x, typ)
        if v is None: continue
        tries += 1
        step = 0.05
        while step > 1e-7:
            improved = False
            for i in range(5):
                for sgn in (1, -1):
                    y = list(x); y[i] += sgn*step
                    w = feas_and_val(y, typ)
                    if w is not None and w < v: x, v, improved = y, w, True
            if not improved: step /= 2
        if v < best[0]: best = (v, x)
    print('%s: smallest max(T\',CJ) found = %.6f (target %.6f) at kappa,mu,rho,pi,tau = %s' % (typ, best[0], target, [round(t, 5) for t in best[1]]))
    print('   below target: %s' % (best[0] < target - 1e-6))
