"""review_check.py -- independent referee checks for LEMMA_C.md (Lemma C).
Run: nice -n 19 /usr/bin/python3 -I -B review_check.py [part] > review_check_<part>.out
Parts:
  local : local complete sums K_l (V4), via FFT over y; e=1 all l<=61 all (b,s); e=2 l<=17 all (b,s) with v(b)=v(s).
  vdc   : V1 (exact and rounded), V5 per-shift bound on |C_j|, and final (V), for random + adversarial (a, J).
  shape : C2 shape: exact sup over ALL h with q'(h) > Y of |S(h)|/#n (FFT), as P/Q varies, Q = min_{q1|d} max(q1, d/sqrt q1).
  count : exact max_C M_d(C;P) for k=2,3,4 (FFT convolution), and the large-q' part of M, vs P/Q.
"""
import sys, math, random
from math import gcd, log, sqrt
import numpy as np

random.seed(7)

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
    for p, e in factor(n).items(): ds = [x * p ** i for x in ds for i in range(e + 1)]
    return sorted(ds)
def primes(n): return [p for p in range(2, n + 1) if all(p % r for r in range(2, int(p ** .5) + 1))]

part = sys.argv[1] if len(sys.argv) > 1 else 'all'

# ---------------------------------------------------------------- local
if part in ('local', 'all'):
    print('[local] K_l(b,s,y) = sum_{x mod l^e, l nmid x(x+s)} e((b inv(x(x+s)) + y x)/l^e); claim |K| <= 4 l^{e/2} gcd(j,l^e)^{1/2}')
    worst1 = (0, None); worstc1 = (0, None); cnt = 0
    for l in primes(61):
        m = l; xs = np.arange(m)
        for s in range(m):
            u = (xs * (xs + s)) % m
            ok = (u % l) != 0
            invu = np.zeros(m, dtype=np.int64)
            invu[ok] = [pow(int(t), -1, m) for t in u[ok]]
            for b in range(m):
                phi = np.where(ok, np.exp(2j * np.pi * (b * invu % m) / m), 0)
                K = np.abs(np.fft.ifft(phi) * m)   # K(y) = sum_x phi(x) e(+yx/m)
                g = l if b % l == 0 else 1          # v_l(b) = v_l(j) for e = 1 (b = -a j e'^-2)
                r = K.max() / (sqrt(l) * sqrt(g)); cnt += m
                if r > worstc1[0]: worstc1 = (r, (l, b, s, int(K.argmax())))
                r4 = r / 4
                if r4 > worst1[0]: worst1 = (r4, (l, b, s))
    print('  e=1, l<=61: %d sums; max |K|/(4 sqrt(l) g^{1/2}) = %.4f; needed constant (max |K|/(sqrt l g^{1/2})) = %.4f at %s'
          % (cnt, worst1[0], worstc1[0], worstc1[1]))
    worst2 = (0, None); cnt = 0
    for l in (2, 3, 5, 7, 11, 13, 17):
        m = l * l; xs = np.arange(m)
        for v in (0, 1, 2):
            if v == 0: ss = [s for s in range(m) if s % l]; bs = [b for b in range(m) if b % l]
            elif v == 1: ss = [s for s in range(m) if s % l == 0 and s % m]; bs = [b for b in range(m) if b % l == 0 and b % m]
            else: ss = [0]; bs = [0]
            for s in ss:
                u = (xs * (xs + s)) % m
                ok = (u % l) != 0
                invu = np.zeros(m, dtype=np.int64)
                invu[ok] = [pow(int(t), -1, m) for t in u[ok]]
                for b in bs:
                    phi = np.where(ok, np.exp(2j * np.pi * (b * invu % m) / m), 0)
                    K = np.abs(np.fft.ifft(phi) * m); cnt += m
                    r = K.max() / (l * sqrt(l ** v))
                    if r > worst2[0]: worst2 = (r, (l, v, b, s, int(K.argmax())))
    print('  e=2, l<=17 exhaustive with v(b)=v(s)=v: %d sums; needed constant max|K|/(l * l^{v/2}) = %.4f at %s (claim 4)'
          % (cnt, worst2[0], worst2[1]))
    # e = 2, v(b) = v(j) but s arbitrary unit/nonunit -- not needed by the proof (s = j g1/e', l nmid g1 e'), reported for info
    sys.stdout.flush()

