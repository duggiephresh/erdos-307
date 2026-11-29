"""rcert.py -- referee's independent exact re-certification of TREE8 Layer 0 / Layer 1 inequalities.
Written from the referee's own derivations (REVIEW.md), not from certify_tree8.py.
Differences from the author's certificate: every o(1) in a CASE CONDITION or CONSTRAINT is relaxed by an explicit
slack s (default 1e-9) and charged in the bounds; square roots via integer isqrt; JL-M2 uses only the always-valid
one-pin gain G1 on boxes where the two-pin condition is not certain (no min over schemes).
Usage: python3 -I -B rcert.py [layer] [c]
"""
from fractions import Fraction as F
from math import isqrt
import sys

layer = int(sys.argv[1]) if len(sys.argv) > 1 else 0
c = F(sys.argv[2]) if len(sys.argv) > 2 else (F(129099, 100000) if layer == 0 else F(141420, 100000))
e1 = F(1, 10**6)
k = 1300000 if layer == 0 else 4500000
s = F(1, 10**9)
KMIN, KMAX = 1/(2*c), F(11)
ok = True
def rep(name, good, val=None):
    global ok
    ok &= bool(good)
    print('%-60s %s %s' % (name, 'OK' if good else 'FAIL', '' if val is None else '%+.3e' % float(val)))
def sqlo(x, D=10**15):            # rational r <= sqrt(x)
    r = F(isqrt(int(x*D*D)), D)
    assert r*r <= x
    return r
def flo(m0, m1):                  # exact lower bound of f(m)=1/(2m)+m on [m0,m1], m0>0 (convex, min sqrt2 at 1/sqrt2)
    if m1*m1 <= F(1, 2): return 1/(2*m1) + m1
    if m0*m0 >= F(1, 2): return 1/(2*m0) + m0
    return sqlo(F(2))

print('referee certificate, layer %d, c = %s, e1 = %s, k = %d, slack s = %s' % (layer, c, e1, k, s))
# K-conditions
rep('K1  (k-2)e1 >= c', (k-2)*e1 >= c, (k-2)*e1 - c)
if layer == 1:
    rep('K1c k e1 >= c + 3 (Lemma C error over <= e^{3S} moduli)', k*e1 >= c + 3, k*e1 - c - 3)
# LL / WIN: min_kappa 1/(2k)+k = sqrt2  =>  need c + 4e1 <= sqrt2
rep('LL/WIN (c+4e1)^2 <= 2 (squared form)', (c + 4*e1)**2 <= 2, 2 - (c+4*e1)**2)
if layer == 1:
    # row J, kappa <= 2: min(1/(2k)+k-2e1 [vdC], 1/(2k)+k-4e1 [T']) ; kappa>2: T' >= 1/4 + 3/4(2-2e1)
    rep("J1' 1/4 + (3/4)(2 - 2e1) >= c", F(1, 4) + F(3, 4)*(2 - 2*e1) >= c)
    print('RESULT', 'ALL PASS' if ok else 'SOME FAIL'); sys.exit(0 if ok else 1)

# ---------- Layer 0 closed forms (referee's derivations) ----------
# J2: 1/(2k) + (5/6)(k - 2e1) >= sqrt(5/3) - (5/3)e1  <=>  need (c + 5e1/3)^2 <= 5/3
rep('J2  (c + 5e1/3)^2 <= 5/3', (c + F(5, 3)*e1)**2 <= F(5, 3), F(5, 3) - (c + F(5, 3)*e1)**2)
# S1-Aii: K + 3/4 B + z/2 = 3/(4k) + 5k/4 - c/2 - 5e1/2 >= c  <=>  (3c + 5e1)^2 <= 15
rep('S1-Aii closed form (3c + 5e1)^2 <= 15', (3*c + 5*e1)**2 <= 15, 15 - (3*c + 5*e1)**2)
# S1-B closed form on B_X >= 1/sqrt2: >= 1/(2k) + 5k/6 - 3e1 >= sqrt(5/3) - 3e1  <=> (c + 3e1)^2 <= 5/3
rep('S1-B closed form (c + 3e1)^2 <= 5/3', (c + 3*e1)**2 <= F(5, 3), F(5, 3) - (c + 3*e1)**2)
# JJ
v = (sqlo(F(2)) - 2*e1)/2 + (sqlo(F(3, 2)) - F(3, 2)*e1)/2 - c
rep('JJ  (sqrt2 + sqrt(3/2))/2 - 7e1/4 >= c', v >= 0, v)

