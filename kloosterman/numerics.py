#!/usr/bin/python3
"""Numerical sanity checks for CUBEFREE.md (no proof step depends on this).
Part A: local complete sums of k-fold differenced phases mod l^e (k=1,2,3; e=1,2), checked against Lemma 3 of CUBEFREE.md.
Part B: Lemma 4 (completion) checked on random cube-free q, shift tuples and intervals.
Part C: max_h |S(h)| for S(h)=sum_{n in I,(n,q)=1} e(h nbar/q), q=d^2, |I|=q^eta, eta in {0.3,0.4}.
"""
import numpy as np, math, random, itertools, sys, time
random.seed(1); np.random.seed(1)
t0 = time.time()

def subsets(k):
    return [S for r in range(k + 1) for S in itertools.combinations(range(k), r)]

def vl(x, l, cap):
    v = 0
    x = abs(x)
    if x == 0: return cap
    while x % l == 0 and v < cap:
        x //= l; v += 1
    return v

def local_F(l, e, a, cs):
    """F(x) = 1[all x+c_S units] e(a * sum_S (-1)^{|S|} inv(x+c_S) / l^e), x mod l^e."""
    m = l ** e
    x = np.arange(m)
    phase = np.zeros(m, dtype=np.int64)
    ok = np.ones(m, dtype=bool)
    for S in subsets(len(cs)):
        cS = sum(cs[i] for i in S)
        y = (x + cS) % m
        ok &= (y % l != 0)
        inv = np.array([pow(int(t), -1, m) if t % l else 0 for t in y], dtype=np.int64)
        phase = (phase + (-1) ** len(S) * inv) % m
    F = np.where(ok, np.exp(2j * np.pi * (a * phase % m) / m), 0)
    return F

def partA():
    print("== Part A: local sums ==")
    worst = {}
    for k in (1, 2, 3):
        for e in (1, 2):
            primes = [l for l in (3, 5, 7, 11, 13, 17, 19, 23) if l > max(k, 2)]
            if e == 1: primes += [29, 31, 37]
            for l in primes:
                m = l ** e
                ntr = 400 if e == 2 else 300
                for _ in range(ntr):
                    cs = [random.randrange(1, m) for _ in range(k)]
                    # force some l-divisible shifts sometimes
                    if e == 2 and random.random() < 0.4:
                        i = random.randrange(k); cs[i] = l * random.randrange(1, l)
                    a = random.randrange(1, m)
                    while a % l == 0: a = random.randrange(1, m)
                    F = local_F(l, e, a, cs)
                    L = np.fft.fft(F)  # L[u] = sum F(x) e(-ux/m); |.| same as e(+ux/m) up to u->-u
                    V = sum(min(vl(c, l, e), e) for c in cs)
                    for u in range(m):
                        val = abs(L[u])
                        g = math.gcd(u, m) if u else m
                        if V >= e:
                            cls, bd = 'triv', 2 ** k * g
                        elif e == 2 and V == 1:
                            cls = 'half'
                            bd = 2 ** (k + 2) * l ** 1.5 if u % l == 0 else 1e-6
                        else:
                            cls = 'full'
                            bd = 2 ** (k + 1) * l if e == 2 else 2 ** (k + 2) * l ** 0.5
                        r = val / bd if bd > 1e-5 else (0 if val < 1e-6 else 99)
                        key = (k, e, cls)
                        if r > worst.get(key, (0,))[0]:
                            worst[key] = (r, l, cs, a, u)
    for key in sorted(worst):
        print(key, "max |L|/bound = %.4f" % worst[key][0], "at l,cs,a,u =", worst[key][1:])

def inv_mod_array(ns, q):
    return np.array([pow(int(n), -1, q) for n in ns], dtype=np.int64)

