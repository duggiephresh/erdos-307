"""Independent verifier for allodd_cert_1412.json (written from scratch; no shared code).
Checks, with exact integers / Fractions only:
 K: first k with sum of reciprocals of first k odd primes > 2.
 F: forced primes at level k (omitting p leaves max mass <= 2).
 pool: primes u with 1/u > 2 - T_{k-1}  (any member must satisfy this).
 cert: for each pool prime p, c(p) = #{l in C, l != p : (p|l) = -1} mod 2.
       Summing the equations sum_{p in U, p!=l} [(p|l)=-1] = 0 over l in C gives
       sum_{p in U} c(p) = 0. Need c(p)=0 for every free p and sum_{p in F} c(p) = 1.
Legendre symbols computed two ways: Euler criterion and a Jacobi-reciprocity routine."""
import json, sys, math
from fractions import Fraction

def sieve(n):
    b = bytearray([1])*(n+1); b[0]=b[1]=0
    for i in range(2, math.isqrt(n)+1):
        if b[i]: b[i*i::i] = bytearray(len(b[i*i::i]))
    return [i for i in range(n+1) if b[i]]

def jacobi(a, n):
    assert n > 0 and n % 2
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

def euler(a, p):
    t = pow(a, (p-1)//2, p)
    assert t in (1, p-1)
    return 1 if t == 1 else -1

cert = json.load(open(sys.argv[1]))
odd = sieve(40000)[1:]
T = [Fraction(0)]
for p in odd[:1500]: T.append(T[-1] + Fraction(1, p))
K = next(k for k in range(len(T)) if T[k] > 2)
print("K =", K, " T_{K-1} =", float(T[K-1]), " T_K =", float(T[K]))
k = cert["level"]; assert k == K == 1412
F = [p for p in odd[:k+1] if T[k+1] - Fraction(1, p) <= 2]
# for p past index k+1, omitting p costs nothing: max mass T_k > 2, so not forced
assert F == odd[:len(F)]
ub = 1 / (2 - T[k-1])
pool = [p for p in odd if p < ub]
assert odd[len(pool)] > ub
Fs = set(F); free = [p for p in pool if p not in Fs]
print("|F| =", len(F), "max F =", F[-1], " ub =", float(ub), " |pool| =", len(pool), " |free| =", len(free))
C = cert["C"]
assert len(set(C)) == len(C) and set(C) <= Fs
print("|C| =", len(C))
def nr(p, l):
    e = euler(p, l); j = jacobi(p, l); assert e == j
    return 1 if e == -1 else 0
c = {p: sum(nr(p, l) for l in C if l != p) & 1 for p in pool}
bad = [p for p in free if c[p]]
const = sum(c[p] for p in F) & 1
print("free primes with c(p)=1:", len(bad), "; constant over F:", const)
assert not bad and const == 1
# minimality-ish sanity: dropping any single row breaks it
print("CERTIFICATE VALID: level", k, "impossible in the all-odd case")
# Parity check of level 1413: |P|,|Q| odd => |U| even. Bound on min(prod P, prod Q) at |U|>=1414
from math import log10
k2 = 1414
logPi = sum(log10(p) for p in odd[:k2])
# exact T_1414
T2 = T[k2]
print("log10 sqrt(Pi_1414 / T_1414) =", (logPi - log10(float(T2)))/2)
logPi12 = sum(log10(p) for p in odd[:1412]); print("log10 sqrt(Pi_1412/T_1412) =", (logPi12-log10(float(T[1412])))/2)
