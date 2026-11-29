"""check_counts.py -- numerical sanity check (NOT the certificate) of the two LJ minimisations in TREE3.md Sec. 6.
For random bands beta and random level configurations allowed by Lemma S' (exact type constraints, in levels), with the
light member's level delta at its smallest value allowed by Lemma 1 (Cor. C' and the cutoff q-1), it evaluates
  8a (X of type S1, X-count, pins on P at Q and on q at B):  G1 = min(w2-rho, rho) + min(rho-pi, pi) + delta_min
  8b (X of type S2/T, Y-count, modulus d = X_{<q}, pin on a divisor of Y_{<=Pi0}):  G2 = lev(d) + pi0/2 - tau
and checks G1 >= 3w2/2 - w1 and G2 >= 5 z0/2 (the closed forms used by the certificate), reporting how close the sample
minimum gets (it should approach the bound: the bounds are attained in the limit).
Run: nice -n 19 python3 -I -B check_counts.py > check_counts.out
"""
import random
c = 1.0873; e1 = 1e-5
random.seed(5)
worst = {'S1': 9, 'S2': 9, 'T': 9}; arg = {}; bad = 0; n = {'S1': 0, 'S2': 0, 'T': 0}
r1 = c - (c * c - 1) ** 0.5; r2 = c + (c * c - 1) ** 0.5
for it in range(600000):
    beta = random.uniform(r1, r2)
    a = c - 1 / (2 * beta) + e1; b = min(beta, 1 / (2 * c - beta)) - 2 * e1; z = b - a
    if not (3 * b >= 4 * a): continue
    U = random.uniform
    ty = random.choice(['S1', 'S2', 'T'])
    if ty == 'S1':
        rho = U(b / 2, a); pi = U(b - rho, rho); tau = U(0, a - rho) * random.choice([1, random.random() ** 4])
        delta = max(pi - tau, rho - pi - tau, 0)
        g = min(b - rho, rho) + min(rho - pi, pi) + delta; bound = 1.5 * b - a
    elif ty == 'S2':
        lo = b - a / 2
        if lo >= a: continue
        rho = U(lo, a); p1 = U(b - rho, a); p2 = U(p1, min(rho, a - p1)) if p1 < min(rho, a - p1) else None
        if p2 is None: continue
        tmax = min(a - rho, a - p1 - p2)
        if tmax <= 0: continue
        tau = U(0, tmax)
        g = (tau + p1 + p2) + max(p1 / 2 - tau, 0); bound = 2.5 * z
    else:
        if not (z < 2 * a - b): continue
        rho = U(z, 2 * a - b); hi = min(a - rho, rho)
        if hi <= z: continue
        rp = U(z, hi)
        if b - rho - rp >= rp: continue
        pi = U(b - rho - rp, rp); tmax = a - rho - rp
        tau = U(0, tmax)
        g = (tau + pi + rp) + max(pi / 2 - tau, 0); bound = 2.5 * z
    n[ty] += 1
    m = g - bound
    if m < -1e-12: bad += 1
    if m < worst[ty]: worst[ty] = m; arg[ty] = (round(beta, 4), round(a, 4), round(b, 4))
print('samples per type', n, '; violations of the closed-form bounds:', bad)
for t in worst: print('  %s: min (G - bound) = %+.6f  at (beta, w1, w2) = %s' % (t, worst[t], arg.get(t)))
