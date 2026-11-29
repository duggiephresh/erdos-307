"""Exact check of the two X = 571 leaves (run571.out) (file argument, NOT stdin): mass, Legendre, mod-4 count, squares."""
import sys
from fractions import Fraction
from math import isqrt

for line in open(sys.argv[1]):
    if not line.startswith("LEAF"):
        continue
    U = list(map(int, line.split()[1:]))
    N = 1
    for p in U:
        N *= p
    Np = sum(N // p for p in U)
    T = sum(Fraction(1, p) for p in U)
    leg = all(pow((N // l) % l, (l - 1) // 2, l) == 1 for l in U if l > 2)
    c = sum(1 for p in U if p % 4 == 1)
    a, b = Np - 2 * N, Np + 2 * N
    sq = a >= 0 and isqrt(a) ** 2 == a and isqrt(b) ** 2 == b
    print(f"|U|={len(U)} max={max(U)} T-2={float(T - 2):.6e} Legendre={leg} c%4={c % 4} "
          f"N'-2N square={a >= 0 and isqrt(a)**2 == a} N'+2N square={isqrt(b)**2 == b} SOLUTION={sq}")
