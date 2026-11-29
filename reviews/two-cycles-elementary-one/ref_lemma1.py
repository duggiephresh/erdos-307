#!/usr/bin/env python3
"""Check's independent tests of B1 Lemma 1 (common corner K, unequal sides, any modulus, unit C).
Part 1: exhaustive, all q in [4,QMAX] (composite and squares emphasised), all unit C, all corners K mod q,
        all 1<=B2<=B1<=MMAX: check J <= 2 tau*(4q^2B1^2) (1 + 2sqrt2 B1 sqrt(B2/q) + B1B2/q) and trivial J <= B2(B1/q+1);
        record max of J / (1 + B1 sqrt(B2/q) + B1B2/q).
Part 2: independent replay of the proof (Dirichlet t,u0; z-range; n_z != 0; fibre <= 2 tau(|n_z|); |n_z|<=4q^2B1^2)
        on random square moduli d^2 (d composite, d up to 400) and random composite q, random K, including B1 > q and B1 > q^2.
Part 3: the Prop 3.1 shape: primes p1 in (P1,2P1], p2 in (P2,2P2], q=d^2, C unit; count vs the per-d bound.
"""
import math, random, sys
import numpy as np
from sympy import divisor_count, primerange, isprime
random.seed(20261128)

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s); sys.stdout.flush()

# ---------- Part 1
QMAX, MMAX = 36, 60
viol_triv = viol_main = 0; cases = 0; worst = (0, None)
for q in range(4, QMAX + 1):
    units = [c for c in range(q) if math.gcd(c, q) == 1]
    R = np.arange(q)
    for C in units:
        base = ((C * np.outer(R, R) - R[:, None] - R[None, :]) % q == 0).astype(np.int64)
        for K in range(q):
            n = MMAX + 1
            idx = (K + 1 + np.arange(MMAX)) % q
            G = base[np.ix_(idx, idx)]                    # G[i,j]: x=K+1+i, y=K+1+j
            P = np.zeros((n, n), dtype=np.int64); P[1:, 1:] = G.cumsum(0).cumsum(1)
            for B1 in range(1, MMAX + 1):
                B2s = np.arange(1, B1 + 1)
                J = P[B1, B2s]
                triv = B2s * (B1 / q + 1)
                viol_triv += int((J > triv + 1e-9).sum())
                core = 1 + B1 * np.sqrt(B2s / q) + B1 * B2s / q
                main_noTau = 1 + 2 * math.sqrt(2) * B1 * np.sqrt(B2s / q) + B1 * B2s / q
                r = J / core; i = int(r.argmax())
                if r[i] > worst[0]: worst = (float(r[i]), (q, C, K, B1, int(B2s[i]), int(J[i])))
                # strict check of Lemma 1 with tau* replaced by its trivial lower bound 1 (stronger statement):
                viol_main += int((J > 2 * main_noTau + 1e-9).sum())
                cases += B1
say("Part 1: q=4..%d, all unit C, all corners K mod q, 1<=B2<=B1<=%d: cases" % (QMAX, MMAX), cases)
say("  trivial-bound violations:", viol_triv)
say("  violations of the STRONGER bound J <= 2(1+2sqrt2 B1 sqrt(B2/q)+B1B2/q) (tau* replaced by 1):", viol_main)
say("  max J/(1+B1 sqrt(B2/q)+B1B2/q): %.4f at (q,C,K,B1,B2,J)=%s" % worst)

# ---------- Part 2: replay
def tau(n): return int(divisor_count(abs(n)))
def replay(q, C, K, B1, B2):
    A = pow(C, -1, q)
    L = K - A
    b = (A * A - L * L) % q
    T0 = math.sqrt((B1 + B2) * q / (B1 * B2)); T = math.ceil(T0)
    assert T < q, ("T>=q", q, T)
    # Dirichlet: find t in [1,T] with |tL mod q (centered)| <= q/T
    best = None
    for t in range(1, T + 1):
        u = (t * L) % q
        if u > q // 2: u -= q
        if abs(u) * T <= q: best = (t, u); break
    assert best is not None, "Dirichlet failed"
    t, u0 = best
    b0 = (t * b) % q
    sols = []
    # enumerate solutions by y then x in its residue class (fast)
    for y1 in range(1, B2 + 1):
        y = K + y1
        a_ = (C * y - 1) % q
        if math.gcd(a_, q) != 1: continue   # then no x at all (h | y and h | Cy-1 force h=1)
        x0 = (y * pow(a_, -1, q)) % q
        start = (x0 - (K + 1)) % q + K + 1
        for x in range(start, K + B1 + 1, q):
            sols.append((x - K, y1))
    zs = {}
    for x1, y1 in sols:
        lhs = t * x1 * y1 + u0 * (x1 + y1)
        assert (lhs - b0) % q == 0, "lift congruence"
        z = (lhs - b0) // q
        nz = t * (b0 + z * q) + u0 * u0
        assert (t * x1 + u0) * (t * y1 + u0) == nz
        assert nz != 0, ("n_z = 0", q, C, K, B1, B2)
        assert abs(nz) <= 4 * q * q * B1 * B1, "|n_z| range"
        zs.setdefault(z, []).append((x1, y1))
    nzbound = 1 + 2 * math.sqrt(2) * B1 * math.sqrt(B2 / q) + B1 * B2 / q
    assert len(zs) <= nzbound + 1e-9, ("#z", len(zs), nzbound)
    for z, pts in zs.items():
        nz = t * (b0 + z * q) + u0 * u0
        assert len(pts) <= 2 * tau(nz), "fibre"
    return len(sols), len(zs)

