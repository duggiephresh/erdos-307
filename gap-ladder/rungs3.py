#!/usr/bin/env python3
"""Checks for gap-ladder/NOTE-3.md (Theorems 6 and 7).

Standard library only (fractions, decimal). Run from this folder:

    python3 -I rungs3.py > rungs3.out

Part 1 (Theorem 6, RH). The limit point of the clustered period-2 cycle in exact arithmetic in Q(sqrt 801): the
quadratic 4x^2 - 31x + 10 = 0, the closure r_A = 2y/(2 - y), tau* = (87 - sqrt 801)/188, the identity s_A - x = 1/4,
the five active constraints, the interval of admissible beta_A in closed form, and the slack of every other
constraint.

Part 2 (Theorem 6, RH). A rational cycle just above tau*: every condition of NOTE-3 §3 at both steps, in exact
rationals, with its slack; the closure of the state exponents; tau and its distance to tau* and 5/16; the explicit
size condition of Lemma C; the vacuity of Lemma C(ii) at this point; the seed of NOTE-3 §6.5.

Part 3 (Theorem 7). The cap c(h) = min(2h, (1 + h)/2) of (L2): its agreement with max(h, min(2h, (1 + h)/2)) and
with the bound c(x) <= (13x + 1)/8 (equality only at x = 1/3); the exact value of NOTE-2's (6.3) (the min(2r, .) of
NOTE-2 (5.1), floor E_spac) at points where it attains c(h), for h in [1/3, 1), and the example where it exceeds the
cap max(h, min(2h, 1 - h)) read off Corollary 5.3; a scan of (6.3) on a rational grid against c(h); the pairing
inequality in exact rationals: the two linear pieces of the bracket, a scan over x in (0, 1) in steps of 1/2400, the
unique zero at (x, y) = (1/3, 3/10); and the per-step caps of the cycle of Part 2 against the cap of Theorem 7
(step A lies outside the class covered by Theorem 7).

Part 4 (remarks, not claims). The A-optimised unconditional root of NOTE-3 Remark 8.1; the tau values quoted in
Remark 8.2.

Exponents are logarithms to base V (the scale of the parents of the step). Every o(1) of the note is absent here:
the conditions are checked as strict inequalities between fixed rationals, which is what NOTE-3 §3 requires.
"""
from decimal import Decimal, getcontext
from fractions import Fraction as F

getcontext().prec = 40
FAILS = []


def fx(q, n=6):
    return f"{float(q):+.{n}e}"


def check(name, slack, strict=True, width=56):
    ok = slack > 0 if strict else slack >= 0
    if not ok:
        FAILS.append(name)
    rel = ">" if strict else ">="
    print(f"    {name:<{width}} {fx(slack)}   ({rel} 0: {'ok' if ok else 'FAIL'})")
    return ok


# ---------------------------------------------------------------------------------------------------------------
# Exact arithmetic in Q(sqrt 801)
# ---------------------------------------------------------------------------------------------------------------
R = 801


class Q:
    """a + b*sqrt(801) with rational a, b."""

    def __init__(self, a, b=0):
        self.a, self.b = F(a), F(b)

    @staticmethod
    def c(v):
        return v if isinstance(v, Q) else Q(v)

    def __add__(self, o):
        o = Q.c(o)
        return Q(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-Q.c(o))

    def __rsub__(self, o):
        return Q.c(o) - self

    def __mul__(self, o):
        o = Q.c(o)
        return Q(self.a * o.a + R * self.b * o.b, self.a * o.b + self.b * o.a)

    __rmul__ = __mul__

    def inv(self):
        n = self.a * self.a - R * self.b * self.b
        assert n != 0
        return Q(self.a / n, -self.b / n)

    def __truediv__(self, o):
        return self * Q.c(o).inv()

    def __rtruediv__(self, o):
        return Q.c(o) * self.inv()

    def sign(self):
        a, b = self.a, self.b
        if b == 0:
            return (a > 0) - (a < 0)
        if a == 0:
            return (b > 0) - (b < 0)
        if (a > 0) == (b > 0):
            return 1 if a > 0 else -1
        # opposite signs: compare a^2 with 801 b^2
        d = a * a - R * b * b
        s = (d > 0) - (d < 0)
        return s if a > 0 else -s

    def is_zero(self):
        return self.a == 0 and self.b == 0

    def dec(self):
        return Decimal(self.a.numerator) / Decimal(self.a.denominator) + \
            Decimal(self.b.numerator) / Decimal(self.b.denominator) * Decimal(R).sqrt()

    def __repr__(self):
        return f"{self.a} + ({self.b})*sqrt801"


