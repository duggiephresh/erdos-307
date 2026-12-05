# Exact checks for twist-ladder/NOTE.md. Python 3 standard library only.
#  1. Integer form: a(m)*sum(1/q) + 1/m is an integer, for squarefree m <= 20000.
#  2. Lemma 2 (Prop C) on 7 cores s and all primes x < 400000 in the class.
#  3. Lemma 3 (the 1/3 line) on every squarefree m <= 10^6: a(m)^3 <= m implies a(m) < s and P+(m) < s^2.
#  4. Lemma W on every squarefree m <= 10^6: m <= (j(a(m)+1))^(2^j-1), j = number of prime factors.
#  5. Tower: for n < 10^5 with x_0..x_{j-1} prime (j = 2, 3, 4), a(m) = n - 1.
from fractions import Fraction as F
N = 10**6
spf = list(range(N + 1))
for i in range(2, int(N**0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, N + 1, i):
            if spf[j] == j:
                spf[j] = i
def fac(m):
    ps = []
    while m > 1:
        p = spf[m]; m //= p
        if m % p == 0:
            return None
        ps.append(p)
    return ps
def a(m, ps):
    c = 0
    for q in ps:
        Mq = m // q
        c = (c + (-pow(Mq % q, -1, q)) % q * Mq * pow(Mq % q, -1, q)) % m
    return c
bad = n = 0
for m in range(6, 20001):
    ps = fac(m)
    if not ps or len(ps) < 2:
        continue
    n += 1
    bad += (a(m, ps) * sum(F(1, q) for q in ps) + F(1, m)).denominator != 1
print(f"1. integer form: {n} squarefree m, failures {bad}")
bad = n = 0
for s in [6, 10, 15, 30, 42, 105, 2310]:
    qs = fac(s)
    for x in range(s + 2, 400000):
        if all((x - 1 + q) % (q * q) == 0 for q in qs) and spf[x] == x:
            n += 1
            bad += a(s * x, qs + [x]) != (x - 1) // s
print(f"2. Lemma 2: {n} pairs (s, x), failures {bad}")
hits = viol = wn = wbad = 0
for m in range(6, N + 1):
    ps = fac(m)
    if not ps or len(ps) < 2:
        continue
    c = a(m, ps)
    j = len(ps); wn += 1
    wbad += m > (j * (c + 1)) ** (2**j - 1)
    if c**3 <= m:
        hits += 1
        p = max(ps); s = m // p
        viol += not (c < s and p < s * s)
print(f"3. Lemma 3: {hits} squarefree m <= 10^6 with a(m)^3 <= m, violations {viol}")
print(f"4. Lemma W: {wn} squarefree m <= 10^6, violations {wbad}")
def isprime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    for b in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(b, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
cnt = {2: 0, 3: 0, 4: 0}; bad = 0
for n in range(2, 10**5):
    xs = [n]
    while len(xs) < 4 and isprime(xs[-1]):
        xs.append(xs[-1] ** 2 - xs[-1] + 1)
    for j in (2, 3, 4):
        if len(xs) >= j and all(isprime(x) for x in xs[:j]):
            m = 1
            for x in xs[:j]: m *= x
            cnt[j] += 1
            d = sum(m // x for x in xs[:j])
            bad += (-pow(d, -1, m)) % m != n - 1
print(f"5. Tower: {cnt[2]}, {cnt[3]}, {cnt[4]} cases with j = 2, 3, 4; failures {bad}")
