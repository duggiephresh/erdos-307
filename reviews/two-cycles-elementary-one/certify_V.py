#!/usr/bin/env python3
"""certify_V: the value of the Theorem V option set, in exact rational arithmetic (fractions.Fraction).

Game (ELEMENTARY_ONE.md §5).  A non-H member is described by levels t <= y2 <= y1 (third, second, top prime), all in (0, M].
s(y) = 1/(2y).  Options (savings):
  TRIV_b = s(t_b)                     trivial count of b by its 3-profile (b = m p1 p2, P+(m) = p3)
  TRIV_a = s(t_a)
  LAT2_b = s(t_b) + max(0, min(y2_b/2, (y1_b + y2_b - t_a)/2))   Lemma 1 summed over a free window on a*
  LAT2_a = s(t_a) + max(0, min(y2_a/2, (y1_a + y2_a - t_b)/2))   mirror (window on b*)
V = max of the four;  theta_V = inf V.
Claims certified here:
 (1) reduction: V(full profile) >= V(t_b,t_b,t_b; t_a,t_a,t_a)  (monotone in y1, y2), tested exactly at random rationals;
 (2) V_red >= 1 - 1e-5 on [1/2, 10]^2 by branch and bound with exact rational box lower bounds,
     and V_red >= 1 trivially for min(t) <= 1/2 (a trivial term is >= 1);
 (3) V_red(1,1) = 1 exactly  =>  theta_V = 1;
 (4) the hand proof's identity s(t) + t/2 - 1 = (t-1)^2/(2t) and case split, exactly, on a rational grid;
 (5) the margin inequalities used in the proof of Theorem V (Case 1 and the H cases with M = 10), exactly, on
     random rational parameters.
"""
from fractions import Fraction as F
import random, sys
random.seed(307)
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s); sys.stdout.flush()

def s(y): return F(1, 2) / y
def lat2(t, y2, y1, t_other):
    return s(t) + max(F(0), min(y2 / 2, (y1 + y2 - t_other) / 2))
def V(tb, y2b, y1b, ta, y2a, y1a):
    return max(s(tb), s(ta), lat2(tb, y2b, y1b, ta), lat2(ta, y2a, y1a, tb))
def Vred(tb, ta):
    return V(tb, tb, tb, ta, ta, ta)

def rr(lo, hi, den=10**6):
    return F(random.randint(int(lo * den), int(hi * den)), den)

# (1) reduction
viol = 0
for _ in range(20000):
    tb = rr(F(1, 10), 10); ta = rr(F(1, 10), 10)
    y2b = tb + rr(0, 5); y1b = y2b + rr(0, 5); y2a = ta + rr(0, 5); y1a = y2a + rr(0, 5)
    if V(tb, y2b, y1b, ta, y2a, y1a) < Vred(tb, ta): viol += 1
say("(1) reduction to y1=y2=t: 20000 random rational profiles, violations:", viol)

# (2) branch and bound on [1/2,10]^2.  Exact box lower bounds:
#   g(t) = s(t) + t/2 is convex with minimum 1 at t = 1, so min over [t0,t1] is 1 if t0<=1<=t1, else at the nearer end.
#   On a box with b0 >= a1 (t_b >= t_a throughout) LAT2_b(reduced) = g(t_b) exactly; mirror for a0 >= b1.
#   On a box meeting the diagonal, LAT2_b >= s(b1) + min(b0/2, b0 - a1/2) (separate minima).
target = 1 - F(1, 10**5)
def gmin(t0, t1):
    if t0 <= 1 <= t1: return F(1)
    return min(s(t0) + t0 / 2, s(t1) + t1 / 2)
def lower(box):
    (b0, b1), (a0, a1) = box
    cands = [s(b1), s(a1),
             s(b1) + max(F(0), min(b0 / 2, b0 - a1 / 2)),
             s(a1) + max(F(0), min(a0 / 2, a0 - b1 / 2))]
    if b0 >= a1: cands.append(gmin(b0, b1))
    if a0 >= b1: cands.append(gmin(a0, a1))
    return max(cands)
stack = [((F(1, 2), F(10)), (F(1, 2), F(10)))]
nbox = 0; exact1 = 0
while stack:
    box = stack.pop(); nbox += 1
    lb = lower(box)
    if lb >= target:
        exact1 += (lb >= 1); continue
    (b0, b1), (a0, a1) = box
    if Vred((b0 + b1) / 2, (a0 + a1) / 2) < target:
        say("REFUTED at", box); sys.exit(1)
    if b1 - b0 >= a1 - a0:
        m = (b0 + b1) / 2; stack += [((b0, m), (a0, a1)), ((m, b1), (a0, a1))]
    else:
        m = (a0 + a1) / 2; stack += [((b0, b1), (a0, m)), ((b0, b1), (m, a1))]
