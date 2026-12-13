#!/usr/bin/env python3
"""Checks for gap-ladder/NOTE-2.md (claims C94 and C95).

Standard library only (fractions, decimal). Run from this folder:

    /usr/bin/python3 -I rungs2.py > rungs2.out

Part 1 (C94, RH). The period-2 cycle (h1, b1) = (1/3, 1), (h2, b2) = (3/10, 11/10) in exact rationals, with the
borderline equalities at the exact fixed point; the strict margins at eta = 1e-4 with b1 = 1 kept; the closed-form
collision exponent of Lemma 5.2 cross-checked against the general bookkeeping of NOTE-2 §6; the seed.

Part 2 (C95, unconditional). The quadratics (1 + 2a)((2 - h)r - h) <= (1 - b)r at r = (3 - 5h)/2 for each input,
their integer forms, discriminants and smaller roots (30 digits); the bound mu(h) <= (3/2)(1 - h) of Lemma 3.2 at
the roots (the four monotone pieces); the full bookkeeping of NOTE-2 §6 at h = h* + 1e-3, with (r, beta) strictly
inside the packing bound, every margin printed, and the same at h* - 1e-3 (where it must fail).

Exponents are logarithms to base V (the scale of the parents). The sup over the block exponent D in [0, h] is taken
on a grid of NGRID + 1 points; the function maximised has slope <= 1 in D (NOTE-2 §6), so the true sup is at most
the grid maximum plus 2*h/NGRID, which is added before any margin is reported.
"""
from decimal import Decimal, getcontext
from fractions import Fraction as F
import math

getcontext().prec = 40
NGRID = 20000


def fx(q, n=7):
    return f"{float(q):+.{n}e}"


# ---------------------------------------------------------------------------------------------------------------
# The collision exponent: NOTE-2 §6.  Input: h, beta, r (= log K), d (= log Delta_par), bound type.
# e(D) = log eps_D = max(beta + 2h - 2 - D, max(1, beta) + h - 2); T(D) = -e(D).
# E_spac = e + 2D + (1 - d) + r                                  (|t| <= 1, and 1 <= |t| < D: trivial bound)
# at R = T (all bounds nondecreasing in R):
#   trivial  e + 2D + max(T, 1 - d) + r
#   lindelof e + D + max(T, 1 - d) + r                           (RH)
#   pair k   e + D + 2kT + max(T, 1 - d) + r                     (exponent pair (k, k + 1/2), R >= D)
#   moment   e + D + (2M/A)T + (1 + 2/A)r + (1 - 2/A)max(T, 1 - d)   (int |zeta|^A << T^{M + eps}, R >= D)
# E(D) = max(E_spac, min(trivial, bound)); Ebar(D) = max_{D' <= D} E(D').
# Cexp = max(r + h, 2r, sup_D (h - D) + min(2r, Ebar(D))).
# ---------------------------------------------------------------------------------------------------------------

def E_of(D, h, beta, r, d, kind, par):
    e = max(beta + 2 * h - 2 - D, max(F(1), beta) + h - 2)
    T = -e
    big = max(T, 1 - d)
    spac = e + 2 * D + (1 - d) + r
    triv = e + 2 * D + big + r
    assert T >= D  # the deep bounds apply on the whole range R in [D, T]
    if kind == "lindelof":
        b = e + D + big + r
    elif kind == "pair":
        b = e + D + 2 * par * T + big + r
    elif kind == "moment":
        A, M = par
        b = e + D + (2 * M / A) * T + (1 + 2 / A) * r + (1 - 2 / A) * big
    else:
        b = triv
    return max(spac, min(triv, b))


def collision_exponent(h, beta, r, d, kind, par, n=NGRID, bound=True):
    best = max(r + h, 2 * r)
    run = None
    for i in range(n + 1):
        D = h * F(i, n)
        E = E_of(D, h, beta, r, d, kind, par)
        run = E if run is None else max(run, E)
        best = max(best, (h - D) + min(2 * r, run))
    return best + 2 * h / n if bound else best  # slope <= 1 (Ebar slope <= 2): grid error bound


# ---------------------------------------------------------------------------------------------------------------
# Part 1: C94 under RH
# ---------------------------------------------------------------------------------------------------------------

