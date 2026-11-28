# exhaustive tests of Lemma L (with its proof steps), Cor L', Lemma R (explicit constants), Lemma M, Lemma A.
import random, math
from math import gcd
from fractions import Fraction as F
from sympy import divisor_count, factorint, primerange, isprime
random.seed(11)
TAU = {}
def taustar(q):
    if q not in TAU:
        TAU[q] = max(divisor_count(n) for n in range(1, 15 * q**3 + 1)) if q <= 12 else None
    return TAU[q]
# tau*(q) for larger q: use a safe upper bound via highly composite record: compute max tau(n), n<=15q^3 only for small q;
# for the proof-step tests we use the actual tau(|g_f|) values instead.
def count_J(q, lam, K, L, M, N):
    return sum(1 for x in range(K + 1, K + M + 1) for y in range(L + 1, L + N + 1) if (x * y - lam) % q == 0)
# ---- Lemma L proof-step test: in regime 8N^2<=Mq, MN<=q^2/64 replay (b)-(d) and check every claimed inequality
viol = {'J<=M': 0, 'T>=4': 0, 'delta<=1': 0, 't0found': 0, '|F|<=H': 0, 'H/q<=6X': 0, 'nvalues': 0, 'factor': 0, 'final': 0}
ntest = 0; nreg = 0
moduli = list(range(2, 60)) + [d * d for d in range(2, 23)] + [64, 81, 100, 121, 144, 169, 196, 225, 289, 361, 400, 441, 484, 900, 1225, 1764, 2025]
for q in moduli:
    for _ in range(60):
        lam = random.randrange(1, q)
        if gcd(lam, q) != 1: continue
        N = random.randint(1, q); M = random.randint(1, N); K = random.randrange(-q, 2 * q); L = random.randrange(-q, 2 * q)
        sols = [(x, y) for x in range(K + 1, K + M + 1) for y in range(L + 1, L + N + 1) if (x * y - lam) % q == 0]
        J = len(sols); ntest += 1
        if J > M: viol['J<=M'] += 1
        X = (M * N) ** (2 / 3) * q ** (-1 / 3)
        if not (8 * N * N <= M * q and 64 * M * N <= q * q): continue
        nreg += 1
        T = math.ceil(q ** (2 / 3) * (M * N) ** (-1 / 3) - 1e-12)
        if T < 4: viol['T>=4'] += 1
        d1 = 2 * math.sqrt(N / (M * T)); d2 = 2 * math.sqrt(M / (N * T))
        if d1 > 1 + 1e-12 or d2 > 1 + 1e-12: viol['delta<=1'] += 1
        def nd(z): z %= q; return min(z, q - z)
        t0s = [t for t in range(1, T + 1) if nd(t * L) <= d1 * q + 1e-9 and nd(t * K) <= d2 * q + 1e-9]
        if not t0s: viol['t0found'] += 1; continue
        t0 = t0s[0]
        Lp = (t0 * L) % q; Lp = Lp - q if Lp > q / 2 else Lp
        Kp = (t0 * K) % q; Kp = Kp - q if Kp > q / 2 else Kp
        H = T * M * N + d1 * q * M + d2 * q * N
        if H / q > 6 * X + 1e-9: viol['H/q<=6X'] += 1
        vals = set()
        c = lam - K * L
        for (x, y) in sols:
            u, v = x - K, y - L
            Fv = t0 * u * v + Lp * u + Kp * v
            if abs(Fv) > H + 1e-9: viol['|F|<=H'] += 1
            if (Fv - t0 * c) % q: viol['factor'] += 1
            vals.add(Fv)
        allowed = [f for f in range(-int(H) - 1, int(H) + 2) if abs(f) <= H and (f - t0 * c) % q == 0]
        if len(allowed) > 2 * H / q + 1 + 1e-9: viol['nvalues'] += 1
        # count bound via factorisations
        tot = 0
        for f in allowed:
            g = t0 * f + Kp * Lp
            tot += 2 if g == 0 else 2 * int(divisor_count(abs(g)))
        if J > tot: viol['final'] += 1
print('Lemma L: %d random instances (%d in the box-principle regime); violations:' % (ntest, nreg), viol)
# ---- Lemma L full statement with true tau* for small q (q<=12), exhaustive over all K,L mod q, all lam, all M<=N<=q
bad = 0; cnt = 0
for q in range(2, 13):
    ts = taustar(q)
    for lam in range(1, q):
        if gcd(lam, q) != 1: continue
        for M in range(1, q + 1):
            for N in range(M, q + 1):
                for K in range(q):
                    for L in range(q):
                        J = count_J(q, lam, K, L, M, N); cnt += 1
                        if J > min(M, 2 + 2 * ts * (12 * (M * N) ** (2 / 3) * q ** (-1 / 3) + 1)): bad += 1
