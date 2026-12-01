"""61 distinct products pq of primes p < q <= 41 with sum of 1/(pq) equal to 1.

This is a counterexample to the earlier statement that no such set exists with all primes <= 41.
The earlier search (desc.py) applied its divisibility test at each prime M only to partners
smaller than M, leaving out the partners larger than M that were chosen earlier, so it pruned
valid branches. Exact check with Fractions.
"""
from fractions import Fraction

EDGES = [
    (2, 3), (2, 5), (3, 5), (2, 7), (3, 7), (5, 7), (2, 11), (3, 11), (5, 11), (7, 11),
    (2, 13), (3, 13), (7, 13), (11, 13), (2, 17), (3, 17), (5, 17), (13, 17),
    (2, 19), (5, 19), (7, 19), (11, 19), (13, 19), (2, 23), (3, 23), (7, 23), (13, 23), (17, 23),
    (2, 29), (3, 29), (5, 29), (13, 29), (19, 29), (23, 29),
    (2, 31), (3, 31), (5, 31), (7, 31), (11, 31), (17, 31), (19, 31), (29, 31),
    (2, 37), (3, 37), (5, 37), (7, 37), (11, 37), (17, 37), (19, 37), (29, 37), (31, 37),
    (2, 41), (3, 41), (5, 41), (7, 41), (11, 41), (13, 41), (17, 41), (19, 41), (31, 41), (37, 41),
]


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


assert len(EDGES) == 61 and len(set(EDGES)) == 61
assert all(is_prime(p) and is_prime(q) and p < q <= 41 for p, q in EDGES)
total = sum(Fraction(1, p * q) for p, q in EDGES)
assert total == 1, total
print("61 distinct products pq, primes p < q <= 41, sum of 1/(pq) =", total)
