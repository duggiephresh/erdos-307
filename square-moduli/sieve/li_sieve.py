"""Own numerical check of Li (arXiv:2505.23779v2) Sec. 3 losses (4),(7),(9).
Regions transcribed from Li, arXiv:2505.23779v2, Sec. 3.  RQMC (scrambled Sobol, R replicates)
with nested uniform transforms; error = std over replicates / sqrt(R).
Readings of 'can be partitioned into (m,n) in II' for k>=3 explicit variables:
  literal : split ALL explicit variables into two groups m,n and test II(m,n),
            i.e. some nonempty subset sum in L, or the total in L u U.
  generous: some nonempty subset of explicit variables has sum in L u U.
'partitioned into (m,n) in I' : split all explicit variables into (m,n) in I
  (any subset S, incl. empty, as m; complement as n).
"""
import sys, itertools, json, warnings, os
warnings.filterwarnings('ignore')  # spurious Accelerate matmul FP warnings
import numpy as np
from scipy.stats import qmc
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from buchstab import omega, omega0, omega1, omega_max
VP = float(os.environ.get('LI_VP', 1 / 1400)); SG = float(os.environ.get('LI_SG', 1 / 20.31))
EPS = float(os.environ.get('LI_EPS', '0'))   # epsilon/eta/delta, all set equal; pessimistic direction
a = SG - 2 * VP - (EPS if os.environ.get('LI_ASHIFT') else 0.0)  # Merikoski Z = X^(s-2w-delta)
Llo, Lhi = 0.5 - SG, 0.5 - 2 * VP - EPS      # Type II range shrinks
Ulo, Uhi = 0.5 + 2 * VP + EPS, 0.5 + SG
UlI = 0.5 + 2 * VP                            # Lemma 2.1 bound (eps only helps; not used)
bI = 1 / 8 + SG / 2 - 5 * VP / 2 - EPS        # Lemma 2.2 V bound shrinks by eta

_masks = {}
def masks(k):
    if k not in _masks:
        M = np.array([[(s >> i) & 1 for s in range(1, 2 ** k)] for i in range(k)], float)
        _masks[k] = M
    return _masks[k]

def inL(x): return (x >= Llo) & (x <= Lhi)
def inU(x): return (x >= Ulo) & (x <= Uhi)

def II(vs, reading):
    V = np.stack(vs, axis=1); k = V.shape[1]
    S = V @ masks(k); tot = V.sum(1)
    if reading == 'generous':
        return np.any(inL(S) | inU(S), axis=1)
    elif reading == 'literal':
        return np.any(inL(S), axis=1) | inU(tot)
    raise ValueError

def Ipart(vs):
    V = np.stack(vs, axis=1); k = V.shape[1]
    S = V @ masks(k); tot = V.sum(1)
    S = np.concatenate([np.zeros((len(tot), 1)), S], axis=1)
    return (tot <= UlI) | np.any((S <= Llo) & ((tot[:, None] - S) < bI), axis=1)

def Iord(m, n): return (m + n <= UlI) | ((m <= Llo) & (n < bI))

def U(u, lo, hi):
    """map u in [0,1) to [lo,hi); returns value and length (0 if empty)."""
    ln = np.maximum(hi - lo, 0.0)
    return lo + u * ln, ln

def base(u):
    t1, w1 = U(u[:, 0], a, 0.5)
    t2, w2 = U(u[:, 1], a, np.minimum(t1, (1 - t1) / 2))
    return t1, t2, w1 * w2

def classify(t1, t2, reading):
    # 2-variable II does not depend on reading (t_i<1/2 cannot lie in U)
    ii = II([t1, t2], 'generous')
    A = ~ii & Ipart([t1, t2, t2])
    B = ~ii & ~A & Iord(t1, t2) & Iord(1 - t1 - t2, t2)
    C = ~ii & ~A & ~B
    return ii, A, B, C

# ---------------- integrands -----------------
def f_C1(u, R, W):
    t1, t2, w = base(u)
    _, _, _, C = classify(t1, t2, R)
    return np.where(C, w * W((1 - t1 - t2) / t2) / (t1 * t2 ** 2), 0.0)

def f_C2(u, R, W):
    t1, t2, w = base(u)
    _, _, _, C = classify(t1, t2, R)
    t3, w3 = U(u[:, 2], t2, (1 - t1 - t2) / 2)
    ok = C & (w3 > 0) & II([t1, t2, t3], R)
    return np.where(ok, w * w3 * W((1 - t1 - t2 - t3) / t3) / (t1 * t2 * t3 ** 2), 0.0)