def C_rh(r, d, h, beta):
    """Closed form of Lemma 5.2 (log base U of KG + K^2 + max(U, Delta) G^3 K / (U Delta_par))."""
    return max(r + h, 2 * r, r + (1 - d) + max(F(1), beta) + 3 * h - 2)


def step_rh(r, d, h, beta):
    C = C_rh(r, d, h, beta)
    r_cw = (2 * r + 2 * h - C) / (2 - h)
    r_pk = (2 - h - beta) / (2 - h)
    return C, r_cw, r_pk, beta / (2 - h)


print("=" * 100)
print("PART 1. C94 (assumes RH): the period-2 cycle")
print("=" * 100)
h1, b1, h2, b2 = F(1, 3), F(1), F(3, 10), F(11, 10)
r0, d0 = F(6, 17), F(11, 17)
print("\nExact fixed point: (h1, b1) = (1/3, 1), (h2, b2) = (3/10, 11/10), (r0, d0) = (6/17, 11/17)")
C1, rcw1, rpk1, d1 = step_rh(r0, d0, h1, b1)
print(f"  step 1 terms r+h, 2r, spacing = {r0 + h1}, {2 * r0}, {r0 + (1 - d0) + b1 + 3 * h1 - 2};  C = {C1}")
print(f"         Caro-Wei output {rcw1}, packing {rpk1}, spacing d1 = {d1}")
r1 = min(rcw1, rpk1)
C2, rcw2, rpk2, d2 = step_rh(r1, d1, h2, b2)
print(f"  step 2 terms r+h, 2r, spacing = {r1 + h2}, {2 * r1}, {r1 + (1 - d1) + b2 + 3 * h2 - 2};  C = {C2}")
print(f"         Caro-Wei output {rcw2}, packing {rpk2}, spacing d = {d2}")
assert (rcw1, rpk1, d1) == (F(2, 5), F(2, 5), F(3, 5)) and (rcw2, rpk2, d2) == (r0, r0, d0)
tau = (h1 + (2 - h1) * h2) / (3 - h1)
print(f"  tau = (h1 + (2 - h1) h2)/(3 - h1) = {tau}")
assert tau == F(5, 16)
print("\n  Borderline equalities at the exact fixed point (the perturbation below makes each strict):")
print(f"    Lemma A at step 2:   r1 - (1 - 2 h2) = {r1 - (1 - 2 * h2)}   (equality)")
print(f"    tight packing:       1 - d0 - r0 = {1 - d0 - r0},  1 - d1 - r1 = {1 - d1 - r1}   (equality)")
print(f"    Lemma 4.1 boundary:  b1 - 1 = {b1 - 1}   (beta >= 1 allowed with equality)")
print(f"    step 1:              packing - Caro-Wei = {rpk1 - rcw1}   (equality)")
print(f"    spacing term = K^2:  b + 3h - 2 = {b1 + 3 * h1 - 2}, {b2 + 3 * h2 - 2}   (equality)")
print(f"    Lemma A at step 1:   r0 - (1 - 2 h1) = {r0 - (1 - 2 * h1)} = +1/51 (strict)")


