"""Shared arithmetic for the #307 toolkit (Python 3.8+, standard library; gmpy2 used if installed).

Notation (as in anatomy/NOTE-4.md): for a finite set S of pairwise-coprime integers > 1,
M(S) = prod S and A(S) = sum_{s in S} M(S)/s, so that sum_{s in S} 1/s = A(S)/M(S).
For a split (P, Q): M = M(P), A = A(P), N = M(Q), B = A(Q), T = MN, T' = AN + BM (the arithmetic
derivative of T when P u Q is a set of primes), and the gap D = MN - AB.
"""
from math import gcd, isqrt, prod

try:  # optional speed-up and an independent primality routine
    import gmpy2  # noqa: F401
    HAVE_GMPY2 = True
except ImportError:  # pragma: no cover
    HAVE_GMPY2 = False

SMALL_PRIMES = [p for p in range(2, 1000) if all(p % d for d in range(2, isqrt(p) + 1))]


def MA(S):
    """Return (M(S), A(S))."""
    M = prod(S)
    return M, sum(M // s for s in S)


def frame(P, Q):
    """Return dict with M, A, N, B, T, Tp (= T'), D for the split (P, Q)."""
    M, A = MA(P)
    N, B = MA(Q)
    return dict(M=M, A=A, N=N, B=B, T=M * N, Tp=A * N + B * M, D=M * N - A * B)


def derivative_of_squarefree(S):
    """T' for T = prod S, S a set of distinct primes."""
    return MA(S)[1]


# ---------------------------------------------------------------- primality
_DET_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
_DET_LIMIT = 3317044064679887385961981  # Miller-Rabin with the 13 bases above is deterministic below this


def _strong_probable_prime(n, a):
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    x = pow(a, d, n)
    if x in (1, n - 1):
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False


def _jacobi(a, n):
    a %= n
    result = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def _strong_lucas(n):
    """Strong Lucas probable-prime test with Selfridge's parameters (method A)."""
    if isqrt(n) ** 2 == n:
        return False
    D = 5
    while True:
        j = _jacobi(D, n)
        if j == -1:
            break
        if j == 0 and abs(D) != n:
            return False
        D = -D - 2 if D > 0 else -D + 2
    P, Qp = 1, (1 - D) // 4
    d, s = n + 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # compute U_d, V_d, Q^d by binary method
    U, V, Qk = 0, 2, 1
    for bit in bin(d)[2:]:
        # doubling
        U, V = (U * V) % n, (V * V - 2 * Qk) % n
        Qk = Qk * Qk % n
        if bit == '1':
            U, V = (P * U + V), (D * U + P * V)
            U = (U * (n + 1) // 2) % n if U % 2 else (U // 2) % n
            V = (V * (n + 1) // 2) % n if V % 2 else (V // 2) % n
            Qk = Qk * Qp % n
    if U == 0 or V == 0:
        return True
    for _ in range(s - 1):
        V = (V * V - 2 * Qk) % n
        Qk = Qk * Qk % n
        if V == 0:
            return True
    return False


def primality(n):
    """Return 'prime', 'composite' or 'probable prime (BPSW)'.

    'prime' is a proof for n < 3.3e24 (deterministic Miller-Rabin) and for n with a small factor test.
    Above that bound the answer 'probable prime (BPSW)' is NOT a proof: confirm with a proving program
    (e.g. PARI/GP isprime) before relying on it.
    """
    if n < 2:
        return 'composite'
    for p in SMALL_PRIMES:
        if n == p:
            return 'prime'
        if n % p == 0:
            return 'composite'
    if n < 10 ** 6:
        return 'prime'
    if n < _DET_LIMIT:
        return 'prime' if all(_strong_probable_prime(n, a) for a in _DET_BASES) else 'composite'
    if not _strong_probable_prime(n, 2) or not _strong_lucas(n):
        return 'composite'
    if HAVE_GMPY2 and not gmpy2.is_bpsw_prp(n):  # independent cross-check
        raise AssertionError('primality routines disagree on %d' % n)
    return 'probable prime (BPSW)'


def is_probable_prime(n):
    return primality(n) != 'composite'


def legendre(a, p):
    """Legendre symbol (a/p) for an odd prime p."""
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def is_square(n):
    return n >= 0 and isqrt(n) ** 2 == n


def primes_up_to(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if sieve[i]]


def _selftest():
    # primality against trial division and known primes
    for n in range(2, 5000):
        assert (primality(n) == 'prime') == all(n % d for d in range(2, isqrt(n) + 1))
    for c in (561, 1105, 3215031751, 3825123056546413051, 318665857834031151167461):  # Carmichael / strong pseudoprimes
        assert primality(c) == 'composite', c
    assert primality(2 ** 89 - 1) == 'probable prime (BPSW)'
    assert primality(2 ** 89 + 1) == 'composite'
    assert primality(101585879582567) == 'prime' and primality(627920955477149) == 'prime'
    f = frame([2, 5, 13, 37691, 627920955477149], [3, 7, 11, 23, 43, 103, 101585879582567])
    assert 2 * f['A'] * f['B'] == f['M'] * f['N']  # the ratio-1/2 solution (C98)
    print('arith307 selftest: OK (gmpy2 %s)' % ('present' if HAVE_GMPY2 else 'absent'))


if __name__ == '__main__':
    _selftest()
