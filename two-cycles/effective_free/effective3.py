#!/usr/bin/env python3
"""Theorem E'' (EFFECTIVE_FREE.md): certified evaluation.   usage: python3 effective3.py K [options]
N(x) <= 2 [ SmB + SmA + sum_{Count-1 instances} M1(i) S(2^i; D1, D2) + sum_{Count-2 instances} M2(j) S(2^j; E1, E2) ]
with instances = per-index Prop-3.1 ("LP") windows and per-index FREE windows (Lemma F), coverage of every dyadic
pair (i, j) checked EXACTLY (integers / Fractions).  See ../EFFECTIVE_FREE.md.
Pipeline:  (1) certified Lemma S tables (lemS3) -> M1, M2, SmB, SmA as certified float upper bounds of logs;
           (2) parameter optimisation with a FLOAT model of S (not used in any claimed number);
           (3) certified recomputation: exact coverage, S by exact integer prefix sums + mpmath interval arithmetic,
               final sum in interval arithmetic; the claimed number is the upper end, rounded up.
Options: --bt=yam (Yamada short-interval BT, default; not used for claimed values) | --bt=e2 (EFFECTIVE.md's refereed form; the claimed rows) | --bt=none (trivial P/d^2+1)
         --nofree (EFFECTIVE.md structure: LP windows only, asymmetric allowed)   --h=1/64
"""
import math, sys, time, functools, json
from fractions import Fraction
import numpy as np
import mpmath
from mpmath import iv
import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import lemS3
from lemS3 import ivup, ivlo, sieve

iv.prec = 150
mpmath.mp.prec = 200
L2 = math.log(2); L10 = math.log(10)
NS = 1 << 24
SC = 61
LAMS = [0.0, 3.0, 6.0, 10.0, 15.0, 22.0, 30.0, 40.0]
NQ = 8
ARGS = dict(a.lstrip('-').split('=') if '=' in a else (a.lstrip('-'), '1') for a in sys.argv[2:])
BT = ARGS.get('bt', 'yam')
NOFREE = 'nofree' in ARGS
HGRID = 1.0 / 64 if 'h' not in ARGS else 1.0 / int(ARGS['h'].split('/')[1])
E2C = math.e ** 2

# ------------------------------------------------------------------ exact data for f(d) = mu^2(d)/(d phi(d))
def build():
    n = NS
    phi = np.arange(n + 1, dtype=np.int64)
    sq = np.ones(n + 1, dtype=bool); sq[0] = False
    for p in sieve(n).tolist():
        phi[p::p] -= phi[p::p] // p
        if p * p <= n:
            sq[p * p::p * p] = False
    d = np.arange(n + 1, dtype=np.int64)
    den = d * phi
    assert den[-1] < 2 ** 53
    f = np.zeros(n + 1); f[1:] = 1.0 / den[1:].astype(float)
    g = np.where(sq, np.ceil(f * 2.0 ** SC * (1 + 2.0 ** -50)), 0).astype(np.int64)   # g >= 2^61 f(d) exactly
    CS = np.cumsum(g); assert CS[-1] < 2 ** 63 - 1
    CQ = np.cumsum(sq.astype(np.int64))
    CFf = np.concatenate([np.cumsum(f[::-1] * sq[::-1])[::-1][1:], [0.0]])   # float tail (optimisation only)
    return CS, CQ, CFf
CS, CQ, CFf = build()
C1 = Fraction(19437, 10000)    # >= prod_p (1 + 1/(p(p-1)))  (EFFECTIVE.md Lemma B.2, refereed; re-checked in check_C1)

def check_C1():
    P = lemS3.PRF
    s = math.fsum(np.log1p(1.0 / (P * (P - 1))).tolist()) * (1 + 1e-12) + 1e-15 * len(P) + 1.0 / (10 ** 7 - 1)
    assert math.exp(s) * (1 + 1e-14) < 1.9437
    return math.exp(s)

