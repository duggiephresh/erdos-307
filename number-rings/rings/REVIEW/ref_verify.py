# Independent referee check (does NOT import ring.py / extend.py / family.py).
# Element a + b*theta with theta^2 = t*theta - n  <->  (a + b t/2) + (b/2) sqrt(D),  D = t^2 - 4n.
from fractions import Fraction as F
from sympy import isprime, legendre_symbol
RING = {'i': (0, 1), 'w': (-1, 1), 'm2': (0, 2), 'd7': (1, 2), 'd11': (1, 3)}

class K:
    def __init__(s, name):
        s.t, s.n = RING[name]; s.D = s.t**2 - 4*s.n
        U = [(1,0),(-1,0)]
        if s.D == -4: U += [(0,1),(0,-1)]
        if s.D == -3: U += [(0,1),(0,-1),(1,1),(-1,-1)]
        s.units = [s.el(u) for u in U]
        for u in s.units: assert s.norm(u) == 1 and s.integral(s.inv(u))
    def el(s, ab): a, b = ab; return (F(a) + F(b*s.t, 2), F(b, 2))
    def mul(s, x, y): return (x[0]*y[0] + s.D*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
    def add(s, x, y): return (x[0]+y[0], x[1]+y[1])
    def norm(s, x): return x[0]**2 - s.D*x[1]**2
    def inv(s, x): N = s.norm(x); return (x[0]/N, -x[1]/N)
    def integral(s, x):  # in O_K: back to a + b theta with a,b in Z
        b = 2*x[1]; a = x[0] - b*s.t/2
        return a.denominator == 1 and b.denominator == 1
    def is_prime(s, x):
        N = s.norm(x); assert N.denominator == 1; N = int(N)
        if isprime(N): return True
        r = int(round(N**0.5))
        if r*r == N and isprime(r):
            inert = (s.D % 8 == 5) if r == 2 else (legendre_symbol(s.D % r, r) == -1 if s.D % r else False)
            return inert and any(s.mul((F(r),F(0)), u) == x for u in s.units)
        return False
    def assoc(s, x, y): return any(s.mul(x, u) == y for u in s.units)
    def rsum(s, xs):
        r = (F(0), F(0))
        for x in xs: r = s.add(r, s.inv(x))
        return r
    def prod(s, xs):
        r = (F(1), F(0))
        for x in xs: r = s.mul(r, x)
        return r

def full_check(name, P, Q, label):
    k = K(name); P = [k.el(p) for p in P]; Q = [k.el(q) for q in Q]; A = P + Q
    prime = all(k.is_prime(x) for x in A)
    nonassoc = all(not k.assoc(A[i], A[j]) for i in range(len(A)) for j in range(i+1, len(A)))
    one = k.mul(k.rsum(P), k.rsum(Q)) == (F(1), F(0))
    print('%-28s ring=%-4s |P|=%d |Q|=%d prime=%s nonassoc=%s product==1: %s' % (label, name, len(P), len(Q), prime, nonassoc, one))
    return prime and nonassoc and one

def t1_check(name, P0, Q0, P1, Q1, label):
    """check T1 relations on an explicit extension: n_P1 = cQ^2 mu, n_Q1 = eta cP^2 mu, unit equation"""
    k = K(name); E = lambda L: [k.el(x) for x in L]
    P0, Q0, P1, Q1 = E(P0), E(Q0), E(P1), E(Q1)
    cP, cQ, M1, N1 = k.prod(P0), k.prod(Q0), k.prod(P1), k.prod(Q1)
    nP0 = k.mul(k.rsum(P0), cP); eps0 = k.mul(nP0, k.inv(cQ))
    nP1 = k.mul(k.rsum(P1), M1); nQ1 = k.mul(k.rsum(Q1), N1)
    mu = k.mul(nP1, k.inv(k.mul(cQ, cQ))); eta = k.mul(nQ1, k.inv(k.mul(k.mul(cP, cP), mu)))
    ok = (eps0 in k.units and k.integral(mu) and eta in k.units)
    lhs = k.add(k.add(k.prod([eps0, eta, M1]), k.mul(k.inv(eps0), N1)), k.prod([eta, cP, cQ, mu]))
    kappa = k.prod([eps0, eps0, eta])
    print('   T1 relations %-14s eps0 unit, mu integral, eta unit: %s; unit equation == 0: %s; kappa=eps0^2 eta=%s' %
          (label, ok, lhs == (F(0), F(0)), kappa))

if __name__ == '__main__':
    ok = True
    ok &= full_check('m2', [(1,-1),(-1,-1),(5,0),(5,-3)], [(0,1),(3,1),(-3,16)], 'Z[sqrt-2] base')
    ok &= full_check('d7', [(0,1),(103,-88)], [(1,-1),(1,-2),(3,-2),(11,-4)], 'Z[(1+sqrt-7)/2] |P|=2')
    ok &= full_check('d11', [(0,1),(1,1),(-1,2),(2,3)], [(1,-1),(7,1),(1,-5)], 'Z[(1+sqrt-11)/2] base')
    ok &= full_check('w', [(-2,-3),(-3,-2),(1,-3)], [(1,2),(0,2),(4,7)], 'Z[w] base')
    ok &= full_check('i', [(0,-3),(1,-2),(2,-1),(6,5)], [(1,1),(2,7),(6,11)], 'Z[i] base')
    # extension instances (from ext_w.txt, ext_d11.txt, ext_m2.txt)
    W0 = ([(-2,-3),(-3,-2),(1,-3)], [(1,2),(0,2),(4,7)])
    for P1, Q1 in [([(-4537,-10906),(-35,5902)], [(-1502,5233),(-6289,-10525)]),
                   ([(3889,3307),(-8089,-10879)], [(2800,2967),(-11865,-12718)])]:
        ok &= full_check('w', W0[0]+P1, W0[1]+Q1, 'Z[w] extension'); t1_check('w', *W0, P1, Q1, 'Z[w]')
    D0 = ([(0,1),(1,1),(-1,2),(2,3)], [(1,-1),(7,1),(1,-5)])
    P1, Q1 = [(666797,-253732),(-193160,482869)], [(-343007,376459),(697625,-423286)]
    ok &= full_check('d11', D0[0]+P1, D0[1]+Q1, 'Z[(1+s-11)/2] extension'); t1_check('d11', *D0, P1, Q1, 'd11')
    M0 = ([(1,-1),(-1,-1),(5,0),(5,-3)], [(0,1),(3,1),(-3,16)])
    P1, Q1 = [(5996909,-3780222),(-5177993,3891186)], [(5827845,-3664001),(-5326995,4013651)]
    ok &= full_check('m2', M0[0]+P1, M0[1]+Q1, 'Z[sqrt-2] extension'); t1_check('m2', *M0, P1, Q1, 'm2')
    print('ALL EXAMPLES OK' if ok else 'SOME EXAMPLE FAILED')
