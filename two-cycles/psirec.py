"""Rigorous upper bounds for F_{y,lam}(t) = sum_{n<=t, n squarefree, P+(n)<=y} exp(lam*sigma(n)), lam>=0,
by the Hildebrand-type identity  F(t) log t = int_1^t F(s) ds/s + sum_{n<=t} w(n) log n,
sum_{n<=t} w(n) log n <= sum_{p<=y} e^{lam/p} log p F(t/p).   See EFFECTIVE.md Lemma S."""
import math, numpy as np
Y0 = 10**7
C_RS = 1.01624
SAFE = 1e-10         # per-step relative inflation (covers float rounding, see EFFECTIVE.md S.4)
def primes_upto(n):
    s = np.ones(n+1, dtype=bool); s[:2] = False
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
PR = primes_upto(Y0); PRF = PR.astype(np.float64); LNP = np.log(PRF)
THETA_Y0 = math.fsum(LNP.tolist())

def F_table(lny, lams, vmax, h, lnpmin=0.0):
    """returns grid h and array LG[k, l] = ln of an upper bound G_k for F_{y,lam_l}(t), all t <= e^{k h}."""
    lams = np.asarray(lams, float); nl = len(lams)
    K = int(math.ceil(vmax / h)) + 1
    # small-prime kernel: bins m = floor(ln p / h), p <= min(y, Y0)
    sel = (LNP <= min(lny, math.log(Y0))) & (LNP > lnpmin)
    lp = LNP[sel]; pp = PRF[sel]
    mbin = np.floor(lp / h).astype(np.int64)
    # keep bins conservative: ln p >= m h exactly (guard floating rounding by subtracting 1 if needed)
    mbin = np.where(mbin * h > lp, mbin - 1, mbin)
    mlen = int(mbin.max()) + 1 if len(mbin) else 2
    om = np.zeros((mlen, nl))
    for l, lam in enumerate(lams):
        om[:, l] = np.bincount(mbin, weights=np.exp(lam / pp) * lp, minlength=mlen)
    om *= np.exp(-np.arange(mlen) * h)[:, None]
    om *= (1 + 1e-13)
    big = lny > math.log(Y0)
    if big:
        m0 = int(math.floor(math.log(Y0) / h)); m1 = int(math.floor(lny / h))
        cbig = math.exp(lams.max() * 0 ) # placeholder
        eY = np.exp(lams / Y0)
        wcell = C_RS * math.expm1(h) * eY * (1 + 1e-13)                  # per cell m in [m0, m1]
        wbnd = (C_RS * Y0 - THETA_Y0) * math.exp(-m0 * h) * eY * (1 + 1e-13)  # boundary term at m0
    H = np.zeros((K, nl))       # H_k = G_k e^{-v_k}
    J = np.zeros(nl)
    ln2 = math.log(2)
    csum = np.zeros((K + 1, nl))   # prefix sums of H for the big-prime window
    eh = math.exp(-h)
    for k in range(K):
        v = k * h
        if k >= 1: J = eh * (J + h * H[k - 1])     # J_k = e^{-v_k} sum_{j<k} h G_j
        if v < ln2:
            H[k] = math.exp(-v)
        else:
            lo = max(1, k - mlen + 1)
            # conv over m = 1..min(mlen-1, k): H[k-m] * om[m]
            mm = min(mlen - 1, k)
            conv = (om[1:mm + 1] * H[k - 1::-1][:mm]).sum(0) if mm >= 1 else 0.0
            # m > k: t/p < 1, F = 0
            if big:
                a = max(m0, 1); b = min(m1, k)
                if b >= a:
                    conv = conv + wcell * H[k - b:k - a + 1].sum(0)   # direct positive sum (no cancellation)
                if m0 <= k:
                    conv = conv + wbnd * H[k - m0]
            H[k] = (J + conv) / (v - h - h) * (1 + SAFE)   # divide by v_{k-1} - h
        csum[k + 1] = csum[k] + H[k]
    LG = np.log(H) + (np.arange(K) * h)[:, None]
    return LG

def lookup(LG, h, lnt):
    """ln upper bound of F at t (index ceil(lnt/h))."""
    if lnt < 0: return -np.inf * np.ones(LG.shape[1])
    k = int(math.ceil(lnt / h - 1e-12))
    if k * h < lnt: k += 1
    return LG[k]

def small_hist(lnpmin, lams, vmax, h):
    """W[m, l] = sum over squarefree s with all primes <= pmin and floor-binned log index m of exp(lam_l sigma(s)).
    Index m satisfies m h <= ln s (bins of sums only move down)."""
    lams = np.asarray(lams, float); K = int(math.ceil(vmax / h)) + 1
    W = np.zeros((K, len(lams))); W[0] = 1.0
    for p, lp in zip(PRF[LNP <= lnpmin].tolist(), LNP[LNP <= lnpmin].tolist()):
        m = int(math.floor(lp / h))
        if m * h > lp: m -= 1
        if m >= K: continue
        W[m:] = W[m:] + W[:K - m] * np.exp(lams / p)[None, :] * (1 + 1e-15)
    return W

class Smooth:
    """upper bounds for sum_{n<=t, sqfree, P+(n)<=y} exp(lam sigma(n))."""
    def __init__(self, lny, lams, vmax, h, lnpmin=math.log(1000)):
        self.h = h; self.lams = np.asarray(lams, float)
        lnpmin = min(lnpmin, lny)
        self.LG = F_table(lny, lams, vmax, h, lnpmin)
        self.W = small_hist(lnpmin, lams, vmax, h)
        self.G = np.exp(self.LG - self.LG.max(0)); self.sh = self.LG.max(0)
    def lnF(self, lnt):
        h = self.h; k = int(math.ceil(lnt / h - 1e-12))
        if k * h < lnt: k += 1
        assert k < self.LG.shape[0], "table too short"
        if k < 0: return np.full(len(self.lams), -np.inf)
        tot = (self.W[:k + 1][::-1] * self.G[:k + 1]).sum(0) * (1 + 1e-10)
        return np.log(tot) + self.sh