def T_tail_iv(A):   # >= sum_{d > A} mu^2(d)/(d phi(d)), A >= 2  (EFFECTIVE.md Lemma B.2)
    A = iv.mpf(A)
    return iv.mpf(C1.numerator) / C1.denominator / A + iv.mpf('2.3') * (iv.log(A) + 1) / A ** 2 + \
        iv.mpf('1.645') * iv.sqrt(2) * (iv.mpf(2) / 3 * A ** iv.mpf(-1.5) + A ** iv.mpf(-2.5))

def T_tail_f(lnA):
    A = math.exp(min(lnA, 700.0))
    return 1.9437 / A if lnA < 700 else 0.0

def nsq_upper(lo, hi):
    """>= #{squarefree d in (lo, hi]} (exact table below NS, else integers prime to 4, 9, 25)."""
    if hi <= lo:
        return 0
    if hi <= NS:
        return int(CQ[hi] - CQ[lo])
    def f(N):
        return N - N // 4 - N // 9 - N // 25 + N // 36 + N // 100 + N // 225 - N // 900
    return f(hi) - f(lo)

def isqrt_e2(i, c):
    mpmath.mp.prec = max(mpmath.mp.prec, 200 + 2 * i)
    """exact floor(sqrt(2^i)/e^c) (c = 2), verified at high precision."""
    v = int(mpmath.floor(mpmath.sqrt(mpmath.mpf(2) ** i) / mpmath.e ** c))
    assert v * v * mpmath.e ** (2 * c) <= mpmath.mpf(2) ** i < (v + 1) ** 2 * mpmath.e ** (2 * c)
    return v

# ------------------------------------------------------------------ Lemma B' (certified)
@functools.lru_cache(maxsize=None)
def S_cert(i, D1, D2):
    """certified upper bound (mpf) for sum over squarefree d in (D1, D2] of #{p in (P, 2P]: p = c_d (mod d^2)}, P = 2^i.
    bt=yam: Yamada (arXiv:2312.16090) Thm 2 with x = P, y = P, k = d^2 < P:  < 2P/(d phi(d)(log(P/d^2) + 0.8601));
    bt=e2 : EFFECTIVE.md/C63 form 4P/(d phi(d) log(2P/d^2)) (d^2 < 2P/e^4);  bt=none: P/d^2 + 1 only."""
    P = iv.mpf(2) ** i; Pint = 2 ** i
    if D2 <= D1:
        return mpmath.mpf(0)
    if BT == 'none':
        return min((P / iv.mpf(D1) + nsq_upper(D1, D2)).b, mpmath.mpf(Pint))
    if BT == 'yam':
        dstar = min(D2, isqrt_e2(i, 2))           # log(P/d^2) >= 4 for d <= dstar
    else:
        dstar = min(D2, isqrt_e2(i + 1, 2))       # log(2P/d^2) >= 4
    tot = iv.mpf(0)
    if dstar > D1:
        a = D1
        while a < dstar:
            if a < NS:
                b = min(dstar, max(a + 1, 2 * a), NS)
                blk = iv.mpf(int(CS[b] - CS[a])) / iv.mpf(2) ** SC
            else:
                b = min(dstar, 4 * a)
                blk = T_tail_iv(a)
            if BT == 'yam':
                tot += 2 * P / (iv.log(P / iv.mpf(b) ** 2) + iv.mpf('0.8601')) * blk
            else:
                tot += 4 * P / iv.log(2 * P / iv.mpf(b) ** 2) * blk
            a = b
        lo = dstar
    else:
        lo = D1
    if D2 > lo:
        tot += P / iv.mpf(max(lo, 1)) + nsq_upper(lo, D2)
    return min(tot.b, mpmath.mpf(Pint))

