"""Referee's independent evaluation of Theorem E'' (M2).  usage: python indep_eval3.py K file1.json:bt [file2.json:bt ...]
Reuses NOTHING from effective3.py / lemS3.py.  Exact coverage (integers/Fractions), Lemma S in exact fixed-point
integers with ceil rounding (lemS_exact.py), Lemma B' with exact integer prefix sums + mpmath intervals, final sum in
mpmath interval arithmetic; reported number = upper endpoint of log10."""
import sys, json, math, time
from fractions import Fraction
from multiprocessing import Pool
import numpy as np
import mpmath
from mpmath import iv
import os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import lemS_exact as L

LAMS = [0, 3, 6, 10, 15, 22, 30, 40]
NQ = 8
NS = 1 << 24
SC = 60
T0 = time.time()
def log(*a):
    print(f"[{time.time()-T0:7.0f}s]", *a, flush=True)

# ---------------------------------------------------------------- basic data
def setup(K):
    x = 10 ** K
    X = Fraction(0); pr = 1
    for p in L.my_sieve(1000).tolist():
        if pr * p > x: break
        pr *= p; X += Fraction(1, p)
    I = x.bit_length() - 1
    Xx = X * x
    J = (Xx.numerator // Xx.denominator).bit_length() - 1
    assert 2 ** I <= x < 2 ** (I + 1) and 2 ** J <= Xx < 2 ** (J + 1)
    sg = [1 + (X - 1) * Fraction(q, NQ) for q in range(NQ + 1)]
    return x, X, I, J, sg

def ivF(fr):
    return iv.mpf(fr.numerator) / iv.mpf(fr.denominator)

# ---------------------------------------------------------------- Lemma S worker
def worker(task):
    lam, slist, points, Kmax = task
    iv.prec = 120
    ker = L.Kernel(lam, Kmax)
    base = L.Table(ker, 0)
    out = {}
    for s in slist:
        pts = points[s]
        kneed = max(int(mpmath.ceil(lt * 64)) for (_, lt) in pts) + 1
        if s is None:
            tab = base; tab.extend(kneed)
        else:
            m1 = int(mpmath.floor(L.hi(iv.mpf(s) * iv.log(2) * 64)))
            base.extend(min(m1 + 1, kneed))
            tab = L.Table(ker, kneed, s=s, base=base)
        for tag, lt in pts:
            out[(lam, tag)] = tab.lnF_up(lt)
    return out

# ---------------------------------------------------------------- Lemma B'
def build_f():
    n = NS
    phi = np.arange(n + 1, dtype=np.int64)
    sq = np.ones(n + 1, dtype=bool); sq[0] = False
    for p in L.my_sieve(n).tolist():
        phi[p::p] -= phi[p::p] // p
        if p * p <= n: sq[p * p::p * p] = False
    d = np.arange(n + 1, dtype=np.int64)
    den = d * phi; den[0] = 1
    assert int(den.max()) < 2 ** 49
    g = np.where(sq, ((1 << SC) + den - 1) // den, 0)        # exact ceil(2^60 / (d phi(d))) on squarefree d
    CS = np.cumsum(g); assert int(CS[-1]) < 2 ** 62
    CQ = np.cumsum(sq.astype(np.int64))
    return CS, CQ

def check_C1():
    pr = L.my_sieve(10 ** 7).astype(float)
    s = math.fsum(np.log1p(1.0 / (pr * (pr - 1))).tolist())
    # each log1p term has rel. error < 1e-15; 664579 terms of total ~0.66 -> abs error < 1e-12; tail sum_{n>1e7} 1/(n(n-1)) = 1e-7
    s_up = s + 1e-11 + 1.0 / (10 ** 7)
    v = math.exp(s_up) * (1 + 1e-15)
    assert v < 1.9437, v
    return v
C1 = iv.mpf(19437) / 10000

def T_tail(A):
    A = iv.mpf(A)
    return C1 / A + iv.mpf('2.3') * (iv.log(A) + 1) / A ** 2 + iv.mpf('1.645') * iv.sqrt(2) * (iv.mpf(2) / 3 * A ** iv.mpf(-1.5) + A ** iv.mpf(-2.5))

_DS = {}
def dstar(e):
    """floor(sqrt(2^e)/e^2), certified"""
    if e in _DS: return _DS[e]
    with mpmath.workprec(e + 200):
        v = int(mpmath.floor(mpmath.sqrt(mpmath.mpf(2) ** e) / mpmath.e ** 2))
    old = iv.prec; iv.prec = e + 200
    lo = (iv.mpf(v) * iv.e ** 2) ** 2; hi = (iv.mpf(v + 1) * iv.e ** 2) ** 2
    assert L.hi(lo) <= mpmath.mpf(2) ** e and L.lo(hi) > mpmath.mpf(2) ** e
    iv.prec = old
    _DS[e] = v
    return v

def nsq(CQ, lo, hi):
    if hi <= lo: return 0
    if hi <= NS: return int(CQ[hi] - CQ[lo])
    mods = [4, 9, 25, 49]
    def f(N):
        tot = 0
        for msk in range(16):
            m = 1; c = 0
            for b in range(4):
                if msk >> b & 1: m *= mods[b]; c += 1
            tot += (-1) ** c * (N // m)
        return tot
    return f(hi) - f(lo)

def Sprime(CS, CQ, i, D1, D2, bt):
    P = iv.mpf(2) ** i
    if D2 <= D1: return iv.mpf(0)
    ds = dstar(i) if bt == 'yam' else dstar(i + 1)
    dst = min(D2, ds)
    tot = iv.mpf(0)
    if dst > D1:
        a = D1
        while a < dst:
            if a < NS:
                b = min(dst, max(a + 1, 2 * a), NS)
                blk = iv.mpf(int(CS[b] - CS[a])) / iv.mpf(2) ** SC
            else:
                b = min(dst, 4 * a)
                blk = T_tail(a)
            if bt == 'yam':
                fac = 2 * P / (iv.log(P / iv.mpf(b) ** 2) + iv.mpf('0.8601'))
            else:
                fac = 4 * P / iv.log(2 * P / iv.mpf(b) ** 2)
            assert L.lo(fac) > 0
            tot += fac * blk
            a = b
        lo = dst
    else:
        lo = D1
    if D2 > lo:
        tot += P / iv.mpf(lo) + nsq(CQ, lo, D2)
    if L.hi(tot) > 2 ** i: return iv.mpf(2 ** i)   # union of primes in (P,2P] has at most P elements
    return iv.mpf(L.hi(tot))

# ---------------------------------------------------------------- coverage
def kmax(D1, D2, num, den):
    """largest k>=0 with (D2/D1)^k < num/den (exact)"""
    k = max(0, int(math.log(num / den) / math.log(D2 / D1)) - 2) if D2 > D1 else 0
    while k > 0 and not (D2 ** k * den < num * D1 ** k): k -= 1
    while D2 ** (k + 1) * den < num * D1 ** (k + 1): k += 1
    return k

def coverage(inst, x, X, I, J):
    t0, t0a = inst['t0'], inst['t0a']
    A = {int(i): [tuple(w) for w in v] for i, v in inst['instA'].items()}
    Bw = {int(j): [tuple(w) for w in v] for j, v in inst['instB'].items()}
    for d in (A, Bw):
        for k, v in d.items():
            for w in v:
                assert isinstance(w[0], int) and isinstance(w[1], int) and 1 <= w[0] < w[1], (k, w)
    assert set(A) <= set(range(t0, I + 1)) and set(Bw) <= set(range(t0a, J + 1))
    Xn, Xd = X.numerator, X.denominator
    KA = {i: [kmax(D1, D2, Xn * x, Xd) for (D1, D2, _) in A.get(i, [])] for i in range(t0, I + 1)}
    KB = {j: [kmax(E1, E2, x, 1) for (E1, E2, _) in Bw.get(j, [])] for j in range(t0a, J + 1)}
    nFa = nFb = nP = 0; unc = []
    for i in range(t0, I + 1):
        Ai = A.get(i, [])
        for j in range(t0a, J + 1):
            Bj = Bw.get(j, [])
            m = max(2 ** (i + 1), 2 ** j)
            if any(D1 <= m and D2 >= 2 ** (j + 1) * D1 for (D1, D2, _) in Ai):
                nFa += 1; continue
            if any((E1 <= 2 ** (i + 1) or Xn * E1 <= Xd * 2 ** j) and E2 >= 2 ** (i + 1) * E1 for (E1, E2, _) in Bj):
                nFb += 1; continue
            ok = False
            for (D1, D2, _), ka in zip(Ai, KA[i]):
                if D1 > m: continue
                for (E1, E2, _), kb in zip(Bj, KB[j]):
                    # (X ka D1/D2 + kb E1/E2) D1 E1 <= 1
                    if (Xn * ka * D1 * E2 + Xd * kb * E1 * D2) * D1 * E1 <= Xd * D2 * E2:
                        ok = True; break
                if ok: break
            if ok: nP += 1
            else: unc.append((i, j))
    npairs = (I - t0 + 1) * (J - t0a + 1)
    return dict(pairs=npairs, Fa=nFa, Fb=nFb, P31=nP, uncovered=len(unc), unc_sample=unc[:5],
                ninst=(sum(len(v) for v in A.values()), sum(len(v) for v in Bw.values()))), A, Bw

# ---------------------------------------------------------------- main
def main():
    K = int(sys.argv[1])
    files = [a.split(':') for a in sys.argv[2:]]
    iv.prec = 150
    x, X, I, J, sg = setup(K)
    log(f"K={K} X={float(X):.6f} I={I} J={J}")
    insts = [(json.load(open(f)), bt, f) for f, bt in files]
    for inst, bt, f in insts: assert inst['K'] == K
    LN10 = iv.log(10); LN2 = iv.log(2)
    lnx = iv.mpf(K) * LN10
    lnsg = [iv.log(ivF(s)) for s in sg]
    tmin = min(min(inst['t0'], inst['t0a']) for inst, _, _ in insts)
    t0s = sorted({inst['t0'] for inst, _, _ in insts}); t0as = sorted({inst['t0a'] for inst, _, _ in insts})
    # evaluation points: s -> [(tag, lt_up)]
    points = {}
    for i in range(tmin, J + 1):
        pts = []
        if i <= I:
            pts.append((('M1', i), (L.hi(lnx - i * LN2))))
        for q in range(NQ):
            pts.append((('M2', i, q), (L.hi(lnx + lnsg[q + 1] - i * LN2))))
        points[i + 1] = pts
    for t in t0s:
        points.setdefault(t, []).append((('SmB', t), (L.hi(lnx))))
    for t in t0as:
        for q in range(NQ):
            points.setdefault(t, []).append((('SmA', t, q), (L.hi(lnx + lnsg[q + 1]))))
    Kmax = int(mpmath.ceil(L.hi(lnx + lnsg[NQ]) * 64)) + 4
    # cost-balanced split of s into chunks
    def cost(s):
        kn = max(float(lt) for _, lt in points[s]) * 64
        m1 = s * math.log(2) * 64
        return max(1.0, kn - m1) + 50
    ss = sorted(points, key=cost, reverse=True)
    NCH = 3
    chunks = [[] for _ in range(NCH)]; load = [0.0] * NCH
    for s in ss:
        c = min(range(NCH), key=lambda u: load[u]); chunks[c].append(s); load[c] += cost(s)
    for c in chunks: c.sort(reverse=True)    # largest s first: base grows monotonically
    tasks = [(lam, ch, {s: points[s] for s in ch}, Kmax) for lam in LAMS for ch in chunks]
    log(f"Lemma S: {len(points)} y-values, {len(tasks)} tasks, total branch steps/lam ~ {sum(load):.0f}")
    pool = Pool(2)
    res_async = pool.map_async(worker, tasks, chunksize=1)
    # ---- meanwhile: coverage and S'
    log("C1 product bound:", check_C1())
    CS, CQ = build_f()
    log("f(d) tables built")
    covs = []; Ssums = []
    for inst, bt, f in insts:
        cov, A, Bw = coverage(inst, x, X, I, J)
        log(f"{f} bt={bt} coverage: {cov}")
        assert cov['uncovered'] == 0
        SA = {(i, w[0], w[1]): Sprime(CS, CQ, i, w[0], w[1], bt) for i, v in A.items() for w in v}
        SB = {(j, w[0], w[1]): Sprime(CS, CQ, j, w[0], w[1], bt) for j, v in Bw.items() for w in v}
        covs.append(cov); Ssums.append((A, Bw, SA, SB))
        log(f"{f}: S' computed for {len(SA)}+{len(SB)} windows")
    res = res_async.get(); pool.close()
    lnF = {}
    for r in res:
        for (lam, tag), v in r.items():
            lnF[(lam, tag)] = iv.mpf(v)
    log("Lemma S done")
    def cher(tag, s0):
        # min over lam of exp(lnF - lam*s0): upper endpoints (s0 >= 0 exact Fraction)
        best = None
        for lam in LAMS:
            v = L.hi(lnF[(lam, tag)] - lam * ivF(s0))
            if best is None or v < best: best = v
        return iv.exp(iv.mpf(best))
    out = []
    for (inst, bt, f), cov, (A, Bw, SA, SB) in zip(insts, covs, Ssums):
        t0, t0a = inst['t0'], inst['t0a']
        SmB = cher(('SmB', t0), Fraction(1))
        SmA = sum((cher(('SmA', t0a, q), 1 / sg[q + 1]) for q in range(NQ)), iv.mpf(0))
        M1 = {i: cher(('M1', i), 1 - Fraction(1, 2 ** i)) for i in range(t0, I + 1)}
        M2 = {j: sum((cher(('M2', j, q), max(Fraction(0), 1 / sg[q + 1] - Fraction(1, 2 ** j))) for q in range(NQ)), iv.mpf(0))
              for j in range(t0a, J + 1)}
        parts = dict(SmB=SmB, SmA=SmA, LPa=iv.mpf(0), Fa=iv.mpf(0), LPb=iv.mpf(0), Fb=iv.mpf(0))
        for i, v in A.items():
            for w in v:
                parts['LPa' if w[2] == 'LP' else 'Fa'] += M1[i] * SA[(i, w[0], w[1])]
        for j, v in Bw.items():
            for w in v:
                parts['LPb' if w[2] == 'LP' else 'Fb'] += M2[j] * SB[(j, w[0], w[1])]
        tot = 2 * sum(parts.values(), iv.mpf(0))
        l10 = lambda v: float(L.hi(iv.log(v) / LN10)) if L.hi(v) > 0 else float('-inf')
        lt_m = L.hi(iv.log(tot) / LN10); lt = float(lt_m)
        print(f"RESULT K={K} file={f} bt={bt} t0={t0} t0a={t0a}")
        print("  coverage", cov)
        print("  parts log10 (upper):", {k: round(l10(v), 4) for k, v in parts.items()})
        print(f"  CERTIFIED (referee): log10 N(10^{K}) <= {lt:.6f}  -> rounded up {int(mpmath.ceil(lt_m*100))/100:.2f}", flush=True)
    log("done")

if __name__ == '__main__':
    main()