def f_C4(u, R, W):
    t1, t2, w = base(u)
    _, _, _, C = classify(t1, t2, R)
    t3, w3 = U(u[:, 2], t2, (1 - t1 - t2) / 2)
    t4, w4 = U(u[:, 3], t3, (1 - t1 - t2 - t3) / 2)
    ok = C & (w3 > 0) & (w4 > 0) & ~II([t1, t2, t3], R) & II([t1, t2, t3, t4], R)
    s = t1 + t2 + t3 + t4
    return np.where(ok, w * w3 * w4 * W((1 - s) / t4) / (t1 * t2 * t3 * t4 ** 2), 0.0)

def _A_head(u, R):
    t1, t2, w = base(u)
    _, A, _, _ = classify(t1, t2, R)
    t3, w3 = U(u[:, 2], a, np.minimum(t2, (1 - t1 - t2) / 2))
    t4, w4 = U(u[:, 3], a, np.minimum(t3, (1 - t1 - t2 - t3) / 2))
    ok = A & (w3 > 0) & (w4 > 0) & ~II([t1, t2, t3], R) & ~II([t1, t2, t3, t4], R)
    I5 = Ipart([t1, t2, t3, t4, t4])
    return t1, t2, t3, t4, w * w3 * w4, ok, I5

def f_A51(u, R, W1=omega1):
    t1, t2, t3, t4, w, ok, I5 = _A_head(u, R)
    ok = ok & ~I5; s = t1 + t2 + t3 + t4
    return np.where(ok, w * W1((1 - s) / t4) / (t1 * t2 * t3 * t4 ** 2), 0.0)

def f_A52(u, R, W0=omega0):
    t1, t2, t3, t4, w, ok, I5 = _A_head(u, R)
    s4 = t1 + t2 + t3 + t4
    t5, w5 = U(u[:, 4], t4, (1 - s4) / 2)
    ok = ok & ~I5 & (w5 > 0) & II([t1, t2, t3, t4, t5], R)
    return np.where(ok, w * w5 * W0((1 - s4 - t5) / t5) / (t1 * t2 * t3 * t4 * t5 ** 2), 0.0)

def _A_mid(u, R):
    t1, t2, t3, t4, w, ok, I5 = _A_head(u, R)
    s4 = t1 + t2 + t3 + t4
    t5, w5 = U(u[:, 4], a, np.minimum(t4, (1 - s4) / 2))
    t6, w6 = U(u[:, 5], a, np.minimum(t5, (1 - s4 - t5) / 2))
    ok = ok & I5 & (w5 > 0) & (w6 > 0) & ~II([t1, t2, t3, t4, t5], R) \
        & ~II([t1, t2, t3, t4, t5, t6], R)
    I7 = Ipart([t1, t2, t3, t4, t5, t6, t6])
    return (t1, t2, t3, t4, t5, t6), w * w5 * w6, ok, I7

def f_A53(u, R, W1=omega1):
    t, w, ok, I7 = _A_mid(u, R)
    s = sum(t); ok = ok & ~I7
    return np.where(ok, w * W1((1 - s) / t[5]) / (np.prod(t[:5], axis=0) * t[5] ** 2), 0.0)

def f_A54(u, R, Wm=omega_max, typo='printed'):
    t, w, ok, I7 = _A_mid(u, R)
    t1, t2, t3, t4, t5, t6 = t
    s6 = sum(t)
    cap7 = t5 if typo == 'printed' else t6
    t7, w7 = U(u[:, 6], a, np.minimum(cap7, (1 - s6) / 2))
    cap8 = t5 if typo == 'printed' else t7
    t8, w8 = U(u[:, 7], a, np.minimum(cap8, (1 - s6 - t7) / 2))
    ok = ok & I7 & (w7 > 0) & (w8 > 0) & ~II([*t, t7], R) & ~II([*t, t7, t8], R)
    s = s6 + t7 + t8
    return np.where(ok, w * w7 * w8 * Wm((1 - s) / t8) /
                    (np.prod(np.stack(t), axis=0) * t7 * t8 ** 2), 0.0)

def _b_box(n=1601, pad=None):
    """Bounding box of region B computed from the current parameters (the original
    hard-coded (0.400,0.452,0.098,0.149) was fitted to Li's sigma, varpi)."""
    g = np.linspace(a, 0.5, n); h = g[1] - g[0]
    T1, T2 = np.meshgrid(g, g, indexing='ij'); T1 = T1.ravel(); T2 = T2.ravel()
    ok = T2 < np.minimum(T1, (1 - T1) / 2)
    _, _, Bm, _ = classify(T1[ok], T2[ok], 'generous')
    if not Bm.any():
        return None
    t1, t2 = T1[ok][Bm], T2[ok][Bm]; p = 3 * h if pad is None else pad
    return (max(a, t1.min() - p), min(0.5, t1.max() + p), max(a, t2.min() - p), t2.max() + p)
