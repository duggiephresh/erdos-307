"""lemma_test.py -- numerical sanity tests for LEMMA_C.md (Lemma C: composite single-shift count).

Exact integer / exact-modular arithmetic for every algebraic claim; complex floats only for |exponential sums|, compared
with explicit bounds that have large slack (any failure would be by a large factor, not by rounding).

  [1] local complete sums K_l (all cases of LEMMA_C.md step V4): |K| <= 4 l^{e/2} gcd(j, l^e)^{1/2};
      exhaustive for e = 1, l <= 43 and e = 2, l <= 7; random sample for e = 2, l in 11..31.
      CONTROL: the same sums with the claimed bound 1.0*l^{e/2} (no constant) must fail somewhere.
  [2] phase identity a(inv(m + j g1) - inv(m)) == -a j g1 inv(m(m + j g1))  (mod q')  and its reduction mod r'.
  [3] r' <= d^2/q1 for all squarefree d <= 2310 (all q1 | d, all q' | d^2).
  [4] explicit pointwise inequalities (E) and (V) of Lemma C1 for small composite moduli, many (q1, a, J).
      MUTATION (the gap found by a referee in an earlier draft, step 4): (V) without the completion term N r'^{-1/2} must fail
      (it does at r' = 1, i.e. q' | q1 squarefree).
  [5] saving regime: max over large-q' frequencies of |S(h)|/#n: inside the lemma's range vs CONTROLS
      (variables below the threshold max(q1, d/sqrt q1); small q' (main-term frequencies, the shape2 h = q/2 example)).
  [6] k = 3 count: exact max_C M_d(C) (cyclic convolution) versus the explicit assembled bound
      main = c_k(d)(2 tau(d))^k prod P_i/d^2  +  prod_i Bnd_i,  Bnd_i = max over q' > Y of the explicit C1 bound.
Run: nice -n 19 python3 -I -B lemma_test.py > lemma_test.out
"""
import cmath, math, random, sys
from math import gcd, log, sqrt

random.seed(20261129)

def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]
PR = primes_upto(5000)

def factor(n):
    f = {}
    for p in PR:
        if p * p > n: break
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def tau(n):
    r = 1
    for e in factor(n).values(): r *= e + 1
    return r
def omega(n): return len(factor(n))
def divisors(n):
    ds = [1]
    for p, e in factor(n).items(): ds = [d * p ** i for d in ds for i in range(e + 1)]
    return sorted(ds)
def inv(x, m): return pow(x, -1, m)
def ex(t): return cmath.exp(2j * math.pi * t)

ALLOK = True
def report(name, ok, extra=''):
    global ALLOK
    ALLOK &= ok
    print('%-72s %s %s' % (name, 'OK' if ok else 'FAIL', extra))

# ---------------- [1] local complete sums ----------------
def Kloc(l, e, b, s, y):
    m = l ** e; tot = 0j
    for x in range(m):
        u = x * (x + s) % m
        if u % l == 0: continue
        tot += ex((b * inv(u, m) + y * x) / m)
    return abs(tot)

print('[1] local sums K_l(b, s, y) = sum_{x mod l^e, (x(x+s), l) = 1} e((b inv(x(x+s)) + y x)/l^e)')
worst = 0; worst_ctrl_fail = 0; n1 = 0
for l in [p for p in PR if p <= 43]:
    for b in range(l):
        for s in range(l):
            for y in range(l):
                K = Kloc(l, 1, b, s, y); n1 += 1
                g = l if b % l == 0 else 1             # v_l(b) = v_l(j): b == 0 mod l  <=>  l | j
                bound = 4 * sqrt(l) * sqrt(g)
                worst = max(worst, K / bound)
                if K > 1.0 * sqrt(l) * sqrt(g) + 1e-9: worst_ctrl_fail += 1
report('[1a] e = 1, all l <= 43, all (b, s, y): %d sums, max |K|/bound = %.3f' % (n1, worst), worst <= 1 + 1e-9)
report('[1a] CONTROL bound 1.0*sqrt(l) (no constant) violated %d times (must be > 0)' % worst_ctrl_fail, worst_ctrl_fail > 0)

def e2_cases(l, sample=None):
    m = l * l; out = []
    # structure in V4 (e = 2): l does not divide g1 or e', so v_l(s) = v_l(j) = v_l(b) (b taken mod l^2)
    for v in (0, 1, 2):
        if v == 0: bs = [b for b in range(m) if b % l]; ss = [s for s in range(m) if s % l]
        elif v == 1: bs = [b for b in range(m) if b % l == 0 and b % m]; ss = [s for s in range(m) if s % l == 0 and s % m]
        else: bs = [0]; ss = [0]
        pairs = [(b, s) for b in bs for s in ss]
        if sample and len(pairs) > sample: pairs = random.sample(pairs, sample)
        for (b, s) in pairs:
            ys = range(m) if not sample else random.sample(range(m), min(m, 12))
            for y in ys: out.append((v, b, s, y))
    return out
