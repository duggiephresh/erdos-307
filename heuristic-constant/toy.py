"""Toy check: brute-force exact enumeration (3^k configurations) vs the two code paths, same smoothing."""
import numpy as np
from core import primes_upto, weight
from density import setup, fourier, grid, curve_integral


def brute(S, plist, model, s_sig, s_del, deltas):
    a = S['a']
    sig_c = np.sqrt(4 * S['r0'] + deltas**2)
    w = weight(plist, model)
    pts = [(0.0, 0.0, 1.0)]
    for p, wp in zip(plist, w):
        e = wp * np.exp(a / p); Z = 1 + 2 * e
        new = []
        for (sg, dl, pr) in pts:
            new.append((sg, dl, pr / Z))
            new.append((sg + 1 / p, dl + 1 / p, pr * e / Z))
            new.append((sg + 1 / p, dl - 1 / p, pr * e / Z))
        pts = new
    A = np.array(pts)
    assert abs(A[:, 2].sum() - 1) < 1e-12
    print('   brute tilted mean sigma %.12f (target %.12f), atoms %d' % ((A[:, 0] * A[:, 2]).sum(), S['sigma0'], len(A)))
    vals = np.zeros_like(deltas)
    for j, (sc, d) in enumerate(zip(sig_c, deltas)):
        vals[j] = np.sum(A[:, 2] * np.exp(-0.5 * ((sc - A[:, 0]) / s_sig)**2 - 0.5 * ((d - A[:, 1]) / s_del)**2)) / (2 * np.pi * s_sig * s_del)
    return vals


for (pmax, r0, ss, model) in [(13, 0.30, 0.05, 'set'), (13, 0.45, 0.03, 'B'), (31, 0.60, 0.01, 'set')]:
    plist = primes_upto(pmax)
    S = setup(r0, model, Y1=pmax, plist=plist)
    d1, v1 = fourier(S, Wsig=4.0, Wdel=4.0, s_sig=ss, s_del=ss, dmax=1.2, nd=481)
    vb = brute(S, plist, model, ss, ss, d1)
    d2, v2, _, _ = grid(S, Wsig=4.0, Wdel=4.0, hs=ss / 25, hd=ss / 25, extra_s=(ss, ss), dmax=1.2, nd=481)
    fb = curve_integral(S, d1, vb)[0]; ff = curve_integral(S, d1, v1)[0]; fg = curve_integral(S, d2, v2)[0]
    print('primes<=%d r0=%.2f model=%s smoothing=%.3f  a=%.4f' % (pmax, r0, model, ss, S['a']))
    print('   log10 f: brute %.8f  fourier %.8f  grid %.8f   max|fourier-brute|/max=%.2e  max|grid-brute|/max=%.2e'
          % (fb, ff, fg, np.max(abs(v1 - vb)) / vb.max(), np.max(abs(v2 - vb)) / vb.max()))
