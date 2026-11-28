"""Tabulate theta.raw against the bounds. Columns: X z y Theta Phi.
A = X*W(z), W(z) = prod_{p<=z}(1-1/p)   (the rough-number bound Phi(X,z) << X/log z used in LOG_POWERS.md)
B = A*rho(u), u = log X/log y            (a Dickman-shaped target, for comparison only)"""
import math, sys

def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]

P = primes_upto(10000)
def W(z): return math.prod(1 - 1 / p for p in P if p <= z)

# Dickman rho on a grid: rho(u)=1 (u<=1), u rho'(u) = -rho(u-1)
H = 1e-4; G = int(10 / H) + 2
rho = [1.0] * G
for i in range(int(1 / H) + 1, G):
    u = i * H
    rho[i] = rho[i - 1] - H * rho[i - 1 - int(1 / H)] / (u - H / 2)
def R(u): return 1.0 if u <= 1 else rho[min(int(u / H), G - 1)]

rows = [l.split() for l in open(sys.argv[1])]
print(f"{'X':>9} {'z':>6} {'y':>8} {'Theta':>10} {'Th/A':>6} {'Phi/A':>6} {'u':>5} {'Th/B':>6}")
for X, z, y, th, ph in rows:
    X, z, y, th, ph = int(X), float(z), float(y), int(th), int(ph)
    A = X * W(z); u = math.log(X) / math.log(y)
    print(f"{X:>9} {z:>6.0f} {y:>8.0e} {th:>10} {th/A:6.3f} {ph/A:6.3f} {u:5.2f} {th/(A*R(u)):6.3f}")