def qcheck(name, val, strict=True, width=56):
    s = val.sign()
    ok = s > 0 if strict else s >= 0
    if not ok:
        FAILS.append(name)
    rel = ">" if strict else ">="
    print(f"    {name:<{width}} {float(val.dec()):+.6e}   ({rel} 0: {'ok' if ok else 'FAIL'})")


def qzero(name, val, width=56):
    ok = val.is_zero()
    if not ok:
        FAILS.append(name)
    print(f"    {name:<{width}} {'= 0 exactly' if ok else 'NONZERO: ' + repr(val)}")


# ---------------------------------------------------------------------------------------------------------------
# The step model of NOTE-3 §3.  Logarithms to base V.
#   Ordinary step (NOTE-2, beta >= 1):  C = max(r + h, 2r, r + (1 - s) + beta + 3h - 2)
#   Clustered step (Prop. C2, cluster exponent e, r_c = r - e):
#     C = max(r_c + h, 2 r_c, 2 r_c + h - (1 + e)/3,                                  [KG, K^2, Lemma C term]
#             r_c + (1 - s) + beta + 3h - 2,                                             [T3]
#             r_c + (1 - s) + 3h + beta/2 + l/2 - 2)        with l = 1 - e             [T4, L_max = V^l]
#   Output: r' < (2 r_c + 2h - C)/(2 - h),  s' = beta/(2 - h).
# ---------------------------------------------------------------------------------------------------------------

def terms_cl(r, s, h, beta, e, l=None):
    l = 1 - e if l is None else l
    rc = r - e
    return {
        "diagonal  r_c + h": rc + h,
        "K^2       2 r_c": 2 * rc,
        "Lemma C   2 r_c + h - (1 + e)/3": 2 * rc + h - (1 + e) / 3,
        "T3        r_c + (1 - s) + beta + 3h - 2": rc + (1 - s) + beta + 3 * h - 2,
        "T4        r_c + (1 - s) + 3h + beta/2 + l/2 - 2": rc + (1 - s) + 3 * h + beta / 2 + l / 2 - 2,
    }


def terms_ord(r, s, h, beta):
    assert beta >= 1
    return {
        "diagonal  r + h": r + h,
        "K^2       2 r": 2 * r,
        "T3        r + (1 - s) + beta + 3h - 2": r + (1 - s) + beta + 3 * h - 2,
    }


def out_r(rc, h, C):
    return (2 * rc + 2 * h - C) / (2 - h)


def tau2(x, y):
    """log D / log S along generations 2j for the period-2 cycle (x first): NOTE-2 §7."""
    return (x + (2 - x) * y) / (3 - x)


# ---------------------------------------------------------------------------------------------------------------
# Part 1
# ---------------------------------------------------------------------------------------------------------------
print("=" * 112)
print("PART 1. Theorem 6 (assumes RH): the limit point of the clustered period-2 cycle, exact in Q(sqrt 801)")
print("=" * 112)

x = Q(F(31, 8), F(-1, 8))                  # (31 - sqrt 801)/8
print(f"\n  x* = (31 - sqrt801)/8 = {x.dec():.25f}")
qzero("4x*^2 - 31x* + 10", 4 * x * x - 31 * x + 10)
qcheck("x* - 1/3", x - F(1, 3))
qcheck("11/25 - x*  (x* < 1/2 as well)", F(11, 25) - x)