say("(2) branch and bound: V_red >= 1 - 1e-5 on [1/2,10]^2 certified,", nbox, "boxes visited (exact Fractions);",
    exact1, "leaf boxes certified >= 1 exactly")
say("    outside: min(t) <= 1/2 gives a trivial term s(t) >= 1; t > 10 is H (handled in Cases 2, 3).")
say("    (the minimum 1 is attained on the whole segment t_b = 1, t_a in [1/2,1] and its mirror, so a box")
say("     certificate cannot reach exactly 1; the exact statement V_red >= 1 is the hand proof, re-checked in (4).)")

# (3) upper bound
say("(3) V_red(1,1) =", Vred(F(1), F(1)), " (terms: TRIV", s(F(1)), ", LAT2_b", lat2(F(1), F(1), F(1), F(1)), ")")
say("    => theta_V <= 1; with the exact lower bound of (4) (hand proof), theta_V = 1 for this option set.")

# (4) the hand proof
bad = 0
for _ in range(20000):
    t = rr(F(1, 100), 20)
    if s(t) + t / 2 - 1 != (t - 1) ** 2 / (2 * t): bad += 1
    ta = rr(F(1, 100), 20); tb = rr(F(1, 100), 20)
    # case split: if ta <= tb then LAT2_b(reduced) = s(tb) + tb/2, else LAT2_a = s(ta) + ta/2
    if ta <= tb:
        if lat2(tb, tb, tb, ta) != s(tb) + tb / 2: bad += 1
    else:
        if lat2(ta, ta, ta, tb) != s(ta) + ta / 2: bad += 1
    if Vred(tb, ta) < 1: bad += 1
say("(4) identity s(t)+t/2-1=(t-1)^2/(2t), case split, V_red>=1: 20000 rational points, failures:", bad)

# (5) margins of the proof (ELEMENTARY_ONE.md §4).  theta in (1/2,1), eta = (1-theta)/4, l0 = 1/(2 theta), M = 10.
bad = 0; worst = None
for _ in range(20000):
    th = rr(F(1, 2), F(999999, 10**6)); eta = (1 - th) / 4; l0 = 1 / (2 * th)
    # Case 1, variables from b (t_a <= t_b), t_b >= l0 - 1/10 (else trivial), levels <= M
    tb = rr(l0 - F(1, 10), 10); ta = rr(F(1, 100), tb)
    y2 = tb + rr(0, 10 - tb); y1 = y2 + rr(0, 10 - y2) if y2 < 10 else y2
    gam = th - s(tb)
    if gam <= 0:
        continue                 # trivial count saves s(t_b) >= theta
    m_main = (s(tb) + gam) - th                         # = 0: saving exactly theta from 1/D1
    m_P2 = s(tb) + y2 / 2 - th                          # P2^{-1/2} term: need >= 4 eta
    m_top = s(tb) + y1 + y2 - (gam + ta) - th           # D2/(P1P2) term: need >= 2 eta
    if m_main != 0 or m_P2 < 4 * eta or m_top < 2 * eta: bad += 1
    if gam > th or gam >= 11:   # window bottom e^{gam S} <= e^{(M+1)S} (Lemma F*)
        bad += 1
    # H cases with M = 10: branch 1 (mu <= M-2th-eta): M - mu - th >= th + eta
    M = F(10)
    mu = rr(F(1, 100), M - 2 * th - eta)
    if M - mu - th < th + eta: bad += 1
    # branch 2 (mu > M-2th-eta): Count 1 needs M - 3th >= th + eta ; Count 2 needs mu - 3th >= th + eta
    mu2 = rr(M - 2 * th - eta, M)
    if M - 3 * th < th + eta or mu2 - 3 * th < th + eta: bad += 1
    # Case 3: M - 3 th >= th + eta
    if M - 3 * th < th + eta: bad += 1
say("(5) proof margins (Case 1: 1/D1 exact, P2 term >= 4eta, window-top term >= 2eta; H cases, M=10):"
    " 20000 random rational instances, failures:", bad)

with open(__file__.replace(".py", ".out"), "w") as f:
    f.write("\n".join(out) + "\n")
