"""Exact checks of the elementary inequalities in NOTE.md (illustration; the proofs are by hand).
Run from this folder: python3 -I -B checks.py > checks.out (stdlib only).
[1] Credit lemma: lambda_a + lambda_b >= zeta  =>  max of the two count credits >= zeta (random exact rationals).
[2] Thin row: (1/2 + c')/kappa + kappa >= 2 sqrt(1/2 + c') on a grid, and the min is attained at kappa = sqrt(1/2+c').
[3] Mutation controls: credit with only ONE count, and near-miss credit kappa/2, both fail to reach 2."""
from fractions import Fraction as Fr
import random, math
rng = random.Random(7)

def credit(lo, ls, z):  # count the member 'self' with modulus from 'other'
    return lo + max(Fr(0), min(ls, z - ls))

bad = 0; bad1 = 0
for _ in range(200000):
    z = Fr(rng.randint(1, 1000), 1000)
    la = Fr(rng.randint(0, 3000), 1000)
    lb = max(Fr(0), z - la + Fr(rng.randint(0, 500), 1000))
    if la + lb < z: continue
    best = max(credit(lb, la, z), credit(la, lb, z))
    if best < z: bad += 1
    if credit(lb, la, z) < z: bad1 += 1
print(f"[1] credit lemma violations: {bad} (control, single fixed count: {bad1} violations)")

for cp in (Fr(1, 4), Fr(2, 5), Fr(49, 100)):
    A = float(Fr(1, 2) + cp)
    m = min(A / (k / 1000) + k / 1000 for k in range(100, 5000))
    print(f"[2] c'={cp}: min_kappa (1/2+c')/kappa + kappa = {m:.6f}, 2 sqrt(1/2+c') = {2*math.sqrt(A):.6f}")
    m2 = min(A / (k / 1000) + k / 2000 for k in range(100, 5000))
    print(f"[3]   control with credit kappa/2: {m2:.6f} (= sqrt(2(1/2+c')) = {math.sqrt(2*A):.6f}, < 2)")
