"""All-odd case (2 not in P u Q): close the minimal level K=1412 by a GF(2) Legendre certificate.

Facts used (all elementary, see NOTES.md):
 (M) T(U) = sum_{p in U} 1/p > 2  (strict AM-GM; sigma_P != 1).
 (L) For every odd l in U:  (N/l | l) = +1, N = prod U   [N' = a^2+b^2 and N' = N/l mod l].
 (Par) |P|, |Q| odd => |U| even (Bonfioli Thm parity (ii)).
So |U| >= K=1412 (first k with T'_k > 2), and |U|=1413 is parity-excluded.
This script shows that |U| = 1412 is impossible: the forced primes F (which must lie in U)
give |F| linear equations over GF(2) in the free pool variables, and these are inconsistent.
It outputs an explicit certificate: a subset C of F whose rows sum to (0 mask, constant 1).
All mass comparisons are exact (Fraction).
"""
import sys, json
from fractions import Fraction
from sympy import primerange

def leg(a, p):  # Legendre symbol, p odd prime, p !| a
    r = pow(a % p, (p - 1) // 2, p)
    assert r in (1, p - 1)
    return 1 if r == 1 else -1

def main(level_check=None):
    ps = list(primerange(3, 40000))
    # exact prefix sums
    T = [Fraction(0)]
    for p in ps[:1500]:
        T.append(T[-1] + Fraction(1, p))
    K = next(k for k in range(len(T)) if T[k] > 2)
    k = level_check or K
    print("K =", K, "p_K(odd) =", ps[K - 1], "checking level", k)
    assert T[k - 1] < 2
    # forced: omitting p caps mass at T[k+1]-1/p  (p among first k+1) -> forced iff T[k+1]-1/p <= 2
    F = [p for p in ps[:k + 1] if T[k + 1] - Fraction(1, p) <= 2]
    # for p beyond position k+1 omission costs nothing, so F is an initial segment; check
    assert F == ps[:len(F)]
    # pool: u in U needs (sum of other k-1) + 1/u > 2, others <= T[k-1] if u beyond first k-1;
    # if u among first k-1 it is automatically small. so u < 1/(2-T[k-1])
    ub = 1 / (2 - T[k - 1])  # Fraction
    pool = [p for p in ps if p < ub]
    assert ps[len(pool)] >= ub
    free = [p for p in pool if p not in set(F)]
    print("forced |F| =", len(F), "max", F[-1], "; pool up to", float(ub), "|pool| =", len(pool), "; free vars =", len(free))
    idx = {p: i for i, p in enumerate(free)}
    rows = []  # (mask over free vars, const, ell)
    for l in F:
        const = 0
        for p in F:
            if p != l and leg(p, l) == -1:
                const ^= 1
        mask = 0
        for p in free:
            if leg(p, l) == -1:
                mask |= 1 << idx[p]
        rows.append((mask, const, l))
    # Gaussian elimination with tracking of combination (as bitmask over row indices)
    basis = {}  # pivot -> (mask, const, combo)
    cert = None
    for ri, (m, c, l) in enumerate(rows):
        combo = 1 << ri
        while m:
            piv = m.bit_length() - 1
            if piv in basis:
                bm, bc, bco = basis[piv]
                m ^= bm; c ^= bc; combo ^= bco
            else:
                basis[piv] = (m, c, combo)
                break
        if m == 0 and c == 1:
            cert = combo
            break
    print("rank so far", len(basis), "rows used", ri + 1)
    if cert is None:
        print("NO certificate: system consistent")
        return None
    C = [rows[i][2] for i in range(len(rows)) if cert >> i & 1]
    # independent re-verification of certificate directly from Legendre symbols
    tot_mask, tot_c = 0, 0
    for l in C:
        tot_c ^= sum(1 for p in F if p != l and leg(p, l) == -1) & 1
        for p in free:
            if leg(p, l) == -1:
                tot_mask ^= 1 << idx[p]
    assert tot_mask == 0 and tot_c == 1
    print("CERTIFICATE: |C| =", len(C), "; sum of rows = (0 | 1)  -> level", k, "impossible")
    json.dump({"level": k, "F_max": F[-1], "pool_bound_float": float(ub), "C": C},
              open(f"allodd_cert_{k}.json", "w"))
    return C

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else None)