worst = 0; n2 = 0; cf = 0
for l in (2, 3, 5, 7):
    for (v, b, s, y) in e2_cases(l):
        K = Kloc(l, 2, b, s, y); n2 += 1
        bound = 4 * l * sqrt(l ** min(v, 2)); worst = max(worst, K / bound)
        if K > 1.0 * l * sqrt(l ** min(v, 2)) + 1e-9: cf += 1
for l in (11, 13, 17, 19, 23, 29, 31):
    for (v, b, s, y) in e2_cases(l, sample=60):
        K = Kloc(l, 2, b, s, y); n2 += 1
        bound = 4 * l * sqrt(l ** min(v, 2)); worst = max(worst, K / bound)
        if K > 1.0 * l * sqrt(l ** min(v, 2)) + 1e-9: cf += 1
report('[1b] e = 2 (exhaustive l <= 7, sampled 11..31): %d sums, max |K|/bound = %.3f' % (n2, worst), worst <= 1 + 1e-9)
report('[1b] CONTROL bound 1.0*l*gcd^{1/2} violated %d times (must be > 0)' % cf, cf > 0)

# ---------------- [2] phase identity ----------------
bad = 0; n = 0
sqf = [d for d in range(2, 400) if all(e == 1 for e in factor(d).values())]
for _ in range(4000):
    d = random.choice(sqf); q = d * d
    qp = random.choice([t for t in divisors(q) if t > 1])
    q1 = random.choice(divisors(d)); g1 = gcd(q1, qp); rp = qp // g1
    a = random.randrange(1, qp)
    if gcd(a, qp) != 1: continue
    m = random.randrange(1, 10 * qp); j = random.randrange(1, 50)
    if gcd(m * (m + j * g1), qp) != 1: continue
    n += 1
    lhs = a * (inv(m + j * g1, qp) - inv(m, qp)) % qp
    rhs = (-a * j * g1 * inv(m * (m + j * g1), qp)) % qp
    # reduction: lhs/qp == -a j inv(m(m+jg1) mod rp)/rp  (mod 1)
    red = (-a * j * inv(m * (m + j * g1) % rp, rp)) % rp if rp > 1 else 0
    if lhs != rhs or (lhs * rp - red * qp) % (qp * rp) != 0: bad += 1
report('[2] phase identity and reduction mod r\' (%d random cases), failures %d' % (n, bad), bad == 0 and n > 1000)

