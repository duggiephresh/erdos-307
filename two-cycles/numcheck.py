#!/usr/bin/env python3
"""Numerical checks for WINDOW.md.  Run with /usr/bin/python3 (needs numpy).

Setting: m squarefree, p prime in (P, 2P], N = m'p + m, b = m p.  A prime l is VALID for (m, p) if
    l | N  and  b == N/l (mod l)        <=>   N == l*m*p (mod l^2)          (WINDOW.md, Lemma 1.3)
A divisor d of N is valid if every prime of d is valid (this is what Lemma 1 forces when (N, mp) is a 2-cycle).

(A) prime classes: valid set == { p == c_l (mod l^2) }, c_l = -m (m' - l m)^{-1}, empty if l | m'.
(B) composite d: over ALL integers n in (P, 2P], {n : valid at every l | d} is contained in ONE class mod d^2
    (the CRT class), and has size floor or ceil of P/d^2 (exactly the claim used in Count 1).
(C) windows: #{p in (P,2P] prime : N_p has a valid divisor in (D1, D2]} versus the bound P/D1 + D2
    (the bound is for integers; we also run the integer version for a subsample of m).
"""
import sys, random, math
import numpy as np

P = int(sys.argv[1]) if len(sys.argv) > 1 else 10**5
NM = int(sys.argv[2]) if len(sys.argv) > 2 else 300
SEED = 307
random.seed(SEED)

def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

PR = primes_upto(2 * P + 10)
ps = PR[(PR > P) & (PR <= 2 * P)].astype(np.int64)
ints = np.arange(P + 1, 2 * P + 1, dtype=np.int64)

def factor(n):
    f = []; d = 2
    while d * d <= n:
        if n % d == 0:
            f.append(d); n //= d
            if n % d == 0: return None   # not squarefree
        d += 1
    if n > 1: f.append(n)
    return f

ms = []
while len(ms) < NM:
    m = random.randint(6, 3000)
    f = factor(m)
    if f and len(f) >= 2:
        ms.append((m, f))

WINDOWS = [(10, 1000), (18, 5623), (30, 3000), (100, 1000), (100, 3000), (316, 3162)]
D2MAX = max(w[1] for w in WINDOWS)
ELLS = [int(l) for l in PR[PR <= D2MAX]]

def valid_matrix(m, mp, arr):
    """boolean matrix [len(ELLS), len(arr)]: l valid for (m, n) for n in arr"""
    M = np.zeros((len(ELLS), len(arr)), dtype=bool)
    N = mp * arr + m
    for i, l in enumerate(ELLS):
        l2 = l * l
        M[i] = (N - l * m * arr) % l2 == 0
    return M

def has_div_in(valid_ls, D1, D2):
    prods = [1]
    for l in valid_ls:
        prods += [q * l for q in prods if q * l <= D2]
    return any(D1 < q <= D2 for q in prods)

class_mismatch = 0; class_checks = 0
comp_checks = 0; comp_bad = 0
win_counts = {w: [] for w in WINDOWS}
win_int_counts = {w: [] for w in WINDOWS}
nvalid_hist = {}
for idx, (m, f) in enumerate(ms):
    mp = sum(m // q for q in f)          # m' for squarefree m
    V = valid_matrix(m, mp, ps)
    # (A) prime classes
    for i, l in enumerate(ELLS):
        l2 = l * l
        if math.gcd(l, mp) > 1:
            pred = np.zeros(len(ps), dtype=bool)
        else:
            c = (-m * pow(mp - l * m, -1, l2)) % l2
            pred = (ps % l2) == c
        class_mismatch += int(np.count_nonzero(pred != V[i])); class_checks += len(ps)
    # (B) composite d over all integers, d from primes <= 60 not dividing m'
    if idx < 60:
        small = [l for l in ELLS if l <= 60 and math.gcd(l, mp) == 1]
        cand = []
        for a in range(len(small)):
            for b in range(a + 1, len(small)):
                cand.append((small[a], small[b]))
                for c in range(b + 1, len(small)):
                    if small[a] * small[b] * small[c] <= 400: cand.append((small[a], small[b], small[c]))
        N = mp * ints + m
        for tup in cand:
            ok = np.ones(len(ints), dtype=bool)
            for l in tup:
                ok &= (N - l * m * ints) % (l * l) == 0
            d = 1
            for l in tup: d *= l
            d2 = d * d
            sel = ints[ok]
            classes = set((sel % d2).tolist())
            lo, hi = P // d2, -(-P // d2)
            comp_checks += 1
            if len(classes) > 1 or not (lo <= len(sel) <= hi):
                comp_bad += 1
    # (C) windows over primes
    cols = [[] for _ in range(len(ps))]
    ii, jj = np.nonzero(V)
    for i, j in zip(ii.tolist(), jj.tolist()):
        cols[j].append(ELLS[i])
    for j in range(len(ps)):
        k = len(cols[j]); nvalid_hist[k] = nvalid_hist.get(k, 0) + 1
    for w in WINDOWS:
        win_counts[w].append(sum(1 for j in range(len(ps)) if cols[j] and has_div_in(cols[j], *w)))
    if idx < 20:   # integer version
        VI = valid_matrix(m, mp, ints)
        colsI = [[] for _ in range(len(ints))]
        ii, jj = np.nonzero(VI)
        for i, j in zip(ii.tolist(), jj.tolist()):
            colsI[j].append(ELLS[i])
        for w in WINDOWS:
            win_int_counts[w].append(sum(1 for j in range(len(ints)) if colsI[j] and has_div_in(colsI[j], *w)))

print(f"P = {P}, #m = {NM} (random squarefree m in [6,3000], omega>=2, seed {SEED}), #primes p in (P,2P] = {len(ps)}")
print(f"(A) prime-class claim: {class_checks} (m,l,p) checks with l <= {D2MAX}, mismatches = {class_mismatch}")
print(f"(B) composite d (2-3 primes <= 60, d^2 vs all integers in (P,2P]), first 60 m: {comp_checks} d's, "
      f"failures (more than one class, or count not floor/ceil of P/d^2) = {comp_bad}")
print("    histogram of #valid primes l <= %d per (m,p):" % D2MAX, dict(sorted(nvalid_hist.items())))
print("(C) windows: #p with a valid divisor in (D1,D2], per m")
print("    D1    D2   bound P/D1+D2   primes: max   mean   | integers (20 m): max   mean   | max/bound(int)")
for w in WINDOWS:
    D1, D2 = w
    bound = P / D1 + (D2 - D1)
    c = win_counts[w]; ci = win_int_counts[w]
    print(f"  {D1:5d} {D2:5d}   {bound:10.0f}   {max(c):8d} {sum(c)/len(c):9.1f}   | {max(ci):8d} {sum(ci)/len(ci):9.1f}   | {max(ci)/bound:.3f}")