e = 3 * x - 1
rc = x
rA = rc + e                                # = 4x - 1
rB = 2 * x / (2 - x)                       # K^2 at step A: output 2x/(2 - x)
y = (1 - rB) / 2                           # Lemma A at step B with equality
sA = 1 / (2 - y)                           # beta_B = 1
print(f"  e  = 3x* - 1            = {e.dec():.15f}")
print(f"  r_A = 4x* - 1           = {rA.dec():.15f}   (cluster exponent r_c = r_A - e = x*)")
print(f"  r_B = 2x*/(2 - x*)      = {rB.dec():.15f}")
print(f"  y* = (1 - r_B)/2        = {y.dec():.15f}   = (2 - 3x*)/(2(2 - x*)): ", end="")
print("ok" if (y - (2 - 3 * x) / (2 * (2 - x))).is_zero() else "MISMATCH")
print(f"  s_A = 1/(2 - y*)        = {sA.dec():.15f}")
print("\n  Exact identities at the limit point:")
qzero("closure  r_A - 2y*/(2 - y*)", rA - 2 * y / (2 - y))
tau = tau2(x, y)
qzero("tau(x*, y*) - (2 - x*)/(2(3 - x*))", tau - (2 - x) / (2 * (3 - x)))
qzero("tau(x*, y*) - (87 - sqrt801)/188", tau - Q(F(87, 188), F(-1, 188)))
qzero("s_A - x* - 1/4", sA - x - F(1, 4))
qzero("94 tau*^2 - 87 tau* + 18", 94 * tau * tau - 87 * tau + 18)
print(f"\n  tau* = (87 - sqrt801)/188 = {tau.dec():.25f}")
print(f"  5/16 - tau*             = {(F(5, 16) - tau).dec():.6e}")

print("\n  The five active constraints (each = 0 exactly at the limit point):")
qzero("step A, diagonal = K^2:      (r_c + x) - 2 r_c", (rc + x) - 2 * rc)
qzero("step A, Lemma C  = K^2:      x - (1 + e)/3", x - (1 + e) / 3)
qzero("step A output = 2x/(2 - x):  (2r_c + 2x - 2r_c)/(2 - x) - r_B", (2 * x) / (2 - x) - rB)
qzero("step B, Lemma A:             r_B - (1 - 2y)", rB - (1 - 2 * y))
qzero("step B output = 2y/(2 - y):  closure r_A", 2 * y / (2 - y) - rA)

print("\n  beta_A interval (closed forms; s_B = beta_A/(2 - x*)):")
lo = (6 - 13 * x) / 2
hi_cl = F(1, 2) + x
hi_U = F(3, 2) - 2 * x
# verify the closed forms against the defining inequalities
qzero("lower end: T3 at B = 2 r_B  <=>  beta_A = (2 - x)(3y - r_B)", (2 - x) * (3 * y - rB) - lo)
sA_ = sA
qzero("upper end: T4 at A = 2 r_c (l = 1 - e)  <=>  beta_A = 1/2 + x",
      2 * (1 + sA_ - 2 * x) - (1 - e) - hi_cl)
qzero("upper end with l = 1: beta_A = 3/2 - 2x", 2 * (F(1, 2) + sA_ - 2 * x) - hi_U)
print(f"    (6 - 13x*)/2 = {lo.dec():.10f} <= beta_A <= 1/2 + x* = {hi_cl.dec():.10f}"
      f"   (<= 3/2 - 2x* = {hi_U.dec():.10f} if L_max = V)")
qcheck("interval nonempty: (3/2 - 2x*) - (6 - 13x*)/2", hi_U - lo)

bA = F(41, 50)
print(f"\n  Slack of every other constraint at the limit point, beta_A = {bA}, beta_B = 1:")
sB = bA / (2 - x)
TA = terms_cl(rA, sA, x, bA, e)
for k, v in TA.items():
    qcheck(f"A: 2 r_c - [{k.split('  ')[0]}]", 2 * rc - v, strict=False)
qcheck("A: T4 with l = 1 instead (L_max = V)", 2 * rc - terms_cl(rA, sA, x, bA, e, l=1)["T4        r_c + (1 - s) + 3h + beta/2 + l/2 - 2"])
qcheck("A: Lemma A  r_A - (1 - 2x)   (= 2e)", rA - (1 - 2 * x))
qcheck("A: separation  s_A - x       (= 1/4)", sA - x)
qcheck("A: Prop. C2 / Lemma C  2 - beta_A - 3x", 2 - bA - 3 * x)
qcheck("A: far classes  l - beta_A = 1 - e - beta_A", 1 - e - bA)
qcheck("A: cluster holds r_c + s_A <= l:  1 - e - r_c - s_A", 1 - e - rc - sA)
qcheck("A: packing  (2 - x - beta_A)/(2 - x) - r_B", (2 - x - bA) / (2 - x) - rB)
TB = terms_ord(rB, sB, y, F(1))
for k, v in TB.items():
    qcheck(f"B: 2 r_B - [{k.split('  ')[0]}]", 2 * rB - v, strict=False)
