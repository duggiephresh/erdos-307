# Re-run bnb.py's partition, then re-certify EVERY certified box with mpmath.iv (rigorous, 30 digits), using an
# independent implementation of the NEAR/FAR bounds; re-check every "infeasible" box exactly with Fractions.
import sys, numpy as np, time
from fractions import Fraction as F
from mpmath import iv
iv.dps = 30
K = int(sys.argv[1])
sys.argv = ['bnb.py', str(K)]
src = open('../LEMMA_E/bnb.py').read().split('def main')[0]
sys.path.insert(0, '../LEMMA_E'); ns = {}; exec(src, ns)
EMAX = 2.0 ** -K
g = 8; edges = np.linspace(0, 1, g + 1)
B = np.array([[edges[i]/2, edges[i+1]/2, edges[j], edges[j+1], edges[l], edges[l+1], 0.0, EMAX]
              for i in range(g) for j in range(g) for l in range(g)])
cert = []; infeas = []
while len(B):
    feas, ok = ns['evaluate'](B)
    cert += list(B[feas & ok]); infeas += list(B[~feas])
    bad = B[feas & ~ok]; B = ns['split'](bad) if len(bad) else bad
print("partition: certified", len(cert), "infeasible", len(infeas))
for bx in infeas:
    b0, b1, D0, D1, t0, t1, e0, e1 = [F(float(x)) for x in bx]
    D0 = max(D0, 2*e0); t0 = max(t0, e0)
    assert 2*b0 + D0 + t0 > 1 or t0 > t1 or D0 > D1, ("infeasible box actually feasible", bx)
print("all infeasible boxes exactly infeasible")

def sq(x):
    lo, hi = x.a, x.b
    if lo >= 0 or hi <= 0: return x * x
    return iv.mpf([0, max(-lo, hi) ** 2])
def negG2(v, tau, eps):
    X = 1 - v; Y = 1 - tau; D = X + Y - 2*eps; N = sq(X) + sq(Y); Q = 2*X*D - N
    SG = 4*N*D*Q - v*(4*N*(sq(Y - 2*eps) + sq(Y)) - sq(Q))
    return SG / (4*N*iv.sqrt(N)*D*D*iv.sqrt(D))
def G1(v, tau, eps):
    X = 1 - v; Y = 1 - tau; D = X + Y - 2*eps; N = sq(X) + sq(Y)
    return (2*N*D - v*(2*X*D - N)) / (2*D*iv.sqrt(D)*iv.sqrt(N))
def negT2(w, m, eps):
    c = sq(1 - m); W = sq(w); A = 2 / (2 - 2*m - 2*eps)
    return iv.sqrt(A)*(6*sq(W) + 9*c*W + c*(2*c - sq(m))) / ((c + W)*iv.sqrt(c + W))
def negT1(d, m, eps):
    c = sq(1 - m); A = 2 / (2 - 2*m - 2*eps)
    return d*iv.sqrt(A)*(3*sq(d) + 2*c - sq(m)) / iv.sqrt(c + sq(d))
def E(x): return iv.mpf(x.numerator) / x.denominator
def H(lo, hi): return iv.mpf([E(lo).a, E(hi).b])

t = time.time(); fails = 0; nnear = nfar = 0
for bx in cert:
    b0, b1, D0, D1, t0, t1, e0, e1 = [F(float(x)) for x in bx]
    D0 = max(D0, 2*e0); t0 = max(t0, e0)
    t1 = min(t1, 1 - 2*b0 - D0); D1 = min(D1, 1 - 2*b0 - t0); b1 = min(b1, (1 - D0 - t0)/2)  # exact tightening
    assert t0 <= t1 and D0 <= D1 and b0 <= b1
    beta = H(b0, b1); Dl = H(D0, D1); tau = H(t0, t1); eps = H(e0, e1)
    Rn = 1 - 2*beta - Dl; Rn = iv.mpf([max(Rn.a, E(t0).a), Rn.b])  # R/n >= tau >= t0
    m = beta + Dl/2
    near = Rn*negG2(H(b0, b1 + D1), tau, eps) + negT2(H(F(0), D1/2), m, eps)/2
    far = Rn*(G1(H(b0, b1 + e1), tau, eps) - G1(H(max(b0 + D0 - e1, F(0)), b1 + D1), tau, eps)) \
        + negT1(H(max(D0/2 - e1, F(0)), D1/2), m, eps)
    okn = near.a > 0; okf = far.a > 0
    nnear += okn; nfar += okf
    if not (okn or okf): fails += 1; print("FAIL box", bx, near, far)
print(f"K={K}: mpmath.iv re-certified {len(cert)-fails}/{len(cert)} boxes (NEAR ok {nnear}, FAR ok {nfar}); "
      f"fails {fails}; {time.time()-t:.1f}s")
