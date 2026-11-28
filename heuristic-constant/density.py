"""Density of r = s*s' at r0 under the normalized product measure (see core.py), by exponential tilting.

  f(r0) = Lambda(a) * Int d(delta) (2/sigma_c) exp(-a sigma_c) ptil(sigma_c, delta),   sigma_c = sqrt(4 r0 + delta^2)

ptil = density of the tilted measure in (sigma, delta) coordinates, mean sigma = sigma0 = 2 sqrt(r0).
Two independent evaluations of ptil:
  method 'fourier': exact characteristic function (product over primes, separable factor per prime),
                    Gaussian smoothing (s_sig, s_del), inverse Fourier sum evaluated exactly on the curve.
  method 'grid'   : direct cloud-in-cell convolution, prime by prime, on a (sigma, delta) grid; no recentering
                    diffusion (window offset moved by whole cells only); optional extra Gaussian smoothing.
Primes <= Y1 exact; primes in (Y1, PMAX] and the analytic remainder enter through mean (exact) and variance
(Gaussian), which for Y1 >= 2e4 is a smoothing of standard deviation < 2e-5 (negligible).
"""
import numpy as np
from core import allprimes, tilted_pi, tilt_stats, solve_tilt, weight, PMAX


def setup(r0, model, Y1, plist=None):
    sigma0 = 2.0 * np.sqrt(r0)
    a = solve_tilt(sigma0, model, plist)
    mean, logLam, _, _ = tilt_stats(a, model, plist)
    P = allprimes() if plist is None else plist
    ex = P[P <= Y1]
    tl = P[P > Y1]
    pi_ex = tilted_pi(ex, a, model)
    if len(tl):
        pit = tilted_pi(tl, a, model)
        tail_var_sig = np.sum(2 * pit * (1 - 2 * pit) / tl**2)
        tail_var_del = np.sum(2 * pit / tl**2)
    else:
        tail_var_sig = tail_var_del = 0.0
    mean_ex = np.sum(2 * pi_ex / ex)
    tail_mean = mean - mean_ex  # includes analytic remainder beyond PMAX when plist is None
    return dict(a=a, logLam=logLam, sigma0=sigma0, ex=ex, pi=pi_ex, mean_ex=mean_ex, tail_mean=tail_mean,
                tvs=tail_var_sig, tvd=tail_var_del, r0=r0)


def curve_integral(S, deltas, ptil_vals):
    """f = Lambda e^{-a sigma0} * Int d delta (2/sigma_c) e^{-a(sigma_c - sigma0)} ptil.  returns log10 f."""
    sc = np.sqrt(4 * S['r0'] + deltas**2)
    integrand = (2.0 / sc) * np.exp(-S['a'] * (sc - S['sigma0'])) * ptil_vals
    I = np.trapezoid(integrand, deltas)
    log10f = (S['logLam'] - S['a'] * S['sigma0']) / np.log(10) + np.log10(I)
    return log10f, I


def fourier(S, Wsig, Wdel, s_sig, s_del, ncut=6.5, dmax=0.45, nd=361):
    """smoothed tilted density on the curve via the exact characteristic function."""
    dt = 2 * np.pi / Wsig
    du = 2 * np.pi / Wdel
    Kt = int(np.ceil(ncut / s_sig / dt))
    Ku = int(np.ceil(ncut / s_del / du))
    t = dt * np.arange(-Kt, Kt + 1)
    u = du * np.arange(-Ku, Ku + 1)
    # log of characteristic function of (sigma - sigma0, delta); accumulate the complex product
    phi = np.ones((len(t), len(u)), dtype=np.complex128)
    for p, pi in zip(S['ex'], S['pi']):
        A = np.exp(1j * t / p)
        C = np.cos(u / p)
        phi *= (1 - 2 * pi) + (2 * pi) * np.outer(A, C)
    # tail mean and variance, recentring at sigma0, Gaussian smoothing
    phase = np.exp(1j * t * (S['tail_mean'] - S['sigma0']))   # prod z_p is the uncentred c.f. of sigma_ex
    gt = np.exp(-0.5 * (s_sig**2 + S['tvs']) * t**2)
    gu = np.exp(-0.5 * (s_del**2 + S['tvd']) * u**2)
    phi *= (phase * gt)[:, None] * gu[None, :]
    deltas = np.linspace(-dmax, dmax, nd)
    sc = np.sqrt(4 * S['r0'] + deltas**2) - S['sigma0']
    Eu = np.exp(-1j * np.outer(u, deltas))            # (Nu, nd)
    Gt = phi @ Eu / Wdel                               # (Nt, nd)
    Et = np.exp(-1j * np.outer(t, sc))                 # (Nt, nd)
    vals = np.real(np.sum(Gt * Et, axis=0)) / Wsig
    return deltas, vals


