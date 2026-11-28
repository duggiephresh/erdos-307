"""Independent evaluation of Theorem E' (EFFECTIVE.md section 6) at the production parameters.
- M1, M2, SmB, SmA: lemS_ref.RefSmooth (independent Lemma S code, outward margins).
- S_bound: exact integer prefix sums (int64, ceil-rounded at scale 2^61) + mpmath interval arithmetic.
- X: exact rational (Fraction).  Windows D1, D2: the production formula (a free choice), then all coverage
  tests W1/W2/W3 are EXACT integer/rational comparisons.
- Final sum: mpmath interval arithmetic; reported number = upper end, rounded up.
usage: python indep_eval.py K t0 t0a th ph ca cb [divisor]"""
import math, sys, time
from fractions import Fraction
import numpy as np
import mpmath
from mpmath import iv, mpf
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'two-cycles'))
from lemS_ref import RefSmooth, primes

iv.prec = 120
mpmath.mp.prec = 4000
L2 = math.log(2); L10 = math.log(10)
H = 0.02
LAMS = [0.0, 3.0, 8.0, 15.0, 30.0]
NS = 1 << 24
SC = 61
import os
FALLBACK = os.environ.get("FALLBACK") == "1"

# ---------- exact data for f(d) = mu^2(d)/(d phi(d)) ----------
def build():
    n = NS
    phi = np.arange(n + 1, dtype=np.int64)
    sq = np.ones(n + 1, dtype=bool); sq[0] = False
    for p in primes(n).tolist():
        phi[p::p] -= phi[p::p] // p
        if p * p <= n:
            sq[p * p::p * p] = False
    d = np.arange(n + 1, dtype=np.int64)
    den = d * phi                      # exact, < 2^53
    assert den[-1] < 2 ** 53
    f = np.zeros(n + 1)
    f[1:] = 1.0 / den[1:].astype(float)          # correctly rounded: rel err <= 2^-53
    g = np.where(sq, np.ceil(f * 2.0 ** SC * (1 + 2.0 ** -50)), 0).astype(np.int64)   # g >= 2^61 f exactly
    CS = np.cumsum(g)                  # exact int64
    assert CS[-1] < 2 ** 63 - 1
    CQ = np.cumsum(sq.astype(np.int64))
    return CS, CQ
CS, CQ = build()

C1 = iv.mpf('1.9437')
def T_tail(A):   # Lemma B.2, interval
    A = iv.mpf(A)
    return C1 / A + iv.mpf('2.3') * (iv.log(A) + 1) / A ** 2 + iv.mpf('1.645') * iv.sqrt(2) * (iv.mpf(2) / 3 * A ** iv.mpf(-1.5) + A ** iv.mpf(-2.5))

def check_C1():
    # prod_p (1 + 1/(p(p-1))) over p <= 1e7 in interval arithmetic would be slow; use exact-ish:
    # log of product <= fsum(log1p) * (1+1e-12) + 1/(1e7-1) (tail sum_{p>1e7} 1/(p(p-1)) < 1/(1e7-1))
    P = primes(10 ** 7).astype(float)
    s = math.fsum(np.log1p(1.0 / (P * (P - 1))).tolist()) * (1 + 1e-12) + 1e-15 * len(P) + 1.0 / (10 ** 7 - 1)
    assert math.exp(s) * (1 + 1e-15) < 1.9437, math.exp(s)
    return math.exp(s)

def floor_sqrt2P_e2(i):
    """exact floor(sqrt(2^(i+1)) / e^2) (high precision, verified by integer check)."""
    v = int(mpmath.floor(mpmath.sqrt(mpmath.mpf(2) ** (i + 1)) / mpmath.e ** 2))
    # verify: v^2 e^4 <= 2^(i+1) < (v+1)^2 e^4
    e4 = mpmath.e ** 4
    assert v * v * e4 <= mpmath.mpf(2) ** (i + 1) < (v + 1) ** 2 * e4
    return v

def S_bound(i, D1, D2):
    """interval upper bound (returns mpf upper end) of Lemma B's S(P;D1,D2), P = 2^i."""
    P = iv.mpf(2) ** i
    Pint = 2 ** i
    if D2 <= D1:
        return mpf(0)
    if FALLBACK:   # no Brun-Titchmarsh: D1 Lemma 4.1 style, integers in a class, squarefree d only
        nsq = int(CQ[D2] - CQ[D1]) if D2 <= NS else D2 - D1
        return min((P / iv.mpf(D1) + nsq).b, mpf(Pint))
    dstar = min(D2, floor_sqrt2P_e2(i))
    tot = iv.mpf(0)
    if dstar > D1:
        a = D1
        while a < dstar:
            if a < NS:
                b = min(dstar, max(a + 1, 2 * a), NS)
                blk = iv.mpf(int(CS[b] - CS[a])) / iv.mpf(2) ** SC
            else:
                b = min(dstar, 4 * a)
                blk = T_tail(a)
            tot += 4 * P / iv.log(2 * P / iv.mpf(b) ** 2) * blk
            a = b
        lo = dstar
    else:
        lo = D1
    if D2 > lo:
        nsq = int(CQ[D2] - CQ[lo]) if D2 <= NS else D2 - lo
        tot += P / iv.mpf(max(lo, 1)) + nsq
    up = tot.b
    return min(up, mpf(Pint))