def lnS_fast(i, lnD1, lnD2):
    """FLOAT model of ln S (optimisation only; vectorised over lnD1/lnD2 arrays)."""
    lnD1 = np.asarray(lnD1, float); lnD2 = np.asarray(lnD2, float)
    lnP = i * L2
    lds = 0.5 * lnP - 2.0 if BT == 'yam' else 0.5 * (lnP + L2) - 2.0
    up_ = np.minimum(lnD2, lds)
    def CF(l):
        l = np.asarray(l, float)
        out = np.empty_like(l)
        small = l < math.log(NS - 1)
        idx = np.clip(np.floor(np.exp(np.minimum(l, math.log(NS - 1)))).astype(np.int64), 1, NS - 1)
        out[small] = CFf[idx[small]]
        out[~small] = 1.9437 * np.exp(-np.minimum(l[~small], 700.0))
        return out
    with np.errstate(all='ignore'):
        fl = np.minimum(lnD1 + 0.7, up_)      # most of sum_{d>D1} f(d) sits within a factor 2 of D1 (model only)
        if BT == 'yam':
            fac = 2.0 / (lnP - 2 * fl + 0.8601)
        elif BT == 'e2':
            fac = 4.0 / (lnP + L2 - 2 * fl)
        else:
            fac = np.zeros_like(up_)
        bt = np.where(up_ > lnD1, fac * np.maximum(CF(lnD1) - CF(up_), 0.0), 0.0)
        if BT == 'none':
            bt = 0 * bt; lo = lnD1
        else:
            lo = np.maximum(lnD1, lds)
        triv = np.where(lnD2 > lo, np.exp(-lo) + 0.64 * np.exp(np.minimum(lnD2, 700) - lnP) , 0.0)
        tot = bt + triv
        out = lnP + np.log(np.maximum(tot, 1e-300))
    return np.minimum(out, lnP)

