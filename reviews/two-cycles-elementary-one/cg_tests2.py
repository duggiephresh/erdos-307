# B: rectangle corollary with COMMON shift A (the application's geometry).
# C: two DIFFERENT shifts (Lemma L of LATTICE.md geometry) -- shows the common shift is what gives 3/2.
# D: the lifting identity of the proof, checked on all solutions of random instances.
import numpy as np, math, random
from cg_tests import worst, units_mask

print("PART B: rectangle (P1,2P1]x(P2,2P2], common shift; d^2 >= P2")
print(f"{'q=d^2':>6} {'P1':>5} {'P2':>4} {'count':>6} {'P1P2^.5/d+P1/P2+1':>18} {'ratio':>6} {'P1P2^.5/d+1':>12} {'ratio2':>6}")
mr = mr2 = 0
for d in [10, 12, 15, 16, 18, 21, 25, 30, 36]:
    q = d*d
    for P2 in [max(2, int(d**0.8)), int(d**1.2), int(d**1.6), q]:
        if P2 > q: continue
        for P1 in [P2, 3*P2, 10*P2, 3*q]:
            if P1 < P2: continue
            X = np.arange(P1+1, 2*P1+1); Y = np.arange(P2+1, 2*P2+1)
            c, A, lam = worst(q, X, Y)
            ref = P1*P2**0.5/d + P1/P2 + 1; ref2 = P1*P2**0.5/d + 1
            mr = max(mr, c/ref); mr2 = max(mr2, c/ref2)
            print(f"{q:>6} {P1:>5} {P2:>4} {c:>6} {ref:>18.2f} {c/ref:>6.2f} {ref2:>12.2f} {c/ref2:>6.2f}")
print("max ratio (claimed form) =", round(mr, 3), "; max ratio (+1 form) =", round(mr2, 3))

print("\nPART C: square box, two independent shifts A,B (worst over both), vs M^1.5 q^-.5+1 and M^(4/3)q^(-1/3)")
def worst2(q, M):
    um = units_mask(q); X = np.arange(1, M+1); best = 0
    for A in range(q):
        cx = np.bincount((X - A) % q, minlength=q)
        for B in range(q):
            cy = np.bincount((X - B) % q, minlength=q)
            nzx = np.nonzero(cx*um)[0]; nzy = np.nonzero(cy*um)[0]
            h = np.bincount(((nzx[:,None]*nzy[None,:]) % q).ravel(), minlength=q)
            best = max(best, h.max())
    return int(best)
for q, M in [(101, 25), (121, 25), (144, 30), (169, 30), (196, 35), (225, 40)]:
    c = worst2(q, M); c1, _, _ = worst(q, np.arange(1, M+1), np.arange(1, M+1))
    print(f"q={q} M={M}: two shifts {c}, common shift {c1}, M^1.5/q^.5+1={M**1.5/q**.5+1:.1f}, M^(4/3)/q^(1/3)={M**(4/3)/q**(1/3):.1f}")

print("\nPART D: lifting identity (t x1+u0)(t y1+u0) = t*w + u0^2, w = c0 mod q, n != 0")
random.seed(1); bad = 0; tot = 0
for _ in range(300):
    d = random.randint(4, 60); q = d*d; P1 = random.randint(2, 3*q); P2 = random.randint(1, min(P1, q))
    C = random.randrange(q)
    while math.gcd(C, q) != 1: C = random.randrange(q)
    A = pow(C, -1, q); lam = A*A % q; L = (P2 - A)
    T = max(1, math.ceil(math.sqrt(q / P2)))
    # Dirichlet: t in [1,T] with |tL mod q (centered)| <= q/(T+1)
    best = None
    for t in range(1, T+1):
        u = (t*L) % q; u = u - q if u > q//2 else u
        if best is None or abs(u) < abs(best[1]): best = (t, u)
    t, u0 = best
    assert abs(u0) <= q/(T+1) + 1e-9
    c0 = (t*(lam - L*L)) % q
    zs = set()
    for x in range(P1+1, 2*P1+1):
        if math.gcd(x - A, q) != 1: continue
        y0 = (lam * pow((x - A) % q, -1, q) + A) % q
        for y in range(P2+1, 2*P2+1):
            if (y - y0) % q: continue
            tot += 1
            x1 = x - P2; y1 = y - P2   # common shift L = P2 - A
            w = t*x1*y1 + u0*(x1 + y1)
            n = (t*x1 + u0)*(t*y1 + u0)
            if n != t*w + u0*u0 or (w - c0) % q or n == 0: bad += 1
            zs.add((w - c0)//q)
    # number of distinct z vs proof's bound
    Wmax = T*2*P1*P2 + (q/T)*(2*P1 + P2)
    assert len(zs) <= 2*Wmax/q + 1 + 1e-9, (len(zs), Wmax/q)
print(f"checked {tot} solutions: identity/class/nonzero failures = {bad}; #z within proof bound in all 300 instances")
