"""Exact check of every LEAF printed by maxprime.c: mass > 2 (exact) and N'-2N, N'+2N squares.
Also re-checks the Legendre conditions independently. Prints survivors (expected: none)."""
import sys
from math import isqrt
from sympy import legendre_symbol
n = surv = 0; done = []
for fn in sys.argv[1:]:
    for line in open(fn):
        if line.startswith("DONE"): done.append(line.strip()); continue
        if not line.startswith("LEAF"): continue
        U = list(map(int, line.split()[1:])); n += 1
        N = 1
        for p in U: N *= p
        Np = sum(N // p for p in U)
        assert all(legendre_symbol((N // l) % l, l) == 1 for l in U if l > 2)
        if Np <= 2 * N: continue
        a, b = Np - 2 * N, Np + 2 * N
        if isqrt(a) ** 2 == a and isqrt(b) ** 2 == b:
            surv += 1; print("SURVIVOR", U)
print(f"leaves {n}, survivors {surv}; runs complete: {len(done)}"); [print(d) for d in done]
