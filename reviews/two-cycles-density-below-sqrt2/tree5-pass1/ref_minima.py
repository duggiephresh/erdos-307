"""ref_minima.py -- referee's sanity check (floats; NOT part of the certificate) of the minimisations behind L8, JJ', R5A, R5B
of TREE5 Secs. 5-7: true minimum over the S1 constraint region (levels) of the best available count, versus the closed form.
S1 region: rho in [w2/2, w1], pi in [w2 - rho, rho], tau in [0, min(w1 - rho, pi - z0)].
Run: nice -n 19 python3 -I -B ref_minima.py > ref_minima.out
"""
c = 1.1324; e1 = 1e-5; eps = 5e-6
def params(b):
    zc = min(b, 1 / (2 * c - b)); w2 = zc - 2 * e1; w1 = c - 1 / (2 * b) + e1
    return w2, w1, w2 - w1, 1 / (2 * (b + eps))
def lin(a, b, n): return [a + (b - a) * i / n for i in range(n + 1)] if b > a else [a]
for beta in [0.95, 1.0, 1.06, 1.3]:
    w2, w1, z0, K = params(beta); cp = c - K
    N = 60
    best = dict(L8=9, R5A=9, R5B=9, JJ=9); condS = 9
    S1pts = []
    for rho in lin(w2 / 2, w1, N):
        for pi in lin(w2 - rho, rho, N):
            top = min(w1 - rho, pi - z0)
            if top < 0: continue
            for tau in lin(0, top, N):
                S1pts.append((tau, pi, rho))
                best['L8'] = min(best['L8'], K + max(w2 - tau, rho + pi / 2 + tau / 2) - c)
                if tau > z0: best['R5B'] = min(best['R5B'], K + rho + pi / 2 + tau / 2 - c)
                for mu in lin(rho, w1 - tau, 30):
                    Nr = K + mu + pi / 2 + tau / 2; Sg = pi - tau - e1 + 1 / (2 * mu)
                    best['R5A'] = min(best['R5A'], max(Nr, Sg) - c)
                    if Nr < c: condS = min(condS, Sg - c)
    # JJ': coarse pairs
    sub = S1pts[::max(1, len(S1pts) // 4000)]
    for (tX, pX, rX) in sub:
        for (tY, pY, rY) in sub[::7]:
            if pY <= pX or tX + tY < pX: continue
            best['JJ'] = min(best['JJ'], K + max(rX + pX / 2 + tX / 2, rY + pY / 2 + tY / 2) - c)
    cf = dict(L8=K + 5 * w2 / 6 - c, R5A=2 * (w2 - cp) - e1 + 1 / (4 * cp - 2 * w2) - c, R5B=K + 3 * w2 / 4 + z0 / 2 - c, JJ=K + 7 * w2 / 8 - c)
    print('beta=%.2f w1=%.4f w2=%.4f z0=%.4f' % (beta, w1, w2, z0))
    print('   R5A conditional: min of (Sigma_mu - c) over grid points with N_r < c: %+.5f  vs closed form %+.5f  bound <= min: %s  (R5A row below compares max(N_r,Sigma)-c, which need only be >= 0)' % (condS, cf['R5A'], cf['R5A'] <= condS + 1e-9))
    for k in best:
        print('   %-4s grid min of (best count - c) %+.5f   closed form (bound - c) %+.5f   bound <= min: %s'
              % (k, best[k], cf[k], cf[k] <= best[k] + 1e-9))
