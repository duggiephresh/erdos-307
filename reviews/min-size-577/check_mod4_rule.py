"""Independent check of the mod-4 rule used by maxprime_v2 (c := #{odd p in U : p = 1 mod 4} = 2 mod 4
whenever 2 is in U and U is an Erdos #307 support).

Two necessary conditions, each proved in REVIEW.md:
  (i)  N' = A^2 + B^2 with A = 2A' (A' odd), B odd  =>  N' = 5 (mod 8).
       With N = 2M:  N' = M + 2*sum_{odd p} M/p, and M/p = M*p (mod 8), so N' = M*(1 + 2*sum p) (mod 8).
  (ii) product over odd l in U of (N/l | l) = +1, which by reciprocity is (-1)^(n3+n5) * (-1)^C(a,2) = +1.
This enumerates residue counts (n1,n3,n5,n7) over 0..7 (period 8 covers sums mod 8 and products mod 8)
and confirms that (i) and (ii) together force c = n1+n5 = 2 (mod 4) in every case.
Also: Sum_{3<=p<=571} 1/p < 2 exactly (T(U) > 2 is necessary), so 2 is in U for any support with max <= 571.
"""
from fractions import Fraction
from itertools import product

bad = 0
for n1, n3, n5, n7 in product(range(8), repeat=4):
    M = pow(3, n3, 8) * pow(5, n5, 8) * pow(7, n7, 8) % 8
    s = (n1 + 3 * n3 + 5 * n5 + 7 * n7) % 8
    Np = M * (1 + 2 * s) % 8
    a = n3 + n7
    recip = (n3 + n5 + a * (a - 1) // 2) % 2 == 0
    if Np == 5 and recip and (n1 + n5) % 4 != 2:
        bad += 1
        print("counterexample class", n1, n3, n5, n7)
print("mod-4 rule: residue classes violating c=2 mod 4 under (i)+(ii):", bad)

# cross-check (i) numerically on random small 'fake' U: N' mod 8 formula vs direct
import random
random.seed(1)
ps = [p for p in range(3, 400) if all(p % d for d in range(2, int(p ** .5) + 1))]
for _ in range(2000):
    U = random.sample(ps, random.randint(1, 12))
    M = 1
    for p in U:
        M *= p
    Np = M + 2 * sum(M // p for p in U)          # N' for N = 2M
    n = [sum(1 for p in U if p % 8 == r) for r in (1, 3, 5, 7)]
    Mm = pow(3, n[1], 8) * pow(5, n[2], 8) * pow(7, n[3], 8) % 8
    assert Np % 8 == Mm * (1 + 2 * (n[0] + 3 * n[1] + 5 * n[2] + 7 * n[3])) % 8
print("N' mod 8 formula: 2000 random checks OK")

ps571 = [p for p in range(3, 572) if all(p % d for d in range(2, int(p ** .5) + 1))]
S = sum(Fraction(1, p) for p in ps571)
print(f"odd primes <= 571: {len(ps571)}; sum 1/p = {float(S):.6f} (< 2: {S < 2})")