# ---------------------------------------------------------------- vdc
def T_and_C(a, qp, g1, lo, N):
    ms = range(lo, lo + N)
    F = {}
    for m in ms:
        if gcd(m, qp) == 1: F[m] = np.exp(2j * np.pi * (a * pow(m, -1, qp) % qp) / qp)
    T = sum(F.values()) if F else 0
    H = N // g1
    C = []
    for j in range(1, H):
        c = 0
        for m, v in F.items():
            w = F.get(m + j * g1)
            if w is not None: c += w * np.conj(v)
        C.append(c)
    return T, C, H

if part in ('vdc', 'all'):
    print('[vdc] V1 exact: |T|^2 <= (N/H + g1)(N + 2 sum|C_j|); V1 rounded: <= 4 g1 N + 8 g1 sum|C_j|;')
    print('      V5: |C_j| <= tau(g1)(N/r\' + 2 + log r\') 4^{w(r\')} r\'^{1/2} gcd(j,r\')^{1/2};  (V) final.')
    ds = [30, 42, 70, 105, 154, 165, 210, 231, 330, 385, 462]
    nV1 = nV5 = nV = 0; w1 = w1r = w5 = wV = 0.0; bad = 0; w5case = None
    for d in ds:
        q = d * d
        for qp in [t for t in divisors(q) if t > 1]:
            for q1 in divisors(d):
                g1 = gcd(q1, qp); rp = qp // g1
                if qp > 6000 and random.random() < 0.7: continue
                for trial in range(2):
                    N = random.choice([g1, g1 + 1, 2 * g1 - 1, 3 * g1 + 2, 7 * g1, max(g1, int(qp ** .5)), max(g1, 2 * int(qp ** .5))])
                    if N > 1500: N = max(g1, 1500)
                    if N > 2500: continue
                    lo = random.randrange(1, 3 * qp + 2)
                    # adversarial a: maximise |T| over a sample of a
                    cands = [a for a in random.sample(range(1, qp), min(qp - 1, 40)) if gcd(a, qp) == 1] or [1]
                    best = None
                    for a in cands[:25]:
                        Fs = sum(np.exp(2j * np.pi * (a * pow(m, -1, qp) % qp) / qp) for m in range(lo, lo + N) if gcd(m, qp) == 1)
                        if best is None or abs(Fs) > best[0]: best = (abs(Fs), a)
                    a = best[1]
                    T, C, H = T_and_C(a, qp, g1, lo, N)
                    sC = sum(abs(c) for c in C)
                    T2 = abs(T) ** 2
                    b1 = (N / H + g1) * (N + 2 * sC); b1r = 4 * g1 * N + 8 * g1 * sC
                    nV1 += 1; w1 = max(w1, T2 / b1); w1r = max(w1r, T2 / b1r)
                    if T2 > b1 * (1 + 1e-9) or T2 > b1r * (1 + 1e-9): bad += 1
                    for j, c in enumerate(C, start=1):
                        b5 = tau(g1) * (N / rp + 2 + log(rp)) * 4 ** omega(rp) * sqrt(rp) * sqrt(gcd(j, rp))
                        nV5 += 1
                        if abs(c) / b5 > w5: w5 = abs(c) / b5; w5case = (d, qp, q1, j, N)
                        if abs(c) > b5 * (1 + 1e-9): bad += 1
                    E = tau(g1) * tau(rp) * 4 ** omega(rp)
                    bV = 4 * g1 * N + 8 * E * N * (N / sqrt(rp) + (2 + log(rp)) * sqrt(rp))
                    nV += 1; wV = max(wV, T2 / bV)
                    if T2 > bV * (1 + 1e-9): bad += 1
    print('  V1: %d cases, max ratio exact %.4f, rounded %.4f' % (nV1, w1, w1r))
    print('  V5: %d shifts, max ratio %.4f at (d,q\',q1,j,N)=%s' % (nV5, w5, w5case))
    print('  (V): %d cases, max ratio %.4f;  violations total: %d' % (nV, wV, bad))
    sys.stdout.flush()

