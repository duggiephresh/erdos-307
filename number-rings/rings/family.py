# One-parameter polynomial families extending a base solution (d = unit in (z-w)(z+w) = T).
# mu = mu0 * x  (x a rational integer); elements are pairs of polynomials in x.
import sys
from sympy import symbols, expand, Poly, factor_list, gcd as sgcd, Rational, isprime
from ring import Ring, check
from extend import base_data
x = symbols('x')

def run(name, P0, Q0, mu0, delta, X, res_mod=8, mu1=(0, 0), dmode='unit'):
    R = Ring(name); t, n = R.t, R.n
    M = lambda a, b: (expand(a[0]*b[0] - n*a[1]*b[1]), expand(a[0]*b[1] + a[1]*b[0] + t*a[1]*b[1]))
    A = lambda a, b: (expand(a[0]+b[0]), expand(a[1]+b[1]))
    S = lambda a, b: (expand(a[0]-b[0]), expand(a[1]-b[1]))
    sc = lambda c, a: (expand(c*a[0]), expand(c*a[1]))
    cP, cQ, eps0 = base_data(R, P0, Q0)
    eta = next(u for u in R.units if R.mul(R.mul(eps0, eps0), u) == (-1, 0))
    mu = (mu1[0] + mu0[0]*x, mu1[1] + mu0[1]*x)
    cP2, cQ2 = R.mul(cP, cP), R.mul(cQ, cQ)
    T = A(S(M(R.mul(R.mul(eta, eta), R.mul(cP2, cP2)), M(mu, mu)), M(R.mul(cQ2, cQ2), M(mu, mu))),
          M(R.mul((4, 0), R.prod([eps0, eta, cP, cQ])), mu))
    dinv = R.conj(delta)
    if dmode == 'unit':
        dv = delta; e = M(T, dinv)
    else:  # d = delta*mu, e = T/d is linear in mu
        dv = M(delta, mu)
        lin = A(M(S(R.mul(R.mul(eta, eta), R.mul(cP2, cP2)), R.mul(cQ2, cQ2)), mu), R.mul((4, 0), R.prod([eps0, eta, cP, cQ])))
        e = M(lin, dinv)
    w = sc(Rational(1, 2), S(e, dv)); z = sc(Rational(1, 2), A(e, dv))
    f1 = sc(Rational(1, 2), A(w, M(cQ2, mu))); f2 = S(M(cQ2, mu), f1)
    s = M(R.mul(eta, cP2), mu)
    g1 = sc(Rational(1, 2), A(s, z)); g2 = sc(Rational(1, 2), S(s, z))
    new = [f1, f2, g1, g2]
    # residue classes of x giving integral elements
    good = [r for r in range(res_mod) if all(v.subs(x, r).is_integer for el in new for v in el)]
    print('ring', name, 'mu = mu1 + mu0*x', mu1, mu0, 'delta', delta, 'integral x mod %d:' % res_mod, good)
    if not good: return
    Ns = []
    for el in new:
        Nx = expand(el[0]**2 + t*el[0]*el[1] + n*el[1]**2)
        Ns.append(Nx)
        print('  elem', el, '\n   norm', factor_list(Nx))
    hits = []
    for xv in range(-X, X+1):
        if xv % res_mod not in good or xv == 0: continue
        els = [(int(el[0].subs(x, xv)), int(el[1].subs(x, xv))) for el in new]
        if all(R.isprime_elem(v) for v in els):
            P, Q = P0 + els[:2], Q0 + els[2:]
            ok = check(R, P, Q)
            hits.append((xv, ok))
    print('  x in [-%d,%d]: all-prime & verified:' % (X, X), hits)
    return new

if __name__ == '__main__':
    bases = {'w': ([(-2, -3), (-3, -2), (1, -3)], [(1, 2), (0, 2), (4, 7)]),
             'i': ([(0, -3), (1, -2), (2, -1), (6, 5)], [(1, 1), (2, 7), (6, 11)])}
    name = sys.argv[1]; X = int(sys.argv[2])
    R = Ring(name)
    for mu0 in [(1, 0), (0, 1), (1, 1)]:
        for delta in R.units:
            run(name, *bases[name], mu0, delta, X)
