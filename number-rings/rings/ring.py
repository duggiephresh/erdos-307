# Generic imaginary quadratic ring O = Z[theta], theta^2 = t*theta - n.  Exact integer arithmetic.
# Elements are tuples (a,b) = a + b*theta.  Exact rationals in K as (num_elem, den_int).
from math import gcd, isqrt
from sympy import factorint, sqrt_mod, isprime

RINGS = {  # name: (t, n)
    'i': (0, 1), 'w': (-1, 1), 'm2': (0, 2), 'd7': (1, 2), 'd11': (1, 3),
    'd19': (1, 5), 'd43': (1, 11), 'd67': (1, 17), 'd163': (1, 41)}


class Ring:
    def __init__(self, name):
        self.name = name
        self.t, self.n = RINGS[name]
        self.units = [x for x in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)]
                      if self.N(x) == 1]

    def mul(self, x, y):
        a, b = x; c, d = y
        return (a * c - self.n * b * d, a * d + b * c + self.t * b * d)

    def add(self, x, y): return (x[0] + y[0], x[1] + y[1])
    def sub(self, x, y): return (x[0] - y[0], x[1] - y[1])
    def neg(self, x): return (-x[0], -x[1])
    def conj(self, x): return (x[0] + self.t * x[1], -x[1])
    def N(self, x): return x[0] * x[0] + self.t * x[0] * x[1] + self.n * x[1] * x[1]

    def divexact(self, x, y):
        """x/y if y | x in O, else None"""
        c = self.mul(x, self.conj(y)); m = self.N(y)
        if c[0] % m or c[1] % m: return None
        return (c[0] // m, c[1] // m)

    def divides(self, y, x): return self.divexact(x, y) is not None

    def prod(self, xs):
        r = (1, 0)
        for x in xs: r = self.mul(r, x)
        return r

    def assoc(self, x, y): return any(self.mul(x, u) == y for u in self.units)

    def canon(self, x):
        return max(self.mul(x, u) for u in self.units)

    # --- exact field arithmetic: (elem, positive int den), normalised
    def fr(self, num, den=1):
        if den < 0: num, den = self.neg(num), -den
        g = gcd(gcd(num[0], num[1]), den)
        return ((num[0] // g, num[1] // g), den // g)

    def fadd(self, x, y): return self.fr(self.add(self.mul(x[0], (y[1], 0)), self.mul(y[0], (x[1], 0))), x[1] * y[1])
    def fmul(self, x, y): return self.fr(self.mul(x[0], y[0]), x[1] * y[1])
    def finv(self, x):  # 1/(a/d) = d*conj(a)/N(a)
        return self.fr(self.mul((x[1], 0), self.conj(x[0])), self.N(x[0]))
    def recip(self, x): return self.finv(((x[0], x[1]), 1))
    def rsum(self, xs):
        s = ((0, 0), 1)
        for x in xs: s = self.fadd(s, self.recip(x))
        return s

    # --- primes
    def prime_above(self, p):
        """a prime element of norm p (split/ramified), or None if p inert"""
        disc = self.t * self.t - 4 * self.n
        # theta root mod p of x^2 - t x + n
        roots = [r for r in range(p)] if p < 50 else None
        if roots is not None:
            rs = [r for r in roots if (r * r - self.t * r + self.n) % p == 0]
        else:
            s = sqrt_mod(disc % p, p, all_roots=False)
            if s is None: return None
            inv2 = pow(2, -1, p)
            rs = [((self.t + s) * inv2) % p]
        if not rs: return None
        r = rs[0]
        # lattice {a + b theta : a + b r = 0 mod p}: basis v1=(p,0), v2=(-r,1); Gauss-reduce wrt N
        v1, v2 = (p, 0), (-r, 1)
        B = lambda x, y: (2 * x[0] * y[0] + self.t * (x[0] * y[1] + x[1] * y[0]) + 2 * self.n * x[1] * y[1])
        while True:
            if self.N(v1) > self.N(v2): v1, v2 = v2, v1
            m = round(B(v1, v2) / (2 * self.N(v1)))
            # exact rounding
            num, den = B(v1, v2), 2 * self.N(v1)
            m = (2 * num + den) // (2 * den)
            if m == 0: break
            v2 = (v2[0] - m * v1[0], v2[1] - m * v1[1])
            if self.N(v2) >= self.N(v1): break
        for v in (v1, v2):
            if self.N(v) == p: return v
        raise RuntimeError('reduction failed %d' % p)

    def isprime_elem(self, x):
        Nx = self.N(x)
        if Nx < 2: return False
        if isprime(Nx): return True
        r = isqrt(Nx)
        if r * r == Nx and isprime(r) and self.prime_above(r) is None:
            return any(self.mul((r, 0), u) == x for u in self.units)
        return False

    def factor(self, x):
        """dict canon_prime -> exponent, plus unit"""
        out = {}
        for p, e in factorint(self.N(x)).items():
            pi = self.prime_above(p)
            cands = [(p, 0)] if pi is None else ([pi] if self.assoc(pi, self.conj(pi)) else [pi, self.conj(pi)])
            for c in cands:
                while True:
                    y = self.divexact(x, c)
                    if y is None: break
                    x = y; k = self.canon(c); out[k] = out.get(k, 0) + 1
        assert self.N(x) == 1, x
        return out, x

    def primes_upto(self, B):
        ps = []
        R = isqrt(4 * B) + 3
        seen = set()
        for a in range(-R, R + 1):
            for b in range(-R, R + 1):
                x = (a, b)
                if 2 <= self.N(x) <= B and self.isprime_elem(x):
                    c = self.canon(x)
                    if c not in seen: seen.add(c); ps.append(c)
        ps.sort(key=lambda x: (self.N(x), x))
        return ps

    def show(self, x):
        a, b = x
        th = {'i': 'i', 'w': 'w', 'm2': 's'}.get(self.name, 'th')
        return '%d%+d%s' % (a, b, th)


def check(R, P, Q):
    """exact: P,Q pairwise non-associate primes, disjoint, product of reciprocal sums == 1"""
    allp = list(P) + list(Q)
    for x in allp: assert R.isprime_elem(x), x
    for i in range(len(allp)):
        for j in range(i + 1, len(allp)):
            if R.assoc(allp[i], allp[j]): return False
    return R.fmul(R.rsum(P), R.rsum(Q)) == ((1, 0), 1)