def _shift2(arr, dx, dy):
    """cloud-in-cell shift of a periodic 2-D array by (dx, dy) cells (dx along axis 0)."""
    ix = int(np.floor(dx)); fx = dx - ix
    iy = int(np.floor(dy)); fy = dy - iy
    out = arr
    if fx == 0.0:
        a0 = np.roll(arr, ix, axis=0)
    else:
        a0 = (1 - fx) * np.roll(arr, ix, axis=0) + fx * np.roll(arr, ix + 1, axis=0)
    if fy == 0.0:
        return np.roll(a0, iy, axis=1)
    return (1 - fy) * np.roll(a0, iy, axis=1) + fy * np.roll(a0, iy + 1, axis=1)


def grid(S, Wsig, Wdel, hs, hd, extra_s=(0.0, 0.0), dmax=0.45, nd=361):
    Ns = int(round(Wsig / hs)); Nd = int(round(Wdel / hd))
    hs = Wsig / Ns; hd = Wdel / Nd
    g = np.zeros((Ns, Nd))
    g[0, 0] = 1.0 / (hs * hd)            # index 0 <-> sigma_tilde = 0, delta = 0 (periodic indexing)
    c = 0.0                              # exact accumulated mean
    off = 0                              # window offset in whole cells (grid holds sigma - off*hs)
    for p, pi in zip(S['ex'], S['pi']):
        c += 2 * pi / p
        new_off = int(round(c / hs))
        d_off = new_off - off
        # exclusion: shift by -d_off cells (integer, no diffusion)
        g0 = np.roll(g, -d_off, axis=0)
        # inclusion: sigma shift 1/p - d_off*hs; delta shift +-1/p
        gi = _shift2(g, 1.0 / p / hs - d_off, 0.0)
        gP = _shift2(gi, 0.0, 1.0 / p / hd)
        gQ = _shift2(gi, 0.0, -1.0 / p / hd)
        g = (1 - 2 * pi) * g0 + pi * (gP + gQ)
        off = new_off
    # grid now holds density of sigma_ex - off*hs; total sigma = sigma_ex + tail_mean
    # optional Gaussian smoothing (+ tail variance) via FFT
    vs = extra_s[0]**2 + S['tvs']; vd = extra_s[1]**2 + S['tvd']
    ks = 2 * np.pi * np.fft.fftfreq(Ns, d=hs); kd = 2 * np.pi * np.fft.fftfreq(Nd, d=hd)
    G = np.fft.fft2(g) * np.exp(-0.5 * vs * ks**2)[:, None] * np.exp(-0.5 * vd * kd**2)[None, :]
    g = np.real(np.fft.ifft2(G))
    deltas = np.linspace(-dmax, dmax, nd)
    sc = np.sqrt(4 * S['r0'] + deltas**2)
    # coordinate of sigma_c on grid: x = (sigma_c - tail_mean - off*hs)/hs, periodic; bilinear interpolation
    x = (sc - S['tail_mean'] - off * hs) / hs
    y = deltas / hd
    x0 = np.floor(x).astype(int); fx = x - x0
    y0 = np.floor(y).astype(int); fy = y - y0
    def at(i, j):
        return g[i % Ns, j % Nd]
    vals = ((1 - fx) * (1 - fy) * at(x0, y0) + fx * (1 - fy) * at(x0 + 1, y0)
            + (1 - fx) * fy * at(x0, y0 + 1) + fx * fy * at(x0 + 1, y0 + 1))
    return deltas, vals, g, (hs, hd, off)
