"""Certified Lemma S (EFFECTIVE.md section 1, with the tightened divisor v_{k-1} of its review), upper bounds for
    F_{y,lam}(t) = sum_{n<=t, mu^2(n)=1, P+(n)<=y} exp(lam*sigma(n)),   lam >= 0,
stored NORMALISED (H_k = G_k e^{-v_k}, so nothing overflows at any x; log space for the caller).

ROUNDING MODEL (one-sided interval arithmetic, upper endpoints only; PROOF.md section 2):
 * every stored quantity is a nonnegative float64 that is >= the exact real quantity it bounds;
 * IEEE-754 +,*,/ are correctly rounded (round to nearest): fl(z) <= z(1+u), u = 2^-53;
 * a numpy sum / dot product of n nonnegative terms (any order) has relative error <= gamma_n <= 1.01 n u;
   after each such operation the result is multiplied by up(n) = (1+(n+4)2^-52)(1+2^-50) (itself rounded),
   which dominates 1/(1-gamma_{n+2}) including its own rounding: so the stored result is an upper bound;
 * transcendental constants: e^{-mh}, e^h-1, e^{lam/p} (p <= 1000), log 2 are mpmath interval upper (or lower)
   endpoints; e^{lam/p} for p > 1000 by the polynomial bound e^y <= 1+y+y^2/2+0.19 y^3 (0<=y<=0.1);
   log p for 1000 < p <= 10^7 from numpy, VERIFIED against mpmath (rel. err <= 2^-51) by verify_logs();
 * overflow/invalid raise (np.seterr); underflow is allowed but every operation adds an absolute margin
   (n+4)*2^-1060 >= the total underflow error (|fl(z)-z| <= u|z| + 2^-1075 per op), so flushed terms are covered;
 * grid h is a power of 2, so v_k = k h and the bin tests are exact.
The recursion is monotone (nonnegative coefficients), so by induction the computed H_k dominate the exact ones.
"""
import math
import numpy as np
import mpmath
from mpmath import iv

np.seterr(under='ignore', over='raise', invalid='raise', divide='raise')
TINY = 2.0 ** -1060     # absolute margin per operation: |fl(z)-z| <= u|z| + 2^-1075 (gradual underflow)
iv.prec = 120
U52 = 2.0 ** -52
RU = 1.0 + 2.0 ** -50
C_RS = 1.01624           # theta(t) < 1.01624 t for t > 0 (Rosser-Schoenfeld 1962, Thm 9; as in WINDOW.md/EFFECTIVE.md, refereed)
Y0 = 10 ** 7
PS = 1000


def up(n):
    return (1.0 + (n + 4) * U52) * RU * RU


def ivup(v):
    """float >= the upper end of an mpmath interval (or mpf)."""
    b = v.b if hasattr(v, 'b') else mpmath.mpf(v)
    f = float(b)
    while mpmath.mpf(f) < b:
        f = np.nextafter(f, np.inf)
    return float(f)


def ivlo(v):
    a = v.a if hasattr(v, 'a') else mpmath.mpf(v)
    f = float(a)
    while mpmath.mpf(f) > a:
        f = np.nextafter(f, -np.inf)
    return float(f)


def sieve(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0].astype(np.int64)


PR = sieve(Y0)
PRF = PR.astype(np.float64)
LNP = np.log(PRF)
LNP_UP = LNP * (1.0 + 2.0 ** -50) * RU      # valid once verify_logs() has passed (|err| <= 2^-51 rel.)
LNP_LO = LNP * (1.0 - 2.0 ** -50) / RU
LN2_LO = ivlo(iv.log(2)); LN2_UP = ivup(iv.log(2))
THETA_LO = math.fsum(LNP_LO.tolist()) * (1 - 1e-15)   # fsum is exactly rounded; <= theta(10^7)
_VERIFIED = [False]