qcheck("B: separation  s_B - y", sB - y)
qcheck("B: beta_B + 2y < 2:  1 - 2y", 1 - 2 * y)
qcheck("B: packing  (1 - y)/(2 - y) - r_A", (1 - y) / (2 - y) - rA)
qcheck("B: Lemma A  r_B - (1 - 2y)   (= 0: the perturbation)", rB - (1 - 2 * y), strict=False)

# ---------------------------------------------------------------------------------------------------------------
# Part 2
# ---------------------------------------------------------------------------------------------------------------
print()
print("=" * 112)
print("PART 2. Theorem 6 (assumes RH): a rational cycle just above tau*, exact rationals")
print("=" * 112)

x = F(843, 2500)           # 0.3372 < x*
e = 3 * x - 1              # 29/2500
bA = F(41, 50)
bB = F(1)
y = F(148613, 500000)      # 0.297226
rA = F(349097, 1000000)
sA = F(587275, 1000000)
rB = F(40557, 100000)
sB = F(493143, 1000000)
print(f"\n  step A (clustered): h = x = {x}, e = {e}, beta_A = {bA};   step B (ordinary): h = y = {y}, beta_B = {bB}")
print(f"  state at A: (r_A, s_A) = ({rA}, {sA});   state at B: (r_B, s_B) = ({rB}, {sB})")

print("\n  Step A:")
rc = rA - e
TA = terms_cl(rA, sA, x, bA, e)
CA = max(TA.values())
for k, v in TA.items():
    print(f"    term {k:<48} {float(v):.9f}" + ("   <- C" if v == CA else ""))
oA = out_r(rc, x, CA)
print(f"    C_A = {float(CA):.9f};  Caro-Wei output (2 r_c + 2x - C_A)/(2 - x) = {float(oA):.9f};  s' = beta_A/(2 - x) = {float(bA / (2 - x)):.9f}")
check("A: Lemma A (global, before clustering)  r_A - (1 - 2x)", rA - (1 - 2 * x))
check("A: Lemma A range  1/2 - x", F(1, 2) - x)
check("A: separation  s_A - x", sA - x)
check("A: diagonal below K^2:  r_c - x", rc - x)
check("A: Lemma 4.1 range  2 - 2x - beta_A", 2 - 2 * x - bA)
check("A: Prop. C2 / Lemma C  2 - 3x - beta_A", 2 - 3 * x - bA)
check("A: cluster exponent  e > 0", e)
check("A: L_max >= Delta:  (1 - e) - beta_A", (1 - e) - bA, strict=False)
check("A: Delta_par <= V:  1 - s_A", 1 - sA, strict=False)
check("A: cluster holds K_c points:  (1 - e) - r_c - s_A", (1 - e) - rc - sA, strict=False)
check("A: closure  output - r_B", oA - rB)
check("A: closure  beta_A/(2 - x) - s_B", bA / (2 - x) - sB)
check("A: packing  (2 - x - beta_A)/(2 - x) - r_B   (consequence)", (2 - x - bA) / (2 - x) - rB)
TA1 = terms_cl(rA, sA, x, bA, e, l=1)
CA1 = max(TA1.values())
check("A: closure with T4 at l = 1 (L_max = V; not needed)", out_r(rc, x, CA1) - rB)

print("\n  Step B:")
TB = terms_ord(rB, sB, y, bB)
CB = max(TB.values())
for k, v in TB.items():
    print(f"    term {k:<48} {float(v):.9f}" + ("   <- C" if v == CB else ""))
