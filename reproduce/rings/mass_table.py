"""Mass bound m(d) for #307 over the class-number-one rings O_d (claim C21 in CLAIMS.md).

Written for this repository (2026-11-28) from the statement in docs/CONJECTURES.md, section 4.

Lemma: since |1/pi| = N(pi)^(-1/2), a solution (P, Q) over O_d needs
    (sum_P N(pi)^(-1/2)) * (sum_Q N(rho)^(-1/2)) >= 1.
Primes are taken up to units (one element per prime ideal). m(d) is the least k such that
some split of the k primes of smallest norm into two non-empty sets reaches product >= 1;
any k-prime solution uses k primes whose weights are at most those of the k smallest, so a
solution needs at least m(d) primes. Exact arithmetic is not needed for the decision except
near ties; the script prints the margin so ties would be visible.
Usage: python3 mass_table.py
"""
from itertools import combinations
from math import sqrt

DS = [-1, -2, -3, -7, -11, -19, -43, -67, -163]


def primes_upto(n):
    s = [True] * (n + 1)
    s[0] = s[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = [False] * len(s[i * i::i])
    return [i for i in range(n + 1) if s[i]]


def disc(d):
    return d if d % 4 == 1 else 4 * d


def kron(D, p):
    """Kronecker symbol (D/p) for a prime p."""
    if p == 2:
        if D % 2 == 0:
            return 0
        return 1 if D % 8 in (1, 7) else -1
    r = pow(D % p, (p - 1) // 2, p)
    return 0 if D % p == 0 else (1 if r == 1 else -1)


def prime_norms(d, bound=400):
    """Norms of the prime ideals of O_d, with multiplicity, up to `bound` (norm)."""
    D = disc(d)
    out = []
    for p in primes_upto(bound):
        k = kron(D, p)
        if k == 1:
            out += [p, p]
        elif k == 0:
            out += [p]
        elif p * p <= bound:
            out += [p * p]
    return sorted(out)


def m_of(d):
    w = [1 / sqrt(n) for n in prime_norms(d)]
    for k in range(2, len(w) + 1):
        ws = w[:k]
        best = 0.0
        tot = sum(ws)
        idx = range(k)
        for r in range(1, k // 2 + 1):
            for A in combinations(idx, r):
                a = sum(ws[i] for i in A)
                best = max(best, a * (tot - a))
        if best >= 1:
            return k, best
    raise ValueError(d)


if __name__ == "__main__":
    print("d m(d) best_product")
    for d in DS:
        k, b = m_of(d)
        print(f"{d} {k} {b:.4f}")
