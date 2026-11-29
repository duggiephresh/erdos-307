"""Referee (review of Theorem E''): Lemma S in EXACT fixed-point integer arithmetic with upward (ceil) rounding.
Written from EFFECTIVE.md section 1 + the divisor v_{k-1} of its review; shares no code with lemS3.py / effective3.py.
Every stored integer Z represents the real Z/2^B, and Z/2^B >= the exact quantity it bounds (all maps monotone,
nonnegative coefficients; every division/multiplication rounded up by exact integer ceil).
Transcendental constants: mpmath interval arithmetic (upper endpoints), converted by exact ceil.
F_{y,lam}(t) = sum_{n<=t, mu^2(n)=1, P+(n)<=y} exp(lam*sigma(n)).  Normalised H_k = G_k e^{-k h}, h = 1/64."""
import math
import numpy as np
import mpmath
from mpmath import iv

B = 256
ONE = 1 << B
HINV = 64                      # h = 1/64
Y0 = 10 ** 7
PS = 1000
C_RS = iv.mpf('1.01624')       # theta(t) < 1.01624 t  (Rosser-Schoenfeld 1962, Thm 9)
iv.prec = 120


def hi(v):
    """upper endpoint of an iv interval as an exact mpf"""
    return mpmath.mp.make_mpf(v._mpi_[1]) if hasattr(v, '_mpi_') else v   # exact, no rounding


def lo(v):
    return mpmath.mp.make_mpf(v._mpi_[0]) if hasattr(v, '_mpi_') else v


def cup(v):
    """exact ceil(v * 2^B) for an iv/mpf upper value (exact mpf multiply by 2^B, exact ceil)"""
    b = hi(v)
    with mpmath.workprec(max(mpmath.mp.prec, 400)):
        return int(mpmath.ceil(b * ONE)) if b > 0 else 0


