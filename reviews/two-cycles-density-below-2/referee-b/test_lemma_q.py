# Referee B: exact toy-scale tests for the first version of the proof of C80 (two-cycles/density-below-2/NOTE.md), Lemma Q.
# stdlib only, single thread. Run from this folder: python3 -I -B test_lemma_q.py > test_lemma_q.out
import cmath
import math
import random

def egcd(a, b):
    if a == 0:
        return b, 0, 1
    g, y, x = egcd(b % a, a)
    return g, x - (b // a) * y, y

def modinv(a, m):
    g, x, _ = egcd(a % m, m)
    assert g == 1
    return x % m

def e_func(x):
    return cmath.exp(2j * math.pi * x)

print("=== 1. Exact check of Postnikov 2-step cancellation for l^2 | q' ===")
# Test l = 5, 7, 11 with q' = l^2 * l_star^2, block B = l
for l, lstar in [(5, 7), (7, 11), (11, 13)]:
    q_prime = (l**2) * (lstar**2)
    B = l
    a_val = 3  # coprime to q_prime
    t1, t2 = 2, 3
    # Compute 2nd difference of a_val * inv(m) / q_prime with steps s1 = t1*B, s2 = t2*B
    # Check that its l^2-part is 0 mod 1, i.e., the difference is periodic mod lstar^2!
    vals_by_mod_lstar2 = {}
    for m in range(1, q_prime):
        if math.gcd(m, l * lstar) != 1:
            continue
        if any(math.gcd(m + tau, l * lstar) != 1 for tau in [0, t1*B, t2*B, (t1+t2)*B]):
            continue
        # 2nd difference
        phase = (a_val * (modinv(m, q_prime)
                          - modinv(m + t1*B, q_prime)
                          - modinv(m + t2*B, q_prime)
                          + modinv(m + (t1+t2)*B, q_prime))) % q_prime
        # Must be divisible by l^2!
        assert phase % (l**2) == 0, f"Postnikov failed for l={l}, m={m}"
        r = m % (lstar**2)
        if r in vals_by_mod_lstar2:
            assert vals_by_mod_lstar2[r] == phase
        else:
            vals_by_mod_lstar2[r] = phase
    print(f"  l={l}, l*={lstar}: Postnikov 2-step cancellation EXACT (phase always 0 mod l^2, depends only on m mod l*^2)")

print("\n=== 2. Exact check of Type-2 (l^2) and Type-1 (l) complete sum bounds ===")
# For K'=2 (4 shifts: 0, s1, s2, s1+s2), check |Kc_l(y)| <= 2^{K'+1} * l for type-2
# and |Kc_l(y)| <= 2^{K'+2} * sqrt(l) for type-1, for all non-degenerate (s1, s2) and all y.
for l in [7, 11, 13, 17, 19]:
    K_prime = 2
    s1, s2 = 1, 2  # non-degenerate mod l for l >= 5 (subsets: 1, 2, 3 != 0 mod l)
    taus = [0, s1, s2, s1 + s2]
    signs = [1, -1, -1, 1]
    a_star = 3 % l
    # Type 1: mod l
    max_t1 = 0.0
    for y in range(l):
        s = 0j
        for x in range(l):
            if any((x + tau) % l == 0 for tau in taus):
                continue
            phi = sum(sg * a_star * modinv(x + tau, l) for sg, tau in zip(signs, taus))
            s += e_func((phi + y * x) / l)
        max_t1 = max(max_t1, abs(s))
    bound_t1 = (2**(K_prime + 1)) * math.sqrt(l)
    assert max_t1 <= bound_t1 + 1e-9

    # Type 2: mod l^2
    max_t2 = 0.0
    q2 = l * l
    for y in range(q2):
        s = 0j
        for x in range(q2):
            if any((x + tau) % l == 0 for tau in taus):
                continue
            phi = sum(sg * a_star * modinv(x + tau, q2) for sg, tau in zip(signs, taus))
            s += e_func((phi + y * x) / q2)
        max_t2 = max(max_t2, abs(s))
    bound_t2 = (2**(K_prime + 1)) * l
    assert max_t2 <= bound_t2 + 1e-9
    print(f"  l={l:2d}: max|Kc_l| type-1 = {max_t1:6.2f} <= {bound_t1:6.2f} | type-2 = {max_t2:6.2f} <= {bound_t2:6.2f}")

print("\n=== 3. Toy-scale exact check of M_d(C) vs Lemma Q main term ===")
# Small toy: d = 3*5 = 15, d^2 = 225, N = 25, k = 3, I_i = (25, 50]
d = 15
d2 = d * d
I = [n for n in range(26, 51) if math.gcd(n, d) == 1]
invs = [modinv(n, d2) for n in I]
# Count M_d(C) for all C mod d^2 with k = 3
counts = [0] * d2
for i1 in invs:
    for i2 in invs:
        s12 = (i1 + i2) % d2
        for i3 in invs:
            counts[(s12 + i3) % d2] += 1
expected = (len(I)**3) / d2
max_c = max(counts)
min_c = min(counts)
print(f"  d={d} (d^2={d2}), |I|={len(I)}, k=3: min={min_c}, max={max_c}, expected={expected:.2f}, max/expected={max_c/expected:.3f}")
