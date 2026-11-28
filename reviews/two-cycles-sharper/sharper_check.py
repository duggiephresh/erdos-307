"""Independent check of Lemma M and the Key Lemma 3 of two-cycles/SHARPER.md (does not use model_conc.py / keylemma_fine.py).
Part 1: model Z = sum_{l in S} X_l/l, X_l~Bern(1/(l-1)); distribution computed by deterministic
grid convolution (no Monte Carlo). Q(Z;lam) bracketed by windows lam -/+ total rounding error.
Part 2: primes: sigma^{<=V}(m'p+m) for p<=Y, Q at 1/V vs P0(m).
Run: python3 -I sharper_check.py   (needs numpy)
"""
import numpy as np, math, sys

def primes_upto(n):
    s = np.ones(n+1, bool); s[:2] = False
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]

def model(V, excl, K):
    h = 1.0/(K*V)
    P = [int(l) for l in primes_upto(V) if l >= 3 and l not in excl]
    tot = sum(1/l for l in P)
    n = int(tot/h) + 10
    d = np.zeros(n); d[0] = 1.0
    err = 0.0; top = 0
    for l in P:
        q = 1/(l-1); s = int(round(1/(l*h))); err += abs(s*h - 1/l)
        top += s
        d[s:top+1] = (1-q)*d[s:top+1] + q*d[:top+1-s].copy()
        d[:s] *= (1-q)
    P0 = math.prod(1-1/(l-1) for l in P)
    c = np.concatenate([[0], np.cumsum(d)])
    def Q(w):
        k = max(1, int(w/h))
        return (c[k:] - c[:-k]).max() if k < len(c) else 1.0
    lam = 1.0/V
    return Q(lam - err), Q(lam + err), P0, err*V

print("# Part 1: model, deterministic grid; Q bracket [Q(lam-err), Q(lam+err)] / P0")
print("V excl K Qlo/P0 Qhi/P0 P0 P0*logV err*V")
for V, K in [(1000, 1000), (1000, 4000), (3000, 1000), (10000, 200)]:
    for excl in [(), (3,5,7,11,13), (3,7,19,43,101,211)]:
        a, b, P0, e = model(V, set(excl), K)
        print(V, "none" if not excl else "-".join(map(str, excl)), K, "%.4f %.4f %.5f %.4f %.3f" % (a/P0, b/P0, P0, P0*math.log(V), e))
        sys.stdout.flush()

print("# Part 2: primes p<=Y, Q(sigma^{<=V}(m'p+m);1/V)/P0(m)")
Y, VV = 2*10**6, 1000
pr = primes_upto(Y); SP = primes_upto(VV)
def fac(n):
    f=[]; 
    for p in primes_upto(int(n**.5)+1):
        if n % p == 0: f.append(int(p)); n//=p
    if n>1: f.append(n)
    return f
for m in [30, 1155, 2310, 4199, 9699, 6545, 30030, 46189]:
    fs = fac(m); mp = sum(m//q for q in fs)
    ps = pr[(m % pr) != 0].astype(np.int64)
    sv = np.zeros(len(ps))
    for l in SP:
        l = int(l)
        if (mp*0 + m) % l == 0 or mp % l == 0: continue
        sv[((mp % l)*(ps % l) + m) % l == 0] += 1.0/l
    P0 = math.prod(1-1/(l-1) for l in SP if l >= 3 and m % l and mp % l)
    v = np.sort(sv); j = np.searchsorted(v, v + 1.0/VV, side='right')
    Q = (j - np.arange(len(v))).max()/len(v)
    E = math.prod((l-1)/(l-2) for l in SP if l >= 3 and (m % l == 0 or mp % l == 0))
    print(m, "sigma=%.3f E_m=%.3f P0=%.4f Q=%.4f Q/P0=%.3f" % (sum(1/q for q in fs), E, P0, Q, Q/P0))