oB = out_r(rB, y, CB)
print(f"    C_B = {float(CB):.9f};  Caro-Wei output (2 r_B + 2y - C_B)/(2 - y) = {float(oB):.9f};  s' = beta_B/(2 - y) = {float(bB / (2 - y)):.9f}")
check("B: Lemma A  r_B - (1 - 2y)", rB - (1 - 2 * y))
check("B: Lemma A range  1/2 - y", F(1, 2) - y)
check("B: separation  s_B - y", sB - y)
check("B: Lemma 4.1 range  2 - 2y - beta_B", 2 - 2 * y - bB)
check("B: Lemma 4.1 without the G/U term  beta_B - 1", bB - 1, strict=False)
check("B: closure  output - r_A", oB - rA)
check("B: closure  beta_B/(2 - y) - s_A", bB / (2 - y) - sA)
check("B: packing  (2 - y - beta_B)/(2 - y) - r_A   (consequence)", (2 - y - bB) / (2 - y) - rA)

t = tau2(x, y)
tstar = (Decimal(87) - Decimal(801).sqrt()) / 188
td = Decimal(t.numerator) / Decimal(t.denominator)
print(f"\n  tau = (x + (2 - x) y)/(3 - x) = {t} = {td:.12f}")
print(f"  tau - tau*  = {float(td - tstar):+.4e}")
print(f"  5/16 - tau  = {float(F(5, 16) - t):+.4e}")
check("5/16 - tau", F(5, 16) - t)

print("\n  Explicit size conditions at step A (Lemma C, Prop. C2):")
ex = 2 - bA - 3 * x
print(f"    5 Delta G^3/U^2 <= 1/2  <=>  U^({float(ex):.4f}) >= 10  <=>  U >= 10^{float(1 / ex):.3f}")
print(f"    G <= U/30               <=>  U^({float(1 - x):.4f}) >= 30")
print("  Lemma C(ii) is vacuous at step A: a curved triple needs d1 d2 (d1 + d2) |Phi''|/2 >= 1 - eta0 G >= 1/2,")
print("  while d1 d2 (d1 + d2) < G^3/32 and |Phi''| <= 9 L_max/U^2 give at most (9/64) U^(3x + l - 2), exponent:")
check("  -(3x + (1 - e) - 2)  (exponent <= 0, so the bound is 9/64 < 1/2)", -(3 * x + (1 - e) - 2), strict=False)

print("\n  Seed (NOTE-3 §6.5): one clean state, window G0 = u0^(3/5) (von Koch), children at scale V1 = u0^(7/5):")
check("h0 - 1/2  (von Koch needs h0 > 1/2)", F(3, 5) - F(1, 2))
check("cells: (7/5) s_A - 4/5", F(7, 5) * sA - F(4, 5))
check("count: (1 - s_A) - r_A", (1 - sA) - rA)

# ---------------------------------------------------------------------------------------------------------------
# Part 3
# ---------------------------------------------------------------------------------------------------------------
print()
print("=" * 112)
print("PART 3. Theorem 7: the pairing inequality, exact rationals")
print("=" * 112)
T = F(5, 16)


def cap(h):
    """The cap of (L2): c(h) = min(2h, (1 + h)/2)."""
    return min(2 * h, (1 + h) / 2)


def cap_max_form(h):
    return max(h, min(2 * h, (1 + h) / 2))


def cap_v1(h):
    """The cap read off Corollary 5.3, max(h, min(2h, 1 - h)) (not valid for 1/3 < h < 1/2)."""
    return max(h, min(2 * h, 1 - h))


def C63(r, s, h, b):
    """NOTE-2 (6.3) with E(lam) = max(lam + r, E_spac(lam)), E_spac = e + 2 lam + (1 - s) + r,
    e(lam) = max(b + 2h - 2 - lam, max(1, b) + h - 2): the exact supremum over lam in [0, h] of
    (h - lam) + min(2r, E(lam)), a piecewise linear function, taken over its breakpoints."""
    m1 = max(F(1), b)
    lines = [(F(1), r),                                   # lam + r
             (F(1), b + 2 * h - 1 - s + r),               # E_spac before the kink
             (F(2), m1 + h - 1 - s + r),                  # E_spac after the kink
             (F(0), 2 * r)]                               # 2r
    pts = {F(0), h}
    for i1 in range(len(lines)):
        for i2 in range(i1 + 1, len(lines)):
            (a1, c1), (a2, c2) = lines[i1], lines[i2]
            if a1 != a2:
                z = (c2 - c1) / (a1 - a2)
                if 0 <= z <= h:
                    pts.add(z)

    def g(lam):
        E = max(lam + r, max(b + 2 * h - 2 - lam, m1 + h - 2) + 2 * lam + (1 - s) + r)
        return (h - lam) + min(2 * r, E)
    return max(r + h, 2 * r, max(g(z) for z in pts))


