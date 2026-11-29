"""Exact check of the all-odd semiprime witnesses and the elementary mass floor (C79).
Each witness: a set of distinct products p*q of two distinct odd primes with sum of reciprocals exactly 1."""
import json, glob
from fractions import Fraction as F

def isp(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

for fn in sorted(glob.glob("witnesses/odd_*.json")):
    d = json.load(open(fn))
    E = [tuple(sorted(map(int, e))) for e in d["edges"]]
    ok = all(isp(a) and isp(b) and a != b and a % 2 and b % 2 for a, b in E) and len(set(E)) == len(E)
    s = sum(F(1, a * b) for a, b in E)
    V = sorted({x for e in E for x in e})
    print(f"{fn}: terms={len(E)} primes={len(V)} max_prime={max(V)} distinct_odd_semiprimes={ok} sum_is_1={s == 1}")

# Mass floor: if every prime is <= X, the sum is at most the sum over ALL pairs of odd primes <= X.
odd = [p for p in range(3, 400) if isp(p)]
def pair_mass(ps):
    s1 = sum(F(1, p) for p in ps); s2 = sum(F(1, p * p) for p in ps)
    return (s1 * s1 - s2) / 2
for X in (251, 257):
    ps = [p for p in odd if p <= X]
    m = pair_mass(ps)
    print(f"all pairs of odd primes <= {X}: {len(ps)} primes, mass {float(m):.8f} ({'< 1' if m < 1 else '>= 1'})")
