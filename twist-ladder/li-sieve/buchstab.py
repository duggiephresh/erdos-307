"""Buchstab omega(u) from the delay-differential equation, own implementation.
omega(u)=1/u on [1,2];  (u omega(u))' = omega(u-1) for u>=2,
equivalently u*omega(u) = 1 + int_1^{u-1} omega(t) dt  (u>=2).
Solved on a uniform grid with step h by trapezoid rule (exact 1/u on [1,2]).
"""
import numpy as np

H = 1e-5
UMAX = 40.0
_grid = np.arange(1.0, UMAX + H / 2, H)
_n = len(_grid)
_w = np.empty(_n)
_k1 = int(round(1.0 / H))          # index offset of 1 unit
_i2 = _k1                           # index of u=2
_w[:_i2 + 1] = 1.0 / _grid[:_i2 + 1]
# cumulative integral of omega from 1 to grid[i], built incrementally
_cum = np.zeros(_n)
_cum[1:_i2 + 1] = np.log(_grid[1:_i2 + 1])  # exact int_1^u dt/t on [1,2]
for start in range(_i2 + 1, _n, _k1):
    stop = min(start + _k1, _n)
    # omega on [start,stop) needs cum at index i-_k1, already known
    _w[start:stop] = (1.0 + _cum[start - _k1:stop - _k1]) / _grid[start:stop]
    # extend cum over [start,stop) by trapezoid
    seg = 0.5 * H * (_w[start - 1:stop - 1] + _w[start:stop])
    _cum[start:stop] = _cum[start - 1] + np.cumsum(seg)


def omega(u):
    u = np.asarray(u, dtype=float)
    out = np.interp(u, _grid, _w)
    out = np.where(u < 1.0, 0.0, out)
    return out


def _I34(u):
    # int_2^{u-1} log(t-1)/t dt, vectorized via fine Gauss-Legendre
    u = np.atleast_1d(np.asarray(u, float))
    x, wq = np.polynomial.legendre.leggauss(40)
    lo, hi = 2.0, u - 1.0
    t = (hi[:, None] - lo) / 2 * x[None, :] + (hi[:, None] + lo) / 2
    return ((hi - lo) / 2) * np.sum(wq[None, :] * np.log(t - 1) / t, axis=1)


def omega_closed(u):
    """Exact omega on [1,4) by closed forms (for validation / Li's w0,w1)."""
    u = np.atleast_1d(np.asarray(u, float))
    out = np.full_like(u, np.nan)
    m1 = (u >= 1) & (u < 2); out[m1] = 1 / u[m1]
    m2 = (u >= 2) & (u < 3); out[m2] = (1 + np.log(u[m2] - 1)) / u[m2]
    m3 = (u >= 3) & (u < 4)
    if m3.any():
        out[m3] = (1 + np.log(u[m3] - 1)) / u[m3] + _I34(u[m3]) / u[m3]
    return out


def omega0(u):  # Li's printed lower bound
    u = np.asarray(u, float)
    out = np.full_like(u, 0.5612)
    m = u < 4
    if m.any():
        out[m] = omega_closed(u[m])
    return np.where(u < 1, 0.0, out)


def omega1(u):  # Li's printed upper bound
    u = np.asarray(u, float)
    out = np.full_like(u, 0.5617)
    m = u < 4
    if m.any():
        out[m] = omega_closed(u[m])
    return np.where(u < 1, 0.0, out)


def omega_max(u):  # Li's max(1/u, 0.5672)
    u = np.asarray(u, float)
    return np.where(u < 1, 0.0, np.maximum(1 / np.maximum(u, 1e-300), 0.5672))


if __name__ == "__main__":
    us = np.linspace(1.0, 3.999, 4000)
    print("max |omega_grid - closed| on [1,4):", np.max(np.abs(omega(us) - omega_closed(us))))
    uu = np.arange(4.0, UMAX, 1e-4)
    w = omega(uu)
    print("min omega on [4,40]: %.7f at u=%.4f" % (w.min(), uu[w.argmin()]))
    print("max omega on [4,40]: %.7f at u=%.4f" % (w.max(), uu[w.argmax()]))
    print("omega(40) %.8f  e^-gamma %.8f" % (omega(39.99), np.exp(-np.euler_gamma)))
    uu = np.arange(1.0, UMAX, 1e-4); w = omega(uu)
    print("max over u>=1 of omega - max(1/u,0.5672):", np.max(w - np.maximum(1/uu, 0.5672)))
    for h in [3.0, 4.0, 5.0, 10.0]:
        print("omega(%g)=%.8f" % (h, omega(h)))