def rh_margins(eta, verbose=True):
    h1, b1 = F(1, 3) + eta, F(1)
    h2, b2 = F(3, 10) + 2 * eta, F(11, 10) - 2 * eta
    r0, d0 = F(6, 17) - 2 * eta, F(11, 17) - 2 * eta
    C1, rcw1, rpk1, d1 = step_rh(r0, d0, h1, b1)
    r1 = min(rcw1, rpk1)
    C2, rcw2, rpk2, d0n = step_rh(r1, d1, h2, b2)
    r0n = min(rcw2, rpk2)
    m = {
        "LemA_1  r0 - (1 - 2h1)": r0 - (1 - 2 * h1),
        "LemA_2  r1 - (1 - 2h2)": r1 - (1 - 2 * h2),
        "r0-close  r0' - r0": r0n - r0,
        "d0-close  d0' - d0": d0n - d0,
        "Disj_1  d0 - h1": d0 - h1,
        "Disj_2  d1 - h2": d1 - h2,
        "pack_1  1 - d0 - r0": 1 - d0 - r0,
        "pack_2  1 - d1 - r1": 1 - d1 - r1,
        "b1 + 2h1 < 2": 2 - b1 - 2 * h1,
        "b2 + 2h2 < 2": 2 - b2 - 2 * h2,
        "b2 - 1 (b1 = 1 exactly)": b2 - 1,
        "h2 < h1 < 1/2": min(F(1, 2) - h1, h1 - h2),
    }
    tau = (h1 + (2 - h1) * h2) / (3 - h1)
    if verbose:
        print(f"\n  eta = {float(eta):g}: h1 = 1/3 + eta, b1 = 1, h2 = 3/10 + 2 eta, b2 = 11/10 - 2 eta, "
              f"r0 = 6/17 - 2 eta, d0 = 11/17 - 2 eta")
        print(f"    step 1: C = {float(C1):.7f}, r1 = min({float(rcw1):.7f}, {float(rpk1):.7f}) = {float(r1):.7f}, "
              f"d1 = {float(d1):.7f}")
        print(f"    step 2: C = {float(C2):.7f}, r0' = min({float(rcw2):.7f}, {float(rpk2):.7f}) = {float(r0n):.7f}, "
              f"d0' = {float(d0n):.7f}")
        for k, v in m.items():
            print(f"    {k:26s} {fx(v, 4)}")
        print(f"    tau(eta) = {float(tau):.7f}  (5/16 + {float((tau - F(5, 16)) / eta):.4f} eta)")
        # cross-check of the closed form against the general bookkeeping (Lindelof bound)
        for (rr, dd, hh, bb, CC) in ((r0, d0, h1, b1, C1), (r1, d1, h2, b2, C2)):
            g = collision_exponent(hh, bb, rr, dd, "lindelof", None, n=4000)
            print(f"    general bookkeeping vs closed form: {float(g):.7f} vs {float(CC):.7f} "
                  f"(grid bound {float(2 * hh / 4000):.1e})")
            assert CC <= g <= CC + 2 * hh / 4000
    return m, tau


m, _ = rh_margins(F(1, 10000))
assert all(v > 0 for v in m.values())
for eta in (F(1, 10 ** 6), F(1, 10 ** 8)):
    m, _ = rh_margins(eta, verbose=False)
    lin = {k: float(v / eta) for k, v in m.items() if k.startswith(("LemA_2", "r0-close", "d0-close"))}
    assert all(v > 0 for v in m.values())
    print(f"\n  eta = {float(eta):g}: all margins > 0; binding margins / eta: "
          + ", ".join(f"{k.split()[0]} {v:.4f}" for k, v in lin.items()))

print("\n  Seed (one step from a clean state, window exponent 0.6 > 1/2, von Koch): children at V1 = u0^(7/5),")
eta = F(1, 10000)
dseed, rseed = F(11, 17) - 2 * eta, F(6, 17) - 2 * eta
print(f"    cell length V1^d0 <-> g-interval of exponent (7/5)d0 - 4/5 = {float(F(7, 5) * dseed - F(4, 5)):.5f} > 0 "
      f"(Brun-Titchmarsh applies)")
print(f"    occupied cells >> V1^(1 - d0) = V1^{float(1 - dseed):.6f} >= V1^r0 = V1^{float(rseed):.6f}")
assert F(7, 5) * dseed - F(4, 5) > 0 and 1 - dseed > rseed

# ---------------------------------------------------------------------------------------------------------------
# Part 2: C95 unconditional
# ---------------------------------------------------------------------------------------------------------------
print()
print("=" * 100)
print("PART 2. C95 (unconditional): the stationary tree")
print("=" * 100)

RUNGS = [
    # name, kind, par, (a, b), claimed closed form (p, q, s): (p - sqrt(q))/s
    ("Trudgian-Yang M(14) <= 259/114", "moment", (F(14), F(259, 114)), (3225, 4313265, 2720)),
    ("Ivic M(178/13) <= 29/13", "moment", (F(178, 13), F(29, 13)), (1435, 854065, 1210)),
    ("Heath-Brown M(12) <= 2", "moment", (F(12), F(2)), (95, 3745, 80)),
    ("Bourgain pair (13/84, 55/84)", "pair", F(13, 84), (405, 68145, 340)),
    ("van der Corput pair (1/6, 2/3)", "pair", F(1, 6), (6, 15, 5)),
]