def verify_logs(stride=1):
    """Check |numpy log p - log p| <= 2^-51 log p for every prime p <= 10^7 (mpmath, 100 bits)."""
    if _VERIFIED[0]:
        return True
    old = mpmath.mp.prec
    mpmath.mp.prec = 100
    bad = 0
    for k in range(0, len(PR), stride):
        ex = mpmath.log(int(PR[k]))
        if abs(mpmath.mpf(float(LNP[k])) - ex) > ex * mpmath.mpf(2) ** -51:
            bad += 1
    mpmath.mp.prec = old
    assert bad == 0, bad
    _VERIFIED[0] = True
    return True


def exp_small_up(y):
    """vectorised upper bound for e^y, 0 <= y <= 0.1:  e^y - (1+y+y^2/2) = sum_{k>=3} y^k/k! <= (y^3/6) e^y
    <= 0.1842 y^3; we use 0.19 y^3."""
    y = np.asarray(y, float)
    assert np.all(y >= 0)
    out = (1.0 + y + 0.5 * y * y + 0.19 * y * y * y) * up(8)
    for idx in np.nonzero(y > 0.1)[0]:          # rare (only when ps is small): interval exp of an upper bound of y
        out[idx] = ivup(iv.exp(iv.mpf(float(y[idx]))))
    return out


