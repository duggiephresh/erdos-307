"""Independent re-check of allodd_cert_1412.json (different code path: sympy.legendre_symbol,
integer mass comparisons via cofactor sums, sets recomputed from scratch).

Claim checked: if 2 not in U, |U| = 1412, U a set of odd primes with sum 1/p > 2, and every
odd l in U has (prod(U)/l | l) = 1, contradiction. Proof shape:
  F  := odd primes p such that  sum_{first 1413 odd primes} 1/q - 1/p <= 2   (must lie in U)
  Pool := odd primes u with  sum_{first 1411 odd primes} 1/q + 1/u > 2       (contains U)
  For l in C (subset of F):  sum over p in U\\{l} of [p NR mod l] = 0 mod 2.
  Summing over l in C, the coefficient of every p in Pool\\F is even, and the F-part is odd.
"""
import json, sys
from sympy import primerange, legendre_symbol, prime
sys.set_int_max_str_digits(0)
cert = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "allodd_cert_1412.json"))
k = cert["level"]; C = cert["C"]
odd = list(primerange(3, 60000))

def mass_gt(primes, extra_num, extra_den, rhs):
    """decide sum_{p in primes} 1/p + extra_num/extra_den  vs rhs (integer), exact: returns sign."""
    N = 1
    for p in primes: N *= p
    S = sum(N // p for p in primes)
    lhs = S * extra_den + extra_num * N
    r = rhs * N * extra_den
    return (lhs > r) - (lhs < r)

first = odd[:k + 1]
N1 = 1
for p in first: N1 *= p
S1 = sum(N1 // p for p in first)          # sum_{first k+1} 1/q = S1/N1
F = [p for p in first if S1 - N1 // p <= 2 * N1]   # T_{k+1} - 1/p <= 2
base = odd[:k - 1]
Nb = 1
for p in base: Nb *= p
Sb = sum(Nb // p for p in base)
assert Sb < 2 * Nb
# u in pool iff Sb/Nb + 1/u > 2  iff  u < Nb/(2Nb - Sb)
den = 2 * Nb - Sb
pool = [u for u in odd if u * den < Nb]
assert odd[len(pool)] * den >= Nb and len(pool) < len(odd) - 10
Fs = set(F); free = [p for p in pool if p not in Fs]
assert set(C) <= Fs
coef = {p: 0 for p in pool}
for l in C:
    for p in pool:
        if p != l and legendre_symbol(p, l) == -1:
            coef[p] ^= 1
fpart = sum(coef[p] for p in F) % 2
assert all(coef[p] == 0 for p in free), "free coefficient odd"
assert fpart == 1
print(f"VERIFIED: level {k} all-odd impossible. |F|={len(F)} (max {F[-1]}), |pool|={len(pool)} (max {pool[-1]}), |C|={len(C)}")
