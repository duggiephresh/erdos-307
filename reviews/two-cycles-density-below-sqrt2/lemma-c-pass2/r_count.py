"""r_count.py -- referee test of Lemma C2/C on small composite moduli (d = p1 p2 p3), above and below the threshold.

For each d and box (P, 2P]:  v[c] = #{n in (P,2P], (n,d)=1 : inv(n) = c mod d^2};  S(h) = sum_c v[c] e(hc/d^2) (exact via FFT).
 (a) pointwise: max over h with q'(h) > Y=floor(sqrt P) of |S(h)|/#n   (Lemma C2's object), with the q' attaining it;
     CONTROL 1: max over h with q'(h) <= Y (main-term frequencies, no saving claimed) -- must be ~1;
 (b) explicit method bound: B(h) = min over q1 | d of the fully explicit C2 chain (untruncated Moebius over e | d2,
     each T_e bounded by min((E), sqrt((V)) if N_e >= g1)), maximised over q' > Y, divided by #n.  B < 1 means the
     method proves a saving at this size. Threshold thr = min_{q1|d} max(q1, d/sqrt q1) shown for comparison.
 (b') B0: the same chain with all constants/tau/log dropped and only e = 1: shows where the METHOD saves (B0 < 1).
 (c) k = 3 count: max_C M(C) exactly (cyclic convolution), split as main (q' <= Y) + error (q' > Y);
     reports max_C |error|/prod #n and the main-term ratio max_C M / (prod #n / d^2).
Run: nice -n 19 /usr/bin/python3 -E -B r_count.py
"""
import numpy as np, math
from math import gcd, log, sqrt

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

def explicit_T(N, qp, q1):
    """best explicit bound for |T| (interval of N integers, modulus q', shift divisor q1) from C1 (E),(V)."""
    E1 = N / qp + tau(qp) * sqrt(qp) * (1 + log(qp))
    g1 = gcd(q1, qp); rp = qp // g1
    if N >= g1:
        Ec = tau(g1) * tau(rp) * 4 ** omega(rp)
        V = sqrt(4 * g1 * N + 8 * Ec * N * (N / sqrt(rp) + (2 + log(rp)) * sqrt(rp)))
        E1 = min(E1, V)
    return min(E1, N)

def run(d, Ps, k=3):
    q = d * d
    qprime = np.array([q // gcd(h, q) for h in range(q)])
    thr = min(max(q1, d / sqrt(q1)) for q1 in divisors(d))
    bestq1 = min(divisors(d), key=lambda q1: max(q1, d / sqrt(q1)))
    print(f"\n=== d = {d} = {'*'.join(map(str, factor(d)))}, d^2 = {q}; best single-shift threshold "
          f"max(q1, d/sqrt q1) = {thr:.1f} at q1 = {bestq1}; Estermann threshold d = {d}")
    print(f"{'P':>6} {'#n':>6} {'side':>6} | {'max|S|/#n q>Y':>14} {'at q_prime':>10} | {'ctrl q<=Y':>9} | "
          f"{'explicit B':>10} {'B0(no const)':>12} | {'k=3: max|err|/prod':>18} {'maxM/main':>9}")
    for P in Ps:
        ns = [n for n in range(P + 1, 2 * P + 1) if gcd(n, d) == 1]
        v = np.zeros(q)
        for n in ns: v[pow(n, -1, q)] += 1
        S = np.fft.ifft(v) * q              # S(h) = sum_c v[c] e(+hc/q)
        Y = int(sqrt(P))
        big = qprime > Y
        A = np.abs(S)
        i = int(np.argmax(np.where(big, A, -1)))
        r_big = A[i] / len(ns)
        r_small = np.max(np.where(~big, A, -1)) / len(ns)
        # explicit chain bound over all q' > Y (depends on h only through q')
        Bmax = 0.0
        for qp in sorted(set(qprime[big].tolist())):
            d2 = 1
            for l in factor(d):
                if qp % l: d2 *= l
            best = None
            for q1 in divisors(d):
                tot = 0.0
                for e in divisors(d2):
                    N = P // e + 1
                    tot += explicit_T(N, qp, q1)
                best = tot if best is None else min(best, tot)
            Bmax = max(Bmax, best / len(ns))
        # constant-free (exponent-level) version of the same chain, e = 1 only: is the METHOD non-trivial at this P?
        B0 = 0.0
        for qp in sorted(set(qprime[big].tolist())):
            best = min(min(P / qp + sqrt(qp), sqrt(gcd(q1, qp) * P + P * P / sqrt(qp // gcd(q1, qp)) + P * sqrt(qp // gcd(q1, qp))) if P >= gcd(q1, qp) else 1e18) for q1 in divisors(d))
            B0 = max(B0, min(best, P) / P)
        # k = 3 count
        Sk = S ** k
        Mfull = np.real(np.fft.fft(Sk)) / q        # M(C) = q^{-1} sum_h e(-hC/q) S(h)^k
        Merr = np.real(np.fft.fft(np.where(big, Sk, 0))) / q
        prod = len(ns) ** k
        side = 'above' if P > thr else 'BELOW'
        print(f"{P:>6} {len(ns):>6} {side:>6} | {r_big:>14.4f} {int(qprime[i]):>10} | {r_small:>9.3f} | {Bmax:>10.3f} {B0:>12.3f} | "
              f"{np.max(np.abs(Merr)) / prod:>18.3e} {np.max(Mfull) / (prod / q):>9.3f}")

if __name__ == '__main__':
    run(1001, [8, 16, 30, 60, 100, 150, 300, 600, 1000, 2000])     # 7*11*13: thr ~105 (q1 = 91)
    run(1085, [8, 16, 30, 60, 120, 200, 400, 800, 1500])           # 5*7*31, q1 = 31 = p1: thr ~195
    run(1309, [8, 16, 30, 60, 120, 200, 400, 800, 1500])           # 7*11*17
