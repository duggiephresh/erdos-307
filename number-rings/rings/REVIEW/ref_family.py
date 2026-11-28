# Independent rebuild + certification of the conditional families (no project imports).
# Field elements: (u, v) = u + v*s, s = sqrt(D), u, v in Q[x] (sympy).
import sys, re
from sympy import symbols, expand, Rational, Poly, factor_list, primerange, isprime, gcd_list, simplify
from fractions import Fraction
sys.path.insert(0, '.')
from ref_verify import K, full_check
x, y = symbols('x y')

def build(name, P0, Q0, mu_el, delta_ab, dmode):
    k = K(name); D = k.D
    E = lambda ab: (Rational(ab[0]) + Rational(ab[1]*k.t, 2), Rational(ab[1], 2))
    mul = lambda a, b: (expand(a[0]*b[0] + D*a[1]*b[1]), expand(a[0]*b[1] + a[1]*b[0]))
    add = lambda a, b: (expand(a[0]+b[0]), expand(a[1]+b[1]))
    sub = lambda a, b: (expand(a[0]-b[0]), expand(a[1]-b[1]))
    half = lambda a: (expand(a[0]/2), expand(a[1]/2))
    def inv(a):  # constants only
        N = a[0]**2 - D*a[1]**2; return (a[0]/N, -a[1]/N)
    prod = lambda L: __import__('functools').reduce(mul, L, (Rational(1), Rational(0)))
    P0e, Q0e = [E(p) for p in P0], [E(q) for q in Q0]
    cP, cQ = prod(P0e), prod(Q0e)
    rs = lambda L: __import__('functools').reduce(add, [inv(z) for z in L], (Rational(0), Rational(0)))
    eps0 = mul(mul(rs(P0e), cP), inv(cQ))
    eta = (lambda e2: (-inv(e2)[0], -inv(e2)[1]))(mul(eps0, eps0))   # kappa = eps0^2 eta = -1
    mu = (expand(mu_el[0] + Rational(mu_el[1]*k.t, 2)), Rational(mu_el[1], 2))  # theta-coords -> field coords
    cP2, cQ2 = mul(cP, cP), mul(cQ, cQ)
    T = add(sub(mul(mul(mul(eta, eta), mul(cP2, cP2)), mul(mu, mu)), mul(mul(cQ2, cQ2), mul(mu, mu))),
            mul(prod([(Rational(4), 0), eps0, eta, cP, cQ]), mu))
    dl = E(delta_ab)
    d = dl if dmode == 'unit' else mul(dl, mu)
    # e = T/d : exact polynomial division (d = unit or delta*mu)
    dinv_const = inv(dl)
    if dmode == 'unit': e = mul(T, dinv_const)
    else:
        e = mul(add(mul(sub(mul(mul(eta, eta), mul(cP2, cP2)), mul(cQ2, cQ2)), mu), prod([(Rational(4), 0), eps0, eta, cP, cQ])), dinv_const)
        assert sub(mul(e, d), T) == (0, 0)
    w, z = half(sub(e, d)), half(add(e, d))
    f1 = half(add(w, mul(cQ2, mu))); f2 = sub(mul(cQ2, mu), f1)
    sg = mul(mul(eta, cP2), mu); g1 = half(add(sg, z)); g2 = half(sub(sg, z))
    new = [f1, f2, g1, g2]
    # symbolic identity: (sum_P 1/pi)(sum_Q 1/rho) == 1 identically in x  <=>  T1 relation (*) as polynomials
    M1, N1 = mul(f1, f2), mul(g1, g2); nP1, nQ1 = add(f1, f2), add(g1, g2)
    nP0 = mul(rs(P0e), cP); nQ0 = mul(rs(Q0e), cQ)
    # (nP0/cP + nP1/M1)(nQ0/cQ + nQ1/N1) - 1, cleared by cP cQ M1 N1:
    lhs = mul(add(mul(nP0, M1), mul(nP1, cP)), add(mul(nQ0, N1), mul(nQ1, cQ)))
    rhs = prod([cP, cQ, M1, N1])
    ident = sub(lhs, rhs) == (0, 0)
    return k, new, ident

