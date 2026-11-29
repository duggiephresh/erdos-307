"""r_vdc.py -- independent referee check of Lemma C1 (R), (E), (V) and the intermediate V2/V3/V4-V5 per-shift bound.

For squarefree d with 3-4 primes, every q1 | d, every q' | d^2 (so every g1, r', including primes l | g1 with l^2 | q'),
random a coprime to q', random intervals J of N >= g1 integers:
  * (R)  r' <= d^2/q1
  * V3   C_j computed directly == Moebius/reduced formula (exact phases compared as residues mod r')
  * per-shift bound |C_j| <= tau(g1) (N/r' + 2 + log r') 4^{w(r')} r'^{1/2} gcd(j,r')^{1/2}
  * (E)  |T| <= N/q' + tau(q') q'^{1/2} (1 + log q')
  * (V)  |T|^2 <= 4 g1 N + 8 E N (N r'^{-1/2} + (2 + log r') r'^{1/2}),  E = tau(g1) tau(r') 4^{w(r')}
MUTATION: (V) without the N r'^{-1/2} term (an earlier draft, step 4) -- must fail somewhere (r' = 1 / small r').
Run: nice -n 19 /usr/bin/python3 -E -B r_vdc.py
"""
import cmath, math, random
from math import gcd, log, sqrt
random.seed(7_2026_11_29)

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def tau(n):
    r = 1
    for e in factor(n).values(): r *= e + 1
    return r
def omega(n): return len(factor(n))
def divisors(n):
    ds = [1]
    for p, e in factor(n).items(): ds = [x * p ** k for x in ds for k in range(e + 1)]
    return sorted(ds)
def ex(t): return cmath.exp(2j * math.pi * t)

DS = [105, 385, 1001, 1155, 2310, 4199]  # 3*5*7, 5*7*11, 7*11*13, 3*5*7*11, 2*3*5*7*11, 13*17*19
cnt = dict(R=0, V3=0, Cj=0, E=0, V=0, Vmut=0, cases=0, Cjcases=0)
worst = dict(Cj=0.0, E=0.0, V=0.0)
mut_examples = []
for d in DS:
    for q1 in divisors(d):
        for qp in divisors(d * d):
            g1 = gcd(q1, qp); rp = qp // g1
            if rp > d * d // q1: cnt['R'] += 1
            # sample a few (a, J)
            for _ in range(3 if qp < 50000 else 1):
                while True:
                    a = random.randrange(1, qp + 1)
                    if gcd(a, qp) == 1: break
                Nmax = min(4 * qp + 50, 6000)
                N = random.randint(max(g1, 1), max(g1, Nmax))
                if N > 6000: continue
                A = random.randrange(0, 10 ** 6)
                J = range(A, A + N)
                F = {m: (ex((a * pow(m, -1, qp)) / qp) if gcd(m, qp) == 1 else 0) for m in J} if qp > 1 else {m: 1 for m in J}
                T = sum(F.values())
                cnt['cases'] += 1
                Ebd = N / qp + tau(qp) * sqrt(qp) * (1 + log(qp))
                worst['E'] = max(worst['E'], abs(T) / Ebd)
                if abs(T) > Ebd + 1e-9: cnt['E'] += 1
                Ec = tau(g1) * tau(rp) * 4 ** omega(rp)
                Vb = 4 * g1 * N + 8 * Ec * N * (N / sqrt(rp) + (2 + log(rp)) * sqrt(rp))
                Vm = 4 * g1 * N + 8 * Ec * N * ((2 + log(rp)) * sqrt(rp))
                worst['V'] = max(worst['V'], abs(T) ** 2 / Vb)
                if abs(T) ** 2 > Vb + 1e-6: cnt['V'] += 1
                if abs(T) ** 2 > Vm + 1e-6:
                    cnt['Vmut'] += 1
                    if len(mut_examples) < 3: mut_examples.append((d, q1, qp, g1, rp, N, round(abs(T) ** 2 / Vm, 3)))
                # per-shift checks on a few j
                H = N // g1
                g1s = 1
                for l in factor(g1):
                    if rp % l: g1s *= l
                for j in random.sample(range(1, H), min(H - 1, 4)) if H > 1 else []:
                    Cj = sum(F[m + j * g1] * F[m].conjugate() for m in J if m + j * g1 in F)
                    # reduced formula (V2+V3)
                    Cf = 0
                    for e in divisors(g1s):
                        mu = (-1) ** omega(e)
                        s = j * g1 // e
                        b = (-a * j * pow(e * e, -1, rp)) % rp if rp > 1 else 0
                        for mprime in range(-(-A // e), (A + N - 1 - j * g1) // e + 1):
                            u = mprime * (mprime + s)
                            if gcd(u, rp) != 1: continue
                            # also need (m, q') = 1 at primes of g1s dividing m only via e: handled by Moebius;
                            Cf += mu * (ex((b * pow(u, -1, rp)) / rp) if rp > 1 else 1)
                    cnt['Cjcases'] += 1
                    if abs(Cj - Cf) > 1e-6 * max(1, N): cnt['V3'] += 1
                    Cb = tau(g1) * (N / rp + 2 + log(rp)) * 4 ** omega(rp) * sqrt(rp) * sqrt(gcd(j, rp))
                    worst['Cj'] = max(worst['Cj'], abs(Cj) / Cb)
                    if abs(Cj) > Cb + 1e-9: cnt['Cj'] += 1
print("cases:", cnt['cases'], " shift cases:", cnt['Cjcases'])
print("(R) violations:", cnt['R'])
print("V3 formula mismatches:", cnt['V3'])
print(f"per-shift |C_j| bound violations: {cnt['Cj']}  (max ratio {worst['Cj']:.3f})")
print(f"(E) violations: {cnt['E']}  (max ratio {worst['E']:.3f})")
print(f"(V) violations: {cnt['V']}  (max ratio {worst['V']:.4f})")
print(f"MUTATION (V) w/o completion term: violations {cnt['Vmut']}  e.g. (d,q1,q',g1,r',N,ratio) {mut_examples}")
print("C1:", "PASS" if cnt['R'] == cnt['V3'] == cnt['Cj'] == cnt['E'] == cnt['V'] == 0 and cnt['Vmut'] > 0 else "CHECK")
