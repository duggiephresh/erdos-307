import math, random, subprocess, sys
from fractions import Fraction
import gmpy2
from gmpy2 import mpz
from sympy import primerange, isprime, factorint

SM = list(primerange(2, 2_000_000))   # trial-division range y
YLIM = 2_000_000
_chunks = []
for i in range(0, len(SM), 256):
    ch = SM[i:i+256]
    pr = mpz(1)
    for p in ch: pr *= p
    _chunks.append((ch, pr))

def sigma(P):
    """exact (A, M): sum 1/p = A/M, M = prod P (distinct primes => gcd(A,M)=1)."""
    M = mpz(1)
    for p in P: M *= p
    A = sum(M // p for p in P)
    return A, M

def smooth_part(n):
    """trial-divide n by all primes < YLIM. returns (dict p->e, cofactor)."""
    n = mpz(n); f = {}
    for ch, pr in _chunks:
        if n == 1: break
        g = gmpy2.gcd(n, pr)
        if g == 1: continue
        for p in ch:
            if g % p == 0:
                e = 0
                while n % p == 0: n //= p; e += 1
                f[p] = e
    return f, n

def full_factor(n, tlimit=20):
    """(dict, status) status 'full' | 'partial'."""
    f, c = smooth_part(n)
    if c == 1: return f, 'full'
    if gmpy2.is_prime(c): f[int(c)] = 1; return f, 'full'
    if gmpy2.is_square(c):
        r = gmpy2.isqrt(c); f[int(r)] = 2; return f, 'full' if gmpy2.is_prime(r) else 'partial'
    if c.bit_length() <= 190:
        try:
            out = subprocess.run(['gp','-q','--default','parisizemax=1G'], input='print(factor(%d))\n' % c,
                                 capture_output=True, text=True, timeout=tlimit).stdout
            M = eval(out.strip().replace(' ', '').replace(';', ',').replace('[', '(').replace(']', ')')
                     .replace('\n', '').replace('),(', '),(').replace('Mat(', '(')) if False else None
            out2 = subprocess.run(['gp','-q'], input='v=factor(%d);for(i=1,#v~,print(v[i,1]," ",v[i,2]))\n' % c,
                                  capture_output=True, text=True, timeout=tlimit).stdout
            for line in out2.split('\n'):
                if line.strip():
                    a, b = line.split(); f[int(a)] = f.get(int(a), 0) + int(b)
            return f, 'full'
        except Exception:
            pass
    f['cof'] = c
    return f, 'partial'

def sigma_frac(Q):
    return sum(Fraction(1, int(q)) for q in Q)