# ------------------------------------------------------------------ main
def run(K):
    T0 = time.time()
    print("C1 check: prod <", check_C1(), flush=True)
    x = 10 ** K
    Xf = Fraction(0); prod = 1
    for p in sieve(10 ** 5).tolist():
        if prod * p > x:
            break
        prod *= p; Xf += Fraction(1, p)
    lnx_up = ivup(iv.mpf(K) * iv.log(10)); lnx = K * L10
    lnX_up = ivup(iv.log(iv.mpf(Xf.numerator) / Xf.denominator)); Xflo = float(Xf)
    I = int(math.floor(lnx / L2)); J = int(math.floor((lnx + math.log(Xflo)) / L2))
    assert 2 ** I <= x < 2 ** (I + 1) and 2 ** J <= Xf * x < 2 ** (J + 1)
    sgF = [1 + (Xf - 1) * Fraction(q, NQ) for q in range(NQ + 1)]
    ln_sg_up = [ivup(iv.log(iv.mpf(s.numerator) / s.denominator)) for s in sgF]
    inv_lo = [ivlo(iv.mpf(s.denominator) / s.numerator) for s in sgF]
    lams = np.array(LAMS)
    # ---- certified M tables
    tmin = max(8, int(0.25 * math.sqrt(2 * lnx * math.log(lnx)) / L2))
    step = max(1, (J - tmin) // 90)
    ygrid = list(range(tmin + 1, J + 2 + step, step))
    M1 = {}; M2 = {}
    for s in ygrid:
        need = [i for i in range(max(tmin, s - step), s) if i <= J]
        if not need:
            continue
        vmax = lnx + math.log(Xflo) - min(need) * L2 + 0.2
        Sm = lemS3.Smooth(s, LAMS, max(vmax, 1.0), HGRID)
        for i in need:
            assert s >= i + 1                                   # y = 2^s >= 2^(i+1) >= 2P
            iP = iv.mpf(2) ** (-i)
            if i <= I:
                lt = ivup(iv.mpf(lnx_up) - iv.mpf(i) * iv.log(2))
                thr = ivlo(1 - iP)                              # sigma(m) > 1 - 1/P
                M1[i] = min(ivup(iv.mpf(float(a)) - iv.mpf(float(l)) * iv.mpf(thr)) for a, l in zip(Sm.lnF(lt), lams))
            acc = []
            for q in range(NQ):
                lt = ivup(iv.mpf(lnx_up) + iv.mpf(ln_sg_up[q + 1]) - iv.mpf(i) * iv.log(2))
                thr = max(0.0, ivlo(iv.mpf(inv_lo[q + 1]) - iP))   # sigma(k) >= 1/s_{q+1} - 1/R
                acc.append(min(ivup(iv.mpf(float(a)) - iv.mpf(float(l)) * iv.mpf(thr)) for a, l in zip(Sm.lnF(lt), lams)))
            M2[i] = acc
    print(f"  [K={K}] M tables {time.time()-T0:.0f}s", flush=True)
    def lse(v):
        v = [t for t in v if t > -1e300]
        if not v: return -1e301
        m = max(v); return m + math.log(sum(math.exp(t - m) for t in v))
    M2s = {i: lse(M2[i]) for i in M2}
    # ---- smooth terms
    cand = sorted(set(range(tmin, min(I, 4 * tmin), max(1, tmin // 8))))
    SB = {}; SA = {}
    for t0 in cand:
        Sm = lemS3.Smooth(t0, LAMS, lnx + math.log(Xflo) + 0.2, HGRID)
        SB[t0] = min(ivup(iv.mpf(float(a)) - iv.mpf(float(l))) for a, l in zip(Sm.lnF(lnx_up), lams))   # sigma(b) > 1
        SA[t0] = [min(ivup(iv.mpf(float(a)) - iv.mpf(float(l)) * iv.mpf(inv_lo[q + 1]))
                      for a, l in zip(Sm.lnF(ivup(iv.mpf(lnx_up) + iv.mpf(ln_sg_up[q + 1]))), lams)) for q in range(NQ)]
    SAs = {t: lse(SA[t]) for t in SA}
    print(f"  [K={K}] smooth terms {time.time()-T0:.0f}s", flush=True)
    lnXx = lnx + math.log(Xflo)

    # ---- free-window cost tables (float model):  FR1[i][Jt] = min_D M1(i) S(2^i; D, D 2^(Jt+1)), D <= 2^(i+1)
    def free_table(Mtab, lo_idx, hi_idx, other_hi, side):
        FR = {}; ARG = {}
        tops = np.arange(0, other_hi + 2)
        for i in range(lo_idx, hi_idx + 1):
            top = (i + 1) * L2 if side == 'a' else max(0.0, i * L2 - math.log(Xflo) - 1e-6)
            lnDg = np.linspace(0.0, top, 160)
            A = lnS_fast(i, lnDg[None, :] + 0 * tops[:, None], lnDg[None, :] + (tops[:, None] + 1) * L2)
            k = np.argmin(A, axis=1)
            FR[i] = Mtab[i] + A[np.arange(len(tops)), k]
            ARG[i] = lnDg[k]
        return FR, ARG
    FR1, AR1 = free_table(M1, tmin, I, J, 'a')
    FR2, AR2 = free_table(M2s, tmin, J, I, 'b')
    print(f"  [K={K}] free tables {time.time()-T0:.0f}s", flush=True)

    # ---- one configuration (float model)
    def lpwin(i, th, ph, ca, cb):
        lnP = i * L2
        lD1 = max(0.0, min(th * lnP + ca, lnP - 1))
        lT = max(L2, ph * lnP + cb)
        return lD1, lD1 + lT
    def config(t0, t0a, pa, pb, delta, use_lp=True, polish=True, detail=False):
        ii = np.arange(t0, I + 1); jj = np.arange(t0a, J + 1)
        wa = np.array([lpwin(i, *pa) for i in ii]); wb = np.array([lpwin(j, *pb) for j in jj])
        lD1, lD2 = wa[:, 0], wa[:, 1]; lE1, lE2 = wb[:, 0], wb[:, 1]
        lTa = lD2 - lD1; lTb = lE2 - lE1
        if use_lp:
            cLa = np.array([M1[i] for i in ii]) + np.array([lnS_fast(i, a, b) for i, a, b in zip(ii, lD1, lD2)])
            cLb = np.array([M2s[j] for j in jj]) + np.array([lnS_fast(j, a, b) for j, a, b in zip(jj, lE1, lE2)])
            Fa = (jj[None, :] + 1) * L2 <= lTa[:, None] - 1e-9
            Fb = (ii[:, None] + 1) * L2 <= lTb[None, :] - 1e-9
            ka = np.floor(lnXx / lTa); kb = np.floor(lnx / lTb)
            with np.errstate(all='ignore'):
                lhs = Xflo * ka * np.exp(-lTa)
                P31 = (lhs[:, None] + (kb * np.exp(-lTb))[None, :]) <= np.exp(-(lD1[:, None] + lE1[None, :])) * (1 - 1e-9)
            cov = Fa | Fb | P31
        else:
            cLa = np.full(len(ii), -1e301); cLb = np.full(len(jj), -1e301)
            cov = np.zeros((len(ii), len(jj)), bool)
        U = ~cov
        if NOFREE:
            parts = dict(SmB=SB[t0], SmA=SAs[t0a], LPa=lse(list(cLa)), LPb=lse(list(cLb)))
            tot = L2 + lse(list(parts.values())) + (1e3 if U.any() else 0.0)
            if detail:
                return tot, parts, dict(ii=ii, jj=jj, wa=wa, wb=wb, JF=-np.ones(len(ii), int), IF=-np.ones(len(jj), int),
                                        nU=int(U.sum()), cLa=cLa, cLb=cLb, fA=[], fB=[])
            return tot, parts
        dif = jj[None, :] - ii[:, None]
        toA = U & (dif <= delta); toB = U & (dif > delta)
        JF = np.where(toA.any(1), np.max(np.where(toA, jj[None, :], -1), axis=1), -1)
        IF = np.where(toB.any(0), np.max(np.where(toB, ii[:, None], -1), axis=0), -1)
        def fcostA(k, Jt): return FR1[ii[k]][Jt] if Jt >= 0 else -1e301
        def fcostB(k, It): return FR2[jj[k]][It] if It >= 0 else -1e301
        if polish:   # local improvement: hand the top pairs of an a-free instance to the b side, and vice versa
            for _ in range(2):
                for k in range(len(ii)):
                    while JF[k] >= 0:
                        jt = JF[k]; kj = jt - t0a
                        newJ = np.max(np.where(toA[k] & (jj < jt), jj, -1))
                        newI = max(IF[kj], ii[k])
                        old = lse([fcostA(k, JF[k]), fcostB(kj, IF[kj])]); new = lse([fcostA(k, newJ), fcostB(kj, newI)])
                        if new < old:
                            toA[k, kj] = False; toB[k, kj] = True; JF[k] = newJ; IF[kj] = newI
                        else:
                            break
                for kj in range(len(jj)):
                    while IF[kj] >= 0:
                        it = IF[kj]; k = it - t0
                        newI = np.max(np.where(toB[:, kj] & (ii < it), ii, -1))
                        newJ = max(JF[k], jj[kj])
                        old = lse([fcostA(k, JF[k]), fcostB(kj, IF[kj])]); new = lse([fcostA(k, newJ), fcostB(kj, newI)])
                        if new < old:
                            toB[k, kj] = False; toA[k, kj] = True; IF[kj] = newI; JF[k] = newJ
                        else:
                            break
        fA = [fcostA(k, JF[k]) for k in range(len(ii))]; fB = [fcostB(k, IF[k]) for k in range(len(jj))]
        parts = dict(SmB=SB[t0], SmA=SAs[t0a], LPa=lse(list(cLa)), LPb=lse(list(cLb)), FRa=lse(fA), FRb=lse(fB))
        tot = L2 + lse(list(parts.values()))
        if detail:
            return tot, parts, dict(ii=ii, jj=jj, wa=wa, wb=wb, JF=JF, IF=IF, nU=int(U.sum()), cLa=cLa, cLb=cLb, fA=fA, fB=fB)
        return tot, parts
    # ---- optimisation: coordinate descent over (t0, t0a, pa, pb, delta)
    best = None
    starts = []
    FAST = 'fast' in ARGS
    for th in ((0.19,) if FAST else (0.17, 0.2, 0.23)):
        for ph in ((0.56,) if FAST else (0.5, 0.56, 0.62)):
            starts.append(((th, ph, 0.0, 2.0), (th, ph, 0.0, 2.0)))
    if FAST:
        cand = cand[::2]
    use_lp = True
    deltas = [-1e9] if NOFREE else [-40, -10, 0, 10, 40]
    for pa, pb in starts:
        for t0 in cand[::2]:
            for t0a in cand[::2]:
                de = 0
                r = config(t0, t0a, pa, pb, de, polish=False)
                if best is None or r[0] < best[0]:
                    best = (r[0], [t0, t0a, list(pa), list(pb), de])
    print(f"  [K={K}] coarse best {best[0]/L10:.3f}  {best[1]}  {time.time()-T0:.0f}s", flush=True)
    steps = {'th': 0.02, 'ph': 0.04, 'ca': 1.0, 'cb': 1.0}
    for rnd in range(2 if FAST else 4):
        improved = False
        t0, t0a, pa, pb, de = best[1]
        trials = []
        for t in cand:
            trials.append([t, t0a, pa, pb, de]); trials.append([t0, t, pa, pb, de])
        for side in (2, 3):
            for k, nm in enumerate(('th', 'ph', 'ca', 'cb')):
                for sg in (-1, 1):
                    p = list(best[1][side]); p[k] += sg * steps[nm] / (1 + rnd)
                    tr = list(best[1]); tr[side] = p; trials.append(tr)
        if not NOFREE:
            for d in deltas:
                tr = list(best[1]); tr[4] = d; trials.append(tr)
        for tr in trials:
            r = config(tr[0], tr[1], tuple(tr[2]), tuple(tr[3]), tr[4], polish=(rnd >= 2))
            if r[0] < best[0] - 1e-9:
                best = (r[0], tr); improved = True
        print(f"  [K={K}] round {rnd}: {best[0]/L10:.3f} {best[1]}  {time.time()-T0:.0f}s", flush=True)
    # random local search (float model), shrinking steps
    rng = np.random.default_rng(12345)
    NIT = int(ARGS.get('iters', 120 if FAST else 400))
    for it in range(NIT):
        sc = 1.0 - 0.8 * it / max(NIT, 1)
        t0, t0a, pa, pb, de = best[1]
        tr = [t0, t0a, list(pa), list(pb), de]
        for side in (2, 3):
            for k, nm in enumerate(('th', 'ph', 'ca', 'cb')):
                if rng.random() < 0.5:
                    tr[side][k] = tr[side][k] + rng.normal() * steps[nm] * sc
        if rng.random() < 0.2:
            tr[0] = int(min(max(cand[0], tr[0] + rng.integers(-3, 4)), cand[-1]))
        if rng.random() < 0.2:
            tr[1] = int(min(max(cand[0], tr[1] + rng.integers(-3, 4)), cand[-1]))
        if not NOFREE and rng.random() < 0.2:
            tr[4] = tr[4] + int(rng.integers(-8, 9))
        try:
            r = config(tr[0], tr[1], tuple(tr[2]), tuple(tr[3]), tr[4], polish=False)
        except (KeyError, FloatingPointError, ValueError):
            continue
        if r[0] < best[0] - 1e-9:
            best = (r[0], tr)
    print(f"  [K={K}] random search: {best[0]/L10:.3f} {best[1]}  {time.time()-T0:.0f}s", flush=True)
    # also: pure free windows (no LP instances), for the breakdown
    pf = (float('nan'),) if NOFREE else config(best[1][0], best[1][1], tuple(best[1][2]), tuple(best[1][3]), best[1][4], use_lp=False, polish=True)
    print(f"  [K={K}] pure-free (no Prop 3.1) model value {pf[0]/L10:.3f}", flush=True)
    t0, t0a, pa, pb, de = best[1]
    tot, parts, det = config(t0, t0a, tuple(pa), tuple(pb), de, polish=not NOFREE, detail=True)
    print(f"  [K={K}] float-model total {tot/L10:.4f} parts " + " ".join(f"{k}={v/L10:.2f}" for k, v in parts.items()), flush=True)
    res = certify(K, x, Xf, I, J, t0, t0a, det, AR1, AR2, M1, M2, SB, SA, T0)
    res.update(params=best[1], model=tot / L10, pure_free_model=pf[0] / L10)
    return res

# ------------------------------------------------------------------ certification
def certify(K, x, Xf, I, J, t0, t0a, det, AR1, AR2, M1, M2, SB, SA, T0):
    """Exact coverage + interval-arithmetic sum.  Returns the certified log10 bound and its parts."""
    ii, jj, wa, wb, JF, IF = det['ii'], det['jj'], det['wa'], det['wb'], det['JF'], det['IF']
    Xn, Xd = Xf.numerator, Xf.denominator
    def mk(lD1, lD2):
        D1 = max(1, int(mpmath.floor(mpmath.exp(mpmath.mpf(float(lD1))))))
        D2 = int(mpmath.floor(D1 * mpmath.exp(mpmath.mpf(float(lD2 - lD1)))))
        return D1, D2
    use_lp = (len(det['cLa']) > 0) and det['cLa'][0] > -1e300
    instA = {int(i): [] for i in ii}; instB = {int(j): [] for j in jj}
    for k, i in enumerate(ii):
        i = int(i)
        if use_lp:
            D1, D2 = mk(*wa[k])
            if D2 > D1: instA[i].append((D1, D2, 'LP'))
        if JF[k] >= 0:
            Jt = int(JF[k]); D = max(1, int(mpmath.floor(mpmath.exp(mpmath.mpf(float(AR1[i][Jt]))))))
            D = min(D, 2 ** (i + 1)); instA[i].append((D, D * 2 ** (Jt + 1), 'F'))
    for k, j in enumerate(jj):
        j = int(j)
        if use_lp:
            E1, E2 = mk(*wb[k])
            if E2 > E1: instB[j].append((E1, E2, 'LP'))
        if IF[k] >= 0:
            It = int(IF[k]); E = max(1, int(mpmath.floor(mpmath.exp(mpmath.mpf(float(AR2[j][It]))))))
            while E > 1 and Xn * E > Xd * 2 ** j:      # E <= 2^j / X  (so E < b for every cycle of block j)
                E -= 1
            instB[j].append((E, E * 2 ** (It + 1), 'F'))
    # ---- exact coverage of every pair (i, j), t0 <= i <= I, t0a <= j <= J
    Xx_num = Xn * x
    def kmax(D1, D2, bnum, bden):
        """largest k >= 0 with (D2/D1)^k < bnum/bden  (exact)."""
        k = 0; a = 1; b = 1          # (D2/D1)^k = a/b
        while a * D2 * bden < bnum * b * D1:
            a *= D2; b *= D1; k += 1
        return k
    LPA = {i: [(D1, D2, kmax(D1, D2, Xx_num, Xd)) for (D1, D2, t) in instA[i] if t == 'LP'] for i in instA}
    LPB = {j: [(E1, E2, kmax(E1, E2, x, 1)) for (E1, E2, t) in instB[j] if t == 'LP'] for j in instB}
    # F_a: an A-instance (D1, D2] at i covers (i, j) if D1 <= max(2^(i+1), 2^j) and D2 >= D1 2^(j+1)  (Lemma F, T = 2^(j+1) >= r)
    # F_b: a B-instance (E1, E2] at j covers (i, j) if E1 <= max(2^(i+1), 2^j/X) and E2 >= E1 2^(i+1)   (Lemma F, T = 2^(i+1) >= p)
    nF = nP = 0; unc = []
    for i in ii.tolist():
        for j in jj.tolist():
            ok = False
            for (D1, D2, t) in instA[i]:
                if (D1 <= 2 ** (i + 1) or D1 <= 2 ** j) and D2 >= D1 * 2 ** (j + 1):
                    ok = True; break
            if not ok:
                for (E1, E2, t) in instB[j]:
                    if (E1 <= 2 ** (i + 1) or Xn * E1 <= Xd * 2 ** j) and E2 >= E1 * 2 ** (i + 1):
                        ok = True; break
            if ok:
                nF += 1; continue
            # Prop 3.1 (D1 Prop 3.1 with D1 < a): (X ka D1/D2 + kb E1/E2) D1 E1 <= 1, X = Xn/Xd, exact integers
            for (D1, D2, ka) in LPA[i]:
                if not (D1 <= 2 ** (i + 1) or D1 <= 2 ** j):
                    continue
                for (E1, E2, kb) in LPB[j]:
                    if (Xn * ka * D1 * E2 + Xd * kb * E1 * D2) * D1 * E1 <= Xd * D2 * E2:
                        ok = True; break
                if ok: break
            if ok:
                nP += 1
            else:
                unc.append((i, j))
    print(f"  [K={K}] exact coverage: free {nF}, Prop3.1 {nP}, UNCOVERED {len(unc)}  {time.time()-T0:.0f}s", flush=True)
    assert not unc, unc[:10]
    # ---- interval sum
    E = lambda a: iv.exp(iv.mpf(a))
    terms = {'SmB': E(SB[t0]), 'SmA': sum((E(a) for a in SA[t0a]), iv.mpf(0))}
    acc = {'LPa': iv.mpf(0), 'Fa': iv.mpf(0), 'LPb': iv.mpf(0), 'Fb': iv.mpf(0)}
    peak = {}
    for i in instA:
        for (D1, D2, t) in instA[i]:
            v = E(M1[i]) * iv.mpf(S_cert(i, D1, D2)); acc[('LPa' if t == 'LP' else 'Fa')] += v
            lv = float(mpmath.log10(v.b)); key = 'LPa' if t == 'LP' else 'Fa'
            if lv > peak.get(key, (0, -1e9))[1]: peak[key] = (i, lv)
    for j in instB:
        m2 = sum((E(a) for a in M2[j]), iv.mpf(0))
        for (E1, E2, t) in instB[j]:
            v = m2 * iv.mpf(S_cert(j, E1, E2)); acc[('LPb' if t == 'LP' else 'Fb')] += v
            lv = float(mpmath.log10(v.b)); key = 'LPb' if t == 'LP' else 'Fb'
            if lv > peak.get(key, (0, -1e9))[1]: peak[key] = (j, lv)
    terms.update(acc)
    total = 2 * sum(terms.values(), iv.mpf(0))
    out = {k: (float(mpmath.log10(v.b)) if v.b > 0 else float('-inf')) for k, v in terms.items()}
    out['total'] = float(mpmath.log10(total.b))
    out['peaks'] = peak; out['t0'] = t0; out['t0a'] = t0a; out['secs'] = time.time() - T0
    out['ninst'] = (sum(len(v) for v in instA.values()), sum(len(v) for v in instB.values()))
    with open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), f'inst_{K}_{BT}{"_nofree" if NOFREE else ""}.json'), 'w') as fh:
        json.dump(dict(K=K, t0=t0, t0a=t0a, instA=instA, instB=instB), fh)
    return out

if __name__ == "__main__":
    K = int(sys.argv[1])
    r = run(K)
    print(f"RESULT x=10^{K} bt={BT} nofree={NOFREE} h={HGRID}")
    for k in ('SmB', 'SmA', 'LPa', 'Fa', 'LPb', 'Fb'):
        print(f"  log10 {k:4s} <= {r[k]:.4f}")
    print(f"  peaks {r['peaks']}  instances {r['ninst']}  params {r['params']}  model {r['model']:.4f}  pure-free model {r['pure_free_model']:.3f}")
    print(f"  CERTIFIED: log10 N(10^{K}) <= {r['total']:.6f}  -> {math.ceil(r['total'] * 100) / 100:.2f}   decades saved {K - math.ceil(r['total'] * 100) / 100:.2f}   [{r['secs']:.0f}s]")