# ---------------------------------------------------------------- shape / count helpers
def hist(P, d, q):
    ns = np.arange(P + 1, 2 * P + 1, dtype=np.int64)
    ns = ns[np.gcd(ns, d) == 1]
    inv = np.array([pow(int(n), -1, q) for n in ns], dtype=np.int64)
    H = np.bincount(inv, minlength=q).astype(np.float64)
    return H, len(ns)

def qprime_vec(q):
    h = np.arange(q, dtype=np.int64)
    return q // np.gcd(h, q)

def Qthr(d):
    best = None
    for q1 in divisors(d):
        v = max(q1, d / sqrt(q1))
        if best is None or v < best[0]: best = (v, q1)
    return best

if part in ('shape', 'all'):
    print('[shape] sup_{q\'(h) > Y} |S(h)|/#n over ALL h mod d^2 (exact FFT); Q = min_q1 max(q1, d/sqrt q1)')
    for d in (143, 323, 899, 1763, 105, 385, 1001, 2431, 1155, 2310):
        q = d * d; Q, q1 = Qthr(d); qpv = qprime_vec(q)
        row = []
        for c in (0.25, 0.5, 1, 2, 4, 8):
            P = int(c * Q)
            if P < 4 or 2 * P > 3 * d * d: continue
            H, cnt = hist(P, d, q)
            S = np.abs(np.fft.fft(H))  # |S(h)| (sign of exponent irrelevant for |.|)
            Y = int(P ** .5)
            mask = qpv > Y
            k = int(np.argmax(np.where(mask, S, -1)))
            row.append('P/Q=%-4s P=%5d sup=%.3f (q\'=%d)' % (c, P, S[k] / cnt, qpv[k]))
        print('  d=%5d %-14s Q=%7.1f (q1=%d) d=%d:' % (d, str(sorted(factor(d))), Q, q1, d))
        for r in row: print('      ' + r)
        sys.stdout.flush()

if part in ('count', 'all'):
    print('[count] exact max_C M_d(C;P,...,P) (k copies of the box (P,2P]); mean = #n^k/d^2;')
    print('        ERR = max_C |M(C) - M_small(C)| / #n^k, M_small = contribution of q\'(h) <= Y; lemma: ERR <~ e^{o(S)} (Q/P)^{k/3}')
    for d in (143, 323, 899, 105, 385, 1001, 1155, 1763, 2310):
        q = d * d; Q, q1 = Qthr(d); qpv = qprime_vec(q)
        print('  d=%5d primes=%s Q=%.1f (q1=%d)' % (d, sorted(factor(d)), Q, q1))
        for c in (0.5, 1, 2, 4, 8):
            P = int(c * Q)
            if P < 4: continue
            H, cnt = hist(P, d, q)
            F = np.fft.fft(H)
            Y = int(P ** .5); small = qpv <= Y
            out = []
            for k in (2, 3, 4):
                Fk = F ** k
                M = np.real(np.fft.ifft(Fk))
                Ms = np.real(np.fft.ifft(np.where(small, Fk, 0)))
                mx = M.max(); mean = cnt ** k / q
                err = np.abs(M - Ms).max() / cnt ** k
                out.append('k=%d max=%.4g max/mean=%.3g ERR=%.2e (Q/P)^{k/3}=%.2e' % (k, round(mx), mx / mean, err, (Q / P) ** (k / 3)))
            print('     P/Q=%-4s P=%5d #n=%5d | ' % (c, P, cnt) + ' | '.join(out))
            sys.stdout.flush()