# ---------- S1 branches with slack, adaptive boxes ----------
def boxrun(lb, init, minw, name):
    st = [init]; n = 0; mn = None
    while st:
        b = st.pop()
        v = lb(b)
        if v is None or v >= c:
            n += 1
            if v is not None and (mn is None or v - c < mn): mn = v - c
            continue
        w = [b[2*i+1] - b[2*i] for i in range(len(b)//2)]
        i = max(range(len(w)), key=lambda j: w[j])
        if w[i] < minw:
            rep('%s FAIL at %s' % (name, [float(x) for x in b]), False); return
        m = (b[2*i] + b[2*i+1])/2
        l1 = list(b); l1[2*i+1] = m; l2 = list(b); l2[2*i] = m
        st += [tuple(l1), tuple(l2)]
    rep('%s: %d leaves' % (name, n), True, mn)

def s1B(b):        # (kappa, mu): mu in [B_X - s, kappa + 2e1 + s]; value (2/3)(K + 3/4 B) + (1/3)(f(mu) - 4e1 - 2s)
    k0, k1, m0, m1 = b
    if m1 < k0 - 2*e1 - s or m0 > k1 + 2*e1 + s: return None
    K = 1/(2*k1); B0 = k0 - 2*e1
    mlo = max(m0, B0 - s, KMIN); mhi = min(m1, k1 + 2*e1 + s)
    if mlo > mhi: return None
    return F(2, 3)*(K + F(3, 4)*(B0 - s)) + F(1, 3)*(flo(mlo, mhi) - 4*e1 - 2*s)
boxrun(s1B, (KMIN, KMAX, KMIN, KMAX + 1), F(1, 10**11), 'S1-B   (kappa,mu) with slack')

def s1Aii(b):      # kappa only: tau >= z_X - 2s ; T' >= K + 3/4 B + tau/2
    k0, k1 = b
    if c - 1/(2*k1) + s <= KMIN: return None   # mu <= A_X + s impossible
    z0 = k0 + 1/(2*k1) - c - 2*e1
    return 1/(2*k1) + F(3, 4)*(k0 - 2*e1) + max(0, z0 - 2*s)/2
boxrun(s1Aii, (KMIN, KMAX), F(1, 10**12), 'S1-Aii (kappa) with slack')

def s1Ai(b):       # (kappa, tau): mu in (KMIN, A_X - tau + s]; max(K+3/4B+tau/2, f(mu) - 2e1 - tau - s)
    k0, k1, t0, t1 = b
    mhi = c - 1/(2*k1) - t0 + s
    if mhi <= KMIN: return None
    T = 1/(2*k1) + F(3, 4)*(k0 - 2*e1) + t0/2
    CJ = flo(KMIN, mhi) - 2*e1 - t1 - s
    return max(T, CJ)
boxrun(s1Ai, (KMIN, KMAX, F(0), c), F(1, 10**9), 'S1-Ai  (kappa,tau) with slack')

# ---------- M2, 5-D (kappa, mu, rho, pi, tau) ----------
def m2(b):
    k0, k1, m0, m1, r0, r1, p0, p1, t0, t1 = b
    A1 = c - 1/(2*k1); A0 = c - 1/(2*k0); B0 = k0 - 2*e1; B1 = k1 - 2*e1
    z0 = k0 + 1/(2*k1) - c - 2*e1
    # constraints, relaxed by s
    if p1 + r1 < B0 - s: return None            # U4
    if p0 > r1 + s: return None                 # U3
    if t0 + r0 > A1 + s: return None            # U1
    if p1 - t0 < z0 - s: return None            # U2
    if 2*p0 + t0 > A1 + s: return None          # (M2)
    if m0 > k1 + 2*e1 + s: return None          # Fact L
    if m0 > A1 + s and m1 < B0 - s: return None # Fact N
    K = 1/(2*k1)
    pimax = min(p1, (A1 - t0 + s)/2)
    T = K + max(r0 + p0/2, B0 - s - pimax/2, F(3, 4)*(B0 - s) - s/4) + t0/2
    zl = m0 - 2*e1
    G1 = min(2*p0, zl) - t1
    G = G1
    if r1 <= zl - s:                              # two pins certainly available
        G2 = (p0 - t1) + max(0, min(p0, r0 - p1)) + max(0, min(r0, zl - r1)) - 2*s
        G = max(G1, G2)
    CJ = 1/(2*m1) + G
    return max(T, CJ)
boxrun(m2, (KMIN, KMAX, KMIN, KMAX + 1, F(0), F(13, 10), F(0), F(13, 10), F(0), F(13, 10)), F(1, 10**7), 'JL-M2  5-D with slack')
print('RESULT', 'ALL PASS' if ok else 'SOME FAIL')
sys.exit(0 if ok else 1)
