"""brute_lemmaS.py -- referee's counterexample hunt for Lemma S (TREE2.md Sec. 5).

Lemma S: 1 < A < B, B^2 >= A^3, n squarefree, no divisor in [A,B], n_{<=B} >= A.
q = smallest prime of n with n_{<=q} >= A (prefix products in INCREASING order of primes), h = n_{<q}.
Claims: (S0) h < A, q < A, hq > B.  (S1) exactly one prime P | h with P > B/q; t = h/P has t*q < A.
        (S2) B/q < P < q, Pq > B, q^2 > B.   (S3) primes of n below q = {P} u primes(t)  (tautological).
Mode A: genuine squarefree integers (exact integer/rational arithmetic), exhaustive over subsets of the first 14 primes,
        on a grid of rational (A, B) including the boundary B^2 = A^3.
Mode B: abstract "sizes" (exact rationals = logs), random multisets incl. equal / near-equal sizes, boundary 2b = 3a.
Mode C (control): same as A/B but with B^2 < A^3, to show the hunt CAN detect failures when the hypothesis is dropped.
"""
from fractions import Fraction as F
from itertools import combinations
import random, sys

random.seed(20261129)
PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]

def divisors_in(ps, A, B):
    """does prod-subset of ps (ints or Fractions in the multiplicative domain) hit [A,B]?"""
    prods = [1]
    for p in ps:
        prods += [x * p for x in prods]
    return any(A <= x <= B for x in prods)

def check_int(ps, A, B):
    """ps sorted primes; returns None if hypotheses fail, else list of violated conclusions."""
    n_leB = 1
    for p in ps:
        if p <= B: n_leB *= p
    if n_leB < A: return None
    if divisors_in(ps, A, B): return None
    pref = 1; q = None; h = None
    for p in ps:
        if pref * p >= A:
            q, h = p, pref; break
        pref *= p
    bad = []
    if not (h < A and q < A and h * q > B): bad.append('S0')
    small = [p for p in ps if p < q]
    big_in_h = [p for p in small if p * q > B]       # P > B/q  <=>  P q > B
    if len(big_in_h) != 1: bad.append('S1-unique(%d)' % len(big_in_h)); return bad
    P = big_in_h[0]; t = h // P
    if not (t * q < A): bad.append('S1-t')
    if not (P < q and P * q > B and q * q > B): bad.append('S2')
    return bad

def modeA(control=False):
    # rational grid for A, and B values at / above A^{3/2} (or below, for control)
    As = [F(n, d) for n in range(3, 400, 7) for d in (1, 2, 3)]
    tested = viol = 0; ex = []
    subsets = []
    for r in range(1, 7):
        subsets += list(combinations(PR, r))
    for A in As:
        if A <= 1: continue
        # B candidates: boundary B^2 = A^3 when A is a square of a rational with B rational; else just above
        Bs = []
        for mult in (F(1), F(101, 100), F(3, 2), F(4), F(30)):
            # smallest rational B >= A^{3/2} on a fine grid
            target = A ** 3
            B0 = F(int((target) ** 0.5 * 1000) - 2, 1000)
            while B0 * B0 < target: B0 += F(1, 1000)
            B = B0 * mult
            if control:   # B strictly between A and A^{3/2}: A * (B0/A)^{frac}, crude rational interpolation
                B = A + (B0 - A) * F(1, int(mult * 2) + 1)
            if B > A: Bs.append(B)
        # exact boundary cases: A = s^2, B = s^3
        for B in Bs:
            if (not control) and B * B < A ** 3: continue
            if control and B * B >= A ** 3: continue
            for ps in subsets:
                res = check_int(list(ps), A, B)
                if res is None: continue
                tested += 1
                if res:
                    viol += 1
                    if len(ex) < 5: ex.append((ps, float(A), float(B), res))
    # explicit boundary B^2 = A^3 with integer A = s^2, B = s^3
    if not control:
        for s in range(2, 13):
            A, B = s * s, s ** 3
            for ps in subsets:
                res = check_int(list(ps), A, B)
                if res is None: continue
                tested += 1
                if res:
                    viol += 1
                    if len(ex) < 5: ex.append((ps, A, B, res))
    return tested, viol, ex

def check_sizes(xs, a, b):
    """xs: list of (size, label) with exact Fraction sizes = log p; a=log A, b=log B (2b>=3a). Order by (size,label).
    Returns None if hypotheses fail; else violations."""
    xs = sorted(xs)
    sizes = [s for s, _ in xs]
    sums = [F(0)]
    for s in sizes:
        sums += [x + s for x in sums]
    if any(a <= x <= b for x in sums): return None
    if sum(s for s in sizes if s <= b) < a: return None
    pref = F(0); qi = None
    for i, s in enumerate(sizes):
        if pref + s >= a:
            qi = i; break
        pref += s
    lq = sizes[qi]; lh = pref
    bad = []
    if not (lh < a and lq < a and lh + lq > b): bad.append('S0')
    below = sizes[:qi]
    big = [s for s in below if s > b - lq]
    if len(big) != 1: bad.append('S1-unique(%d)' % len(big)); return bad
    lP = big[0]; lt = lh - lP
    if not (lt + lq < a): bad.append('S1-t')
    if not (lP < lq): bad.append('S2:P<q (P=%s q=%s)' % (lP, lq))
    if not (lP + lq > b and 2 * lq > b): bad.append('S2')
    return bad

def modeB(trials, control=False):
    tested = viol = 0; ex = []
    for _ in range(trials):
        a = F(random.randint(20, 200), 10)
        if control:
            b = a + F(random.randint(1, int(a * 5) - 1), 10) if a * 5 > 1 else a + F(1, 10)
            if 2 * b >= 3 * a: continue
        else:
            b = F(3, 2) * a if random.random() < 0.4 else F(3, 2) * a + F(random.randint(0, 100), 10)
        m = random.randint(2, 9)
        style = random.random()
        xs = []
        for i in range(m):
            if style < 0.3:      # many equal / near-equal sizes
                base = a * F(random.choice([1, 2, 3, 4, 5, 6]), 7)
                s = base + F(random.choice([0, 0, 1, -1]), 1000)
            elif style < 0.6:    # several tiny sizes plus a few mid sizes (jump prime not the largest small prime)
                s = F(random.randint(1, 40), 100) * a if random.random() < 0.6 else F(random.randint(30, 99), 100) * a
            else:
                s = F(random.randint(1, 3000), 1000) * b
            if s <= 0: s = F(1, 1000)
            xs.append((s, i))
        res = check_sizes(xs, a, b)
        if res is None: continue
        tested += 1
        # report only genuine failures; 'S2:P<q' with equal sizes is the tie artefact
        if res:
            viol += 1
            if len(ex) < 5: ex.append(([float(s) for s, _ in sorted(xs)], float(a), float(b), res))
    return tested, viol, ex

print('Mode A (integers, hypothesis B^2 >= A^3):', modeA())
print('Mode C-A (integers, CONTROL B^2 < A^3):', modeA(control=True))
print('Mode B (sizes, hypothesis 2b >= 3a, incl. ties/near-ties/boundary):', modeB(300000))
print('Mode C-B (sizes, CONTROL 2b < 3a):', modeB(300000, control=True))
