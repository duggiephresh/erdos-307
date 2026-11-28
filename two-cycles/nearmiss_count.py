# Numerics: count near-miss frames (m, k) in a box and compare with X^2/P-type predictions.
# Frame conditions (exact, as in BARRIER.md Definition 1, dyadic box version):
#   m, k in (X, 2X], squarefree, gcd(m,k)=1, sigma(m) > 1 > sigma(m)sigma(k),
#   p* = (sigma(k)+k/m)/delta in (P, 2P], r* = (sigma(m)+m/k)/delta in (P, 2P], delta = 1 - sigma(m)sigma(k),
#   P^+(m) < p*, P^+(k) < r*   (we impose the slightly stronger P^+ < P, automatic-equivalent since p*,r* > P).
# Also reports the "free" shell count S(w) = #{0 < delta <= w} and the coarse-scale density estimate.
# Usage: python3 nearmiss_count.py X P
import sys, math, numpy as np

def spf_sieve(n):
    spf = np.zeros(n + 1, np.int64)
    for i in range(2, n + 1):
        if spf[i] == 0:
            spf[i::i][spf[i::i] == 0] = i
    return spf

def data(X, P):
    N = 2 * X
    # largest prime factor, squarefree flag, sigma via linear pass over primes
    sig = np.zeros(N + 1); lpf = np.ones(N + 1, np.int64); sqf = np.ones(N + 1, bool)
    isp = np.ones(N + 1, bool); isp[:2] = False
    for p in range(2, int(N ** .5) + 1):
        if isp[p]: isp[p*p::p] = False
    for p in np.nonzero(isp)[0]:
        sig[p::p] += 1.0 / p
        lpf[p::p] = p
        if p * p <= N: sqf[p*p::p*p] = False
    idx = np.arange(X + 1, N + 1)
    ok = sqf[idx] & (lpf[idx] < P)
    return idx[ok], sig[idx[ok]]

def main():
    X = int(sys.argv[1]); P = float(sys.argv[2])
    n, s = data(X, P)
    Mi = s > 1; Ki = s < 1
    m, sm = n[Mi], s[Mi]; k, sk = n[Ki], s[Ki]
    o = np.argsort(sm); m, sm = m[o], sm[o]
    # free shell counts: #{(m,k): 0 < 1 - sm*sk <= w}, all pairs (no gcd), for several w
    def shell(w):
        lo = np.searchsorted(sm, (1 - w) / sk, 'left'); hi = np.searchsorted(sm, 1 / sk, 'left')
        return int((hi - lo).sum())
    tot = len(m) * len(k)
    w0 = 0.02
    S0 = shell(w0); S1 = shell(3.0 / P)
    # exact constrained count, enumerate candidates from the 3/P shell
    lo = np.searchsorted(sm, (1 - 3.0 / P) / sk, 'left'); hi = np.searchsorted(sm, 1 / sk, 'left')
    cnt = 0; cnt_nogcd = 0
    for j in np.nonzero(hi > lo)[0]:
        mm = m[lo[j]:hi[j]]; ss = sm[lo[j]:hi[j]]; kk = k[j]; s2 = sk[j]
        d = 1 - ss * s2
        ps = (s2 + kk / mm) / d; rs = (ss + mm / kk) / d
        good = (d > 0) & (ps > P) & (ps <= 2 * P) & (rs > P) & (rs <= 2 * P)
        cnt_nogcd += int(good.sum())
        if good.any():
            cnt += int((np.gcd(mm[good], kk) == 1).sum())
    x = X * P
    t = math.log(P) / math.log(x)
    print(f"X={X} P={P:g} x=XP={x:.3g} t=log P/log x={t:.3f}  #M(sig>1)={len(m)} #K(sig<1)={len(k)}")
    print(f"  free shell: S(0.02)/(tot*0.02)={S0/(tot*w0):.4f}  S(3/P)/(tot*3/P)={S1/(tot*3/P):.4f}  (bounded density near 1-)")
    print(f"  frames in box: {cnt} (no gcd: {cnt_nogcd});  frames*P/X^2={cnt*P/X**2:.4g};  frames/x={cnt/x:.4g};  x^(2-3t)={x**(2-3*t):.3g}")

main()