class Smooth:
    """Certified upper bounds for F_{y,lam}(t), y = 2^s (s integer), lam in lams, t <= e^{vmax}."""

    def __init__(self, s, lams, vmax, h=1.0 / 64, ps=PS, blk=256, Y0=Y0):
        assert h > 0 and math.frexp(h)[0] == 0.5, "h must be a power of 2"
        verify_logs()
        self.h = h
        self.lams = np.asarray(lams, float)
        assert np.all(self.lams >= 0)
        nl = len(self.lams)
        K = int(math.ceil(vmax / h)) + 3
        self.K = K
        ylim = 2 ** s                                  # exact integer comparisons with primes
        # ---------- kernel: primes in (ps, min(y, Y0)]
        sel = (PR > ps) & (PR <= min(ylim, Y0))
        lpu = LNP_UP[sel]; lpl = LNP_LO[sel]; pp = PRF[sel]
        mb = np.floor(lpl / h).astype(np.int64)          # m h <= log p (lpl/h exact scaling by 2^k)
        assert np.all(mb * h <= lpl)
        mlen = int(mb.max()) + 1 if len(mb) else 1
        nmax = int(np.bincount(mb).max()) if len(mb) else 0
        emh = np.array([ivup(iv.exp(-iv.mpf(m) * iv.mpf(h))) for m in range(max(mlen, 1))])
        om = np.zeros((mlen, nl))
        for l, lam in enumerate(self.lams):
            ew = exp_small_up(lam / pp * RU)
            om[:, l] = np.bincount(mb, weights=ew * lpu * RU, minlength=mlen) * up(nmax) + (nmax + 4) * TINY
        om = om * emh[:, None] * RU + TINY
        self.mlen = mlen
        # ---------- large primes (Y0, y]
        big = ylim > Y0
        if big:
            m0 = int(math.floor(ivlo(iv.log(Y0)) / h))       # m0 h <= log Y0
            assert m0 * h <= ivlo(iv.log(Y0))
            m1 = int(math.floor(s * LN2_UP / h))              # (m1+1) h > s log 2_up >= log y
            eY = exp_small_up(self.lams / Y0 * RU)
            em1 = ivup(iv.expm1(iv.mpf(h)))
            c_cell = C_RS * em1 * eY * up(4)
            th_lo = math.fsum(LNP_LO[PR <= Y0].tolist()) * (1 - 1e-15)     # <= theta(Y0)
            assert C_RS * Y0 - th_lo > 0
            c_bnd = (C_RS * Y0 - th_lo) * up(2) * ivup(iv.exp(-iv.mpf(m0) * iv.mpf(h))) * eY * up(4)
        H = np.zeros((K, nl))
        nb = K // blk + 2
        BS = np.zeros((nb, nl))                    # block sums of H (complete blocks only), upper bounds
        Jc = np.zeros(nl)
        e_h = ivup(iv.exp(-iv.mpf(h)))
        nrm = int(math.floor(0.69314718 / h))      # k h <= 0.69314718 < log 2  =>  t <= e^{kh} < 2, F <= 1
        for k in range(K):
            if k >= 2:
                Jc = e_h * (Jc + h * H[k - 1]) * up(4) + 8 * TINY
            if k <= nrm:
                H[k] = ivup(iv.exp(-iv.mpf(k) * iv.mpf(h)))       # G_k = 1
            else:
                mm = min(mlen - 1, k)
                sacc = np.zeros(nl); nterm = 0
                if mm >= 1:
                    sacc = (om[1:mm + 1] * H[k - mm:k][::-1]).sum(0) + (2 * mm + 4) * TINY; nterm += mm
                if big and k >= m0:
                    lo = k - min(m1, k); hi = k - m0           # indices of H in the cell sum
                    ws, nt = self._wsum(H, BS, blk, lo, hi)
                    sacc = sacc + c_cell * ws + c_bnd * H[k - m0] + 8 * TINY; nterm += nt + 4
                H[k] = (Jc + sacc) / ((k - 1) * h) * up(nterm + 6) + 8 * TINY
            if (k + 1) % blk == 0:
                b = (k + 1) // blk - 1
                BS[b] = H[b * blk:(b + 1) * blk].sum(0) * up(blk) + (blk + 4) * TINY
        self.H = H
        # ---------- exact knapsack over primes <= ps (and <= y)
        W = np.zeros((K, nl)); W[0] = 1.0
        for p in PR[PR <= min(ps, ylim)].tolist():
            m = int(math.floor(ivlo(iv.log(p)) / h))
            if m >= K:
                continue
            ew = np.array([ivup(iv.exp(iv.mpf(lam) / p)) for lam in self.lams])
            W[m:] = (W[m:] + W[:K - m] * ew[None, :]) * up(2) + 4 * TINY * (W[m:] > 0)
        emk = np.array([ivup(iv.exp(-iv.mpf(k) * iv.mpf(h))) for k in range(0, K)]) if K < 4000 else None
        if emk is None:   # e^{-kh} = (e^{-h})^k computed by repeated upward multiplication
            emk = np.empty(K); emk[0] = 1.0
            for k in range(1, K):
                emk[k] = emk[k - 1] * e_h * RU + TINY
        self.Wn = W * emk[:, None] * RU + TINY * (W > 0)              # W_j e^{-jh}

    @staticmethod
    def _wsum(H, BS, blk, lo, hi):
        """upper bound for sum_{i=lo}^{hi} H[i] (lo <= hi), using complete-block sums."""
        if hi < lo:
            return 0.0, 0
        bl = -(-lo // blk); bh = (hi + 1) // blk          # full blocks bl..bh-1
        if bh <= bl:
            return H[lo:hi + 1].sum(0) * up(hi - lo + 1) + (hi - lo + 5) * TINY, hi - lo + 1
        s = H[lo:bl * blk].sum(0) + BS[bl:bh].sum(0) + H[bh * blk:hi + 1].sum(0)
        n = (bl * blk - lo) + (bh - bl) + (hi + 1 - bh * blk)
        return s * up(n + 3) + (n + 8) * TINY, n + 3

    def lnF(self, lnt_up):
        """certified upper bound (float) for ln F(t), given an UPPER bound lnt_up for ln t."""
        if lnt_up < 0:
            return np.full(len(self.lams), -np.inf)
        k = int(math.ceil(lnt_up / self.h))
        if k * self.h < lnt_up:
            k += 1
        assert k < self.K, "table too short"
        tot = (self.Wn[:k + 1][::-1] * self.H[:k + 1]).sum(0) * up(k + 1) + (2 * k + 6) * TINY    # = F(e^{kh}) e^{-kh} bound
        out = np.empty(len(self.lams))
        for l in range(len(self.lams)):
            out[l] = ivup(iv.log(iv.mpf(float(tot[l]))) + iv.mpf(k) * iv.mpf(self.h))
        return out
