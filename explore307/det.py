import gmpy2, subprocess, math, itertools, sys, time, json
from gmpy2 import mpz
from sympy import primerange
_P = list(primerange(2, 2_000_000))
def _mk(lo, hi):
    out = []
    for i in range(lo, min(hi, len(_P)), 128):
        ch = _P[i:min(i + 128, hi, len(_P))]
        pr = mpz(1)
        for p in ch:
            pr *= p
        out.append((ch, pr))
    return out
CH1 = _mk(0, 303)          # primes < 2000
CH2 = _mk(303, len(_P))
stats = dict(tail_reject=0, det_calls=0, b_notsqfree=0, mod_reject=0, resolved=0, unresolved=0)

def _gp_factor(c):
    out = subprocess.run(['gp', '-q'], input='v=factor(%d);for(i=1,#v~,print(v[i,1]," ",v[i,2]))\n' % c,
                         capture_output=True, text=True, timeout=60).stdout
    return [tuple(map(int, l.split())) for l in out.split('\n') if l.strip()]

def peel(n, chunks, found):
    """divide out primes of n found in chunks; ok=False if a prime divides twice."""
    for ch, pr in chunks:
        if n == 1:
            break
        g = gmpy2.gcd(n, pr)
        if g == 1:
            continue
        for p in ch:
            if g % p == 0:
                n //= p
                if n % p == 0:
                    return n, False
                found.append(p)
    return n, True

def tail_reject(a, b, found, c, ylo, signed):
    # remaining prime factors of c are all >= ylo, at most log2(c)/log2(ylo) of them: contribute < nmax/ylo to sum 1/q
    nmax = c.bit_length() / math.log2(ylo)
    ctx = gmpy2.get_context()
    x = gmpy2.mpfr(a) / gmpy2.mpfr(b)
    for r in found:
        x -= gmpy2.mpfr(1) / r if True else 0   # signed case: signs unknown -> be lenient
    if signed:
        return abs(x) > 1e9 and False
    return abs(x) > nmax / ylo + 1e-9

def determine_Q(a, b, signed=False):
    """Find a set Q of primes (with signs if signed) with sum eps/q == a/b (lowest terms, b>0), else None.
    Uses: reduced denominator of a sum over distinct primes is exactly their product, so Q = primes of b, b squarefree,
    and for each q: a == eps*(b/q) mod q."""
    stats['det_calls'] += 1
    a = mpz(a); b = mpz(b)
    if a == 0 or b == 1:
        return None
    found = []
    c, ok = peel(b, CH1, found)
    if not ok:
        stats['b_notsqfree'] += 1
        return None
    def modtest(r):
        if r == 2:
            return True
        t = (b // r) % r
        x = (a * gmpy2.invert(t, r)) % r
        return (x == 1 or x == r - 1) if signed else (x == 1)
    for r in found:
        if not modtest(r):
            stats['mod_reject'] += 1
            return None
    if c > 1 and tail_reject(a, b, found, c, 2000, signed):
        stats['tail_reject'] += 1
        return None
    if c > 1:
        c2, ok = peel(c, CH2, found)
        if not ok:
            stats['b_notsqfree'] += 1
            return None
        for r in found:
            if not modtest(r):
                stats['mod_reject'] += 1
                return None
        c = c2
        if c > 1 and tail_reject(a, b, found, c, 2_000_000, signed):
            stats['tail_reject'] += 1
            return None
        if c > 1:
            if gmpy2.is_prime(c):
                found.append(c)
                if not modtest(c):
                    stats['mod_reject'] += 1
                    return None
            else:
                if gmpy2.is_square(c):
                    stats['b_notsqfree'] += 1
                    return None
                if c.bit_length() <= 200:
                    for p, e in _gp_factor(c):
                        if e > 1:
                            stats['b_notsqfree'] += 1
                            return None
                        found.append(p)
                    if not all(modtest(r) for r in found):
                        stats['mod_reject'] += 1
                        return None
                else:
                    stats['unresolved'] += 1
                    return None
    stats['resolved'] += 1
    if not signed:
        if sum(b // q for q in found) == a:
            return [(int(q), 1) for q in found]
        return None
    eps = {}
    for r in found:
        if r == 2:
            continue
        x = (a * gmpy2.invert((b // r) % r, r)) % r
        eps[r] = 1 if x == 1 else -1
    opts = [(1, -1) if r == 2 else (eps[r],) for r in found]
    for sg in itertools.product(*opts):
        if sum(s * (b // q) for s, q in zip(sg, found)) == a:
            return [(int(q), int(s)) for q, s in zip(found, sg)]
    return None

def subset_numerators(primes, signed=False):
    """list of (mask, s): s = sum of +-L/p over the subset, L = prod(primes). bit i = +, bit i+16 = -."""
    L = mpz(1)
    for p in primes:
        L *= p
    terms = [L // p for p in primes]
    sums = [(0, mpz(0))]
    for i, t in enumerate(terms):
        if signed:
            sums = sums + [(m | (1 << i), s + t) for m, s in sums] + [(m | (1 << (i + 16)), s - t) for m, s in sums]
        else:
            sums = sums + [(m | (1 << i), s + t) for m, s in sums]
    return L, sums
