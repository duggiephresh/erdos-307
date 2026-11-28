"""Independent implementation of Lemma S (EFFECTIVE.md section 1), written from the math,
not from psirec.py.  Upper bounds for
    F_{y,lam}(t) = sum_{n<=t, mu^2(n)=1, P+(n)<=y} exp(lam*sigma(n)),   lam >= 0.

Rigour model (outward rounding by margin): every quantity is a sum/product of positive float64 terms.
A float dot product / sum of n positive terms has relative error <= gamma_n = n u/(1-n u), u = 2^-53
(any summation order).  Every step is multiplied by (1+EPS), EPS = 1e-9 >> gamma_n for n <= 10^6,
and the map from inputs to outputs is monotone (positive coefficients), so the computed sequence
dominates the exact sequence by induction.  exp/log (libm) are within 1 ulp; constants built from them
are inflated by (1+EPS).  Grid indices use 1e-9 safety margins so that m*h <= log p and k*h >= log t
hold exactly.
"""
import math
import numpy as np

EPS = 1e-9
C_RS = 1.01624           # theta(t) < 1.01624 t, t > 0 (Rosser-Schoenfeld 1962, Thm 9)


def sieve(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0].astype(np.int64)


_PR_CACHE = {}


def primes(n):
    if n not in _PR_CACHE:
        _PR_CACHE[n] = sieve(n)
    return _PR_CACHE[n]


def floor_bin(lp, h):
    """m with m*h <= lp guaranteed (margin)."""
    return np.floor(lp / h - 1e-9).astype(np.int64)


class RefSmooth:
    def __init__(self, lny, lams, vmax, h=0.02, ps=1000, Y0=10 ** 7, divisor="loose"):
        self.h = h
        self.lams = np.asarray(lams, float)
        nl = len(self.lams)
        K = int(math.ceil(vmax / h)) + 3
        self.K = K
        PR = primes(Y0)
        lnPR = np.log(PR.astype(float))
        y_lim = math.exp(lny) * (1 + 1e-12)
        # ---- kernel for primes in (ps, min(y, Y0)]
        sel = (PR > ps) & (PR <= min(y_lim, Y0))
        lp = lnPR[sel]
        pp = PR[sel].astype(float)
        mb = floor_bin(lp, h)
        assert np.all(mb * h <= lp)
        mlen = int(mb.max()) + 1 if len(mb) else 1
        om = np.zeros((mlen, nl))
        for l, lam in enumerate(self.lams):
            om[:, l] = np.bincount(mb, weights=np.exp(lam / pp) * lp, minlength=mlen)
        om *= np.exp(-np.arange(mlen) * h)[:, None]
        om *= (1 + EPS)
        # ---- large primes (Y0, y]
        big = y_lim > Y0 and lny > math.log(Y0)
        if big:
            theta_lo = math.fsum(lnPR.tolist()) * (1 - 1e-12)      # lower bound for theta(Y0)
            m0 = int(math.floor(math.log(Y0) / h - 1e-9))          # m0 h <= log Y0
            m1 = int(math.floor(lny / h + 1e-9))                   # (m1+1) h > log y
            eY = np.exp(self.lams / Y0) * (1 + EPS)
            c_cell = C_RS * math.expm1(h) * (1 + EPS) * eY
            c_bnd = (C_RS * Y0 - theta_lo) * math.exp(-m0 * h) * (1 + EPS) * eY
            assert C_RS * Y0 - theta_lo > 0
        H = np.zeros((K, nl))
        Jc = np.zeros(nl)
        emh = math.exp(-h) * (1 + EPS)
        ln2 = math.log(2)
        cs = np.zeros((K + 1, nl))            # running sums only used as direct slices below
        for k in range(K):
            if k >= 2:
                Jc = emh * (Jc + h * H[k - 1]) * (1 + EPS)     # J_k = e^{-v_k} sum_{1<=j<k} h G_j
            elif k == 1:
                Jc = np.zeros(nl)
            if (k + 1e-9) * h < ln2 * (1 - 1e-12):
                H[k] = math.exp(-k * h) * (1 + EPS)             # G_k = 1  (t <= e^{v_k} < 2)
                continue
            mm = min(mlen - 1, k)
            s = np.zeros(nl)
            if mm >= 1:
                s = (om[1:mm + 1] * H[k - mm:k][::-1]).sum(0)
            if big:
                a, b = m0, min(m1, k)
                if b >= a:
                    s = s + c_cell * H[k - b:k - a + 1].sum(0) + c_bnd * H[k - m0]
            if divisor == "loose":
                den = (k - 2) * h          # v_{k-1} - h, as in PROOF S.2
            else:
                den = (k - 1) * h          # v_{k-1} (also valid)
            assert den > 0
            H[k] = (Jc + s) / den * (1 + EPS) * (1 + EPS)
        self.LG = np.log(H) + (np.arange(K) * h)[:, None] + 1e-12
        # ---- exact knapsack over primes <= ps
        W = np.zeros((K, nl))
        W[0] = 1.0
        for p in primes(ps).tolist():
            if p > y_lim:
                break
            m = int(math.floor(math.log(p) / h - 1e-9))
            if m >= K:
                continue
            W[m:] = (W[m:] + W[:K - m] * np.exp(self.lams / p)[None, :]) * (1 + EPS)
        self.W = W
        self.sh = self.LG.max(0)
        self.G = np.exp(self.LG - self.sh) * (1 + EPS)

    def lnF(self, lnt):
        """upper bound for ln F(t), t = e^lnt."""
        if lnt < 0:
            return np.full(len(self.lams), -np.inf)
        k = int(math.ceil(lnt / self.h + 1e-9))
        assert k < self.K, "table too short"
        tot = (self.W[:k + 1][::-1] * self.G[:k + 1]).sum(0) * (1 + EPS) * (1 + EPS)
        return np.log(tot) + self.sh + 1e-12
