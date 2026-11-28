"""Numerical sanity probe for Theorem M (K2). Not part of any proof.

For Y in {200, 1000} and h = 1..Tmax computes S(h) = sum_{Y<p<=2Y} ||h/p||^2 and reports:
  - empirical tail counts #{h<=T : S(h) < kappa*N} at several T and kappa,
  - empirical central moments E(S-mu)^{2m} (mu = exact periodic mean) vs the independent-residue model,
  - the theorem's bound (vacuous at these sizes: needs T >= (2Y)^(2m+1)),
  - the independent-model tail (Monte Carlo) for comparison.
Usage: python tail_probe.py Tmax
"""
import sys
import numpy as np


def primes_in(a, b):
    s = np.ones(b + 1, bool); s[:2] = False
    for i in range(2, int(b ** .5) + 1):
        if s[i]: s[i * i::i] = False
    return [p for p in range(a + 1, b + 1) if s[p]]


def indep_moments(P, mmax):
    # exact moments of sum of independent X_p = ||U/p||^2 - E_p, U uniform mod p, via cumulant-free convolution of
    # moment generating polynomials: E (sum X)^{k} via recursive binomial combination of per-prime moments.
    K = 2 * mmax
    tot = np.zeros(K + 1); tot[0] = 1.0
    for p in P:
        a = np.arange(p)
        x = (np.minimum(a, p - a) / p) ** 2
        x = x - x.mean()
        mp = np.array([np.mean(x ** k) for k in range(K + 1)])
        new = np.zeros(K + 1)
        from math import comb
        for k in range(K + 1):
            new[k] = sum(comb(k, i) * tot[i] * mp[k - i] for i in range(k + 1))
        tot = new
    return tot


def main():
    Tmax = int(float(sys.argv[1]))
    rng = np.random.default_rng(1)
    for Y in (200, 1000):
        P = primes_in(Y, 2 * Y); N = len(P)
        Pa = np.array(P, dtype=np.int64)
        mu = sum((p * p - 1) / (12 * p * p) for p in P)
        kappas = [1 / 24, 1 / 36, 1 / 48]
        checkpoints = [10 ** k for k in range(3, 8) if 10 ** k <= Tmax]
        counts = {k: {} for k in kappas}
        cnt = {k: 0 for k in kappas}
        mom = np.zeros(9); minS = (1e9, 0); minS_big = (1e9, 0)
        chunk = 200_000; start = 1; ci = 0
        while start <= Tmax:
            end = min(Tmax, start + chunk - 1)
            h = np.arange(start, end + 1, dtype=np.int64)
            r = h[:, None] % Pa[None, :]
            d = np.minimum(r, Pa - r) / Pa
            S = (d * d).sum(1)
            for k in kappas:
                bad = S < k * N
                # handle checkpoints inside chunk
                cs = np.cumsum(bad)
                for c in checkpoints:
                    if start <= c <= end:
                        counts[k][c] = cnt[k] + int(cs[c - start])
                cnt[k] += int(bad.sum())
            z = S - mu
            for j in range(9): mom[j] += np.sum(z ** j)
            i = int(np.argmin(S));
            if S[i] < minS[0]: minS = (float(S[i]), int(h[i]))
            sel = h >= 2 * Y
            if sel.any():
                i2 = int(np.argmin(np.where(sel, S, 1e9)))
                if S[i2] < minS_big[0]: minS_big = (float(S[i2]), int(h[i2]))
            start = end + 1
        mom /= Tmax
        im = indep_moments(P, 4)
        # independent-model tail by Monte Carlo
        M = 400_000
        Sm = np.zeros(M)
        for p in P:
            u = rng.integers(0, p, M)
            Sm += (np.minimum(u, p - u) / p) ** 2
        print(f"Y={Y} N={N} mu={mu:.4f} (N/12={N/12:.4f}) Tmax={Tmax:g}")
        print(f"  min S(h), h<=T: {minS[0]:.4f} at h={minS[1]};  min over h>=2Y: {minS_big[0]:.4f} at h={minS_big[1]}")
        for k in kappas:
            print(f"  kappa={k:.4f} threshold={k*N:.3f}: counts at T=" +
                  ", ".join(f"{c:g}:{counts[k].get(c)}" for c in checkpoints) +
                  f";  indep-model P(S<thr)~{np.mean(Sm < k*N):.2e} (MC {M})")
        for m in (1, 2, 3, 4):
            print(f"  m={m}: empirical E(S-mu)^{2*m} = {mom[2*m]:.4e}   indep model = {im[2*m]:.4e}   "
                  f"bound (2mN/45)^m = {(2*m*N/45)**m:.4e}")
        print(f"  odd moments emp: m1={mom[1]:.3e} m3={mom[3]:.3e} (indep m3={im[3]:.3e})")
        for m in (1, 2, 3):
            print(f"  theorem needs T >= (2Y)^{2*m+1} = {(2*Y)**(2*m+1):.2e} for m={m}; bound factor 4.4*(26m/N)^m = {4.4*(26*m/N)**m:.3g}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
