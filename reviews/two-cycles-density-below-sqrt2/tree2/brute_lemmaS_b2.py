"""brute_lemmaS_b2.py -- second pass for Lemma S.
(1) abstract sizes: classify violations into exact-tie artefacts (P and q of equal size: impossible for distinct primes)
    versus genuine; (2) larger random integer search: primes < 400, random subsets, random rational A, B with B^2 >= A^3,
    a share exactly on the boundary B = A^{3/2} (A a perfect square)."""
from fractions import Fraction as F
import random
random.seed(7)

def primes(n):
    s = [True] * (n + 1); s[0] = s[1] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = [False] * len(s[i*i::i])
    return [i for i in range(n + 1) if s[i]]
PR = primes(400)

def subset_prods(ps):
    out = [1]
    for p in ps: out += [x * p for x in out]
    return out

def lemmaS(sizes, a, b, logdomain):
    """sizes sorted ascending; returns None (hyp fails) / [] ok / list of violations."""
    add = (lambda x, y: x + y) if logdomain else (lambda x, y: x * y)
    one = F(0) if logdomain else 1
    sums = [one]
    for s in sizes: sums += [add(x, s) for x in sums]
    if any(a <= x <= b for x in sums): return None
    nb = one
    for s in sizes:
        if s <= b: nb = add(nb, s)
    if nb < a: return None
    pref = one
    for i, s in enumerate(sizes):
        if add(pref, s) >= a: qi = i; break
        pref = add(pref, s)
    q, h = sizes[qi], pref
    bad = []
    if not (h < a and q < a and add(h, q) > b): bad.append('S0')
    big = [s for s in sizes[:qi] if add(s, q) > b]
    if len(big) != 1: return bad + ['S1-unique(%d)' % len(big)]
    P = big[0]
    t = (h - P) if logdomain else h // P
    if not add(t, q) < a: bad.append('S1-t')
    if not P < q: bad.append('TIE' if P == q else 'S2-P<q')
    if not (add(P, q) > b and add(q, q) > b): bad.append('S2')
    return bad

# (1) sizes
tally = {}; tested = 0
for _ in range(400000):
    a = F(random.randint(20, 300), 10)
    b = F(3, 2) * a + (0 if random.random() < 0.5 else F(random.randint(0, 80), 10))
    m = random.randint(2, 10)
    st = random.random()
    xs = []
    for i in range(m):
        if st < 0.35:
            s = a * F(random.choice([1, 2, 3, 4, 5, 6, 8, 9]), 10) + F(random.choice([0, 0, 1, -1, 2]), 10**4)
        elif st < 0.7:
            s = a * F(random.randint(1, 30), 100) if random.random() < 0.6 else a * F(random.randint(30, 99), 100)
        else:
            s = b * F(random.randint(1, 2500), 1000)
        xs.append(max(s, F(1, 1000)))
    xs.sort()
    r = lemmaS(xs, a, b, True)
    if r is None: continue
    tested += 1
    key = tuple(r) if r else ('ok',)
    tally[key] = tally.get(key, 0) + 1
print('sizes: tested', tested, 'outcomes', tally)

# (2) integers
tested = 0; viol = []
for _ in range(60000):
    m = random.randint(2, 9)
    ps = sorted(random.sample(PR[:random.choice([10, 25, 78])], m))
    if random.random() < 0.3:
        s = random.randint(2, 60); A, B = s * s, s ** 3
    else:
        A = F(random.randint(30, 10**5), random.randint(1, 9))
        if A <= 1: continue
        B = F(int(float(A) ** 1.5) + random.randint(1, 50) * random.choice([1, 1, 10, 1000]))
        if B * B < A ** 3: continue
    r = lemmaS(ps, A, B, False)
    if r is None: continue
    tested += 1
    if r: viol.append((ps, A, B, r))
print('integers: tested', tested, 'violations', len(viol), viol[:3])