# ---------------- [3] r' <= d^2/q1 ----------------
bad = 0; n = 0
for d in [d for d in range(2, 2311) if all(e == 1 for e in factor(d).values())][::7]:
    for q1 in divisors(d):
        for qp in divisors(d * d):
            n += 1
            if (qp // gcd(q1, qp)) * q1 > d * d: bad += 1
report('[3] r\' <= d^2/q1: %d triples, violations %d' % (n, bad), bad == 0)

# ---------------- [4] explicit pointwise inequalities (E), (V) ----------------
def Tsum(a, qp, lo, N):
    tot = 0j
    for m in range(lo, lo + N):
        if gcd(m, qp) == 1: tot += ex(a * inv(m, qp) / qp)
    return abs(tot)
def boundE(N, qp): return N / qp + tau(qp) * sqrt(qp) * (1 + log(qp))
def boundV2(N, g1, rp, mutate=False):
    E = tau(g1) * tau(rp) * 4 ** omega(rp)
    comp = 0 if mutate else N / sqrt(rp)
    return 4 * g1 * N + 8 * E * N * (comp + (2 + log(rp)) * sqrt(rp))
moduli = [30, 42, 66, 70, 78, 105, 110, 130, 154, 165, 210]
nE = nV = 0; wE = wV = 0; mut_fail = 0; mut_n = 0
for d in moduli:
    q = d * d
    for qp in [t for t in divisors(q) if t > 1]:
        for q1 in divisors(d):
            g1 = gcd(q1, qp); rp = qp // g1
            for _ in range(3):
                a = random.randrange(1, qp)
                while gcd(a, qp) != 1: a = random.randrange(1, qp)
                N = random.choice([g1, 2 * g1 + 3, 5 * g1 + 17, 40, 300])
                N = max(N, g1)
                lo = random.randrange(1, 5000)
                T = Tsum(a, qp, lo, N)
                nE += 1; wE = max(wE, T / boundE(N, qp))
                nV += 1; wV = max(wV, T * T / boundV2(N, g1, rp))
                if rp == 1:
                    mut_n += 1
                    if T * T > boundV2(N, g1, rp, mutate=True) + 1e-9: mut_fail += 1
report('[4] (E) |T| <= N/q\' + tau(q\')sqrt(q\')(1+log q\'): %d cases, max ratio %.3f' % (nE, wE), wE <= 1 + 1e-9)
report('[4] (V) |T|^2 <= 4g1N + 8E N(N/sqrt r\' + (2+log r\')sqrt r\'): %d cases, max ratio %.3f' % (nV, wV), wV <= 1 + 1e-9)
report('[4] MUTATION (V) without N/sqrt(r\'), cases r\' = 1: %d, violated %d (must be > 0)' % (mut_n, mut_fail), mut_fail > 0)

# ---------------- [5] saving regime ----------------
def S_of_h(h, q, d, P):
    tot = 0j; cnt = 0
    for n in range(P + 1, 2 * P + 1):
        if gcd(n, d) == 1: tot += ex(h * inv(n, q) / q); cnt += 1
    return abs(tot), cnt
def regime(d, P, hs_filter, nh=150):
    q = d * d; worst = 0; got = 0
    while got < nh:
        h = random.randrange(1, q)
        if not hs_filter(q // gcd(h, q)): continue
        got += 1
        s, cnt = S_of_h(h, q, d, P); worst = max(worst, s / cnt)
    return worst
print('[5] max_h |S(h)|/#n (an illustration of the regime; the e^{o(S)} constants are not visible at this size):')
d = 7 * 11 * 13 * 17           # 17017, q ~ 2.9e8: sample frequencies
Y = lambda P: int(P ** .5)
for (P, label) in ((9000, 'inside: q1 = 7*11*13 = 1001, max(q1, d/sqrt q1) = 1001 < P'),):
    w = regime(d, P, lambda qp: qp > Y(P), nh=60)
    print('     d = 17017, P = %d, large q\' frequencies: %.3f   [%s]' % (P, w, label))
    inside = w
P = 600
w_below = regime(d, P, lambda qp: qp > Y(P), nh=60)
print('     d = 17017, P = %d (< max(q1, d/sqrt q1) = 1001 for every q1 | d): %.3f   [control: below threshold]' % (P, w_below))
d2 = 2 * 101 * 3 * 103; q2 = d2 * d2
s, cnt = S_of_h(q2 // 2, q2, d2, 3000)
report('[5] CONTROL small q\' = 2 (h = q/2, shape2 example): |S|/#n = %.3f (no saving; must be ~1)' % (s / cnt), s / cnt > 0.99)
s, cnt = S_of_h(q2 // 3, q2, d2, 3000)
print('     small q\' = 3: |S|/#n = %.3f (main term mu(q\')/phi(q\') = 1/2)' % (s / cnt))

# ---------------- [6] k = 3 count versus the explicit assembled bound ----------------
def hist(P, d, q):
    H = {}
    for n in range(P + 1, 2 * P + 1):
        if gcd(n, d) == 1:
            c = inv(n, q); H[c] = H.get(c, 0) + 1
    return H
def maxM(Ps, d):
    q = d * d
    H1, H2, H3 = (hist(P, d, q) for P in Ps)
    conv = [0] * q
    for c1, v1 in H1.items():
        for c2, v2 in H2.items(): conv[(c1 + c2) % q] += v1 * v2
    best = 0
    for C in range(q):
        tot = 0
        for c3, v3 in H3.items(): tot += conv[(C - c3) % q] * v3
        if tot > best: best = tot
    return best
def explicit_pointwise(P, d, q1):
    """max over q' | d^2 with q' > Y of the explicit bound for S(h): Mobius over e | d2 (all e, no truncation) and
    min((E), sqrt(V)) for each interval of length ~P/e."""
    q = d * d; Yv = int(P ** .5); best = 0
    for qp in divisors(q):
        if qp <= Yv: continue
        d2 = 1
        for p in factor(d):
            if qp % p: d2 *= p
        g1 = gcd(q1, qp); rp = qp // g1; tot = 0
        for e in divisors(d2):
            N = P // e + 1
            bE = boundE(N, qp)
            bV = sqrt(boundV2(N, g1, rp)) if N >= g1 else float('inf')
            tot += min(bE, bV, N)
        best = max(best, tot)
    return best
print('[6] k = 3 counts: exact max_C M_d(C) vs explicit bound c_3(d)(2tau(d))^3 prod P/d^2 + prod Bnd_i')
for (d, Ps) in ((30, (120, 150, 170)), (42, (200, 220, 260)), (66, (300, 330, 350)), (105, (400, 450, 500))):
    q = d * d
    Mx = maxM(Ps, d)
    ck = sum(t ** (1 - 3) for t in divisors(q))
    main = ck * (2 * tau(d)) ** 3 * Ps[0] * Ps[1] * Ps[2] / q
    errs = []
    for q1 in divisors(d):
        errs.append(explicit_pointwise(Ps[0], d, q1) * explicit_pointwise(Ps[1], d, q1) * explicit_pointwise(Ps[2], d, q1))
    err = min(errs)
    ok = Mx <= main + err
    report('     d = %3d, P = %s: max_C M = %7d, mean prod/d^2 = %9.1f, bound = %.3g' %
           (d, Ps, Mx, Ps[0] * Ps[1] * Ps[2] / q, main + err), ok)
print()
print('RESULT:', 'ALL PASS' if ALLOK else 'SOME FAIL')
sys.exit(0 if ALLOK else 1)
