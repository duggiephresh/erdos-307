#!/usr/bin/env python3
"""
Exact check of the seven 2 in P laws (T6 in REPORT.md) on random pairs (P, Q) with
P = {2} u P', U' = P' u Q made of distinct odd primes <= 500, with the forcing identities
imposed modulo 16 and the quadratic-reciprocity cofactor condition imposed.

Also measures:
1. which items need reciprocity and which follow from forcing modulo 16 alone;
2. the share of random supports and splits that pass the support-level laws (items 2, 7)
   and the split-level laws (items 1, 3, 5, 6).
The pairs are not solutions; this tests the implications, not existence.
Output: check_t6.out (python3 check_t6.py > check_t6.out).
"""

import random
from math import prod

def primes_up_to(n: int) -> list[int]:
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i, v in enumerate(sieve) if v]

def jacobi(a: int, n: int) -> int:
    assert n > 0 and n % 2 == 1
    a %= n
    result = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0

def M_mod(S: list[int], mod: int) -> int:
    r = 1
    for x in S:
        r = (r * x) % mod
    return r

def A_mod(S: list[int], mod: int) -> int:
    # Exact sum of cofactors mod `mod`, works even if elements aren't coprime to mod
    n = len(S)
    pref = [1] * (n + 1)
    suff = [1] * (n + 1)
    for i in range(n):
        pref[i + 1] = (pref[i] * S[i]) % mod
    for i in range(n - 1, -1, -1):
        suff[i] = (suff[i + 1] * S[i]) % mod
    return sum((pref[i] * suff[i + 1]) % mod for i in range(n)) % mod