print("\n  The cap c(h) = min(2h, (1 + h)/2) of (L2), on x = k/2400, 0 < k < 2400:")
N = 2400
bad_eq, bad_adm, eqs = [], [], []
for k in range(1, N):
    xx = F(k, N)
    if cap(xx) != cap_max_form(xx):
        bad_eq.append(xx)
    sl = (13 * xx + 1) / 8 - cap(xx)
    if sl < 0:
        bad_adm.append(xx)
    if sl == 0:
        eqs.append(xx)
print(f"    c(h) = max(h, min(2h, (1 + h)/2)) at every scan point: {'ok' if not bad_eq else 'MISMATCH'}")
print(f"    c(x) <= (13x + 1)/8 at every scan point: {'ok' if not bad_adm else 'FAIL'};  equality at {eqs}")
print(f"    c >= Cor. 5.3 cap max(h, min(2h, 1 - h)) at every scan point: "
      f"{'ok' if all(cap(F(k, N)) >= cap_v1(F(k, N)) for k in range(1, N)) else 'FAIL'}")
if bad_eq:
    FAILS.append("cap forms differ")
if bad_adm or eqs != [F(1, 3)]:
    FAILS.append("cap admissibility")

print("\n  NOTE-2 (6.3) (min(2r, .) of (5.1), floor E_spac) at r + s = 1, s = h + 1/1000, beta = 1/100:")
print("  certified 2r + 2h - C against c(h); r' = (2r + 2h - C)/(2 - h); output packing r' + beta/(2 - h) <= 1")
for hh in [F(1, 3), F(2, 5), F(9, 20), F(1, 2), F(3, 5), F(3, 4), F(9, 10)]:
    ss = hh + F(1, 1000)
    rr = 1 - ss
    bb = F(1, 100)
    cert = 2 * rr + 2 * hh - C63(rr, ss, hh, bb)
    rp = cert / (2 - hh)
    lemA = (rr > 1 - 2 * hh) if hh <= F(1, 2) else True
    ok = cert == cap(hh) and lemA and rp + bb / (2 - hh) <= 1 and ss > hh and bb < 2 - 2 * hh
    if not ok:
        FAILS.append(f"attainment at h = {hh}")
    print(f"    h = {str(hh):<5} certified {str(cert):<11} c(h) = {str(cap(hh)):<9} "
          f"Cor. 5.3 cap {str(cap_v1(hh)):<6} {'attained' if ok else 'FAIL'}")
rr, ss, hh, bb = F(2, 5), F(3, 5), F(2, 5), F(3, 10)
rp = (2 * rr + 2 * hh - C63(rr, ss, hh, bb)) / (2 - hh)
print(f"  example (r, s, h, beta) = (2/5, 3/5, 2/5, 3/10): r' = {rp}, Cor. 5.3 cap {cap_v1(hh) / (2 - hh)}, "
      f"c(h)/(2 - h) = {cap(hh) / (2 - hh)}")
check("  r' - Cor. 5.3 cap  (> 0: (L2) with the Cor. 5.3 cap fails here)", rp - cap_v1(hh) / (2 - hh))
check("  c(h)/(2 - h) - r'", cap(hh) / (2 - hh) - rp, strict=False)

