"""Exact check of the small O_{-11} solution (claim C19 in CLAIMS.md).

Written for this repository (2026-11-28). theta = (1 + sqrt(-11))/2, theta^2 = theta - 3.
P = {theta, 1 + theta}, Q = {1 - theta, 2 - theta}. Checks, in exact rational arithmetic in
Q(sqrt(-11)): (1/theta + 1/(1+theta)) * (1/(1-theta) + 1/(2-theta)) = 1, the four norms are
the primes 3, 5, 3, 5 (so each element is prime), and the four elements are pairwise
non-associate (the only units are +1, -1).
Usage: python3 tiny_d11.py
"""
from fractions import Fraction as F

T, N = 1, 3  # theta^2 = T*theta - N


def el(a, b):  # a + b*theta as (x, y) meaning x + y*theta, rationals
    return (F(a), F(b))


def mul(u, v):
    a, b = u
    c, d = v
    # (a + b th)(c + d th) = ac + (ad + bc) th + bd th^2, th^2 = T th - N
    return (a * c - N * b * d, a * d + b * c + T * b * d)


def add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def norm(u):
    a, b = u
    return a * a + T * a * b + N * b * b


def conj(u):  # theta -> T - theta
    a, b = u
    return (a + T * b, -b)


def inv(u):
    n = norm(u)
    c = conj(u)
    return (c[0] / n, c[1] / n)


P = [el(0, 1), el(1, 1)]
Q = [el(1, -1), el(2, -1)]
sP = add(inv(P[0]), inv(P[1]))
sQ = add(inv(Q[0]), inv(Q[1]))
prod = mul(sP, sQ)
norms = [norm(x) for x in P + Q]
units = [el(1, 0), el(-1, 0)]
elems = P + Q
nonassoc = all(mul(u, x) != y for i, x in enumerate(elems) for y in elems[i + 1:] for u in units)
print("product =", prod, "equals 1:", prod == (1, 0))
print("norms =", [int(n) for n in norms])
print("pairwise non-associate:", nonassoc)
print("OK" if prod == (1, 0) and [int(n) for n in norms] == [3, 5, 3, 5] and nonassoc else "FAIL")
