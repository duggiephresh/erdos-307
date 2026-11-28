"""Main computation: log10 f(1) for the full measure (primes to 1e7 + analytic remainder).
usage: run_main.py method model Y1 s_sig s_del [h_sig h_del]
  fourier: Gaussian smoothing (s_sig, s_del)
  grid:    CIC grid steps (h_sig, h_del) plus extra Gaussian smoothing (s_sig, s_del) (may be 0)
"""
import sys, time, warnings
import numpy as np
from density import setup, fourier, grid, curve_integral

warnings.filterwarnings('ignore')
method, model = sys.argv[1], sys.argv[2]
Y1 = float(sys.argv[3]); ss = float(sys.argv[4]); sd = float(sys.argv[5])
t0 = time.time()
S = setup(1.0, model, Y1)
W_sig, W_del = 0.2, 4.4
if method == 'fourier':
    d, v = fourier(S, W_sig, W_del, ss, sd, dmax=0.45, nd=451)
    tag = 's=(%.1e,%.1e)' % (ss, sd)
else:
    hs, hd = float(sys.argv[6]), float(sys.argv[7])
    d, v, g, info = grid(S, W_sig, W_del, hs, hd, extra_s=(ss, sd), dmax=0.45, nd=451)
    tag = 'h=(%.1e,%.1e) s=(%.1e,%.1e)' % (hs, hd, ss, sd)
lf, I = curve_integral(S, d, v)
# also report ptil at (2,0) and edge check
i0 = len(d) // 2
line = ('%s model=%s Y1=%g %s a=%.6f log10(Lam e^-2a)=%.6f ptil(2,0)=%.6f I=%.6e log10f=%.6f edge=%.1e time=%.0fs'
        % (method, model, Y1, tag, S['a'], (S['logLam'] - 2 * S['a']) / np.log(10), v[i0], I, lf,
           max(abs(v[0]), abs(v[-1])) / v.max(), time.time() - t0))
print(line)
with open('results.log', 'a') as fh:
    fh.write(line + '\n')
