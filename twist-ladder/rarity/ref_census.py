# Independent referee census. a(m) via the global formula c = -(sum m/q)^{-1} mod m,
# sign=+1 -> #313 side (c(m/q) = -1 mod q); sign=-1 -> Giuga side (c(m/q) = +1 mod q).
import sys, math, numpy as np
X = int(sys.argv[1])
spf = np.zeros(X+1, dtype=np.int32)
for p in range(2, int(X**0.5)+1):
    if spf[p] == 0:
        idx = np.arange(p*p, X+1, p)
        sel = idx[spf[idx] == 0]
        spf[sel] = p
r = np.arange(X+1, dtype=np.int32); spf = np.where(spf == 0, r, spf); spf = spf.tolist()
def primes_of(m):
    ps = []
    while m > 1:
        p = spf[m]; m //= p
        if m % p == 0: return None
        ps.append(p)
    return ps
out = []
for m in range(2, X+1):
    ps = primes_of(m)
    if ps is None or len(ps) < 2: continue
    s = sum(m//q for q in ps)
    inv = pow(s, -1, m)
    aplus = (-inv) % m
    aminus = inv % m
    out.append((m, len(ps), aplus, aminus, ps))
import pickle
pickle.dump(out, open(f'/tmp/ref_census_{X}.pkl','wb'))
print(len(out))
