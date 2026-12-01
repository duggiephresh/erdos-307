"""Certificate for Theorem R7 (NOTE.md, section 5.9): chi < log2(1.2762) and p_e^+ < a on a cover of [0, 1/2].

Floats only SUGGEST rational parameters; every accepted
inequality is checked in exact Fractions, with explicit floor/ceiling (exact_tools.rd / ru) wherever a log or sqrt is bounded.

Per main-range cell [a0, a1] with an exact rational Model B channel
    rho_0 = diag(1-e01-e02, e01, e02),  rho_+ = (1-e1) vv^T/|v|^2 + e1 ww^T/|w|^2,  rho_- = U rho_+ U,  U = diag(1,1,-1),
    sigma(a) = (1-2a) rho_0 + a (rho_+ + rho_-):
 (A) sigma(a0), sigma(a1) positive definite (exact Sylvester minors); sigma is linear in a, so sigma(a) > 0 on the cell.
 (B) Entropy (Klein/Gibbs) bound, no eigensolver: for an exact rational orthogonal Q (Cayley transform) and exact rational
     t > 0 with sum t = 1,  S(sigma) <= sum_k <q_k|sigma|q_k> * (-log2 t_k)  [diagonal majorisation + Gibbs].
     So chi(a) <= sum_k d_k(a) L_k - (1-2a) S0_lo - 2a Sp_lo, which is LINEAR in a; checked exactly at a0 and a1.
 (C) PGM bound, no square roots: for B > 0, Hermitian Y and any G with G > 0 and G^2 >= B,
         f(A, B) := Tr(A B^{-1/2} A B^{-1/2}) >= 2 Tr(Y A) - Tr(Y G Y G).
     With A = a rho_+, Y = a Y1 and G^2 >= sigma(a0), sigma(a1) (hence >= sigma(a) on the cell):
         f(a rho_+, sigma(a)) >= a^2 c1,  c1 := 2 Tr(Y1 rho_+) - Tr(Y1 G Y1 G),
     and p_e^+ = 2(a - f) < a  <=  a c1 > 1/2  <=  a0 c1 > 1/2 (c1 > 0). All exact rational arithmetic.
Run: nice python3 -I -B certify_c4.py   (writes the accepted cells to cert_c4_ref_cells.txt next to this file)
"""
import os
import sys
import time
from fractions import Fraction as Fr
from math import sqrt, log2, cos, sin, pi

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c4_exact_tools import (rd, ru, log2_iv, eta_lo, eta_hi, sqrt_iv, mmul, madd, mtr, mT, det3, is_pd, cayley, I3)
from c4_linalg import jacobi

# ============================ float helpers (suggestions only) ============================


def fl_states(th):
    e01, e02, e1, al, be, ga, de = th
    v = (cos(al), sin(al) * cos(be), sin(al) * sin(be))
    w = (cos(ga), sin(ga) * cos(de), sin(ga) * sin(de))
    r0 = [[1 - e01 - e02, 0, 0], [0, e01, 0], [0, 0, e02]]
    rp = [[(1 - e1) * v[i] * v[j] + e1 * w[i] * w[j] for j in range(3)] for i in range(3)]
    return r0, rp


def fl_sigma(a, r0, rp):
    s = [[(1 - 2 * a) * r0[i][j] + 2 * a * rp[i][j] for j in range(3)] for i in range(3)]
    s[0][2] = s[2][0] = s[1][2] = s[2][1] = 0.0
    return s


def fl_eta(x):
    return -x * log2(x) if x > 1e-300 else 0.0