print('Lemma L statement exhaustive q<=12 (incl. 4, 9): %d cases, %d violations' % (cnt, bad))
# ---- Cor L' per-x / piece bounds in the regime N>q: J <= 2MN/q
bad = 0; cnt = 0
for q in [4, 6, 9, 12, 25, 36, 49]:
    for _ in range(200):
        lam = random.randrange(1, q)
        if gcd(lam, q) != 1: continue
        M = random.randint(1, 3 * q); N = random.randint(max(M, q + 1), 4 * q)
        J = count_J(q, lam, random.randrange(q), random.randrange(q), M, N); cnt += 1
        if J > 2 * M * N / q: bad += 1
print("Cor L' (N>q branch, J<=2MN/q): %d cases, %d violations" % (cnt, bad))
# ---- Lemma R, exhaustive, explicit-constant form; and structure facts
def inv(a, m): return pow(a, -1, m)
worst = 0; cnt = 0; badphi = 0; badalways = 0
for d in [2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 21, 30]:
    q = d * d
    for C in range(q):
        g = math.prod(l for l in factorint(d) if C % l == 0); hh = d // g
        for P2 in [1, 2, 3, 5, 8, 13, 20, 40]:
            for P1 in [P2, 2 * P2, 3 * P2 + 1, 7 * P2]:
                sols = [(n1, n2) for n1 in range(P1 + 1, 2 * P1 + 1) if gcd(n1, d) == 1
                        for n2 in range(P2 + 1, 2 * P2 + 1) if gcd(n2, d) == 1 and (inv(n1, q) + inv(n2, q) - C) % q == 0]
                J = len(sols); cnt += 1
                if J > P2 * (P1 / q + 1) + 1e-9: badalways += 1
                if g > 1:
                    for (n1, n2) in sols:
                        if (n2 * (C * n1 - 1) - n1) % (g * g): badphi += 1
                X = (P1 * P2) ** (2 / 3) * q ** (-1 / 3)
                rhs = 1 + P1 * P2 / q + min(P2, g * g + X)
                worst = max(worst, J / rhs)
print('Lemma R exhaustive: %d (d,C,P1,P2) cases; always-bound violations %d; phi-congruence violations %d; max J/(1+P1P2/q+min(P2,g^2+X)) = %.3f'
      % (cnt, badalways, badphi, worst))
# ---- Lemma M exhaustive small
def sigma_num(m):  # m' = m*sum 1/p for squarefree m
    return sum(m // p for p in factorint(m))
bad = 0; cnt = 0
from sympy import primepi
def psi(y, z):
    return sum(1 for n in range(1, int(y) + 1) if n == 1 or max(factorint(n)) <= z)
for w in [200, 1000, 3000]:
    for Z in [6, 10, 14, 22, 30]:
        for g in [2, 3, 5, 6, 7, 10, 15]:
            Mset = [m for m in range(2, w + 1) if all(e == 1 for e in factorint(m).values()) and Z / 2 < max(factorint(m)) <= Z]
            c = sum(1 for m in Mset if sigma_num(m) % g == 0); cnt += 1
            if c > psi(2 * w / Z, Z) * (Z / (2 * g) + 1): bad += 1
print('Lemma M exhaustive: %d (w,Z,g) cases, %d violations' % (cnt, bad))
# ---- Lemma A identity (holds for every squarefree b = m p1 p2, a := b'): gcd(a, m') | p1+p2, a* coprime to m' when a squarefree
bad = 0; cnt = 0; bad2 = 0
for b in range(30, 200000):
    f = factorint(b)
    if any(e > 1 for e in f.values()) or len(f) < 3: continue
    ps = sorted(f); p1, p2 = ps[-1], ps[-2]; m = b // (p1 * p2)
    a = sum(b // p for p in ps); mp = sum(m // p for p in factorint(m))
    gg = gcd(a, mp); cnt += 1
    if (p1 + p2) % gg: bad += 1
    if all(e == 1 for e in factorint(a).values()) and gcd(a // gg, mp) != 1: bad2 += 1
print('Lemma A: %d squarefree b; gcd(b\',m\') | p1+p2 violations %d; coprimality (a sqfree) violations %d' % (cnt, bad, bad2))
