"""Referee A toy checks for the first version of the proof of C80 (two-cycles/density-below-2/NOTE.md). Illustration only; no verdict rests on these alone.
Run from this folder: python3 -I -B checks.py > checks.out   (numpy, sympy; single process)

[A] Lemma Q, pointwise part: max over h with reduced modulus q' > N^{delta/2} of |S(h)|/#{n}, S(h) = sum_{n in (N,2N], (n,d)=1} e(h nbar/d^2),
    compared with N^{-delta/8} (the size the proof's single-prime case predicts before the Holder root).
[B] Lemma Q, full count: max_C M_d(C) / (prod N_i dens^k / d^2) for k = 2..6 (exact via FFT of the inverse-value distribution).
    Lemma Q predicts <= tau(d^2)(1+o(1)) + (error), decaying error with k.
[C] Shell count: #{g <= G squarefree, all primes in (Z, Q]} vs the Rankin bound G exp(-u log(u/(4 delta')) + u), delta' := shell sum / 4,
    and vs the "Poisson" heuristic G * sum_j m^j/j! restricted (printed as log ratios).
"""
import math, itertools
import numpy as np
from sympy import primerange, factorint, divisor_count

def inv_table(q):
    inv = np.zeros(q, dtype=np.int64)
    for n in range(1, q):
        if math.gcd(n, q) == 1:
            inv[n] = pow(n, -1, q)
    return inv

def dist(d, N):
    q = d * d
    A = np.zeros(q)
    for n in range(N + 1, 2 * N + 1):
        if math.gcd(n, d) == 1:
            A[pow(n, -1, q)] += 1
    return A

def reduced_modulus(h, q):
    return q // math.gcd(h, q)

def checkA_B(d, N, ks=(2, 3, 4, 6)):
    q = d * d
    A = dist(d, N)
    cnt = A.sum()
    F = np.fft.fft(A)  # F[h] = sum_r A[r] e(-hr/q); |.| same as S(h)
    lp = max(factorint(d))
    delta = 1 - math.log(lp) / math.log(N)
    thr = N ** (delta / 2)
    hs = np.arange(q)
    g = np.gcd(hs, q)
    qp = q // g
    big = qp > thr
    mx = (np.abs(F[big]) / cnt).max() if big.any() else float('nan')
    print(f"[A] d={d} N={N} P+(d)={lp} delta={delta:.3f}: max_(q'>N^(delta/2)) |S|/count = {mx:.4f};"
          f" N^(-delta/8)={N ** (-delta / 8):.4f}; exponent log(max)/log N = {math.log(mx) / math.log(N):.4f}")
    tau = divisor_count(q)
    for k in ks:
        Mk = np.real(np.fft.ifft(F ** k))  # convolution: counts of sum of k inverses mod q (conj convention irrelevant for max)
        main = cnt ** k / q
        print(f"    [B] k={k}: max_C M/(count^k/d^2) = {Mk.max() / main:.4f}  (tau(d^2)={tau});"
              f" min_C M/main = {Mk.min() / main:.4f}")

def checkC(Z, Q, G):
    ps = list(primerange(Z + 1, Q + 1))
    m = sum(1 / p for p in ps)
    # count squarefree products <= G of primes in (Z, Q]
    cnt = 0
    def rec(start, prod):
        nonlocal cnt
        cnt += 1
        for i in range(start, len(ps)):
            np_ = prod * ps[i]
            if np_ > G: break
            rec(i + 1, np_)
    rec(0, 1)
    u = math.log(G) / math.log(Q)
    d4 = m  # shell sum = 4 delta' in the proof's notation
    rank = math.log(G) - u * math.log(u / d4) + u
    print(f"[C] Z={Z} Q={Q} G=10^{math.log10(G):.1f}: shell sum={m:.4f} log(Q)/log(Z)={math.log(Q)/math.log(Z):.4f} "
          f"count={cnt} log count={math.log(cnt):.3f} Rankin log bound={rank:.3f} margin={rank - math.log(cnt):.3f} "
          f"u log(u/m) - u = {u*math.log(u/m) - u:.3f}, actual log(G/count)={math.log(G) - math.log(cnt):.3f}")

if __name__ == '__main__':
    # [A]/[B]: one prime just below N^{0.8}; a two-prime d; a smooth d of tiny primes; mixed
    checkA_B(397, 2000)            # P+ = 397 ~ N^0.786
    checkA_B(31 * 37, 200)         # two primes ~ N^0.66, q ~ 1.3e6
    checkA_B(2 * 3 * 5 * 7 * 11, 400)  # all tiny primes, q = 5.3e6
    checkA_B(3 * 5 * 61, 600)     # mixed tiny + medium prime, q ~ 8.4e5
    # [C]: shells
    checkC(1000, int(1000 ** 1.2), 10 ** 13)
    checkC(1000, int(1000 ** 1.1), 10 ** 13)
    checkC(3000, int(3000 ** 1.05), 10 ** 15)
