#!/usr/bin/env python3
"""half_check.py - checks every number in HALF-NOTE.md.

Python 3 standard library; sympy is optional (used for symbolic identities, factorisations and a second
primality test).  All arithmetic is exact (int / Fraction).  Numbers above 3.3e24 (beyond deterministic
Miller-Rabin) are proved prime with PARI/GP's isprime (a primality proof) when `gp` is on the PATH; otherwise only
sympy's BPSW test is applied and the output says so.  Run from this folder:
    python3 half_check.py > half_check.out
Section 7 reads solutions.csv (n, r, P, Q) next to this file, or the csv given as the first argument.
"""
import os
import shutil
import subprocess
import sys
from fractions import Fraction as Fr
from math import gcd, isqrt, prod, log10, log

try:
    import sympy
    from sympy import symbols, expand, simplify, factorint, isprime as sp_isprime
    HAVE_SYMPY = True
except ImportError:
    HAVE_SYMPY = False

FAILS = []


def check(cond, label):
    print(("  OK   " if cond else "  FAIL ") + label)
    if not cond:
        FAILS.append(label)


# ---------------------------------------------------------------- primality (deterministic Miller-Rabin)
MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)  # deterministic below 3.3e24


def is_prime(n):
    if n < 2:
        return False
    for p in MR_BASES:
        if n % p == 0:
            return n == p
    if n >= 3_317_044_064_679_887_385_961_981:
        raise ValueError("MR bases not deterministic at this size")
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


BIG = []
GP = shutil.which("gp")
GP_PROVED = set()


def gp_isprime(n):
    """PARI/GP isprime(n): a primality proof (APRCL / Pocklington-Lehmer above 2^64)."""
    out = subprocess.run([GP, "-q", "-f"], input=f"print(isprime({n}))\n", capture_output=True, text=True, timeout=600)
    return out.stdout.strip() == "1"


def prime_both(n):
    if n >= 3_317_044_064_679_887_385_961_981:  # beyond deterministic MR: PARI/GP proof if available, else BPSW
        BIG.append(n)
        if GP:
            ok = gp_isprime(n)
            if ok:
                GP_PROVED.add(n)
            return ok
        return HAVE_SYMPY and bool(sp_isprime(n))
    ok = is_prime(n)
    if HAVE_SYMPY:
        ok = ok and bool(sp_isprime(n))
    return ok


def next_prime(n):
    n += 1
    while not is_prime(n):
        n += 1
    return n


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def jacobi(a, n):
    a %= n
    res = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                res = -res
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            res = -res
        a %= n
    return res if n == 1 else 0


def fac(n):
    """factorisation dict (sympy if present, else trial division; only used on numbers < 1e16)"""
    if HAVE_SYMPY:
        return {int(p): int(e) for p, e in factorint(n).items()}
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def fstr(f):
    return " * ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(f.items()))


