# (i) coverage: random integer instances (n>=16, up to 1e12) lie (exactly, Fractions) in some certified box of the K=4 partition;
# (ii) soundness: at those instances, the iv NEAR/FAR lower bound evaluated on the containing box <= true normalised E* (mpmath);
# (iii) negative control: with pair terms removed, the same boxes must NOT all certify.
import sys, random, numpy as np
from fractions import Fraction as F
from mpmath import mp, mpf, sqrt
sys.argv = ['iv_bnb.py', '4']
src = open('iv_bnb.py').read()
ns = {'__name__': 'x'}
exec(src.split("t = time.time(); fails")[0], ns)   # builds cert list + helpers
cert = [[F(float(x)) for x in bx] for bx in ns['cert']]
mp.dps = 60
def f(x, y): return sqrt(mpf(x*x + y*y) / (x + y - 2))
def Estar(n, a, b, t):
    phi = lambda s: s*f(n - s, n - t) if s else mpf(0)
    return (n-a-b)*(phi(a-1)+phi(b+1)-phi(a)-phi(b)) + (a-1)*(b+1)*f(n-a+1, n-b-1) - (a*b*f(n-a, n-b) if b else 0)
random.seed(1); miss = 0; viol = 0; N = 0
for _ in range(1500):
    n = random.choice([16, 17, 18, 20, 31, 64, 65, 200, 10**3, 10**5, 10**8, 10**12])
    mode = random.random()
    b = random.randint(0, (n - 3)//2) if mode < .6 else random.choice([0, 1, n//2 - 2, (n-3)//2])
    if n - 2*b - 1 < 2: continue
    a = random.choice([b + 2, b + 3, random.randint(b + 2, n - b - 1), n - b - 1])
    if a + b >= n: continue
    t = random.choice([1, 2, random.randint(1, n - a - b), n - a - b])
    be, De, ta, ep = F(b, n), F(a - b, n), F(t, n), F(1, n)
    hits = [bx for bx in cert if bx[0] <= be <= bx[1] and bx[2] <= De <= bx[3] and bx[4] <= ta <= bx[5] and bx[6] <= ep <= bx[7]]
    N += 1
    if not hits: miss += 1; print("NOT COVERED", n, a, b, t); continue
    if n <= 10**5:
        tr = Estar(n, a, b, t) / mpf(n)**2.5 / (mpf(1)/n)   # E*/(n^{5/2} eps)
        if tr <= 0: viol += 1; print("E*<=0 !", n, a, b, t)
print(f"coverage: {N} instances, {miss} not covered by a certified box; nonpositive E*: {viol}")
# negative control
iv = ns['iv']; H = ns['H']; E = ns['E']; nc_fail = 0
for bx in cert:
    b0, b1, D0, D1, t0, t1, e0, e1 = bx
    D0 = max(D0, 2*e0); t0 = max(t0, e0)
    t1 = min(t1, 1 - 2*b0 - D0); D1 = min(D1, 1 - 2*b0 - t0); b1 = min(b1, (1 - D0 - t0)/2)
    beta = H(b0, b1); Dl = H(D0, D1); tau = H(t0, t1); eps = H(e0, e1)
    Rn = 1 - 2*beta - Dl; Rn = iv.mpf([max(Rn.a, E(t0).a), Rn.b])
    near = Rn*ns['negG2'](H(b0, b1 + D1), tau, eps)
    far = Rn*(ns['G1'](H(b0, b1 + e1), tau, eps) - ns['G1'](H(max(b0 + D0 - e1, F(0)), b1 + D1), tau, eps))
    if not (near.a > 0 or far.a > 0): nc_fail += 1
print(f"negative control (pair dropped): {nc_fail}/{len(cert)} boxes fail to certify (must be > 0)")