fails = 0; inst = 0; maxratio = 0
for it in range(3000):
    kind = it % 3
    if kind == 0:   # square of composite d
        while True:
            d = random.randint(4, 400)
            if not isprime(d): break
        q = d * d
    elif kind == 1:  # random composite
        while True:
            q = random.randint(4, 40000)
            if not isprime(q): break
    else:            # prime power / highly composite
        q = random.choice([2**k for k in range(2, 15)] + [3**k for k in range(2, 9)] + [720, 5040, 30030, 2310*4, 9*25*49])
    while True:
        C = random.randrange(1, q)
        if math.gcd(C, q) == 1: break
    K = random.randrange(-q, 2 * q)
    regime = random.random()
    if regime < 0.6:
        B1 = random.randint(1, 2 * q); B2 = random.randint(1, B1)
    elif regime < 0.9:
        B1 = random.randint(q, 8 * q); B2 = random.randint(1, min(B1, 3 * q))
    else:  # B1 > q^2 (only small q to keep it cheap)
        if q > 60: q = random.choice([4, 6, 8, 9, 12, 16, 18, 25, 36, 49])
        while True:
            C = random.randrange(1, q)
            if math.gcd(C, q) == 1: break
        B1 = random.randint(q * q, q * q * 3); B2 = random.randint(1, min(B1, 4 * q))
    if B1 * B2 / q > 4000:  # keep enumeration cheap
        B2 = max(1, int(4000 * q / B1))
    try:
        J, nz = replay(q, C, K, B1, B2); inst += 1
        maxratio = max(maxratio, J / (1 + B1 * math.sqrt(B2 / q) + B1 * B2 / q))
    except AssertionError as e:
        fails += 1; say("  FAIL", e)
say("Part 2: independent proof replays:", inst, "failures:", fails, " max J/(1+B1 sqrt(B2/q)+B1B2/q)=%.4f" % maxratio)

# ---------- Part 3: Prop 3.1 shape with primes, q=d^2
worst3 = 0; n3 = 0; v3 = 0
for it in range(300):
    while True:
        d = random.randint(6, 120)
        if not isprime(d): break
    q = d * d
    while True:
        C = random.randrange(1, q)
        if math.gcd(C, q) == 1: break
    P2 = random.choice([16, 32, 64, 128, 256]); P1 = P2 * random.choice([1, 2, 4, 8, 16])
    pr1 = [p for p in primerange(P1 + 1, 2 * P1 + 1) if q % p]
    pr2 = set(p for p in primerange(P2 + 1, 2 * P2 + 1) if q % p)
    cnt = 0
    for p1 in pr1:
        a_ = (C * p1 - 1) % q
        if math.gcd(a_, q) != 1: continue
        p2r = (p1 * pow(a_, -1, q)) % q
        for p2 in range(p2r, 2 * P2 + 1, q):
            if p2 > P2 and p2 in pr2: cnt += 1
    B1, B2 = 2 * P1 - P2, P2
    bound_noTau = 2 * (1 + 2 * math.sqrt(2) * B1 * math.sqrt(B2 / q) + B1 * B2 / q)
    if cnt > bound_noTau: v3 += 1
    worst3 = max(worst3, cnt / (1 + B1 * math.sqrt(B2 / q) + B1 * B2 / q)); n3 += 1
say("Part 3: prime pairs, q=d^2:", n3, "instances; exceed 2(1+2sqrt2...)(tau*->1):", v3, " max ratio %.4f" % worst3)

with open(__file__.replace(".py", ".out"), "w") as f:
    f.write("\n".join(out) + "\n")