def divisors(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return sorted(ds)


# ---------------------------------------------------------------- state
class State:
    """M = prod P, N = prod Q, A = M*sigma_P, B = N*sigma_Q, D = aMN - bAB."""

    def __init__(self, a, b, P=(), Q=()):
        self.a, self.b = a, b
        self.P, self.Q = list(P), list(Q)
        self.M = prod(self.P) if self.P else 1
        self.N = prod(self.Q) if self.Q else 1
        self.A = sum(self.M // p for p in self.P)
        self.B = sum(self.N // q for q in self.Q)

    @property
    def D(self):
        return self.a * self.M * self.N - self.b * self.A * self.B

    def add(self, t, side):
        s = State(self.a, self.b, self.P, self.Q)
        if side == "P":
            s.P.append(t); s.A = t * self.A + self.M; s.M = t * self.M
        else:
            s.Q.append(t); s.B = t * self.B + self.N; s.N = t * self.N
        return s

    def spot(self, side):  # z_P = bMB/D, z_Q = bAN/D
        return Fr(self.b * self.M * self.B, self.D) if side == "P" else Fr(self.b * self.A * self.N, self.D)

    def S(self):
        return Fr(self.A, self.M) + Fr(self.B, self.N)


a, b = 1, 2
P = [2, 5, 13, 37691, 627920955477149]
Q = [3, 7, 11, 23, 43, 103, 101585879582567]
x, y = 627920955477149, 101585879582567  # closers: x joins P, y joins Q

print("half_check.py   sympy:", sympy.__version__ if HAVE_SYMPY else "not available")

# ================================================================ 1. the solution
print("\n== 1. The solution")
sP = sum(Fr(1, p) for p in P)
sQ = sum(Fr(1, q) for q in Q)
print("  sigma_P =", sP)
print("  sigma_Q =", sQ)
check(sP * sQ == Fr(1, 2), "sigma_P * sigma_Q = 1/2 exactly (Fraction)")
check(all(prime_both(n) for n in P + Q), "all 12 numbers prime (deterministic MR, 13 bases" + (" + sympy.isprime)" if HAVE_SYMPY else ")"))
check(not set(P) & set(Q) and len(set(P + Q)) == 12, "P, Q disjoint, 12 distinct primes")
fin = State(a, b, P, Q)
check(fin.D == 0, "D = aMN - bAB = 0 for the full sets")
print(f"  M = {fin.M}\n  N = {fin.N}\n  A = {fin.A}\n  B = {fin.B}")
check(sP.denominator == fin.M and sQ.denominator == fin.N, "sigma_P = A/M and sigma_Q = B/N are in lowest terms")
check(fin.A == fin.N and 2 * fin.B == fin.M, "A = N and 2B = M, i.e. m' = n and n' = m/2 for m = M, n = N (arithmetic derivative)")
print(f"  digits: M {len(str(fin.M))}, N {len(str(fin.N))}; log10 x = {log10(x):.3f}, log10 y = {log10(y):.3f}")
# Pocklington-type certificate data used in the Lean proof: the certified factored part F divides p - 1
cert = [(3769, 2**3 * 3), (37691, 2 * 5 * 3769), (5023, 2 * 3**4), (30139, 2 * 3 * 5023),
        (3375569, 2**4 * 7 * 30139), (627920955477149, 2**2 * 3375569),
        (695793695771, 2 * 5 * 19 * 73), (101585879582567, 2 * 73 * 695793695771)]
for p, F in cert:
    check((p - 1) % F == 0 and F**3 > p and is_prime(p),
          f"certificate step {p}: F = {F} divides p - 1, F^3 > p (F/p^(1/3) = {F / p ** (1/3):.2f}), p prime")

# ================================================================ 2. identities
print("\n== 2. Identities (symbolic, sympy)")
if HAVE_SYMPY:
    M_, N_, A_, B_, a_, b_, t, t1, t2, X, Y = symbols("M N A B a b t t1 t2 x y")
    D0 = a_ * M_ * N_ - b_ * A_ * B_
    Dfun = lambda M, N, A, B: a_ * M * N - b_ * A * B
    # one step
    check(expand(Dfun(t * M_, N_, t * A_ + M_, B_) - (t * D0 - b_ * M_ * B_)) == 0, "(2.1) P-step: D' = tD - bMB")
    check(expand(Dfun(M_, t * N_, A_, t * B_ + N_) - (t * D0 - b_ * A_ * N_)) == 0, "(2.1) Q-step: D' = tD - bAN")
    gP = lambda s: s * D0 - b_ * M_ * B_
    gQ = lambda s: s * D0 - b_ * A_ * N_
    # cross two-step
    D2c = Dfun(X * M_, Y * N_, X * A_ + M_, Y * B_ + N_)
    check(expand(gP(X) * gQ(Y) - (a_ * b_ * (M_ * N_) ** 2 + D0 * D2c)) == 0,
          "(2.2) g_P(x) g_Q(y) = ab(MN)^2 + D*D2 (x to P, y to Q, either order)")
    # same side
    D2pp = Dfun(t1 * t2 * M_, N_, t1 * t2 * A_ + (t1 + t2) * M_, B_)
    check(expand(gP(t1) * gP(t2) - ((b_ * M_ * B_) ** 2 + D0 * D2pp)) == 0, "(2.3) g_P(t1) g_P(t2) = (bMB)^2 + D*D2")
    D2qq = Dfun(M_, t1 * t2 * N_, A_, t1 * t2 * B_ + (t1 + t2) * N_)
    check(expand(gQ(t1) * gQ(t2) - ((b_ * A_ * N_) ** 2 + D0 * D2qq)) == 0, "(2.3) g_Q(t1) g_Q(t2) = (bAN)^2 + D*D2")
    # wall identity
    check(expand(b_ * (A_ * N_ + M_ * B_) ** 2 - 4 * a_ * (M_ * N_) ** 2
                 - (b_ * (A_ * N_ - M_ * B_) ** 2 - 4 * D0 * M_ * N_)) == 0,
          "(2.4) b(AN + MB)^2 - 4a(MN)^2 = b(AN - MB)^2 - 4D MN")
    # product rule for closers
    G_ = symbols("g", positive=True)
    zP, zQ = b_ * M_ * B_ / D0, b_ * A_ * N_ / D0
    xg = (G_ + b_ * M_ * B_) / D0
    yg = (a_ * b_ * (M_ * N_) ** 2 / G_ + b_ * A_ * N_) / D0
    check(simplify((xg / zP - 1) * (yg / zQ - 1) - (1 + D0 / (b_ * A_ * B_))) == 0,
          "(2.5) on the closing curve gh = ab(MN)^2: (x/z_P - 1)(y/z_Q - 1) = 1 + D/(bAB)")
    # linear link for keys g = b N^2, h = a M^2
    xk = (b_ * N_ ** 2 + b_ * M_ * B_) / D0
    yk = (a_ * M_ ** 2 + b_ * A_ * N_) / D0
    check(simplify(N_ * yk - A_ * xk - M_) == 0 and simplify(a_ * M_ * xk - b_ * B_ * yk - b_ * N_) == 0,
          "(2.6) keys (g, h) = (bN^2, aM^2): Ny - Ax = M and aMx - bBy = bN")
    check(expand((xk * D0 - b_ * M_ * B_) * (yk * D0 - b_ * A_ * N_) - a_ * b_ * (M_ * N_) ** 2) == 0,
          "(2.6) those keys multiply to ab(MN)^2")
else:
    print("  sympy missing: symbolic identities skipped; numeric instances are checked below")

# ================================================================ 3. anatomy
print("\n== 3. Anatomy: build order = increasing size")
order = sorted(P + Q)
side = {p: "P" for p in P}
side.update({q: "Q" for q in Q})
st = State(a, b)
wall = Fr(4 * a, b)  # S^2 >= 4a/b
states = [st]
print("  step prime            side  D_before -> D_after         spot z            t/z        S          past wall  lpbelow")
for i, p in enumerate(order):
    s = side[p]
    Db = st.D
    z = st.spot(s) if Db > 0 else None
    nxt = st.add(p, s)
    # primes strictly between max(z, largest prime used) and p, not in the state (skipped primes)
    used = st.P + st.Q
    lo = max([int(z) if z is not None else 0] + used)
    skipped = 0
    if p < 10**7:
        skipped = sum(1 for r in range(lo + 1, p) if is_prime(r) and r not in used)
    pastwall = nxt.S() ** 2 >= wall
    zs = f"{float(z):.6f}" if z is not None else "-"
    print(f"  {i:>3}  {p:<17} {s}   {Db:>10} -> {nxt.D:<16} {zs:>18} {float(p / z) if z else 0:>10.6f}  {float(nxt.S()):.6f}  {str(pastwall):<5}  skipped {skipped}")
    st = nxt
    states.append(st)
check(st.D == 0, "build ends at D = 0")
# named states
S0 = State(a, b, [2, 5, 13], [3, 7, 11, 23, 43])
S1 = S0.add(103, "Q")
S2 = S1.add(37691, "P")
print(f"  S0 (after 43): M={S0.M} N={S0.N} A={S0.A} B={S0.B} D={S0.D} = {fstr(fac(S0.D))}")
print(f"  S1 (after 103): M={S1.M} N={S1.N} A={S1.A} B={S1.B} D={S1.D} = {fstr(fac(S1.D))}")
print(f"  S2 (after 37691): M={S2.M} N={S2.N} A={S2.A} B={S2.B} D={S2.D}")
check((S0.D, S1.D, S2.D) == (449060, 104462, 2), "D: 449060 -> 104462 -> 2")
zQ0 = S0.spot("Q"); zP1 = S1.spot("P")
print(f"  z_Q(S0) = {float(zQ0):.6f}, z_P(S0) = {float(S0.spot('P')):.6f}; 103 - z_Q = {float(103 - zQ0):.6f} = D1/D0 = {S1.D / S0.D:.6f}")
check(next_prime(int(zQ0)) == 103 and Fr(S1.D, S0.D) == 103 - zQ0, "103 = least prime above z_Q(S0); D1/D0 = 103 - z_Q")
print(f"  z_P(S1) = {zP1} = {float(zP1):.8f}")
check(next_prime(int(zP1)) == 37691 and 37691 * S1.D == 2 * (S1.M * S1.B + 1), "37691 = least prime above z_P(S1); 37691 * 104462 = 2(MB + 1)")
print(f"  M1*B1 + 1 = {S1.M * S1.B + 1} = {fstr(fac(S1.M * S1.B + 1))}")
# wall
for nm, s_ in (("S0", S0), ("S1", S1)):
    lhs = s_.S() ** 2 - Fr(4 * a, b)
    rhs = (Fr(s_.A, s_.M) - Fr(s_.B, s_.N)) ** 2 - Fr(4 * s_.D, b * s_.M * s_.N)
    bound = Fr(b, 4) * s_.M * s_.N * (Fr(s_.A, s_.M) - Fr(s_.B, s_.N)) ** 2
    print(f"  {nm}: S = {float(s_.S()):.6f} (2 sqrt(1/2) = {2 ** 0.5:.6f}); wall bound (b/4)MN(sP - sQ)^2 = {float(bound):.1f}; D = {s_.D}; past wall: {s_.D < bound}")
    check(lhs == rhs and ((lhs >= 0) == (s_.D <= bound)), f"(2.4) at {nm} exactly; past wall iff D <= bound")
# tau
for nm, s_ in (("S0", S0), ("S1", S1)):
    print(f"  tau({nm}) = ln D / ln MN = {log(s_.D) / log(s_.M * s_.N):.4f}; D/MN = {s_.D / (s_.M * s_.N):.3e}")
# two-step play from S0
print("  -- two-step floor plays from S0 (land on d = b = 2) --")
F = a * b * (S0.M * S0.N) ** 2 + b * S0.D
Ff = fac(F)
print(f"  F_cross = ab(MN)^2 + bD0 = {F} = {fstr(Ff)}; tau(F) = {len(divisors(Ff))}")
cP, cQ = b * S0.M * S0.B, b * S0.A * S0.N
plays = []
for d in divisors(Ff):
    e = F // d
    for first, c1, c2 in (("Q", cQ, cP), ("P", cP, cQ)):
        if (d + c1) % S0.D == 0 and (e + c2) % S0.D == 0:
            t1, t2 = (d + c1) // S0.D, (e + c2) // S0.D
            if t1 > 0 and t2 > 0:
                plays.append((first, t1, t2, d, e))
for first, t1, t2, d, e in plays:
    print(f"    {first}-first: t1 = {t1} (prime {is_prime(t1)}), t2 = {t2} (prime {is_prime(t2)}), D1 = {d}, E = {e}")
pairs = {(t1, t2) if first == "Q" else (t2, t1) for first, t1, t2, d, e in plays}
check(pairs == {(103, 37691)}, "cross form: one class-valid divisor pair {104462, 16887871160} (both orders); it gives 103 into Q, 37691 into P")
for nm, c in (("PP", cP), ("QQ", cQ)):
    Fs = c * c + b * S0.D
    fs = fac(Fs)
    hits = [(d, (d + c) // S0.D, (Fs // d + c) // S0.D) for d in divisors(fs)
            if (d + c) % S0.D == 0 and (Fs // d + c) % S0.D == 0]
    print(f"  F_{nm} = {Fs} = {fstr(fs)}; class-valid divisors: {hits}")
    check(hits == [], f"F_{nm}: no class-valid divisor")
print(f"  tau(F)/D0 = {len(divisors(Ff))}/{S0.D} = {len(divisors(Ff)) / S0.D:.3e} = 1/{S0.D / len(divisors(Ff)):.0f}")
# closing at the floor
print("  -- closing at S2 (D = b = 2) --")
K = a * b * (S2.M * S2.N) ** 2
Kf = fac(K)
core = S2.P + S2.Q
nint, good = 0, []
for g in divisors(Kf):
    h = K // g
    if (g + b * S2.M * S2.B) % S2.D == 0 and (h + b * S2.A * S2.N) % S2.D == 0:
        nint += 1
        xx, yy = (g + b * S2.M * S2.B) // S2.D, (h + b * S2.A * S2.N) // S2.D
        if all(xx % p and yy % p for p in core):
            good.append((g, h, xx, yy))
print(f"  K = ab(MN)^2 has tau(K) = {len(divisors(Kf))}; integer closings: {nint}; closings with x, y prime to every core prime: {len(good)}")
check(nint == 39366 and len(good) == 1, "39366 integer closings, exactly one with x, y coprime to the core")
g, h, xx, yy = good[0]
check((xx, yy) == (x, y) and g == 2 * S2.N ** 2 and h == S2.M ** 2, "it is g = 2N^2, h = M^2, i.e. x = MB + N^2, y = NA + M^2/2")
check(x == S2.M * S2.B + S2.N ** 2 and 2 * y == 2 * S2.N * S2.A + S2.M ** 2, "closer formulas at the floor")
check(S2.N * y - S2.A * x == S2.M and S2.M * x - 2 * S2.B * y == 2 * S2.N, "linear link Ny - Ax = M, Mx - 2By = 2N")
zp, zq = S2.spot("P"), S2.spot("Q")
print(f"  spots at S2: z_P = {zp}, z_Q = {zq}; x/z_P - 1 = {float(x / zp - 1):.4f}, y/z_Q - 1 = {float(y / zq - 1):.4f}")
check((x / zp - 1) * (y / zq - 1) == 1 + Fr(S2.D, b * S2.A * S2.B), "(2.5) product rule at S2")
# QR fingerprints
jx = jacobi(-S2.M * S2.B, x); jy = jacobi(-2 * S2.N * S2.A, y)
print(f"  Jacobi(-MB | x) = {jx}, Jacobi(-2NA | y) = {jy}")
check(jx == 1 and jy == 1, "forced fingerprints: -MB is a square mod x (N^2), -2NA is a square mod y (M^2)")
# factorisations quoted
print(f"  A2 = {S2.A} = {fstr(fac(S2.A))}; B1 = {S1.B} = {fstr(fac(S1.B))}; B0 = {S0.B} = {fstr(fac(S0.B))}")
print(f"  MB + 1 at S2 = {S2.M * S2.B + 1} = {fstr(fac(S2.M * S2.B + 1))}")

# ================================================================ 4. wall sizes at 1/2 and at 1
print("\n== 4. Fewest primes that can reach the AM-GM wall")
pr = primes_upto(400)
for rr in (Fr(1, 2), Fr(1)):
    s, k = Fr(0), 0
    while s * s < 4 * rr:
        s += Fr(1, pr[k]); k += 1
    s_prev = s - Fr(1, pr[k - 1])
    print(f"  r = {rr}: wall S >= {float(2 * rr ** 0.5 if rr != 1 else 2):.5f}; first {k - 1} primes give {float(s_prev):.6f}, first {k} give {float(s):.6f} (p_k = {pr[k - 1]})")
    check(k == (8 if rr == Fr(1, 2) else 59), f"r = {rr}: at least {k} primes before the wall can be crossed")
log_prim = sum(log10(p) for p in pr[:59])
print(f"  log10(product of the first 59 primes) = {log_prim:.2f}")

# ================================================================ 5. transfer lemmas (instances)
print("\n== 5. Transfer to r = 1")
check(Fr(2) * sP != sum(Fr(1, p) for p in P if p != 2), "2 sigma_P != sigma_{P minus 2} (doubling lemma, instance)")
check(1 / sQ - sP == sP and 1 / sP - sQ == sQ, "a one-side block R completing to r = 1 would need sigma_R = sigma_P (resp. sigma_Q)")

# ================================================================ 6. denominators
print("\n== 6. Denominators")
small = primes_upto(200)


def squarefree(n):
    return all(n % (p * p) for p in small if p * p <= n) and all(n % (p * p) for p in primes_upto(isqrt(n) + 1)) if n > 1 else True


ok = 0
for bb in range(6, 10001):
    f = fac(bb)
    if len(f) < 2 or any(e > 1 for e in f.values()):
        continue
    Pp = sorted(f)
    Ab = sum(bb // p for p in Pp)
    sb = Fr(Ab, bb)
    qs = [q for q in fac(Ab) if q > sb]
    if not qs:
        continue
    r = sb / qs[0]
    if r.denominator == bb and r < 1 and qs[0] not in Pp:
        ok += 1
n_comp = sum(1 for bb in range(6, 10001) if len(fac(bb)) >= 2 and all(e == 1 for e in fac(bb).values()))
print(f"  composite squarefree b <= 10^4: {n_comp}; realised by P = primes(b), Q = {{q}}, q | A_b, q > s_b: {ok}")
check(ok == n_comp, "every composite squarefree b <= 10^4 is a denominator (construction of Remark 4.2)")

# ================================================================ 7. the 101 solutions
print("\n== 7. The 101 solutions of the table")
here = os.path.dirname(os.path.abspath(__file__))
csvp = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "solutions.csv")
import csv
rows = list(csv.DictReader(open(csvp)))
print(f"  file: {os.path.basename(csvp)}; rows: {len(rows)}")
nbad = 0
pos = {"third_from_last": 0, "earlier": 0, "closing_pair": 0}
lower_at_cross = 0
floor_count = 0
table = []
for row in rows:
    Pp = [int(v) for v in row["P"].split()]
    Qq = [int(v) for v in row["Q"].split()]
    r = Fr(row["r"])
    sp_ = sum(Fr(1, p) for p in Pp); sq_ = sum(Fr(1, q) for q in Qq)
    good_row = (sp_ * sq_ == r and not set(Pp) & set(Qq) and all(prime_both(n) for n in Pp + Qq)
                and squarefree(r.denominator) and (prod(Pp) * prod(Qq)) % r.denominator == 0)
    if not good_row:
        nbad += 1
        print("  FAIL row", row["n"])
    # wall crossing position and lowering-step test
    od = sorted(Pp + Qq)
    sd = {p: "P" for p in Pp}; sd.update({q: "Q" for q in Qq})
    s_ = State(r.numerator, r.denominator)
    k = len(od)
    for i, p in enumerate(od):
        nxt = s_.add(p, sd[p])
        if nxt.S() ** 2 * r.denominator >= 4 * r.numerator:
            if i == k - 3:
                pos["third_from_last"] += 1
            elif i < k - 3:
                pos["earlier"] += 1
            else:
                pos["closing_pair"] += 1
            # lowering step: spot binding (z above every prime already used) and p = least prime above z
            if s_.D > 0:
                z = s_.spot(sd[p])
                used = s_.P + s_.Q
                if z > max(used, default=0) and next_prime(int(z)) == p:
                    lower_at_cross += 1
            break
        s_ = nxt
    pre = State(r.numerator, r.denominator, [p for p in od[:-2] if sd[p] == "P"], [q for q in od[:-2] if sd[q] == "Q"])
    floor_count += pre.D == r.denominator
    table.append((int(row["n"]), r, k, Pp, Qq))
check(nbad == 0, f"all {len(rows)} rows: product = r exactly, disjoint, all prime, b squarefree, b | MN")
print(f"  ratios: {len(set(t[1] for t in table))} distinct values; largest r = {max(t[1] for t in table)}")
print(f"  first crossing of the wall S >= 2 sqrt(r): third-from-last prime {pos['third_from_last']}, earlier {pos['earlier']}, among the last two {pos['closing_pair']}")
print(f"  crossing step is a lowering step (binding spot, least prime above it): {lower_at_cross}")
print(f"  state before the last two primes has D = b: {floor_count}")
print("  table (n | r | k | P | Q):")
for n, r, k, Pp, Qq in sorted(table, key=lambda t: (t[1], t[0])):
    print(f"  | {n} | {r} | {k} | {' '.join(map(str, Pp))} | {' '.join(map(str, Qq))} |")

big = sorted(set(BIG))
print(f"  numbers above 3.3e24: {len(big)}")
for n in big:
    if n in GP_PROVED:
        print(f"    {n}: proved prime (PARI/GP isprime)")
    else:
        print(f"    {n}: BPSW probable prime only (gp not found)" if not GP else f"    {n}: NOT proved prime by PARI/GP")
if GP:
    check(all(n in GP_PROVED for n in big), "every number above 3.3e24 proved prime (PARI/GP isprime)")

print("\nFAILURES:", len(FAILS))
for f in FAILS:
    print("  ", f)
