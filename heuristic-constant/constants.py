"""Auxiliary constants: P(sigma>=2) (check against Bonfioli prop:f1), C_Z, kappa (frame/log-size factor),
the Gaussian-saddle value of f (to show it is not adequate), and the growth law / first-solution scale."""
import numpy as np
from core import allprimes, tilted_pi, PMAX
from density import setup

EG = 0.5772156649015329
P = allprimes()

# ---- 1. P(sigma >= 2): 1-D tilted marginal by exact characteristic function
for model in ('B', 'set'):
    S = setup(1.0, model, 2e4)
    for s in (2e-4, 1e-4):
        W = 0.3; dt = 2 * np.pi / W; K = int(np.ceil(7 / s / dt)); t = dt * np.arange(-K, K + 1)
        phi = np.ones(len(t), complex)
        for p, pi in zip(S['ex'], S['pi']):
            phi *= (1 - 2 * pi) + 2 * pi * np.exp(1j * t / p)
        phi *= np.exp(1j * t * (S['tail_mean'] - S['sigma0'])) * np.exp(-0.5 * (s * s + S['tvs']) * t * t)
        x = np.linspace(0, 0.03, 3001)
        dens = np.real(np.exp(-1j * np.outer(x, t)) @ phi) / W
        I = np.trapezoid(np.exp(-S['a'] * x) * dens, x)
        lP = (S['logLam'] - 2 * S['a']) / np.log(10) + np.log10(I)
        print('P(sigma>=2) model=%s smoothing %.0e: %.4e   (log10 %.4f)  ptil_sigma(2)=%.4f' % (model, s, 10**lP, lP, dens[0]))

# ---- 2. C_Z = lim prod_{p<L}(1+2/p) / ln^2 L = e^{2 gamma} prod_p (1+2/p)(1-1/p)^2
lt = np.sum(np.log1p(2 / P) + 2 * np.log1p(-1 / P))
lt += -3.0 / (PMAX * np.log(PMAX))     # remainder: log term ~ -3/p^2
CZ = np.exp(2 * EG + lt)
print('C_Z = %.6f' % CZ)
# finite check: prod_{p<1e7}(1+2/p)/ln^2(1e7)
print('   check prod_{p<1e7}(1+2/p)/ln^2(1e7) = %.6f' % (np.exp(np.sum(np.log1p(2 / P))) / np.log(PMAX)**2))

# ---- 3. kappa = E F(A - B), A, B iid with density e^{-gamma} rho_Dickman
h = 1e-3; xmax = 14.0
x = np.arange(0, xmax + h / 2, h); n = len(x); m = int(round(1 / h))
rho = np.ones(n)
for i in range(m + 1, n):   # rho' (x) = -rho(x-1)/x, trapezoid
    rho[i] = rho[i - 1] - 0.5 * h * (rho[i - m] / x[i] + rho[i - 1 - m] / x[i - 1])
dA = np.exp(-EG) * rho
print('Dickman check rho(2)=%.8f (1-ln2=%.8f), rho(3)=%.8f (0.04860839), mass=%.8f'
      % (rho[2 * m], 1 - np.log(2), rho[3 * m], np.trapezoid(dA, x)))
# density of D = A - B on grid (convolution), D >= 0 half by symmetry
dD = np.correlate(dA, dA, mode='full') * h           # lags -(n-1)..(n-1)
lag = h * np.arange(-(n - 1), n)
ax = np.abs(lag)
with np.errstate(divide='ignore', invalid='ignore'):
    Fopp = np.where(ax > 0, np.log1p(ax) / ax, 1.0)
    Fsame = np.where(ax >= 2, np.log(np.maximum(ax - 1, 1e-300)) / ax, 0.0)
mass = np.trapezoid(dD, lag)
kopp = np.trapezoid(dD * Fopp, lag) / mass
ksame = np.trapezoid(dD * Fsame, lag) / mass
print('kappa: opposite-frame %.5f, same-side %.5f, total kappa = %.5f  (mass %.6f, P(|X|>=2)=%.4f)'
      % (kopp, ksame, kopp + ksame, mass, np.trapezoid(dD * (ax >= 2), lag) / mass))
kappa = kopp + ksame

# ---- 4. growth law and first-solution scale (log10 f from run_main / results.log)
for name, lf in (('set (Richardson, both methods)', -88.41759),):
    f = 10**lf
    for lab, k in (('Model A (kappa=1)', 1.0), ('full log-size model', kappa)):
        c = 2 * k * f * CZ
        lnY = 1 / c
        print('%s, %s: E(Y) = %.4e * ln Y ; ln Y* = %.4e ; Y* = 10^(10^%.3f)' % (name, lab, c, lnY, np.log10(lnY / np.log(10))))
fB = 10**-87.73821
lnX = 1 / (fB * 0.3721)
print('Bonfioli normalisation, E(X)=f_B*0.3721*ln X: f_B=%.4e, X* = 10^(10^%.3f) = 10^(%.2e)' % (fB, np.log10(lnX / np.log(10)), lnX / np.log(10)))
print('  his value with f(1) ~ P(B)=2.74e-90: X* = 10^(%.2e)' % (1 / (2.74e-90 * 0.3721) / np.log(10)))
