#!/usr/bin/env python3
"""Evaluates Theorem E' (EFFECTIVE.md section 6).  /usr/bin/python3 effective2.py 100 200 ...
N(x) <= 2 [ SmB + SmA + sum_P M1(P) S(P;D_1,D_2) + sum_R M2(R) S(R;E_1,E_2) + patches ]."""
import math, sys, time, functools, numpy as np
from psirec import Smooth, PRF, LNP
L2 = math.log(2); L10 = math.log(10)
H = 0.02
LAMS = [0.0, 3.0, 8.0, 15.0, 30.0]
NS = 1 << 24                       # exact range for the d-sums

def X_of(lnx):
    c = np.cumsum(LNP); k = int(np.searchsorted(c, lnx, side='right'))
    return math.fsum((1.0 / PRF[:k]).tolist()) * (1 + 1e-12)

# ---- exact data for f(d) = mu^2(d)/(d phi(d)), d <= NS
def build_f():
    n = NS
    phi = np.arange(n + 1, dtype=np.float64)
    sqf = np.ones(n + 1, dtype=bool); sqf[0] = False
    for p in PRF[PRF <= n].astype(np.int64).tolist():
        phi[p::p] -= phi[p::p] / p
        if p * p <= n: sqf[p * p::p * p] = False
    phi = np.rint(phi)
    f = np.where(sqf, 1.0 / (np.arange(n + 1) * np.maximum(phi, 1)), 0.0); f[0] = 0
    sq = sqf.astype(np.float64)
    # CFT[a] = sum_{a < d <= NS-1} f(d)  (reverse cumulative sum: positive terms, relative error <= NS*u < 2e-9)
    CFT = np.concatenate([np.cumsum(f[::-1])[::-1][1:], [0.0]])
    return CFT, np.cumsum(sq)
CF, CQ = build_f()
C1 = 1.9437   # >= prod_p (1 + 1/(p(p-1))) = sum_e mu^2(e)/(e phi(e))   (checked in main)
def T_tail(A):   # >= sum_{d > A} mu^2(d)/(d phi(d)),  A >= 2   (PROOF.md Lemma B.2)
    return C1 / A + 2.3 * (math.log(A) + 1) / A**2 + 1.645 * math.sqrt(2) * (A**-1.5 / 1.5 + A**-2.5)

@functools.lru_cache(maxsize=None)
def S_bound(lnP, D1, D2):
    """>= max over residues c_d of sum_{sqfree d in (D1, D2]} #{primes p in (P,2P]: p = c_d mod d^2}."""
    P = math.exp(lnP)
    if D2 <= D1: return 0.0
    dstar = min(D2, math.floor(math.sqrt(2 * P) / math.e**2))
    tot = 0.0
    if dstar > D1:
        # BT part: N_d <= 4P/(d phi(d) log(2P/d^2))  for d <= dstar
        a = D1
        while a < dstar:
            if a < NS - 1:
                b = min(dstar, max(a + 1, 2 * a), NS - 1)
                tot += 4 * P / math.log(2 * P / b**2) * (CF[a] - CF[b]) * (1 + 1e-7); a = b
            else:   # block (a, b], b = 4a: bounded by the whole tail T(a) (overcount, safe)
                b = min(dstar, 4 * a)
                tot += 4 * P / math.log(2 * P / b**2) * T_tail(a); a = b
        lo = dstar
    else:
        lo = D1
    # trivial part d in (lo, D2]: P/d^2 + 1
    if D2 > lo:
        tot += P / max(lo, 1) + (CQ[int(D2)] - CQ[int(lo)] if D2 < NS else D2 - lo)
    return min(tot * (1 + 1e-9), P)