def ab(kind, par):
    if kind == "moment":
        A, M = par
        return 2 * (M - 1) / A, 2 / A
    return 2 * par, F(0)


def quadratic(a, b):
    """5(1+2a)h^2 - (15(1+2a) - 5(1-b))h + (6(1+2a) - 3(1-b)), scaled to coprime integers."""
    c2, c1, c0 = 5 * (1 + 2 * a), -(15 * (1 + 2 * a) - 5 * (1 - b)), 6 * (1 + 2 * a) - 3 * (1 - b)
    L = math.lcm(c2.denominator, c1.denominator, c0.denominator)
    v = [int(c * L) for c in (c2, c1, c0)]
    g = math.gcd(*v)
    return [x // g for x in v]


def smaller_root(q):
    A2, A1, A0 = (Decimal(x) for x in q)
    disc = A1 * A1 - 4 * A2 * A0
    return (-A1 - disc.sqrt()) / (2 * A2), int(disc)


print("\nQuadratics (1 + 2a)((2 - h)r - h) <= (1 - b) r at r = (3 - 5h)/2, a = 2(M - 1)/A, b = 2/A "
      "(pair (k, k + 1/2): a = 2k, b = 0)")
roots = {}
for name, kind, par, (p, qd, s) in RUNGS:
    a, b = ab(kind, par)
    q = quadratic(a, b)
    root, disc = smaller_root(q)
    closed = (Decimal(p) - Decimal(qd).sqrt()) / Decimal(s)
    # the closed form (p - sqrt(qd))/s must be the smaller root of q: compare up to a common scale
    same = abs(root - closed) < Decimal(10) ** -35
    print(f"  {name:34s} a = {str(a):8s} b = {str(b):6s} {q[0]}h^2 {q[1]:+d}h {q[2]:+d} = 0, disc {disc}")
    print(f"  {'':34s} smaller root {root:.30f}  = ({p} - sqrt({qd}))/{s}: {same}")
    assert same
    roots[name] = root

hstar = roots[RUNGS[0][0]]
print(f"\n  h* = {hstar:.25f}")


def mu_check(t):
    """Lemma 3.2: mu(t) <= (3/2)(1 - t) for 5/12 < t <= 0.44, piece by piece (exact)."""
    out = []
    s_star = F(3, 2) * (1 - t)
    # (i) sigma in (1/2, 7/10]: Ingham; f increasing (f' = 2 - 3(1-t)/(2-s)^2 > 0); value at 7/10
    fi = (1 - t) * F(3, 10) * 3 / (2 - F(7, 10)) + 2 * F(7, 10) - 1
    di = 2 - 3 * (1 - t) / (2 - F(7, 10)) ** 2
    out.append(("(i)   Ingham, sigma <= 7/10", s_star - fi, di))
    # (ii) [7/10, 4/5): Guth-Maynard 15/(3 + 5s); f' = 2 - 120(1-t)/(3+5s)^2 >= value at s = 7/10
    fii = (1 - t) * F(1, 5) * 15 / (3 + 5 * F(4, 5)) + 2 * F(4, 5) - 1
    dii = 2 - 120 * (1 - t) / (3 + 5 * F(7, 10)) ** 2
    out.append(("(ii)  Guth-Maynard, [7/10, 4/5)", s_star - fii, dii))
    # (iii) [4/5, 7/8): Ivic 3/(2s); constraint 3/(2s) >= 1/(1-t) iff s <= s*; f' = 2 - 3(1-t)/(2 s^2) at s = 4/5
    diii = 2 - 3 * (1 - t) / (2 * F(4, 5) ** 2)
    out.append(("(iii) Ivic, [4/5, 7/8): s* in range", min(s_star - F(4, 5), F(7, 8) - s_star), diii))
    # (iv) [7/8, 1): A <= 12/7 < 1/(1 - t): the constraint fails
    out.append(("(iv)  sigma >= 7/8 excluded", 1 / (1 - t) - F(12, 7), None))
    return out


print("\nLemma 3.2 (mu(h) <= (3/2)(1 - h)) at h* - 1e-3, h*, h* + 1e-3: margin of each piece; lower bound for f'")
for t in (F(str(hstar)) - F(1, 1000), F(str(hstar)), F(str(hstar)) + F(1, 1000)):
    for name, marg, slope in mu_check(t):
        sl = "" if slope is None else f"  f' >= {float(slope):.3f}"
        print(f"  h = {float(t):.6f} {name:38s} margin {fx(marg, 3)}{sl}")
        assert marg > 0 and (slope is None or slope > 0)
print(f"  sigma* = (3/2)(1 - h*) = {Decimal(3) / 2 * (1 - hstar):.6f}")


def margins_unc(h, r, beta, kind, par, n=NGRID, bound=True):
    d = beta / (2 - h)
    Cexp = collision_exponent(h, beta, r, d, kind, par, n, bound)
    Cmax = 2 * h + h * r  # 2(r + h) - (2 - h) r: stationary target
    a, b = ab(kind, par)
    X = (2 - h) * r - h
    kink = beta + h - 1
    return {
        "LemA   r - (3 - 5h)/2": r - (3 - 5 * h) / 2,
        "Pack   (2-h-beta)/(2-h) - r": (2 - h - beta) / (2 - h) - r,
        "CS     Cmax - Cexp": Cmax - Cexp,
        "Disj   beta - h(2-h)": beta - h * (2 - h),
        "beta + 2h < 2 (same parent)": 2 - 2 * h - beta,
        "h < 1/2": F(1, 2) - h,
        "kink - X  (D* region)": kink - X,
        "T(X) - (1 - d)": (X + X) - (1 - d),
        "1 - d - h (range 1 <= |t| < J)": 1 - d - h,
        "seed: d - 6/13 (h0 = 7/10)": d - F(6, 13),
        "seed: 1 - d - r": 1 - d - r,
    }, Cexp, Cmax, d


def search(h, kind, par):
    """Search in floating point (grid n = 800, no grid bound) for (r, beta) maximising the smallest of LemA, Pack,
    CS; the chosen point is then re-checked in exact rationals with the grid bound."""
    hf = float(h)
    parf = tuple(float(x) for x in par) if isinstance(par, tuple) else (float(par) if par is not None else None)
    r_lo = (3 - 5 * hf) / 2
    best = None
    for i in range(1, 40):
        r = r_lo + i / 20000
        for j in range(1, 40):
            beta = (2 - hf) * (1 - r) - j / 10000
            m, *_ = margins_unc(hf, r, beta, kind, parf, n=800, bound=False)
            v = min(m["LemA   r - (3 - 5h)/2"], m["Pack   (2-h-beta)/(2-h) - r"], m["CS     Cmax - Cexp"])
            if best is None or v > best[0]:
                best = (v, F(i, 20000), F(j, 10000))
    v, di, dj = best
    r = (3 - 5 * h) / 2 + di
    return v, r, (2 - h) * (1 - r) - dj


for sign, label in ((1, "h* + 1e-3"), (-1, "h* - 1e-3")):
    print(f"\nFull bookkeeping at h = (root of each rung) {label}, (r, beta) searched strictly below tight packing")
    if sign > 0:
        print(f"(search in floating point; the chosen point re-checked in exact rationals, sup over D on {NGRID + 1}")
        print("points plus the grid bound)")
    for name, kind, par, _ in RUNGS:
        h = F(math.ceil(roots[name] * 10 ** 9), 10 ** 9) + sign * F(1, 1000)
        v, r, beta = search(h, kind, par)
        if sign > 0:
            m, Cexp, Cmax, d = margins_unc(h, r, beta, kind, par)
            print(f"  {name}: h = {float(h):.9f}, r = {float(r):.6f}, beta = {float(beta):.6f}, d = {float(d):.6f}")
            print(f"    Cexp <= {float(Cexp):.7f} < Cmax = {float(Cmax):.7f}")
            for k, val in m.items():
                print(f"    {k:30s} {fx(val, 3)}")
            assert all(val > 0 for val in m.values())
        else:
            print(f"  {name}: h = {float(h):.9f}: best min(LemA, Pack, CS) found = {fx(v, 3)} (< 0)")
            assert v < 0

print("  (At h* - 1e-3 this is a sanity check only: every (r, beta) searched fails. The threshold of the")
print("  bookkeeping is given by the quadratic above, derived in NOTE-2 §8.)")
print("\nAll assertions passed.")