def check_all_t6(Pp: list[int], Q: list[int]) -> dict[str, bool]:
    Up = Pp + Q
    a_p = sum(1 for x in Up if x % 4 == 3)
    cnt1 = sum(1 for x in Up if x % 4 == 1)
    b_p = sum(1 for x in Up if x % 8 in (3, 5))
    b_Q = sum(1 for x in Q if x % 8 in (3, 5))
    s_p = -1 if (a_p % 2 == 1) else 1  # (-1)^{a'}

    T_Pp = sum(Pp)
    T_Q = sum(Q)
    M_Pp16 = M_mod(Pp, 16)
    M_Q16 = M_mod(Q, 16)

    return {
        "1_Q_even": (len(Q) % 2 == 0),
        "2_QR_sign": ((a_p * (a_p - 1) // 2) % 2 == b_p % 2),
        "3_MQ_mod16": (M_Q16 == (M_Pp16 * (1 + 2 * T_Pp)) % 16),
        "4_Pp_parity": (len(Pp) % 2 == a_p % 2),
        "5_TQ_mod16": (T_Q % 16 == (2 * s_p + 8 * (b_p + b_Q)) % 16),
        "6_TPp_mod4": (T_Pp % 4 == (-a_p) % 4),
        "7_cnt1_mod4": (cnt1 % 4 == 2),
    }

def main():
    rng = random.Random(20261130)
    odd_primes = [p for p in primes_up_to(500) if p > 2]

    # Part 1: Random pairs (P', Q) with forcing mod 16 + QR
    n_trials = 200_000
    forcing16_only = 0
    forcing16_and_qr = 0
    fails_both = {k: 0 for k in check_all_t6([3], [5, 7])}
    fails_f16_only = {k: 0 for k in fails_both}
    a_mod4_hits = {0: 0, 1: 0, 2: 0, 3: 0}
    pp_parity_hits = {0: 0, 1: 0}

    for _ in range(n_trials):
        kP = rng.randint(1, 20)
        kQ = rng.randint(1, 20)
        sample = rng.sample(odd_primes, kP + kQ)
        Pp = sample[:kP]
        Q = sample[kP:]

        # Impose forcing mod 16:
        # A(P) = M(P') + 2 A(P') ≡ M(Q) (mod 16)
        # A(Q) ≡ M(P) = 2 M(P') (mod 16)
        AP_16 = (M_mod(Pp, 16) + 2 * A_mod(Pp, 16)) % 16
        MQ_16 = M_mod(Q, 16)
        if AP_16 != MQ_16:
            continue
        AQ_16 = A_mod(Q, 16)
        MP_16 = (2 * M_mod(Pp, 16)) % 16
        if AQ_16 != MP_16:
            continue

        forcing16_only += 1
        res = check_all_t6(Pp, Q)
        for k, ok in res.items():
            if not ok:
                fails_f16_only[k] += 1

        # Impose QR product condition: prod_{x in U'} J(2 * prod_{y != x} y | x) == 1
        Up = Pp + Q
        # By QR, this product equals (-1)^{b' + a'(a'-1)/2}; verify directly by Jacobi too!
        if forcing16_only <= 200:
            jprod = 1
            for i, x in enumerate(Up):
                cof = 2
                for j, y in enumerate(Up):
                    if i != j:
                        cof = (cof * y) % x
                jprod *= jacobi(cof, x)
            a_p = sum(1 for x in Up if x % 4 == 3)
            b_p = sum(1 for x in Up if x % 8 in (3, 5))
            qr_formula = 1 if ((a_p * (a_p - 1) // 2 + b_p) % 2 == 0) else -1
            assert jprod == qr_formula, "Jacobi product formula mismatch!"

        if not res["2_QR_sign"]:
            continue

        forcing16_and_qr += 1
        a_p = sum(1 for x in Up if x % 4 == 3)
        a_mod4_hits[a_p % 4] += 1
        pp_parity_hits[len(Pp) % 2] += 1
        for k, ok in res.items():
            if not ok:
                fails_both[k] += 1

    print(f"Trials: {n_trials}")
    print(f"Satisfied forcing mod 16: {forcing16_only}")
    print(f"Satisfied forcing mod 16 + QR: {forcing16_and_qr}")
    print(f"  a' mod 4 coverage: {a_mod4_hits}")
    print(f"  |P'| mod 2 coverage: {pp_parity_hits}")
    print("\nFailures under forcing mod 16 + QR (expected all 0):")
    for k, v in fails_both.items():
        print(f"  {k}: {v}")
    print("\nFailures under forcing mod 16 ONLY (dropping QR):")
    for k, v in fails_f16_only.items():
        print(f"  {k}: {v}")

    # Part 2: Measure independent pruning power on fixed supports passing QR + cnt1 ≡ 2 (mod 4)
    print("\n--- Pruning Power Measurement ---")
    # Random supports of size 60..70 containing 2
    n_supp = 20_000
    pass_qr = 0
    pass_cnt1 = 0
    pass_both_supp = 0
    for _ in range(n_supp):
        k = rng.randint(59, 69)
        Up = rng.sample(odd_primes, k)
        a_p = sum(1 for x in Up if x % 4 == 3)
        b_p = sum(1 for x in Up if x % 8 in (3, 5))
        c1 = sum(1 for x in Up if x % 4 == 1)
        ok_qr = ((a_p * (a_p - 1) // 2) % 2 == b_p % 2)
        ok_c1 = (c1 % 4 == 2)
        if ok_qr:
            pass_qr += 1
        if ok_c1:
            pass_cnt1 += 1
        if ok_qr and ok_c1:
            pass_both_supp += 1
    print(f"Support-level (n={n_supp}, |U'| in 59..69):")
    print(f"  Item 2 (QR):          {pass_qr}/{n_supp} ({100*pass_qr/n_supp:.2f}%)")
    print(f"  Item 7 (cnt1 ≡ 2 m4): {pass_cnt1}/{n_supp} ({100*pass_cnt1/n_supp:.2f}%)")
    print(f"  Both Items 2 & 7:     {pass_both_supp}/{n_supp} ({100*pass_both_supp/n_supp:.2f}%)")

    # Split-level on supports already satisfying Items 2 & 7:
    n_splits = 40_000
    # Generate one valid support of size 60 (even |U'| -> a' even) and one of size 59 (odd |U'| -> a' odd)
    for label, sz in [("Even |U'|=60 (|U|=61, a' even)", 60), ("Odd  |U'|=59 (|U|=60, a' odd)", 59)]:
        while True:
            Up = rng.sample(odd_primes, sz)
            a_p = sum(1 for x in Up if x % 4 == 3)
            b_p = sum(1 for x in Up if x % 8 in (3, 5))
            c1 = sum(1 for x in Up if x % 4 == 1)
            if ((a_p * (a_p - 1) // 2) % 2 == b_p % 2) and (c1 % 4 == 2):
                break
        c_qeven = c_tpp4 = c_mq16 = c_tq16 = c_all = 0
        for _ in range(n_splits):
            # Random non-trivial partition
            mask = rng.getrandbits(sz)
            Pp = [Up[i] for i in range(sz) if (mask >> i) & 1]
            Q = [Up[i] for i in range(sz) if not ((mask >> i) & 1)]
            if not Pp or not Q:
                continue
            r = check_all_t6(Pp, Q)
            if r["1_Q_even"]:
                c_qeven += 1
                if r["6_TPp_mod4"]:
                    c_tpp4 += 1
                    if r["3_MQ_mod16"]:
                        c_mq16 += 1
                        if r["5_TQ_mod16"]:
                            c_tq16 += 1
            if all(r.values()):
                c_all += 1
        print(f"Split-level sequential survival on {label} (n={n_splits}):")
        print(f"  After Item 1 (|Q| even):               {c_qeven}/{n_splits} ({100*c_qeven/n_splits:.2f}%)")
        print(f"  After +Item 6 (T(P') ≡ -a' mod 4):     {c_tpp4}/{n_splits} ({100*c_tpp4/n_splits:.2f}%)")
        print(f"  After +Item 3 (M(Q) mod 16):           {c_mq16}/{n_splits} ({100*c_mq16/n_splits:.2f}%)")
        print(f"  After +Item 5 (T(Q) mod 16):           {c_tq16}/{n_splits} ({100*c_tq16/n_splits:.2f}%)")
        print(f"  All 7 T6 items combined:               {c_all}/{n_splits} ({100*c_all/n_splits:.2f}%, ~1/{n_splits/max(c_all,1):.1f})")

if __name__ == "__main__":
    main()