print("\n  (6.3) on a rational grid: r, s in (0, 1) step 1/24 with s > h, r + s <= 1, r > 1 - 2h if h <= 1/2;")
print("  beta in {1/20, 1/5, 2/5, 3/5, 4/5, 1, 6/5} with beta < 2 - 2h; h in {k/24 : 1 <= k <= 23}:")
worst, npts = None, 0
for kh in range(1, 24):
    hh = F(kh, 24)
    for i in range(0, 24):
        rr = F(i, 24)
        for j in range(1, 24):
            ss = F(j, 24)
            if ss <= hh or rr + ss > 1 or (hh <= F(1, 2) and rr <= 1 - 2 * hh):
                continue
            for bb in [F(1, 20), F(1, 5), F(2, 5), F(3, 5), F(4, 5), F(1), F(6, 5)]:
                if bb >= 2 - 2 * hh:
                    continue
                npts += 1
                sl = cap(hh) - (2 * rr + 2 * hh - C63(rr, ss, hh, bb))
                if worst is None or sl < worst[0]:
                    worst = (sl, hh, rr, ss, bb)
print(f"    {npts} points; least c(h) - (2r + 2h - C) = {worst[0]} at (h, r, s, beta) = {worst[1:]}")
check("  least c(h) - (2r + 2h - C) on the grid", worst[0], strict=False)


def bracket(xx):
    """Lower bound for x + (2 - x) y - T(3 - x) over the y allowed after a step with window x."""
    yb = (1 - cap(xx) / (2 - xx)) / 2        # y >= this when y < 1/2 (Lemma A at the next step)
    low_small = xx + (2 - xx) * yb - T * (3 - xx)
    low_big = xx + (2 - xx) * F(1, 2) - T * (3 - xx)   # y >= 1/2
    return min(low_small, low_big), low_small, low_big


print("\n  Linear pieces of the bracket (y < 1/2 case), (1 + 13x - 8c(x))/16, against their closed forms:")
for xx, form, lab in [(F(1, 5), lambda z: (1 - 3 * z) / 16, "x <= 1/3:  (1 - 3x)/16"),
                      (F(2, 5), lambda z: (9 * z - 3) / 16, "x >= 1/3:  (9x - 3)/16"),
                      (F(3, 4), lambda z: (9 * z - 3) / 16, "x >= 1/3:  (9x - 3)/16")]:
    _, ls, _ = bracket(xx)
    ok = ls == form(xx) and ls == (1 + 13 * xx - 8 * cap(xx)) / 16
    if not ok:
        FAILS.append(lab)
    print(f"    {lab:<26} at x = {xx}: {ls} {'ok' if ok else 'MISMATCH'}")
_, _, lb = bracket(F(1, 5))
print(f"    y >= 1/2 case: 1/16 + 13x/16 > 0 (at x = 1/5: {lb})")

mn, arg = None, None
for k in range(1, N):
    xx = F(k, N)
    b, _, _ = bracket(xx)
    if mn is None or b < mn:
        mn, arg = b, xx
    if b < 0:
        FAILS.append(f"bracket negative at {xx}")
print(f"\n  scan x = k/{N}, 0 < k < {N}: minimum bracket {mn} at x = {arg}")
zeros = [F(k, N) for k in range(1, N) if bracket(F(k, N))[0] == 0]
print(f"  zeros of the bracket on the scan: {zeros}")
if zeros != [F(1, 3)]:
    FAILS.append("bracket zeros")
yb = (1 - cap(F(1, 3)) / (2 - F(1, 3))) / 2
print(f"  at x = 1/3: cap = {cap(F(1, 3))}, r' <= {cap(F(1, 3)) / (2 - F(1, 3))}, y >= {yb}  (the 5/16 cycle (1/3, 3/10))")
check("tau(1/3, 3/10) = 5/16:  5/16 - tau", F(5, 16) - tau2(F(1, 3), F(3, 10)), strict=False)

print("\n  The steps of the cycle of Part 2 against the cap of Theorem 7, r' <= min(2h, (1 + h)/2)/(2 - h):")
x2, y2 = F(843, 2500), F(148613, 500000)
print(f"    step A: output used r_B = {float(rB):.6f};  cap {cap(x2) / (2 - x2)} = {float(cap(x2) / (2 - x2)):.6f};  "
      f"r_B - cap = {rB - cap(x2) / (2 - x2)} = {fx(rB - cap(x2) / (2 - x2))}  (> 0: step A is outside the class of Theorem 7)")
print(f"    step B: output used r_A = {float(rA):.6f};  cap {float(cap(y2) / (2 - y2)):.6f};  "
      f"r_A - cap = {fx(rA - cap(y2) / (2 - y2))}  (<= 0: step B is inside the class)")