B_BOX = None
def base_box(u, box):
    t1 = box[0] + u[:, 0] * (box[1] - box[0])
    t2 = box[2] + u[:, 1] * (box[3] - box[2])
    ok = (t1 >= a) & (t1 < 0.5) & (t2 >= a) & (t2 < np.minimum(t1, (1 - t1) / 2))
    return t1, t2, np.where(ok, (box[1] - box[0]) * (box[3] - box[2]), 0.0)

def _B_head(u, R):
    global B_BOX
    if B_BOX is None:
        B_BOX = _b_box() or (a, a, a, a)
    t1, t2, w = base_box(u, B_BOX)
    _, _, B, _ = classify(t1, t2, R)
    t3, w3 = U(u[:, 2], a, np.minimum(t2, (1 - t1 - t2) / 2))
    t4, w4 = U(u[:, 3], a, t1 / 2)
    beta = 1 - t1 - t2 - t3
    ok = B & (w3 > 0) & (w4 > 0) & ~II([t1, t2, t3], R) & ~II([beta, t2, t3, t4], R)
    I5 = Ipart([beta, t2, t3, t4, t4])
    return t1, t2, t3, t4, beta, w * w3 * w4, ok, I5

def f_B51(u, R, W1=omega1, Wb=omega1):
    t1, t2, t3, t4, beta, w, ok, I5 = _B_head(u, R)
    ok = ok & ~I5
    return np.where(ok, w * W1((t1 - t4) / t4) * Wb(beta / t3) / (t2 * t3 ** 2 * t4 ** 2), 0.0)

def f_B52(u, R, W0=omega0, Wb=omega0):
    t1, t2, t3, t4, beta, w, ok, I5 = _B_head(u, R)
    t5, w5 = U(u[:, 4], t4, (t1 - t4) / 2)
    ok = ok & ~I5 & (w5 > 0) & II([beta, t2, t3, t4, t5], R)
    return np.where(ok, w * w5 * W0((t1 - t4 - t5) / t5) * Wb(beta / t3) /
                    (t2 * t3 ** 2 * t4 * t5 ** 2), 0.0)

def f_B53(u, R, W1=omega1, Wb=omega1):
    t1, t2, t3, t4, beta, w, ok, I5 = _B_head(u, R)
    t5, w5 = U(u[:, 4], a, np.minimum(t4, (t1 - t4) / 2))
    t6, w6 = U(u[:, 5], a, np.minimum(t5, (t1 - t4 - t5) / 2))
    ok = ok & I5 & (w5 > 0) & (w6 > 0) & ~II([beta, t2, t3, t4, t5], R) \
        & ~II([beta, t2, t3, t4, t5, t6], R)
    return np.where(ok, w * w5 * w6 * W1((t1 - t4 - t5 - t6) / t6) * Wb(beta / t3) /
                    (t2 * t3 ** 2 * t4 * t5 * t6 ** 2), 0.0)

# --------------- RQMC driver -----------------
def rqmc(f, d, m=18, NREP=16, seed=1, chunk=2 ** 16, **kw):
    ests = []
    for r in range(NREP):
        eng = qmc.Sobol(d, scramble=True, seed=seed * 1000 + r)
        tot = 0.0; n = 2 ** m
        for _ in range(n // chunk if n >= chunk else 1):
            u = eng.random(min(chunk, n))
            tot += f(u, **kw).sum()
        ests.append(tot / n)
    ests = np.array(ests)
    return ests.mean(), ests.std(ddof=1) / np.sqrt(NREP)

if __name__ == "__main__":
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    res = {}
    def run(name, f, d, mm=m, **kw):
        v, e = rqmc(f, d, m=mm, **kw)
        res[name] = (v, e)
        print("%-28s %.7f +- %.7f" % (name, v, e), flush=True)
    for Rd in ['generous', 'literal']:
        print("== reading:", Rd)
        run(Rd + ' C1', f_C1, 2, mm=m + 4, R=Rd, W=omega)
        run(Rd + ' C2', f_C2, 3, mm=m + 2, R=Rd, W=omega)
        run(Rd + ' C4', f_C4, 4, mm=m + 2, R=Rd, W=omega)
        run(Rd + ' A51', f_A51, 4, R=Rd)
        run(Rd + ' A52', f_A52, 5, R=Rd)
        run(Rd + ' A53', f_A53, 6, R=Rd)
        run(Rd + ' A54print', f_A54, 8, R=Rd, typo='printed')
        run(Rd + ' A54corr', f_A54, 8, R=Rd, typo='corrected')
        run(Rd + ' B51', f_B51, 4, R=Rd)
        run(Rd + ' B52', f_B52, 5, R=Rd)
        run(Rd + ' B53', f_B53, 6, R=Rd)
    json.dump(res, open(sys.argv[2] if len(sys.argv) > 2 else '/dev/null', 'w'), indent=1)
