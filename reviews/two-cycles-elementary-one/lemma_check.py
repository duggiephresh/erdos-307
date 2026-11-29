#!/usr/bin/env python3
"""lemma_check: exhaustive and replay tests of Lemma 1 (unit C), Lemma 1' (any C) and the
square-box claim.  Exact integer counts; floats only in comparisons of bounds (with slack 1e-9
in the direction that makes a violation EASIER to report).  Pure Python, no dependencies.

N(q,C;X1,X2) = #{(n1,n2) in [1,X1]x[1,X2] : C n1 n2 = n1 + n2 (mod q)},  X2 <= X1.
Lemma 1  (gcd(C,q)=1, q>=4):  N <= 2 tau*(4 q^2 X1^2) (1 + 2 sqrt2 X1 X2^(1/2) q^(-1/2) + X1 X2/q)
Lemma 1' (any C, g=gcd(C,q), q'=q/g):
          N <= 2 tau*(9 q^2 X1^2) (1 + 2 sqrt2 X1 X2^(1/2) q^(-1/2) + 2 X1 X2/q') + (X1+X2)/q + 2
Trivial:  N <= X2 (floor(X1/q) + 1).
tau*(Y) = max_{1<=n<=Y} tau(n), computed exactly from the highly-composite-type numbers.
"""
import math, random, sys
from math import gcd, isqrt

random.seed(20261128)
SQ2 = math.sqrt(2.0)

def tau(n):
    n = abs(n); c = 1; p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p; e += 1
        c *= e + 1; p += 1 if p == 2 else 2
    if n > 1: c *= 2
    return c

PR = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71]
_tcache = {}
def taustar(Y):
    """exact max tau(n), n<=Y (max is attained at n = prod p_i^{e_i}, e nonincreasing)."""
    Y = int(Y)
    if Y in _tcache: return _tcache[Y]
    best = 1
    def rec(i, n, emax, t):
        nonlocal best
        if t > best: best = t
        if i >= len(PR): return
        p = PR[i]; m = n; e = 0
        while e < emax:
            m *= p
            if m > Y: break
            e += 1
            rec(i + 1, m, e, t * (e + 1))
    rec(0, 1, 64, 1)
    _tcache[Y] = best
    return best

def bound_Lb(q, X1, X2):
    return 2 * taustar(4 * q * q * X1 * X1) * (1 + 2 * SQ2 * X1 * math.sqrt(X2 / q) + X1 * X2 / q)

def bound_Lp(q, g, X1, X2):
    qp = q // g
    return (2 * taustar(9 * q * q * X1 * X1) * (1 + 2 * SQ2 * X1 * math.sqrt(X2 / q) + 2 * X1 * X2 / qp)
            + (X1 + X2) / q + 2)

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s); sys.stdout.flush()