def partB():
    print("== Part B: completion lemma on random cube-free q ==")
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    worst = 0
    for trial in range(300):
        k = random.choice((1, 2, 3))
        ps = random.sample(primes, random.randint(2, 4))
        q = 1
        for p in ps: q *= p ** random.choice((1, 2))
        if q > 3_000_000: continue
        h = random.randrange(1, q)
        while math.gcd(h, q) != 1: h = random.randrange(1, q)
        cs = [random.randrange(1, q) * random.choice((1, 1, 2, 3, 5, 7)) for _ in range(k)]
        X = random.randrange(0, q); Nn = random.randint(10, min(q, 20000))
        n = np.arange(X, X + Nn)
        tot = np.zeros(Nn, dtype=np.int64); ok = np.ones(Nn, dtype=bool)
        for S in subsets(k):
            cS = sum(cs[i] for i in S)
            y = (n + cS) % q
            g = np.gcd(y, q); ok &= (g == 1)
            inv = np.zeros(Nn, dtype=np.int64)
            inv[ok] = 0
            yy = np.where(g == 1, y, 1)
            inv = inv_mod_array(yy, q)
            tot = (tot + (-1) ** len(S) * inv) % q
        val = abs(np.sum(np.where(ok, np.exp(2j * np.pi * (h * tot % q) / q), 0)))
        small = 1
        for p in ps:
            if p <= max(k, 2): small *= p ** (2 if q % (p * p) == 0 else 1)
        big = q // small
        prodc = 1
        for c in cs: prodc *= c
        g = small * math.gcd(big, prodc)
        omega = len(ps); tau = 1
        for p in ps: tau *= (3 if q % (p * p) == 0 else 2)
        A = (2 ** (k + 2)) ** omega * small
        bound = A * (Nn * (g / q) ** 0.5 + tau * (1 + math.log(q)) * (q / g) ** 0.5)
        worst = max(worst, val / bound)
    print("max |sum|/Lemma-4 bound over 300 trials: %.5f" % worst)

def smooth_ds():
    return [2*3*5*7*11, 3*5*7*11*13 // 13 * 2, 2*3*5*7*13, 3*5*7*11*13, 2*3*5*7*11*13, 3*5*7*11*13*17, 5*7*11*13*17*19 // 19]

def partC():
    print("== Part C: max_h |S(h)|, q = d^2 ==")
    print("d, q, eta, N, max_{(h,q)=1}|S|, ratio to N, ratio to sqrt(N), ratio to sqrt(N)log q, method")
    for d in sorted(set(smooth_ds())):
        q = d * d
        for eta in (0.3, 0.4):
            N = int(round(q ** eta))
            X = N  # I = (N, 2N]
            ns = np.array([n for n in range(X + 1, X + N + 1) if math.gcd(n, d) == 1], dtype=np.int64)
            invs = inv_mod_array(ns, q)
            if q <= 6_000_000:
                A = np.bincount(invs, minlength=q).astype(np.float64)
                Sh = np.abs(np.fft.fft(A))
                hs = np.arange(q)
                cop = np.gcd(hs, d) == 1
                mx = Sh[cop].max(); meth = "FFT all h"
                mx_all = Sh[1:].max()
            else:
                H = np.array([h for h in np.random.randint(1, q, 3000) if math.gcd(int(h), d) == 1], dtype=np.int64)
                ph = (np.outer(H, invs) % q).astype(np.float64) / q
                Sh = np.abs(np.exp(2j * np.pi * ph).sum(axis=1))
                mx = Sh.max(); meth = "%d random h" % len(H); mx_all = float('nan')
            print(d, q, eta, N, "%.1f" % mx, "%.3f" % (mx / N), "%.2f" % (mx / N ** 0.5),
                  "%.3f" % (mx / (N ** 0.5 * math.log(q))), meth, "(all h!=0: %.1f)" % mx_all)
            sys.stdout.flush()

partA(); print("t=%.0fs" % (time.time() - t0)); sys.stdout.flush()
partB(); print("t=%.0fs" % (time.time() - t0)); sys.stdout.flush()
partC(); print("t=%.0fs" % (time.time() - t0))
