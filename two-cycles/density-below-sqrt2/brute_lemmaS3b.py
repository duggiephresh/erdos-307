"""brute_lemmaS3b.py -- Lemma S' on genuine squarefree integers built to hit types S2 and T (exact integer arithmetic).
A, B integers with A < B, condition B^3 >= A^4 checked exactly (control: B^3 < A^4).  Primes drawn near targeted sizes
A^x (x near 1/2, (b-a)/a, b/(3a), 1, small) from a sieve up to 3*10^6.
Run: nice -n 19 python3 -I -B brute_lemmaS3b.py > brute_lemmaS3b.out
"""
import random, bisect, math
from brute_lemmaS3 import classify  # same checker (exact for ints)
N = 3 * 10**6
sieve = bytearray([1]) * (N + 1); sieve[0] = sieve[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if sieve[i]: sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
P = [i for i in range(N + 1) if sieve[i]]
def prime_near(y):
    j = bisect.bisect_left(P, max(2, int(y)))
    j = min(len(P) - 1, max(0, j + random.randint(-3, 3)))
    return P[j]
def run(control, trials):
    random.seed(11 if not control else 12)
    inst = 0; stats = {}; viol = []
    for _ in range(trials):
        A = random.randint(10**3, 10**9)
        r = random.uniform(4 / 3, 1.5) if not control else random.uniform(1.15, 4 / 3)
        B = int(A ** r)
        if B <= A: continue
        if (B ** 3 >= A ** 4) == control: continue
        lA = math.log(A); a = 1.0; b = math.log(B) / lA
        m = random.randint(2, 6); lv = []
        for _ in range(m):
            u = random.random()
            if u < 0.25: lv.append(a / 2 + random.uniform(-0.04, 0.04))
            elif u < 0.45: lv.append(b / 3 + random.uniform(-0.04, 0.04))
            elif u < 0.6: lv.append((b - a) + random.uniform(-0.04, 0.04))
            elif u < 0.75: lv.append(a - random.uniform(0, 0.08))
            elif u < 0.9: lv.append(random.uniform(0.02, 0.3))
            else: lv.append(random.uniform(0.02, b * 1.2))
        ps = sorted(set(prime_near(math.exp(lA * x)) for x in lv if math.exp(lA * x) < N))
        if len(ps) < 2: continue
        res = classify(ps, A, B)
        if res is None: continue
        inst += 1; ok, ty, info = res
        stats[ty] = stats.get(ty, 0) + 1
        if not ok: viol.append((A, B, ps, ty))
    return inst, stats, viol
for control in (False, True):
    i, s, v = run(control, 300000)
    print('%s: %d instances; types %s; violations %d' % ('CONTROL B^3<A^4' if control else 'MAIN B^3>=A^4', i, s, len(v)))
    for e in v[:3]: print('   e.g. A=%d B=%d primes=%s -> %s' % e)
