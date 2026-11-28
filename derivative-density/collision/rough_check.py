# Theorem R numerics: subfamily  m' <= p^(2-delta)  (n = m p, p = P+(n)), i.e. n' <~ P+(n)^3.
# Per P+-stratum: share of squarefree composite n in the subfamily, and observed sum mu^2(n')
# vs predicted sum Artin*h(m m') over the subfamily (the peeled formula).
import numpy as np, sys, math
X = int(float(sys.argv[1])); dl = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
s = np.ones(X+1, bool); s[:2] = False
for i in range(2, math.isqrt(X)+1):
    if s[i]: s[i*i::i] = False
pr = np.nonzero(s)[0]
der = np.zeros(X+1, np.int64); lpf = np.zeros(X+1, np.int32)
sqf = np.ones(X+1, bool); sqf[0] = False
for p in pr:
    p = int(p); der[p::p] += np.arange(1, X//p+1, dtype=np.int64); lpf[p::p] = p
    if p*p <= X: sqf[p*p::p*p] = False
n = np.nonzero(sqf)[0]; n = n[(n > 1) & ~s[n]]          # squarefree composite
p = lpf[n].astype(np.int64); m = n // p; mq = der[m]; nq = der[n]
# squarefreeness of n' (n' up to ~3X): trial by squares of primes up to sqrt(max)
NQ = int(nq.max()); ok = np.ones(len(n), bool)
for l in pr[pr <= math.isqrt(NQ)]:
    l2 = int(l)*int(l); ok &= (nq % l2 != 0)
# h(r) = prod_{l|r} l(l-1)/(l^2-l-1); h(m m') = h(m) h(m'), m' <= max
H = int(mq.max()) + 1
logh = np.zeros(max(H, X//2+1), np.float64)
pr2 = pr if pr[-1] >= len(logh) - 1 else None
s2 = np.ones(len(logh), bool); s2[:2] = False
for i in range(2, math.isqrt(len(logh)-1)+1):
    if s2[i]: s2[i*i::i] = False
for l in np.nonzero(s2)[0]:
    l = int(l); logh[l::l] += math.log(l*(l-1)/(l*l-l-1))
A = 0.3739558136
pred = A * np.exp(logh[m] + logh[mq])
fam = mq.astype(float) <= p.astype(float) ** (2 - dl)
u = np.log(p) / np.log(X)
print(f"X={X:.0e} delta={dl}: sqfree composite n = {len(n)}; subfamily share {fam.mean():.4f}")
for lo, hi in [(0, .2), (.2, .25), (.25, 11/36), (11/36, 1/3), (1/3, .4), (.4, .5), (.5, 1.01)]:
    st = (u >= lo) & (u < hi)
    f = st & fam
    if st.sum() == 0: continue
    o = int(ok[f].sum()); pd = pred[f].sum()
    print(f"  P+ in X^[{lo:.3f},{hi:.3f}): n={st.sum():9d}  in subfamily {f.sum():9d} ({f.sum()/st.sum():.3f})  "
          f"obs {o} pred {pd:.1f} rel {(o-pd)/max(pd,1):+.2e}   [complement obs {int(ok[st&~fam].sum())} pred {pred[st&~fam].sum():.1f}]")