def run(K, t0, t0a, th, ph, ca, cb, divisor="loose"):
    T0 = time.time()
    x = 10 ** K
    lnx = K * L10
    # ---- X exact: sum of 1/p_i over the largest primorial <= x
    Xf = Fraction(0); prod = 1
    for p in primes(10 ** 4).tolist():
        if prod * p > x:
            break
        prod *= p; Xf += Fraction(1, p)
    Xup = float(Xf) * (1 + 1e-15); lnX = math.log(Xup)
    I = int(math.floor(lnx / L2)); J = int(math.floor((lnx + lnX) / L2))
    assert 2 ** I <= x < 2 ** (I + 1)
    assert 2 ** J <= Xf * x < 2 ** (J + 1)
    lams = np.array(LAMS)
    sgF = [1 + (Xf - 1) * Fraction(q, 8) for q in range(9)]
    sg_up = [float(s) * (1 + 1e-15) for s in sgF]
    inv_lo = [float(Fraction(1) / s) * (1 - 1e-15) for s in sgF]
    # ---- y-grid exactly as the production run (a choice; any y >= 2P is valid)
    tmin = max(8, int(0.25 * math.sqrt(2 * lnx * math.log(lnx)) / L2))
    step = max(1, (J - tmin) // 90)
    ygrid = list(range(tmin + 1, J + 2 + step, step))
    M1 = {}; M2 = {}
    for s in ygrid:
        lo_i = max(tmin, s - step)
        need = [i for i in range(lo_i, s) if (t0 <= i <= I) or (t0a <= i <= J)]
        if not need:
            continue
        vmax = lnx + lnX - min(need) * L2 + 4 * H
        Sm = RefSmooth(s * L2, LAMS, max(vmax, 1.0), H, divisor=divisor)
        for i in need:
            assert s >= i + 1
            if t0 <= i <= I:
                thr = 1 - 2.0 ** -i
                M1[i] = float(np.min(Sm.lnF(lnx - i * L2 + 1e-12) - lams * thr * (1 - 1e-15)))
            if t0a <= i <= J:
                acc = []
                for q in range(8):
                    lt = lnx + math.log(sg_up[q + 1]) - i * L2 + 1e-12
                    thr = max(0.0, inv_lo[q + 1] - 2.0 ** -i)
                    acc.append(float(np.min(Sm.lnF(lt) - lams * thr)))
                M2[i] = acc
    print(f"  M tables {time.time()-T0:.0f}s", flush=True)
    SmB_t = RefSmooth(t0 * L2, LAMS, lnx + lnX + 4 * H, H, divisor=divisor)
    SmB = float(np.min(SmB_t.lnF(lnx + 1e-12) - lams * (1 - 1e-15)))
    SmA_t = RefSmooth(t0a * L2, LAMS, lnx + lnX + 4 * H, H, divisor=divisor)
    SmA = [float(np.min(SmA_t.lnF(lnx + math.log(sg_up[q + 1]) + 1e-12) - lams * inv_lo[q + 1])) for q in range(8)]
    print(f"  smooth terms {time.time()-T0:.0f}s", flush=True)
    # ---- windows (the production formula; the choice need not be reproduced exactly, only verified)
    win = {}
    for i in range(min(t0, t0a), J + 1):
        lnP = i * L2
        D1 = max(1, math.floor(math.exp(min(th * lnP + ca, lnP - 1))))
        lT = max(L2, ph * lnP + cb)
        D2 = math.floor(D1 * math.exp(lT))
        assert D1 * mpmath.e <= mpmath.mpf(2) ** i      # D1 <= 2^i / e, exactly
        assert D2 > D1
        win[i] = (D1, D2)
    # ---- exact coverage
    def kmax(T, bound):   # max k >= 0 with T^k < bound  (T, bound Fractions)
        k = 0; Tk = Fraction(1)
        while Tk * T < bound:
            Tk *= T; k += 1
        return k
    Ta = {i: Fraction(win[i][1], win[i][0]) for i in win}
    ka = {i: kmax(Ta[i], Xf * x) for i in win}
    kb = {j: kmax(Ta[j], Fraction(x)) for j in win}
    unc = []; cnt = {'W1': 0, 'W2': 0, 'W3': 0}
    for i in range(t0, I + 1):
        D1i, D2i = win[i]
        for j in range(t0a, J + 1):
            D1j, D2j = win[j]
            if 2 ** (j + 1) * D1i <= D2i:
                cnt['W1'] += 1; continue
            if 2 ** (i + 1) * D1j <= D2j and Xf * D1j <= 2 ** j:
                cnt['W2'] += 1; continue
            if Xf * ka[i] / Ta[i] + Fraction(kb[j]) / Ta[j] <= Fraction(1, D1i * D1j):
                cnt['W3'] += 1; continue
            unc.append((i, j))
    print(f"  coverage {time.time()-T0:.0f}s: {cnt}, uncovered {len(unc)}", flush=True)
    # ---- sums in interval arithmetic
    terms = {}
    terms['SmB'] = iv.exp(iv.mpf(SmB))
    terms['SmA'] = sum((iv.exp(iv.mpf(a)) for a in SmA), iv.mpf(0))
    c1 = iv.mpf(0); c2 = iv.mpf(0); peak1 = (None, -1e9); peak2 = (None, -1e9)
    for i in range(t0, I + 1):
        S = S_bound(i, *win[i])
        if S > 0:
            v = iv.exp(iv.mpf(M1[i])) * iv.mpf(S); c1 += v
            lv = float(mpmath.log10(v.b))
            if lv > peak1[1]: peak1 = (i, lv)
    for j in range(t0a, J + 1):
        S = S_bound(j, *win[j])
        if S > 0:
            v = sum((iv.exp(iv.mpf(a)) for a in M2[j]), iv.mpf(0)) * iv.mpf(S); c2 += v
            lv = float(mpmath.log10(v.b))
            if lv > peak2[1]: peak2 = (j, lv)
    terms['C1'] = c1; terms['C2'] = c2
    # ---- patches: D1 Theorem 2 windows (Delta, 2 X K Delta^3], (Delta, 2 K Delta^3], K >= max(1, log(Xx)/log(2 Delta^2))
    patch = iv.mpf(0)
    lnXx_up = mpmath.mpf(iv.log(iv.mpf(Xf.numerator) / Xf.denominator * iv.mpf(10) ** K).b)
    for (i, j) in unc:
        best = None
        for lD in np.linspace(0, min(i, j) * L2 / 3, 25):
            Dl = max(1, math.floor(math.exp(lD)))
            assert Dl < 2 ** i
            Kup = max(mpf(1), mpmath.mpf((iv.mpf(lnXx_up) / iv.log(iv.mpf(2 * Dl * Dl))).b)) if Dl > 1 else None
            if Kup is None:
                continue          # 2*Delta^2 = 2: K = log(Xx)/log 2; allowed but never useful; skip
            Da = int(mpmath.ceil(2 * mpmath.mpf(Xup) * Kup * Dl ** 3)) + 1
            Db = int(mpmath.ceil(2 * Kup * Dl ** 3)) + 1
            v = iv.exp(iv.mpf(M1[i])) * iv.mpf(S_bound(i, Dl, Da)) + \
                sum((iv.exp(iv.mpf(a)) for a in M2[j]), iv.mpf(0)) * iv.mpf(S_bound(j, Dl, Db))
            if best is None or v.b < best.b:
                best = v
        patch += best
    terms['patch'] = patch
    total = 2 * (terms['SmB'] + terms['SmA'] + c1 + c2 + patch)
    res = {k: (float(mpmath.log10(v.b)) if v.b > 0 else float('-inf')) for k, v in terms.items()}
    res['total'] = float(mpmath.log10(total.b))
    res['unc'] = len(unc); res['X'] = float(Xf); res['peaks'] = (peak1, peak2); res['secs'] = time.time() - T0
    return res

if __name__ == "__main__":
    print("C1 check: prod <", check_C1())
    a = sys.argv[1:]
    K = int(a[0]); t0, t0a = int(a[1]), int(a[2]); th, ph, ca, cb = map(float, a[3:7])
    div = a[7] if len(a) > 7 else "loose"
    r = run(K, t0, t0a, th, ph, ca, cb, div)
    print(f"x=10^{K} params t0={t0} t0a={t0a} th={th} ph={ph} ca={ca} cb={cb} divisor={div}")
    print("  X =", r['X'])
    for k in ('SmB', 'SmA', 'C1', 'C2', 'patch'):
        print(f"  log10 {k:4s} <= {r[k]:.4f}")
    print(f"  uncovered pairs: {r['unc']}   peaks (i,log10): {r['peaks']}")
    print(f"  LOG10 BOUND ON N(x) <= {r['total']:.6f}   (outward: {math.ceil(r['total']*100)/100:.2f})   [{r['secs']:.0f}s]")
