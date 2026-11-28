# Exponent model of the five-term functions V1, Vk of two-cycles/FREE_WINDOWS.md, and a floating-point Lipschitz-grid lower bound.
# Units: S = sqrt(log x loglog x). No step of any proof uses this script; the exact certificate is certify.py.
# Run: python3 game2.py > game2.out
import numpy as np, math

# one-level members: b at level lam, a at level mu; A = 1/(2 lam), B = 1/(2 mu)
def V1(lam, mu):   # one-prime value of the pair
    A, B = 1/(2*lam), 1/(2*mu)
    lp = min((lam + 3*A + B)/4, (mu + A + 3*B)/4)
    return max(B, A + (lam - mu)/2, lp)
def Vk(lam, mu):   # k-prime value of the pair
    A, B = 1/(2*lam), 1/(2*mu)
    lp = min((lam + 2*A + B)/3, (mu + A + 2*B)/3)
    return max(B, A + (lam - mu), lp)

def golden(f, lo, hi, it=200):
    g = (math.sqrt(5) - 1)/2
    a, b = lo, hi
    c, d = b - g*(b - a), a + g*(b - a)
    for _ in range(it):
        if f(c) < f(d): b = d
        else: a = c
        c, d = b - g*(b - a), a + g*(b - a)
    return (a + b)/2

def inner_min(V, mu):  # min over lam >= mu of V(lam, mu): max(increasing, decreasing) -> golden on [mu, 20]
    lam = golden(lambda l: V(l, mu), mu, 20.0)
    return V(lam, mu), lam

for name, V in (('one-prime', V1), ('k-prime', Vk)):
    mu = golden(lambda m: inner_min(V, m)[0], 0.3, 5.0)
    val, lam = inner_min(V, mu)
    print('[A] %-9s value of V at its minimiser: %.10f at lam = %.8f, mu = %.8f' % (name, val, lam, mu))
    best = min((V(l, m), l, m) for l in np.arange(0.05, 12.0, 0.01) for m in np.arange(0.05, 12.0, 0.01) if l >= m)
    print('    grid check (step 0.01, box [0.05,12]^2): min %.6f at (%.2f, %.2f)' % best)

# L_lam <= 1 + 1/(2*0.36) < 2.39 and L_mu <= 1/(2*0.36) < 1.39 (FREE_WINDOWS.md section 6). A grid of step h in each coordinate
# (endpoints included) leaves every point within h/2 per coordinate of a grid point, so min V >= grid min - 3.78*h/2.
# Outside the box mu in [0.6,3], lam in [mu,12] both functions exceed 0.75 analytically (FREE_WINDOWS.md section 6).
def Varr(kind, lam, mu):
    A, B = 1/(2*lam), 1/(2*mu)
    if kind == 1:
        return np.maximum(np.maximum(B, A + (lam - mu)/2), np.minimum((lam + 3*A + B)/4, (mu + A + 3*B)/4))
    return np.maximum(np.maximum(B, A + (lam - mu)), np.minimum((lam + 2*A + B)/3, (mu + A + 2*B)/3))
LIP = 2.39 + 1.39
def gridmin(kind, l0, l1, m0, m1, h, exclude=None):
    best = (9, None, None)
    mus = np.arange(m0, m1 + h/2, h)
    lams = np.arange(l0, l1 + h/2, h)
    for i in range(0, len(mus), 400):
        M = mus[i:i+400][:, None]; Lm = lams[None, :]
        V = Varr(kind, np.maximum(Lm, M), M)          # lam < mu points replaced by lam = mu (still inside the domain)
        if exclude is not None:
            (lc, mc, r) = exclude
            V = np.where((np.abs(Lm - lc) < r) & (np.abs(M - mc) < r), 9.0, V)
        j = np.unravel_index(np.argmin(V), V.shape)
        if V[j] < best[0]: best = (float(V[j]), float(lams[j[1]]), float(mus[i + j[0]]))
    return best
for kind, (lstar, mstar) in ((1, (2.2000392308, 1.3132171540)), (2, (1.6118580189, 1.1458072361))):
    vstar = float(Varr(kind, np.array(lstar), np.array(mstar)))
    h1 = 4e-4; out = gridmin(kind, 0.6, 12.0, 0.6, 3.0, h1, exclude=(lstar, mstar, 0.05))
    h2 = 2e-5; inn = gridmin(kind, lstar - 0.06, lstar + 0.06, mstar - 0.06, mstar + 0.06, h2)
    print('[D] %s: V(point) = %.8f (upper bound for c*); outside the 0.05-box: min >= %.6f; inside: min >= %.7f'
          % ('one-prime' if kind == 1 else 'k-prime', vstar, out[0] - LIP*h1/2, inn[0] - LIP*h2/2))
    print('    => certified  %.6f <= c* <= %.8f' % (min(out[0] - LIP*h1/2, inn[0] - LIP*h2/2), vstar))