# ---------------------------------------------------------------- Part A: exhaustive
say("== Part A: exhaustive, all q<=40, all C mod q, all 1<=X2<=X1<=XM ==")
XM = 48
viol = {"triv": 0, "Lb": 0, "Lp": 0, "pred": 0}
ncase = 0
worst_unit = (0, None); worst_nonunit = (0, None); worst_pred = (0, None)
for q in range(1, 41):
    for C in range(q):
        g = gcd(C, q); qp = q // g
        # solution indicator and 2D prefix sums
        P = [[0] * (XM + 1) for _ in range(XM + 1)]
        for n1 in range(1, XM + 1):
            row = P[n1]; prev = P[n1 - 1]; acc = 0
            for n2 in range(1, XM + 1):
                if (C * n1 * n2 - n1 - n2) % q == 0: acc += 1
                row[n2] = prev[n2] + acc
        for X1 in range(1, XM + 1):
            for X2 in range(1, X1 + 1):
                N = P[X1][X2]; ncase += 1
                if N > X2 * (X1 // q + 1): viol["triv"] += 1
                if g == 1 and q >= 4 and N > bound_Lb(q, X1, X2) + 1e-9: viol["Lb"] += 1
                if N > bound_Lp(q, g, X1, X2) + 1e-9: viol["Lp"] += 1
                base = 1 + X1 * math.sqrt(X2 / q) + X1 * X2 / q   # tau-free "q-form"
                r = N / base
                if g == 1:
                    if r > worst_unit[0]: worst_unit = (r, (q, C, X1, X2, N))
                else:
                    if r > worst_nonunit[0]: worst_nonunit = (r, (q, C, X1, X2, N))
                if qp >= X2:   # the prediction's form (q' >= X2): tau-free ratio
                    rp = N / (1 + X1 * math.sqrt(X2 / qp))
                    if rp > worst_pred[0]: worst_pred = (rp, (q, C, X1, X2, N))
say("cases:", ncase, " violations:", viol)
say("max N/(1+X1 sqrt(X2/q)+X1X2/q), gcd(C,q)=1 :", round(worst_unit[0], 4), worst_unit[1])
say("max N/(1+X1 sqrt(X2/q)+X1X2/q), gcd(C,q)>1 :", round(worst_nonunit[0], 4), worst_nonunit[1])
say("max N/(1+X1 sqrt(X2/q')), q'>=X2 (prediction form):", round(worst_pred[0], 4), worst_pred[1])

# ------------------------------------------------- Part B: Dirichlet / lattice replay (unit C)
def solutions_unit(q, C, X1, X2):
    """all (n1,n2) in box, via n1 -> n2 unique mod q (gcd(Cn1-1,q) must be 1)."""
    sols = []
    for n1 in range(1, X1 + 1):
        a = (C * n1 - 1) % q
        if gcd(a, q) != 1: continue
        n2 = (n1 * pow(a, -1, q)) % q
        if n2 == 0: n2 = q
        while n2 <= X2:
            sols.append((n1, n2)); n2 += q
    return sols

def replay_unit(q, C, X1, X2):
    """Lemma 1 proof replay.  Returns (N, #z, zbound, ok_flags)."""
    A = pow(C, -1, q)
    T = math.ceil(math.sqrt((X1 + X2) * q / (X1 * X2)))
    assert T < q
    # Dirichlet: t in [1,T] with |tA mod q| <= q/T  (pigeonhole guarantees existence)
    best = None
    for t in range(1, T + 1):
        u = (t * A) % q
        if u > q // 2: u -= q
        if T * abs(u) <= q:
            best = (t, u); break
    assert best is not None, "Dirichlet failed"
    t, u0 = best
    sols = solutions_unit(q, C, X1, X2)
    zs = {}
    ok = True
    for (n1, n2) in sols:
        lhs = t * n1 * n2 - u0 * (n1 + n2)
        if lhs % q: ok = False
        z = lhs // q
        nz = t * z * q + u0 * u0
        if (t * n1 - u0) * (t * n2 - u0) != nz: ok = False
        if nz == 0: ok = False                       # n_z != 0 claim
        if abs(nz) > 4 * q * q * X1 * X1: ok = False
        zs.setdefault(z, []).append(nz)
    for z, lst in zs.items():
        if len(lst) > 2 * tau(lst[0]): ok = False    # per-line divisor bound
    zb = T * X1 * X2 / q + (X1 + X2) / T + 1
    if len(zs) > zb + 1e-9: ok = False
    zb2 = 2 * SQ2 * X1 * math.sqrt(X2 / q) + X1 * X2 / q + 1
    if len(zs) > zb2 + 1e-9: ok = False
    return len(sols), len(zs), zb2, ok

say("== Part B: replay of Lemma 1's proof (unit C), random instances incl. d^2 ==")
nb = 0; bad = 0; maxratio = 0; arg = None
for it in range(2500):
    if it % 2 == 0:
        d = random.randint(2, 120); q = d * d
    else:
        q = random.randint(4, 15000)
    while True:
        C = random.randrange(1, q)
        if gcd(C, q) == 1: break
    X2 = random.randint(1, min(3 * q, 4000))
    X1 = random.randint(X2, min(max(X2, 3 * q), 6000))
    if X1 * max(1, X2 // q + 1) > 3_000_000: continue
    N, nz, zb2, ok = replay_unit(q, C, X1, X2)
    nb += 1; bad += (not ok)
    r = N / (1 + X1 * math.sqrt(X2 / q) + X1 * X2 / q)
    if r > maxratio: maxratio, arg = r, (q, C, X1, X2, N)
say("instances:", nb, " failed replays:", bad)
say("max N/(1+X1 sqrt(X2/q)+X1X2/q) over replay instances:", round(maxratio, 4), arg)

# ------------------------------------- Part C: lattice route (Lemma 1'), arbitrary C incl non-unit
def minkowski_vec(q, C, S0, T0):
    """nonzero (sig,tau) in L={(s,t): s = C t mod q} with |sig|<=S0, |tau|<=T0; prefer sig != 0."""
    found = None
    for tt in range(-int(T0), int(T0) + 1):
        s = (C * tt) % q
        for sig in (s, s - q):
            if abs(sig) <= S0 and (sig, tt) != (0, 0):
                if sig != 0: return (sig, tt)
                found = (sig, tt)
    return found

def replay_lattice(q, C, X1, X2):
    g = gcd(C, q); qp = q // g
    T0s = math.sqrt(q * X2 / 2)
    if T0s < qp: T0 = T0s
    else: T0 = qp - 0.5
    S0 = q / T0
    v = minkowski_vec(q, C, S0, T0)
    assert v is not None, "Minkowski failed"
    sig, ta = v
    assert sig != 0, "vertical vector"
    # no reduction needed: det(v,w) is a multiple of q for all v,w in L, so tau*s - sig*t = 0 mod q on L
    # all solutions (brute force: n1 fixes n2 mod q, see trivial bound)
    sols = []
    for n1 in range(1, X1 + 1):
        a = (C * n1 - 1) % q
        if gcd(a, q) != 1: continue
        n2 = (n1 * pow(a, -1, q)) % q
        if n2 == 0: n2 = q
        while n2 <= X2:
            sols.append((n1, n2)); n2 += q
    lines = {}
    ok = True
    for n1, n2 in sols:
        s, t = n1 + n2, n1 * n2
        c = ta * s - sig * t
        if c % q: ok = False
        Nc = (sig * n1 - ta) * (sig * n2 - ta)
        if Nc != ta * ta - sig * c: ok = False
        if abs(Nc) > 9 * q * q * X1 * X1: ok = False
        lines.setdefault(c, []).append(Nc)
    nondeg = 0
    for c, lst in lines.items():
        if lst[0] == 0:
            if len(lst) > (X1 + X2) / q + 2 + 1e-9: ok = False
        else:
            nondeg += 1
            if len(lst) > 2 * tau(lst[0]): ok = False
    Lb = 1 + 2 * SQ2 * X1 * math.sqrt(X2 / q) + 2 * X1 * X2 / qp
    if len(lines) > Lb + 1e-9: ok = False
    return len(sols), len(lines), ok, g

say("== Part C: replay of Lemma 1' (lattice route), random C including non-units ==")
nc = 0; badc = 0; nonunit = 0
for it in range(2500):
    if it % 2 == 0:
        d = random.randint(2, 60); q = d * d
    else:
        q = random.randint(2, 4000)
    if it % 3 == 0:            # force a non-unit C
        divs = [e for e in range(2, q + 1) if q % e == 0]
        e = random.choice(divs); C = (e * random.randrange(0, q)) % q
    else:
        C = random.randrange(0, q)
    X2 = random.randint(1, min(2 * q, 800))
    X1 = random.randint(X2, min(max(X2, 2 * q), 1500))
    N, nl, ok, g = replay_lattice(q, C, X1, X2)
    nc += 1; badc += (not ok); nonunit += (g > 1)
say("instances:", nc, "(non-unit C:", nonunit, ") failed replays:", badc)

# ------------------------------------------------ Part D: square-box claim (square box (P,2P]^2)
say("== Part D: square-box claim: N(P;C,q) <= (12 P^1.5 q^-0.5 + 4) tau*(4q^4), P<=q; 2P^2/q, P>q ==")
nd = 0; badd = 0; badz = 0; worst = 0; wa = None
for it in range(1500):
    if it % 2 == 0:
        d = random.randint(2, 70); q = d * d
    else:
        q = random.randint(4, 5000)
    while True:
        C = random.randrange(1, q)
        if gcd(C, q) == 1: break
    P = random.randint(1, 2 * q if q < 1500 else 3000)
    if P * (P // q + 1) > 2_000_000: continue
    # count on (P,2P]^2
    N = 0
    for x in range(P + 1, 2 * P + 1):
        a = (C * x - 1) % q
        if gcd(a, q) != 1: continue
        y0 = (x * pow(a, -1, q)) % q          # C x y = x + y  <=>  (Cx-1) y = x
        k = (P + 1 - y0 + q - 1) // q
        y = y0 + k * q
        while y <= 2 * P:
            N += 1; y += q
    nd += 1
    if P <= q:
        if N > (12 * P ** 1.5 / math.sqrt(q) + 4) * taustar(4 * q ** 4) + 1e-9: badd += 1
        # sharper replay quantity: #z for the side-P box with shift L = P - A  (T = ceil(sqrt(2q/P)))
        A = pow(C, -1, q); L = P - A
        T = math.ceil(math.sqrt(2 * q / P))
        if T >= q: continue
        tt = None
        for t in range(1, T + 1):
            u = (t * L) % q
            if u > q // 2: u -= q
            if T * abs(u) <= q: tt = (t, u); break
        t, u0 = tt
        zs = set()
        for x in range(P + 1, 2 * P + 1):
            a = (C * x - 1) % q
            if gcd(a, q) != 1: continue
            y0 = (x * pow(a, -1, q)) % q
            k = (P + 1 - y0 + q - 1) // q
            y = y0 + k * q
            while y <= 2 * P:
                x1 = x - P; y1 = y - P            # (L+x1)(L+y1) = A^2 mod q, x1,y1 in [1,P]
                lhs = t * x1 * y1 + u0 * (x1 + y1)
                nz = (t * x1 + u0) * (t * y1 + u0)
                if nz == 0: badz += 1
                b0 = (t * (A * A - L * L)) % q
                if (lhs - b0) % q: badz += 1000
                zs.add((lhs - b0) // q)
                y += q
        zb = (2 * SQ2 + 1) * P ** 1.5 / math.sqrt(q) + 1
        r = len(zs) / zb
        if r > worst: worst, wa = r, (q, C, P, N, len(zs))
    else:
        if N > 2 * P * P / q + 1e-9: badd += 1
say("instances:", nd, " violations of the claimed bound:", badd, " n_z = 0 occurrences:", badz)
say("max #z / ((2sqrt2+1) P^1.5 q^-0.5 + 1):", round(worst, 4), wa)

# ------------------------------- Part E: Lemma 1 in common-corner form (any K, B1 >= B2), unit C, replay
say("== Part E: Lemma 1, common corner: x in (K,K+B1], y in (K,K+B2], replay + bound ==")
ne = 0; bade = 0; worst = 0; we = None
for it in range(2500):
    if it % 2 == 0:
        d = random.randint(2, 100); q = d * d
    else:
        q = random.randint(4, 12000)
    while True:
        C = random.randrange(1, q)
        if gcd(C, q) == 1: break
    K = random.randint(0, 10 * q)
    B2 = random.randint(1, min(2 * q, 3000)); B1 = random.randint(B2, min(max(B2, 2 * q), 5000))
    A = pow(C, -1, q); L = K - A
    T = math.ceil(math.sqrt((B1 + B2) * q / (B1 * B2)))
    if T >= q: continue
    for t in range(1, T + 1):
        u = (t * L) % q
        if u > q // 2: u -= q
        if T * abs(u) <= q: break
    u0 = u
    b0 = (t * (A * A - L * L)) % q
    zs = {}; N = 0; ok = True
    for x in range(K + 1, K + B1 + 1):
        a = (C * x - 1) % q
        if gcd(a, q) != 1: continue
        y0 = (x * pow(a, -1, q)) % q
        k = (K + 1 - y0 + q - 1) // q
        y = y0 + k * q
        while y <= K + B2:
            N += 1
            x1, y1 = x - K, y - K
            lhs = t * x1 * y1 + u0 * (x1 + y1)
            if (lhs - b0) % q: ok = False
            z = (lhs - b0) // q
            nz = (t * x1 + u0) * (t * y1 + u0)
            if nz != t * (z * q + b0) + u0 * u0 or nz == 0 or abs(nz) > 4 * q * q * B1 * B1: ok = False
            zs.setdefault(z, []).append(nz)
            y += q
    for z, l in zs.items():
        if len(l) > 2 * tau(l[0]): ok = False
    if len(zs) > 1 + 2 * SQ2 * B1 * math.sqrt(B2 / q) + B1 * B2 / q + 1e-9: ok = False
    ne += 1; bade += (not ok)
    r = N / (1 + B1 * math.sqrt(B2 / q) + B1 * B2 / q)
    if r > worst: worst, we = r, (q, C, K, B1, B2, N)
say("instances:", ne, " failed replays (n_z=0, #z bound, divisor bound, |n_z|<=4q^2B1^2):", bade)
say("max N/(1+B1 sqrt(B2/q)+B1B2/q):", round(worst, 4), we)

with open(__file__.replace(".py", ".out"), "w") as f:
    f.write("\n".join(out) + "\n")