def to_ab(k, el):  # (u,v) -> (a,b) in a + b theta
    b = expand(2*el[1]); a = expand(el[0] - b*k.t/2); return a, b

def certify(name, P0, Q0, mu_el, delta_ab, dmode, mod=8):
    k, new, ident = build(name, P0, Q0, mu_el, delta_ab, dmode)
    print('family', name, 'mu (theta-coords)=', mu_el, 'delta=', delta_ab, dmode, '| rational identity holds for all x:', ident)
    abs_ = [to_ab(k, el) for el in new]
    for nm, (a, b) in zip(['f1','f2','g1','g2'], abs_): print('  ', nm, '=', a, ' + (', b, ')*theta')
    cls = [r for r in range(mod) if all(Rational(c.subs(x, r)).q == 1 and Rational(c.subs(x, r+mod)).q == 1 for ab in abs_ for c in ab)]
    # integrality on a class: coefficients' denominators divide mod -> check polynomial in y integer-coefficient
    for r in cls:
        Ns = []
        for a, b in abs_:
            A = expand(a.subs(x, mod*y + r)); B = expand(b.subs(x, mod*y + r))
            assert all(Rational(c).q == 1 for c in Poly(A, y).all_coeffs() + Poly(B, y).all_coeffs()), 'not integral on class'
            Ns.append(Poly(expand(A*A + k.t*A*B + k.n*B*B), y))
        cont = [N.content() for N in Ns]
        irr = [all(m == 1 for _, m in factor_list(N.as_expr())[1]) and len(factor_list(N.as_expr())[1]) == 1 for N in Ns]
        lcpos = [N.LC() > 0 for N in Ns]
        distinct = len(set(tuple(N.all_coeffs()) for N in Ns)) == 4
        Fp = Ns[0]*Ns[1]*Ns[2]*Ns[3]; deg = Fp.degree()
        # p > deg can be a fixed divisor only if p | content(F) = prod contents
        small_fixed = [p for p in primerange(2, deg + 1) if all(Fp.eval(v) % p == 0 for v in range(p))]
        big_content = int(Fp.content())
        print('   class x=%d mod %d: norms deg %s, contents %s, irreducible/Q %s, LC>0 %s, distinct %s, fixed primes<=%d: %s, content(F)=%d'
              % (r, mod, [N.degree() for N in Ns], cont, irr, lcpos, distinct, deg, small_fixed, big_content))
    return k, abs_, cls

def instances(k, name, abs_, P0, Q0, xs):
    for xv in xs:
        els = [(int(a.subs(x, xv)), int(b.subs(x, xv))) for a, b in abs_]
        full_check(name, P0 + els[:2], Q0 + els[2:], '  instance x=%d' % xv)

if __name__ == '__main__':
    W0 = ([(-2,-3),(-3,-2),(1,-3)], [(1,2),(0,2),(4,7)])
    k, abs_, cls = certify('w', *W0, (x - 2, -2), (1, 1), 'unit')
    instances(k, 'w', abs_, *W0, [4321, 37849, -248297, 1009315])
    # a non-hit x in the class should still give product == 1 (with composite norms)
    kk = K('w'); xv = 3; els = [(int(a.subs(x, xv)), int(b.subs(x, xv))) for a, b in abs_]
    P = [kk.el(p) for p in W0[0] + els[:2]]; Q = [kk.el(q) for q in W0[1] + els[2:]]
    print('  x=3 (not all prime): product==1 as numbers:', kk.mul(kk.rsum(P), kk.rsum(Q)) == (Fraction(1), Fraction(0)),
          'norms prime:', [isprime(int(kk.norm(kk.el(e)))) for e in els])
    I0 = ([(0,-3),(1,-2),(2,-1),(6,5)], [(1,1),(2,7),(6,11)])
    k, abs_, cls = certify('i', *I0, (x - 2, -2), (0, 1), 'mu')
    instances(k, 'i', abs_, *I0, [-80790])