def my_sieve(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


def binof(p):
    """largest m with m/64 <= log p, certified by interval arithmetic"""
    m = int(math.floor(HINV * math.log(p)))
    while lo(iv.log(iv.mpf(p)) * HINV) < m:
        m -= 1
    while lo(iv.log(iv.mpf(p)) * HINV) >= m + 1:
        m += 1
    assert m <= lo(iv.log(iv.mpf(p)) * HINV)
    return m


def prod_tree(xs):
    xs = list(xs)
    if not xs:
        return 1
    while len(xs) > 1:
        xs = [xs[i] * xs[i + 1] if i + 1 < len(xs) else xs[i] for i in range(0, len(xs), 2)]
    return xs[0]


class Kernel:
    """lam-dependent constants (shared by all y >= 10^7)."""

    def __init__(self, lam, Kmax):
        lam = iv.mpf(lam)
        self.lam = lam
        PR = my_sieve(Y0).tolist()
        small = [p for p in PR if p <= PS]
        mid = [p for p in PR if p > PS]
        # bins: binof is monotone in p; find edges by scanning with float then certify edges
        bins = {}
        for p in mid:
            m = int(math.floor(HINV * math.log(p)))
            bins.setdefault(m, []).append(p)
        # certify: each prime's bin m satisfies m <= 64 log p (check min prime of each bin) and fix any off-by-one
        fixed = {}
        for m, ps in bins.items():
            for p in (ps[0], ps[-1]):
                assert binof(p) in (m, m + 1, m - 1)
            # every prime in bin: m/64 <= log p iff p >= e^{m/64}; check smallest
            lob = hi(iv.exp(iv.mpf(m) / HINV))
            good = [p for p in ps if p >= lob]
            bad = [p for p in ps if p < lob]
            fixed.setdefault(m, []).extend(good)
            if bad:
                assert all(p >= hi(iv.exp(iv.mpf(m - 1) / HINV)) for p in bad)
                fixed.setdefault(m - 1, []).extend(bad)
        self.mlo = min(fixed); self.mhi = max(fixed)
        theta = iv.mpf(0)
        OM = [0] * (self.mhi + 1)
        for m, ps in fixed.items():
            ps.sort()
            # per-prime exact for p <= 1e5, else e^{lam/p} <= e^{lam/pmin}
            s = iv.mpf(0)
            small_ps = [p for p in ps if p <= 10 ** 5]
            rest = [p for p in ps if p > 10 ** 5]
            for p in small_ps:
                lp = iv.log(iv.mpf(p)); theta += lp
                s += iv.exp(lam / p) * lp
            if rest:
                L = iv.log(iv.mpf(prod_tree(rest))); theta += L
                s += iv.exp(lam / rest[0]) * L
            OM[m] = cup(s * iv.exp(-iv.mpf(m) / HINV))
        for p in small:
            theta += iv.log(iv.mpf(p))
        self.OM = np.array(OM[self.mlo:], dtype=object)     # index m - mlo
        self.theta_lo = lo(theta)
        # large primes
        self.m0 = int(mpmath.floor(lo(iv.log(iv.mpf(Y0)) * HINV)))
        eY = iv.exp(lam / Y0)
        self.CC = cup(C_RS * (iv.exp(iv.mpf(1) / HINV) - 1) * eY)
        rem = C_RS * Y0 - iv.mpf(self.theta_lo)
        assert lo(rem) > 0
        self.CB = cup(rem * iv.exp(-iv.mpf(self.m0) / HINV) * eY)
        self.EH = cup(iv.exp(-iv.mpf(1) / HINV))
        self.nrm = max(k for k in range(200) if hi(iv.mpf(k) / HINV) < lo(iv.log(2)))
        # knapsack over primes <= 1000 (exact fixed point)
        W = np.zeros(Kmax + 1, dtype=object); W[:] = 0; W[0] = ONE
        for p in small:
            m = binof(p)
            EP = cup(iv.exp(lam / p))
            add = (W[:Kmax + 1 - m] * EP + (ONE - 1)) // ONE
            W = W.copy(); W[m:] = W[m:] + add
        EMK = [ONE]
        for j in range(1, Kmax + 1):
            EMK.append(-(-EMK[-1] * self.EH // ONE))
        EMK = np.array(EMK, dtype=object)
        self.WN = np.array([-(-int(w) * int(e) // ONE) for w, e in zip(W, EMK)], dtype=object)


class Table:
    """H_k (exact fixed point) for y = 2^s (s=None: no upper cut for large primes, valid as the y-table for k <= m1(y))."""

    def __init__(self, ker, Kneed, s=None, base=None):
        self.ker = ker
        k0 = 0
        if s is None:
            self.m1 = 10 ** 9
        else:
            self.m1 = int(mpmath.floor(hi(iv.mpf(s) * iv.log(2) * HINV)))   # (m1+1)h > s log 2 >= log y
        if base is not None:
            k0 = min(self.m1 + 1, len(base.H))
            self.H = base.H[:k0]; self.PSm = base.PSm[:k0 + 1]; self.Jp = base.Jp[:k0]
        else:
            self.H, self.PSm, self.Jp = [], [0], []
        self.extend(Kneed)

    def extend(self, Kneed):
        ker = self.ker; H = self.H; PSm = self.PSm; Jp = self.Jp
        OM = ker.OM; mlo = ker.mlo; mhi = ker.mhi; m0 = ker.m0
        Hobj = None
        for k in range(len(H), Kneed + 1):
            if k <= 1:
                jp = 0
            else:
                jp = -(-ker.EH * (Jp[k - 1] + H[k - 1]) // ONE)
            if k <= ker.nrm:
                hk = cup(iv.exp(-iv.mpf(k) / HINV))
            else:
                acc = 0
                top = min(mhi, k)
                if top >= mlo:
                    a = np.array(H[k - top:k - mlo + 1][::-1], dtype=object)   # H_{k-m}, m = mlo..top
                    acc = int(np.dot(OM[:top - mlo + 1], a))
                if k >= m0:
                    hi = k - m0; lo = k - min(self.m1, k)
                    if hi >= lo:
                        acc += ker.CC * (PSm[hi + 1] - PSm[lo]) + ker.CB * H[k - m0]
                num = jp * ONE + HINV * acc
                hk = -(-num // ((k - 1) * ONE))
            H.append(hk); Jp.append(jp); PSm.append(PSm[-1] + hk)

    def lnF_up(self, lt_up):
        """upper bound for ln F(t) given an upper bound lt_up (mpf) for ln t. Returns mpf."""
        k = int(mpmath.ceil(lt_up * HINV))   # exact: lt_up is an mpf, *64 is exact
        if k < 0:
            return mpmath.mpf('-inf')
        assert k < len(self.H), (k, len(self.H))
        WN = self.ker.WN
        a = np.array(self.H[:k + 1][::-1], dtype=object)
        tot = int(np.dot(WN[:k + 1], a))            # scale 2^{2B}, = bound for F(e^{kh}) e^{-kh}
        v = iv.log(iv.mpf(tot)) - 2 * B * iv.log(2) + iv.mpf(k) / HINV
        return hi(v)
