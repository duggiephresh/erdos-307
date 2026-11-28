# Numerical sanity check of the exponent optimisation (model only; NOT part of any proof).
# Savings in units of Lambda = sqrt(log x * loglog x). Member types: 'H' (a prime >= e^{M Lambda}) or level l.
# one-prime offer (not-H, top prime level l, cofactor 2P-smooth): 1/(2l) + max(0, min(w, E)), E = inf if beta<=l/2 else l-beta
# k-prime offer (k -> infinity; not-H, k-th prime level l):        1/(2l) + (w if beta < l else 0)
# H offer: w.   Count 1: member b, w = delta, beta = 2 delta + eps.  Count 2: member a, w = eps, beta = 2 eps + delta.
import numpy as np
g = np.arange(0.0, 2.0001, 0.005)
D, E = np.meshgrid(g, g, indexing='ij')
def offer(kind, l, w, beta):
    if l == 'H':
        return w
    if kind == 1:
        err = np.where(beta <= l/2, np.inf, l - beta)
        return 1/(2*l) + np.maximum(0, np.minimum(w, err))
    return 1/(2*l) + np.where(beta < l, w, 0.0)
levels = ['H'] + list(np.round(np.arange(0.30, 4.0001, 0.01), 4))
for kind in (1, 2):
    ob = {l: offer(kind, l, D, 2*D+E) for l in levels}
    oa = {l: offer(kind, l, E, 2*E+D) for l in levels}
    best = (9, None)
    for lb in levels:
        for la in levels:
            v = np.minimum(ob[lb], oa[la]).max()
            if v < best[0]:
                best = (v, (lb, la))
    print('kind', kind, 'game value %.4f' % best[0], 'worst pair (b,a) =', best[1])
print('targets: sqrt(3/8) = %.4f, 2/3 = %.4f, 1/sqrt6 (earlier constant) = %.4f' % (np.sqrt(3/8), 2/3, 1/np.sqrt(6)))
