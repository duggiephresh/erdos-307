# Check the exchange decomposition in GAP/PROOF.md section 2.
from mpmath import mp, mpf, sqrt
import itertools
mp.dps = 40
def f(x, y): return sqrt(mpf(x*x + y*y) / (x + y - 2))
def Phi(s):
    n = sum(s); return sum(s[i]*s[j]*f(n - s[i], n - s[j]) for i in range(len(s)) for j in range(i + 1, len(s)) if s[i] and s[j])
def phi(n, t, s): return s*f(n - s, n - t) if s else mpf(0)
def pair(n, a, b):
    return (a - 1)*(b + 1)*f(n - a + 1, n - b - 1) - (a*b*f(n - a, n - b) if b else 0)
def cross(n, a, b, t): return phi(n, t, a - 1) + phi(n, t, b + 1) - phi(n, t, a) - phi(n, t, b)
# 1) decomposition identity on examples
for s in [(10, 3, 4), (9, 2, 5, 5), (20, 5, 1, 1, 7)]:
    n = sum(s); a, b, rest = s[0], s[1], s[2:]
    s2 = (a - 1, b + 1) + rest
    D = Phi(s2) - Phi(s)
    doc = pair(n, a, b) + sum(cross(n, a, b, t) for t in rest)          # PROOF.md: Delta = pair + sum_c cross
    cor = pair(n, a, b) + sum(t*cross(n, a, b, t) for t in rest)        # with weight t_c
    print(s, "true Delta", mp.nstr(D, 12), " doc formula", mp.nstr(doc, 12), " t-weighted", mp.nstr(cor, 12))
# 2) Is the per-part condition that IS sufficient, Estar = R*cross + pair >= 0, true?  Compare with doc's E.
worst = None; nneg_doc = 0; nneg_star = 0
for n in range(3, 81):
    for a in range(2, n + 1):
        for b in range(0, min(a - 2, n - a) + 1):
            R = n - a - b
            if R == 0: continue
            P = pair(n, a, b)
            for t in range(1, R + 1):
                C = cross(n, a, b, t)
                Es = R*C + P; Ed = R*C + t*P
                if Ed < 0: nneg_doc += 1
                if Es < 0:
                    nneg_star += 1
                    if worst is None or Es < worst[0]: worst = (Es, n, a, b, t, Ed)
print("n<=80: doc-E negatives", nneg_doc, "; Estar=R*cross+pair negatives", nneg_star, "worst", worst and (mp.nstr(worst[0], 10),) + worst[1:5] + (mp.nstr(worst[5], 8),))
# 3) Does the actual Robin-Hood step (Delta>0) and the conjecture still hold? exhaustive over partitions, n<=40, all k
def partitions(n, k, mx=None):
    if mx is None: mx = n
    if k == 0:
        if n == 0: yield ()
        return
    for p in range(min(n, mx), -1, -1):
        for r in partitions(n - p, k - 1, p): yield (p,) + r
bad = 0; minstep = None
for n in range(3, 41):
    for k in range(2, min(n, 8) + 1):
        q, r = divmod(n, k); T = Phi([q + 1]*r + [q]*(k - r))
        for s in partitions(n, k):
            if Phi(s) > T + mpf(10)**-30: bad += 1; print("CONJ FAIL", n, k, s)
            # every Robin-Hood step from s: largest part -> smallest part (and all pairs a>=b+2)
            for i in range(k):
                for j in range(k):
                    if i != j and s[i] >= s[j] + 2:
                        s2 = list(s); s2[i] -= 1; s2[j] += 1
                        d = Phi(s2) - Phi(s)
                        if minstep is None or d < minstep[0]: minstep = (d, n, s, i, j)
print("exhaustive n<=40,k<=8: conjecture failures", bad, "; min Robin-Hood step Delta", mp.nstr(minstep[0], 10), minstep[1:])