def run(k, verbose=True):
    t_start = time.time()
    lnx = k * L10; X = X_of(lnx); lnX = math.log(X)
    I = int(lnx / L2); J = int((lnx + lnX) / L2)
    lams = np.array(LAMS)
    # s-grid for sigma(b) in (1, X]
    sg = [1.0 + (X - 1.0) * (q / 8) for q in range(9)]
    # ---- M tables on a y-grid
    tmin = max(8, int(0.25 * math.sqrt(2 * lnx * math.log(lnx)) / L2))
    step = max(1, (J - tmin) // 90)
    ygrid = list(range(tmin + 1, J + 2 + step, step))
    M1 = {}; M2 = {}
    for s in ygrid:
        vmax = lnx + 2 * lnX - (s - step - 1) * L2 + 4 * H
        if vmax < 1: vmax = 1.0
        Sm = Smooth(s * L2, LAMS, vmax, H)
        for i in range(max(tmin, s - step), s):   # P = 2^i, y = 2^s >= 2^(i+1)
            lnP = i * L2
            if i <= I:
                r = Sm.lnF(lnx - lnP) - lams * (1 - 2.0**-i)
                M1[i] = float(np.min(r))
            if i <= J:
                acc = []
                for q in range(8):
                    lt = lnx + math.log(sg[q + 1]) - lnP
                    r = Sm.lnF(lt) - lams * max(0.0, 1 / sg[q + 1] - 2.0**-i)
                    acc.append(float(np.min(r)))
                m = max(acc); M2[i] = m + math.log(sum(math.exp(a - m) for a in acc))
    if verbose: print(f"  [k={k}] M tables {time.time()-t_start:.0f}s", flush=True)
    def lse(v):
        v = [t for t in v if t > -1e300]
        if not v: return -1e301
        m = max(v); return m + math.log(sum(math.exp(t - m) for t in v))
    # ---- smooth terms for candidate t0 (b side) / t0a (a side)
    cand = sorted(set(range(tmin, min(I, 4 * tmin), max(1, tmin // 6))))
    SB = {}; SA = {}
    for t0 in cand:
        Sm = Smooth(t0 * L2, LAMS, lnx + lnX + 2 * H, H)
        SB[t0] = float(np.min(Sm.lnF(lnx) - lams * 1.0))
        acc = [float(np.min(Sm.lnF(lnx + math.log(sg[q + 1])) - lams / sg[q + 1])) for q in range(8)]
        SA[t0] = lse(acc)
    if verbose: print(f"  [k={k}] smooth terms {time.time()-t_start:.0f}s", flush=True)
    # ---- window optimisation
    def windows(th, ph, ca, cb):
        win = {}
        for i in range(tmin, J + 1):
            lnP = i * L2
            D1 = max(1, math.floor(math.exp(min(th * lnP + ca, lnP - 1))))
            lT = max(L2, ph * lnP + cb)
            D2 = math.floor(D1 * math.exp(lT))
            win[i] = (D1, D2, math.log(D2 / D1))
        c1 = {i: M1[i] + math.log(max(S_bound(i * L2, *win[i][:2]), 1e-300)) for i in range(tmin, I + 1)}
        c2 = {j: M2[j] + math.log(max(S_bound(j * L2, *win[j][:2]), 1e-300)) for j in range(tmin, J + 1)}
        return win, c1, c2
    def full(t0, t0a, wp):
        win, c1, c2 = WCACHE[wp]
        ii = np.arange(t0, I + 1); jj = np.arange(t0a, J + 1)
        D1 = np.array([win[i][0] for i in ii], float); lTa = np.array([win[i][2] for i in ii])
        E1 = np.array([win[j][0] for j in jj], float); lTb = np.array([win[j][2] for j in jj])
        c_a = ((jj[None, :] + 1) * L2 <= lTa[:, None])                       # Count 1 alone: r <= 2R <= T_a
        c_b = ((ii[:, None] + 1) * L2 <= lTb[None, :]) & ((lnX + np.log(E1))[None, :] <= jj[None, :] * L2)
        ka = np.floor((lnx + lnX) / lTa); kb = np.floor(lnx / lTb)
        lhs = X * (ka * np.exp(-lTa))[:, None] + (kb * np.exp(-lTb))[None, :]
        c_31 = lhs <= (1.0 / (D1[:, None] * E1[None, :])) * (1 - 1e-12)      # (3.1)
        unc = ~(c_a | c_b | c_31)
        nunc = int(unc.sum())
        if nunc > 1500: return 1e9, None, nunc, c1, c2
        patches = []
        for (ia, ja) in zip(*np.nonzero(unc)):
            i = int(ii[ia]); j = int(jj[ja]); best = None
            for lD in np.linspace(0, min(i, j) * L2 / 3, 25):
                Dl = max(1, math.floor(math.exp(lD)))
                K = max(1.0, (lnx + lnX) / math.log(2 * Dl * Dl))
                Da = math.floor(2 * X * K * Dl**3) + 1; Db = math.floor(2 * K * Dl**3) + 1
                v = lse([M1[i] + math.log(max(S_bound(i * L2, Dl, Da), 1e-300)),
                         M2[j] + math.log(max(S_bound(j * L2, Dl, Db), 1e-300))])
                best = v if best is None or v < best else best
            patches.append(best)
        parts = dict(SmB=SB[t0], SmA=SA[t0a], C1=lse([c1[i] for i in range(t0, I + 1)]),
                     C2=lse([c2[j] for j in range(t0a, J + 1)]), patch=lse(patches))
        tot = L2 + lse(list(parts.values()))
        return tot, parts, nunc, c1, c2
    WCACHE = {}
    proxies = []
    for th in (0.17, 0.18, 0.19, 0.2, 0.21, 0.22):
        for ph in (0.56, 0.6, 0.64, 0.68):
            for ca in (-3.0, -1.5, 0.0):
                for cb in (0.0, 2.0, 4.0, 6.0):
                    wp = (th, ph, ca, cb); WCACHE[wp] = windows(*wp); win, c1, c2 = WCACHE[wp]
                    for t0 in cand:
                        for t0a in cand:
                            pr = lse([SB[t0], SA[t0a], lse([c1[i] for i in range(t0, I + 1)]),
                                      lse([c2[j] for j in range(t0a, J + 1)])])
                            proxies.append((pr, t0, t0a, wp))
    proxies.sort(key=lambda r: r[0])
    best = None
    for pr, t0, t0a, wp in proxies[:3000]:
        r = full(t0, t0a, wp)
        if False: print("    cand", t0, t0a, wp, round(pr/L10,3), r[2], round(r[0]/L10,3), flush=True)
        if best is None or r[0] < best[0]: best = (r[0], (t0, t0a) + wp)
    if verbose: print(f"  [k={k}] optimised {time.time()-t_start:.0f}s", flush=True)
    tot, parts, unc, c1, c2 = full(best[1][0], best[1][1], best[1][2:])
    imax = max(range(best[1][0], I + 1), key=lambda i: c1[i]); jmax = max(range(best[1][1], J + 1), key=lambda j: c2[j])
    return dict(k=k, X=X, params=best[1], total=tot / L10 + 1e-6, parts={a: b / L10 for a, b in parts.items()},
                unc=unc, peakP=imax, peakR=jmax, secs=time.time() - t_start)

if __name__ == "__main__":
    # check of C1
    c = math.fsum(np.log1p(1.0 / (PRF * (PRF - 1))).tolist()) + 1.0 / (10**7 - 1)
    assert math.exp(c) < C1, math.exp(c)
    THM_E_OLD = {60: None, 80: None, 100: 99.982, 150: None, 200: 197.984, 300: None, 500: 493.443, 1000: 987.818}
    ks = [int(a) for a in sys.argv[1:]] or [60, 80, 100, 150, 200, 300, 500, 1000]
    print("Theorem E' evaluated.  log10 of each term; total = log10 of the bound on N(x).")
    print(" log10x | X      | t0  t0a  th    ph    ca   cb  | SmB     SmA     Count1  Count2  patch   | bound    | decades saved | Theorem E bound | peak P,R | uncovered")
    for k in ks:
        r = run(k)
        p = r['parts']; t0, t0a, th, ph, ca, cb = r['params']
        old = THM_E_OLD.get(k)
        print(f" {k:6d} | {r['X']:.4f} | {t0:3d} {t0a:3d} {th:.3f} {ph:.3f} {ca:4.1f} {cb:4.1f} | "
              f"{p['SmB']:7.2f} {p['SmA']:7.2f} {p['C1']:7.2f} {p['C2']:7.2f} {(p['patch'] if p['patch'] > -1e290 else float('nan')):7.2f} | {r['total']:8.3f} | {k - r['total']:7.3f} | "
              f"{old if old else '-':>8} | 2^{r['peakP']},2^{r['peakR']} | {r['unc']}  ({r['secs']:.0f}s)", flush=True)
