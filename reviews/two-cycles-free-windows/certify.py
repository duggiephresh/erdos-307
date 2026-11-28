# Certification of c1* = inf V1, ck* = inf Vk (two-cycles/FREE_WINDOWS.md section 0).
# Exact rational arithmetic (fractions.Fraction): branch and bound with monotone lower bounds on boxes.
# Run: python3 certify.py   (needs numpy; about 2 minutes)
from fractions import Fraction as F
import sys, heapq, math

def terms(kind, u, v):
    A, B = 1/(2*u), 1/(2*v)
    if kind == 1:
        return [A, B, A + max(u-v, 0)/2, B + max(v-u, 0)/2, min((u+3*A+B)/4, (v+A+3*B)/4)]
    return [A, B, A + max(u-v, 0), B + max(v-u, 0), min((u+2*A+B)/3, (v+A+2*B)/3)]
def V(kind, u, v): return max(terms(kind, u, v))

def lower(kind, u0, u1, v0, v1):
    # valid lower bound of V on [u0,u1]x[v0,v1] (0<u0,v0): each monotone piece bounded separately
    A, B = F(1)/(2*u1), F(1)/(2*v1)          # A,B >= these
    duv = max(u0 - v1, 0); dvu = max(v0 - u1, 0)
    c = F(1, 2) if kind == 1 else F(1)
    t3 = A + c*duv; t4 = B + c*dvu
    if kind == 1: lp = min((u0+3*A+B)/4, (v0+A+3*B)/4)
    else:         lp = min((u0+2*A+B)/3, (v0+A+2*B)/3)
    return max(A, B, t3, t4, lp)

def certify(kind, target, U=(F(6,10), F(12)), Vv=(F(6,10), F(12)), maxboxes=4_000_000):
    # proves V >= target on U x Vv; returns (ok, boxes processed)
    stack = [(U[0], U[1], Vv[0], Vv[1])]; n = 0
    while stack:
        u0, u1, v0, v1 = stack.pop(); n += 1
        if n > maxboxes: return False, n
        if lower(kind, u0, u1, v0, v1) >= target: continue
        um, vm = (u0+u1)/2, (v0+v1)/2
        if V(kind, um, vm) < target: return False, n   # target too high: a point below it
        if u1 - u0 >= v1 - v0: stack += [(u0, um, v0, v1), (um, u1, v0, v1)]
        else: stack += [(u0, u1, v0, vm), (u0, u1, vm, v1)]
    return True, n

def outside_reduction(kind, c):
    # outside [0.6,12]^2: (i) min(u,v) <= 0.6 -> max(A,B) >= 1/1.2 = 0.8333;
    # (ii) min(u,v) >= 12 -> LP >= 12/4 = 3 (kind 1), 12/3 = 4 (kind 2)
    # (iii) u >= 12, v in [0.6,12]: if v <= 3: free term A + c(u-v) >= c*9 ; if v > 3 LP >= min(u,v)/4 > 0.75 (or /3 > 1)
    # mirror for v >= 12 by symmetry V(u,v) = V(v,u).
    cc = 0.5 if kind == 1 else 1.0
    return min(1/1.2, 12/4 if kind == 1 else 4, cc*9, 0.75 if kind == 1 else 1.0) > c

if __name__ == '__main__':
    # high-precision optimum from the stated quartics
    import numpy as np
    for kind, poly in ((1, [32, -224, 378, -216, 27]), (2, [18, -65, 53, -15, 1])):
        Lam = max(r.real for r in np.roots(poly) if abs(r.imag) < 1e-12)
        lam = math.sqrt(Lam)
        mu = math.sqrt(3*(Lam-1)/(2*Lam-3)) if kind == 1 else math.sqrt((2*Lam-1)/(2*(Lam-1)))
        val = 1/(2*lam) + ((lam-mu)/2 if kind == 1 else lam-mu)
        tl = terms(kind, lam, mu)
        # rigorous upper bound: exact rational evaluation at a rational point near the optimum
        ub = V(kind, F(lam).limit_denominator(10**9), F(mu).limit_denominator(10**9))
        print(f'kind {kind}: lam={lam:.10f} mu={mu:.10f} closed-form value={val:.10f}; terms={[round(t,8) for t in tl]}')
        print(f'   exact upper bound V(rational pt) = {float(ub):.10f}; outside-box reduction ok: {outside_reduction(kind, val)}')
        for eps in (F(1, 10**4), F(1, 10**5), F(1, 10**6), F(1, 10**7)):
            target = F(ub) - eps
            ok, n = certify(kind, target)
            print(f'   certify V >= {float(target):.10f} on [0.6,12]^2: {ok} ({n} boxes)'); sys.stdout.flush()
            if not ok: break
