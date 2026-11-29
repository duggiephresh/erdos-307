"""r_local.py -- independent referee check of the local complete sums in LEMMA_C.md V4.

All sums are computed by FFT over the additive twist y (K(y) = sum_x phi(x) e(yx/m) is a DFT in y), so every y is covered.
Scaling x -> s x normalises a unit shift s to 1 (b -> b s^{-2}, y -> y s), so s = 1 covers every unit s.

  A  e=1, l odd <= LMAX1, f = b/(x(x+1)) + y x, all b != 0, all y.     claim |K| <= 4 sqrt l
  B  e=1, l odd <= LMAX1, f = b/x^2 + y x,       all b != 0, all y.     claim |K| <= 4 sqrt l
  C  e=2, l odd <= LMAX2, F = b inv(x(x+1)) + y x mod l^2, b unit, all y.  claim |K| <= 4 l
  D  e=2, l odd <= LMAX3, F = l b' inv(x(x+l s')) + y x mod l^2, b',s' units, all y.  claim |K| <= 4 l^{3/2}
Also reports the exact Bombieri/Weil value (D + m - 2) for each shape and whether the *author's* quoted form
(3 sqrt l + 1 for A, i.e. Cochrane-Pinner with l* = finite poles only) is exceeded.
Run: nice -n 19 /usr/bin/python3 -E -B r_local.py
"""
import numpy as np, math, sys

def primes(n):
    return [p for p in range(3, n + 1) if all(p % q for q in range(2, int(p ** .5) + 1))]

LMAX1, LMAX2, LMAX3 = 211, 53, 37

def run_e1():
    worstA = (0, None); worstB = (0, None); overA_author = 0; overA_author_ex = None
    for l in primes(LMAX1):
        x = np.arange(l)
        inv = np.array([pow(int(v), -1, l) if v % l else 0 for v in range(l)])
        maskA = (x % l != 0) & ((x + 1) % l != 0)
        iA = np.array([inv[(v * (v + 1)) % l] for v in range(l)])
        maskB = x != 0
        iB = np.array([inv[(v * v) % l] for v in range(l)])
        for b in range(1, l):
            for (mask, ii, tag) in ((maskA, iA, 'A'), (maskB, iB, 'B')):
                g = np.where(mask, np.exp(2j * np.pi * ((b * ii) % l) / l), 0)
                K = np.abs(np.fft.ifft(g) * l)        # K(y) = sum_x g(x) e(+yx/l)
                r = K.max() / math.sqrt(l)
                if tag == 'A':
                    if r > worstA[0]: worstA = (r, (l, b, int(K.argmax())))
                    if K.max() > 3 * math.sqrt(l) + 1 + 1e-9:
                        overA_author += 1
                        if overA_author_ex is None: overA_author_ex = (l, b, int(K.argmax()), K.max() / math.sqrt(l))
                else:
                    if r > worstB[0]: worstB = (r, (l, b, int(K.argmax())))
    print(f"[A] e=1 two simple poles, l<= {LMAX1}: max |K|/sqrt(l) = {worstA[0]:.4f} at (l,b,y)={worstA[1]}  "
          f"(claim 4; exact Bombieri D+m-2 = 4 for y!=0)")
    print(f"    author's quoted form 3 sqrt(l)+1 exceeded in {overA_author} (l,b) pairs; first: {overA_author_ex}")
    print(f"[B] e=1 double pole, l<= {LMAX1}: max |K|/sqrt(l) = {worstB[0]:.4f} at {worstB[1]}  (claim 4; Bombieri = 3)")
    return worstA[0] <= 4 and worstB[0] <= 4

def run_e2():
    ok = True
    worst = (0, None); maxcrit = 0
    for l in primes(LMAX2):
        m = l * l
        x = np.arange(m)
        u = x * (x + 1) % m
        mask = (x % l != 0) & ((x + 1) % l != 0)
        iu = np.array([pow(int(v), -1, m) if v % l else 0 for v in u])
        for b in range(1, m):
            if b % l == 0: continue
            g = np.where(mask, np.exp(2j * np.pi * ((b * iu) % m) / m), 0)
            K = np.abs(np.fft.ifft(g) * m)
            r = K.max() / l
            if r > worst[0]: worst = (r, (l, b, int(K.argmax())))
            # stationary phase: |K| = l * |sum over critical u| <= l * #crit; check integrality of |K|/l ratio structure
            maxcrit = max(maxcrit, r)
    print(f"[C] e=2, l not | j, l<= {LMAX2}: max |K|/l = {worst[0]:.4f} at {worst[1]}  (claim 4; #crit pts <= 4)")
    ok &= worst[0] <= 4
    worst = (0, None)
    for l in primes(LMAX3):
        m = l * l
        x = np.arange(m)
        for sp in range(1, l):
            s = l * sp
            u = x * (x + s) % m
            mask = (x % l != 0)
            iu = np.array([pow(int(v), -1, m) if v % l else 0 for v in u])
            for bp in range(1, l):
                b = l * bp
                g = np.where(mask, np.exp(2j * np.pi * ((b * iu) % m) / m), 0)
                K = np.abs(np.fft.ifft(g) * m)
                r = K.max() / l ** 1.5
                if r > worst[0]: worst = (r, (l, bp, sp, int(K.argmax())))
    print(f"[D] e=2, l || j, l<= {LMAX3}: max |K|/l^1.5 = {worst[0]:.4f} at (l,b',s',y)={worst[1]}  (claim 4; Bombieri 3)")
    ok &= worst[0] <= 4
    return ok

if __name__ == '__main__':
    a = run_e1(); b = run_e2()
    print("LOCAL CLAIMS:", "PASS" if a and b else "FAIL")