def fl_eval(a, th):
    """(chi, p_e^+) for Model B at symmetric composition (1-2a, a, a); closed 2x2(+)1 block algebra."""
    e01, e02, e1 = th[0], th[1], th[2]
    if e01 < 0 or e02 < 0 or e01 + e02 > 1 or e1 < 0 or e1 > 0.5:
        return 10.0, 1.0
    r0, rp = fl_states(th)
    s = fl_sigma(a, r0, rp)
    t, d = s[0][0] + s[1][1], s[0][0] * s[1][1] - s[0][1] ** 2
    if d <= 1e-14 or s[2][2] <= 1e-14:
        return 10.0, 1.0
    disc = sqrt(max(0.0, t * t / 4 - d))
    l1, l2 = t / 2 + disc, t / 2 - disc
    if l2 <= 1e-14:
        return 10.0, 1.0
    S_sig = fl_eta(l1) + fl_eta(l2) + fl_eta(s[2][2])
    S0 = fl_eta(1 - e01 - e02) + fl_eta(e01) + fl_eta(e02)
    m = (rp[0][0] * rp[1][1] - rp[0][1] ** 2) + (rp[0][0] * rp[2][2] - rp[0][2] ** 2) + (rp[1][1] * rp[2][2] - rp[1][2] ** 2)
    mu = 0.5 * (1 + sqrt(max(0.0, 1 - 4 * m)))
    Sp = fl_eta(mu) + fl_eta(1 - mu)
    chi = S_sig - (1 - 2 * a) * S0 - 2 * a * Sp
    sd = sqrt(d)
    den = sd * (sqrt(l1) + sqrt(l2))
    Q = [[(s[1][1] + sd) / den, -s[0][1] / den, 0.0], [-s[0][1] / den, (s[0][0] + sd) / den, 0.0], [0.0, 0.0, s[2][2] ** -0.5]]
    Pm = [[sum(rp[i][k] * Q[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    f = sum(Pm[i][j] * Pm[j][i] for i in range(3) for j in range(3))
    return chi, 2 * (a - a * a * f)


def nelder_mead(fun, x0, step, iters):
    n = len(x0)
    S = [list(x0)] + [[x0[j] + (step[j] if j == i else 0.0) for j in range(n)] for i in range(n)]
    V = [fun(p) for p in S]
    for _ in range(iters):
        o = sorted(range(n + 1), key=V.__getitem__)
        S, V = [S[i] for i in o], [V[i] for i in o]
        c = [sum(S[i][j] for i in range(n)) / n for j in range(n)]
        xr = [2 * c[j] - S[-1][j] for j in range(n)]
        vr = fun(xr)
        if vr < V[0]:
            xe = [3 * c[j] - 2 * S[-1][j] for j in range(n)]
            ve = fun(xe)
            S[-1], V[-1] = (xe, ve) if ve < vr else (xr, vr)
        elif vr < V[-2]:
            S[-1], V[-1] = xr, vr
        else:
            xc = [0.5 * (c[j] + S[-1][j]) for j in range(n)]
            vc = fun(xc)
            if vc < V[-1]:
                S[-1], V[-1] = xc, vc
            else:
                for i in range(1, n + 1):
                    S[i] = [0.5 * (S[0][j] + S[i][j]) for j in range(n)]
                    V[i] = fun(S[i])
    i = min(range(n + 1), key=V.__getitem__)
    return S[i], V[i]


def objective(a0, a1, kappa):
    def fun(th):
        c0, p0 = fl_eval(a0, th)
        c1, p1 = fl_eval(a1, th)
        pen = max(0.0, p0 - a0 * (1 - kappa)) + max(0.0, p1 - a1 * (1 - kappa))
        return max(c0, c1) + 50.0 * pen
    return fun


STEP = [2e-4, 2e-4, 5e-3, 2e-2, 2e-2, 2e-2, 2e-2]


def nm_rounds(fun, x, rounds, iters, scale0=1.0):
    v = None
    for r in range(rounds):
        sc = scale0 * 0.5 ** r
        x, v = nelder_mead(fun, x, [1e-3 * sc + 1e-7, 1e-3 * sc + 1e-7, 3e-2 * sc, .2 * sc, .2 * sc, .2 * sc, .2 * sc], iters)
    return x, v


def global_start(a):
    """Multi-start iterated Nelder-Mead for a good Model B channel at a single a (suggestion only)."""
    import random
    rnd = random.Random(7)
    best = None
    for k in range(40):
        th = [rnd.uniform(0, 0.01), rnd.uniform(0, 0.01), rnd.uniform(0, 0.3),
              rnd.uniform(0, pi / 2), rnd.uniform(0, pi), rnd.uniform(0, pi / 2), rnd.uniform(0, pi)]
        x, v = nm_rounds(objective(a, a, 0.0), th, 8, 800)
        if best is None or v < best[1]:
            best = (x, v)
    return best


# ============================ exact certification ============================

def rat(x, bits):
    return Fr(round(x * (1 << bits)), 1 << bits)


def exact_channel(th):
    e01, e02, e1 = rat(max(th[0], 0.0), 32), rat(max(th[1], 0.0), 32), rat(min(max(th[2], 0.0), 0.5), 32)
    r0f, _ = fl_states(th)
    al, be, ga, de = th[3:]
    vi = [round(x * 2 ** 30) for x in (cos(al), sin(al) * cos(be), sin(al) * sin(be))]
    wi = [round(x * 2 ** 30) for x in (cos(ga), sin(ga) * cos(de), sin(ga) * sin(de))]
    return e01, e02, e1, vi, wi


class Chan:
    def __init__(self, e01, e02, e1, vi, wi):
        assert e01 >= 0 and e02 >= 0 and e01 + e02 <= 1 and 0 <= e1 <= 1
        nv, nw = sum(x * x for x in vi), sum(x * x for x in wi)
        assert nv > 0 and nw > 0
        self.params = (e01, e02, e1, tuple(vi), tuple(wi))
        self.r0 = [[1 - e01 - e02, Fr(0), Fr(0)], [Fr(0), e01, Fr(0)], [Fr(0), Fr(0), e02]]
        self.rp = [[(1 - e1) * Fr(vi[i] * vi[j], nv) + e1 * Fr(wi[i] * wi[j], nw) for j in range(3)] for i in range(3)]
        Um = [[Fr(1), 0, 0], [0, Fr(1), 0], [0, 0, Fr(-1)]]
        self.rm = mmul(mmul(Um, self.rp), Um)
        assert mtr(self.rp) == 1 and mtr(self.r0) == 1
        # S(rho_0) lower bound: diagonal
        self.S0_lo = sum(eta_lo(self.r0[i][i]) for i in range(3))
        # S(rho_+) lower bound from the characteristic polynomial: det = 0 exactly (rank <= 2), trace 1,
        # nonzero eigenvalues are roots of x^2 - x + m, m = sum of principal 2x2 minors.
        assert det3(self.rp) == 0
        rp = self.rp
        m = (rp[0][0] * rp[1][1] - rp[0][1] ** 2) + (rp[0][0] * rp[2][2] - rp[0][2] ** 2) + (rp[1][1] * rp[2][2] - rp[1][2] ** 2)
        assert 0 <= m <= Fr(1, 4)
        if m == 0:
            self.Sp_lo = Fr(0)
        else:
            s_lo, s_hi = sqrt_iv(1 - 4 * m)
            mu_lo, mu_hi = (1 + s_lo) / 2, min(Fr(1), (1 + s_hi) / 2)   # largest eigenvalue mu in [mu_lo, mu_hi], >= 1/2
            # h(mu) = eta(mu) + eta(1-mu) is concave: its minimum over [mu_lo, mu_hi] is at an endpoint
            self.Sp_lo = min(eta_lo(mu_lo) + eta_lo(1 - mu_lo), eta_lo(mu_hi) + eta_lo(1 - mu_hi))

    def sigma(self, a):
        return [[(1 - 2 * a) * self.r0[i][j] + a * (self.rp[i][j] + self.rm[i][j]) for j in range(3)] for i in range(3)]


def float_mat(A):
    return [[float(x) for x in r] for r in A]


def fl_fun_mat(A, fn):
    w, V = jacobi(A)
    return [[sum(V[i][k] * fn(w[k]) * V[j][k] for k in range(3)) for j in range(3)] for i in range(3)], w, V


def rat_sym(A, bits):
    return [[rat(0.5 * (A[i][j] + A[j][i]), bits) for j in range(3)] for i in range(3)]


def klein_suggestion(sig_f):
    """Rational orthogonal Q (Cayley) and rational t>0, sum 1, approximating the eigen-decomposition of sig_f."""
    w, V = jacobi(sig_f)
    import itertools
    best = None
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            M = [[signs[k] * V[i][perm[k]] for k in range(3)] for i in range(3)]
            d = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                 + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
            if d < 0:
                continue
            trc = M[0][0] + M[1][1] + M[2][2]
            if best is None or trc > best[0]:
                best = (trc, M, [w[perm[k]] for k in range(3)])
    _, M, lam = best
    # K = (I - M)(I + M)^{-1}, float, then exact skew rational
    IpM = [[float(i == j) + M[i][j] for j in range(3)] for i in range(3)]
    ImM = [[float(i == j) - M[i][j] for j in range(3)] for i in range(3)]
    inv = float_mat(__import__('c4_exact_tools').inv3([[Fr(x) for x in r] for r in IpM]))
    Kf = [[sum(ImM[i][k] * inv[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    K = [[Fr(0)] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(i + 1, 3):
            K[i][j] = rat(0.5 * (Kf[i][j] - Kf[j][i]), 48)
            K[j][i] = -K[i][j]
    Q = cayley(K)
    tr_ = [max(x, 1e-12) for x in lam]
    tq = [rat(x, 60) for x in tr_]
    tot = sum(tq)
    t = [x / tot for x in tq]
    assert all(x > 0 for x in t) and sum(t) == 1
    return Q, t


def cert_cell(a0, a1, ch, kappa):
    """Exact certification of one cell. Returns (chi_hi, a0*c1) or None."""
    S0, S1 = ch.sigma(a0), ch.sigma(a1)
    if not (is_pd(S0) and is_pd(S1)):
        return None
    am = (a0 + a1) / 2
    Sm = ch.sigma(am)
    Smf = float_mat(Sm)
    # (B) Klein bound, linear in a
    Q, t = klein_suggestion(Smf)
    L = [-log2_iv(tk)[0] for tk in t]             # L_k >= -log2 t_k  (exact dyadic upper bounds)
    Bdiff = madd(ch.rp, ch.rm)
    Bdiff = madd(Bdiff, ch.r0, 1, -2)              # sigma(a) = r0 + a * Bdiff

    def chi_hi(a):
        Sa = madd(ch.r0, Bdiff, 1, a)
        tot = Fr(0)
        for k in range(3):
            q = [Q[i][k] for i in range(3)]
            dk = sum(q[i] * Sa[i][j] * q[j] for i in range(3) for j in range(3))
            assert dk >= 0
            tot += dk * L[k]
        return tot - (1 - 2 * a) * ch.S0_lo - 2 * a * ch.Sp_lo
    chi = max(chi_hi(a0), chi_hi(a1))
    # (C) PGM bound, on m equal sub-pieces of the cell (same channel), each with its own G and Y1
    rpf = float_mat(ch.rp)
    c = 2.0 / min(2 * float(a0), 1 - 2 * float(a1))
    m = max(1, int(1.5 * c * float(a1 - a0) / kappa) + 1)
    if m > 300:
        return None
    worst_pgm = None
    for p in range(m):
        b0, b1 = a0 + (a1 - a0) * p / m, a0 + (a1 - a0) * (p + 1) / m
        Sb0, Sb1 = ch.sigma(b0), ch.sigma(b1)
        if not (is_pd(Sb0) and is_pd(Sb1)):
            return None
        Sbf = float_mat(ch.sigma((b0 + b1) / 2))
        lam = 1.0 + c * float(b1 - b0) / 2 * 1.0001 + 1e-12
        for _ in range(8):
            Gf, _, _ = fl_fun_mat([[lam * x for x in r] for r in Sbf], sqrt)
            G = rat_sym(Gf, 56)
            G2 = mmul(G, G)
            if is_pd(G) and is_pd(madd(G2, Sb0, 1, -1)) and is_pd(madd(G2, Sb1, 1, -1)):
                break
            lam = 1 + 2 * (lam - 1)
        else:
            return None
        Gi, _, _ = fl_fun_mat(float_mat(G), lambda x: 1.0 / x)
        Y1f = [[sum(Gi[i][k] * rpf[k][l] * Gi[l][j] for k in range(3) for l in range(3)) for j in range(3)] for i in range(3)]
        Y1 = rat_sym(Y1f, 48)
        c1 = 2 * mtr(mmul(Y1, ch.rp)) - mtr(mmul(mmul(Y1, G), mmul(Y1, G)))
        if not (c1 > 0 and b0 * c1 > Fr(1, 2)):
            return None
        if worst_pgm is None or b0 * c1 < worst_pgm:
            worst_pgm = b0 * c1
    return chi, worst_pgm


def main():
    t_start = time.time()
    T_lo = log2_iv(Fr(12762, 10000))[0]
    print(f"target: log2(1.2762) >= T_lo = {float(T_lo):.15f}")
    log = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cert_c4_ref_cells.txt"), "w")
    cells = []

    # ---- left tail [0, 1/100]: rate <= 2 h(1/100) (h increasing on [0, 1/2])
    left = 2 * (eta_hi(Fr(1, 100)) + eta_hi(Fr(99, 100)))
    assert left < T_lo
    cells.append((Fr(0), Fr(1, 100), "binomial", left))
    print(f"[0, 1/100]: 2h(1/100) <= {float(left):.10f} < T_lo  PASS")

    # ---- right tail [48/100, 1/2]: pure channel rho_0 = e0, psi_pm = (0, u, +-v), <psi_+|psi_-> = z = 99/100.
    # sigma(a) = diag(1-2a, a(1+z), a(1-z)). eta increasing on [0, 1/e], decreasing on [1/e, 1]; 0.04 < 0.36 < 0.37 < 0.9552.
    z = Fr(99, 100)
    assert Fr(4, 100) < Fr(36, 100) and Fr(48, 100) * (1 + z) > Fr(37, 100)   # 1/e in (0.36, 0.37)
    right = eta_hi(Fr(4, 100)) + eta_hi(Fr(48, 100) * (1 + z)) + eta_hi(Fr(50, 100) * (1 - z))
    assert right < T_lo
    # p_e^+ = a (1 - sqrt(1 - z^2)) < a  since z < 1 (proved in NOTE.md, section 5.9); certify 1 - z^2 > 0 exactly:
    assert 1 - z * z > 0
    cells.append((Fr(48, 100), Fr(1, 2), "pure z=99/100", right))
    print(f"[48/100, 1/2]: S(sigma) <= {float(right):.10f} < T_lo; p_e^+ = a(1-sqrt(1-z^2)) < a  PASS")

    # ---- main range [1/100, 48/100]: Model B cells
    print("finding a starting channel at a = 0.155 ...", flush=True)
    th0, v0 = global_start(0.155)
    print(f"  start chi(0.155) ~ {v0:.9f}, th = {[round(x, 6) for x in th0]}", flush=True)
    # continuation table on a coarse grid, both directions from 0.155
    grid = [Fr(1, 100) + Fr(i, 1000) for i in range(471)]   # 0.010 .. 0.480
    table = {}
    i0 = 145
    th = th0
    for idx in list(range(i0, 471)) + list(range(i0 - 1, -1, -1)):
        if idx == i0 - 1:
            th = table[i0]
        a = float(grid[idx])
        th, _ = nm_rounds(objective(a, a, 0.0), th, 4, 400, 0.1)
        table[idx] = th
    print(f"  table built ({time.time() - t_start:.0f}s)", flush=True)

    T_f = float(T_lo)
    stack = [(grid[i], grid[i + 1]) for i in range(470)][::-1]
    main_cells = []
    worst = (Fr(0), None)
    attempts = 0
    while stack:
        a0, a1 = stack.pop()
        attempts += 1
        idx = min(469, int((float(a0) - 0.01) * 1000))
        ok = None
        thc = table[idx]
        for kappa in (1e-2, 1e-3, 1e-4, 2e-5, 4e-6):
            thc, _ = nm_rounds(objective(float(a0), float(a1), kappa), thc, 3, 200, 0.05)
            ch = Chan(*exact_channel(thc))
            c0f, _ = fl_eval(float(a0), thc)
            c1f, _ = fl_eval(float(a1), thc)
            if max(c0f, c1f) > T_f - 1e-8:
                continue
            res = cert_cell(a0, a1, ch, kappa)
            if res is not None and res[0] < T_lo:
                ok = (ch, res)
                break
        if ok is None:
            assert a1 - a0 > Fr(1, 10 ** 8), f"cannot certify near {float(a0)}"
            mid = (a0 + a1) / 2
            stack.append((mid, a1))
            stack.append((a0, mid))
            continue
        ch, (chi, pgm) = ok
        main_cells.append((a0, a1, ch.params, chi, pgm))
        log.write(f"{a0} {a1} chi_hi={float(chi):.12f} a0*c1={float(pgm):.9f} params={ch.params}\n")
        if chi > worst[0]:
            worst = (chi, (a0, a1))
    log.close()
    for (a0, a1, p, chi, pgm) in main_cells:
        cells.append((a0, a1, "modelB", chi))

    # ---- exact coverage check: sorted, contiguous, from 0 to 1/2
    cells.sort(key=lambda c: c[0])
    assert cells[0][0] == 0 and cells[-1][1] == Fr(1, 2)
    for c, d in zip(cells, cells[1:]):
        assert c[1] == d[0], (c[:2], d[:2])
        assert c[0] < c[1]
    assert all(c[3] < T_lo for c in cells)
    print(f"[1/100, 48/100]: {len(main_cells)} Model B cells ({attempts} attempts); every cell: sigma > 0, a0*c1 > 1/2"
          f" (so p_e^+ < a), chi_hi < T_lo")
    print(f"  worst chi_hi = {float(worst[0]):.12f} on [{worst[1][0]}, {worst[1][1]}] = "
          f"[{float(worst[1][0]):.7f}, {float(worst[1][1]):.7f}]; margin T_lo - chi_hi = {float(T_lo - worst[0]):.3e}")
    print(f"  min a0*c1 - 1/2 over cells = {float(min(c[4] for c in main_cells) - Fr(1, 2)):.3e}")
    print(f"COVER: {len(cells)} cells, contiguous exact rationals from 0 to 1/2  PASS")
    print(f"CERTIFIED: limsup (1/N) log2 S(y) <= {float(worst[0]):.10f} < log2(1.2762);  time {time.time() - t_start:.0f}s")


if __name__ == "__main__":
    main()