if not rB > cap(x2) / (2 - x2):
    FAILS.append("step A inside cap")
if not rA <= cap(y2) / (2 - y2):
    FAILS.append("step B outside cap")

# ---------------------------------------------------------------------------------------------------------------
# Part 4
# ---------------------------------------------------------------------------------------------------------------
print()
print("=" * 112)
print("PART 4. Remarks (not claims)")
print("=" * 112)
A = F(13789, 709)
M = F(4335, 1418)
a = 2 * (M - 1) / A
b = 2 / A
print(f"\n  Remark 8.1: A* = {A}, m_A* <= {M}, a = 2(m - 1)/A = {a}, b = 2/A = {b}")
c2 = 5 * (1 + 2 * a)
c1 = -(15 * (1 + 2 * a) - 5 * (1 - b))
c0 = 6 * (1 + 2 * a) - 3 * (1 - b)
scale = F(13789, 5)
print(f"    (8.2) of NOTE-2: {c2} h^2 + ({c1}) h + {c0} = 0; times 13789/5: "
      f"{c2 * scale} h^2 + ({c1 * scale}) h + {c0 * scale}")
ok = (c2 * scale, c1 * scale, c0 * scale) == (19623, -46498, 16125)
print(f"    = 19623 h^2 - 46498 h + 16125: {'ok' if ok else 'MISMATCH'}")
if not ok:
    FAILS.append("A-opt quadratic")
disc = 46498 ** 2 - 4 * 19623 * 16125
print(f"    discriminant {disc} = 4 * {disc // 4}")
hstar = (Decimal(23249) - Decimal(disc // 4).sqrt()) / 19623
print(f"    smaller root (23249 - sqrt{disc // 4})/19623 = {hstar:.25f}")
print(f"    in (5/12, 11/25): {Decimal(5) / 12 < hstar < Decimal(11) / 25};  "
      f"sigma* = (3/2)(1 - h) = {(Decimal(3) / 2 * (1 - hstar)):.6f} in [4/5, 7/8): "
      f"{Decimal('0.8') <= Decimal(3) / 2 * (1 - hstar) < Decimal('0.875')}")
h421 = (Decimal(3225) - Decimal(4313265).sqrt()) / 2720
print(f"    below C95's (3225 - sqrt4313265)/2720 = {h421:.12f} by {float(h421 - hstar):.4e}")

print("\n  Remark 8.2 (floor-free model): tau values of two schedules")
s4 = [F(1, 3), F(3, 10), F(6, 17), F(2, 7)]
W, num, den = F(1), F(0), F(0)
for h in s4:
    num += W * h
    den += W
    W *= 2 - h
print(f"    period 4, windows (1/3, 3/10, 6/17, 2/7): sum W h / sum W = {num / den} = {float(num / den):.9f}")
for k in range(1, 4):
    W, nu, de = F(1), F(0), F(0)
    for h in s4[k:] + s4[:k]:
        nu += W * h
        de += W
        W *= 2 - h
    print(f"      phase starting at {s4[k]}: {nu / de} = {float(nu / de):.9f}")
r2 = Decimal(2).sqrt()
h1, h2 = 1 - 1 / r2, 2 * (r2 - 1) ** 2
t12 = (h1 + (2 - h1) * h2) / (3 - h1)
t21 = (h2 + (2 - h2) * h1) / (3 - h2)
print(f"    period 2, tau = (h1 + (2 - h1) h2)/(3 - h1): (h1, h2) = (2(sqrt2 - 1)^2, 1 - 1/sqrt2): {t21:.12f};"
      f" (10 - 2 sqrt2)/23 = {(10 - 2 * r2) / 23:.12f}")
print(f"      other phase (h1, h2) = (1 - 1/sqrt2, 2(sqrt2 - 1)^2): {t12:.12f}")
if abs(t21 - (10 - 2 * r2) / 23) > Decimal("1e-25"):
    FAILS.append("period-2 floor-free phase")

print()
print("=" * 112)
print("ALL CHECKS PASSED" if not FAILS else f"FAILURES: {FAILS}")
print("=" * 112)
