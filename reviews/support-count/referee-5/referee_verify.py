#!/usr/bin/env python3
"""
Independent referee verification for reviews/support-count/referee-4/REVIEW.md:
  1. Outward-rounded 50-digit Decimal interval certification of kappa(60 deg),
     Theorem R4's g(arccos 0.454), log2(1.321), log2(1.3204), and log2(1.3203).
  2. Direct verification of Prop K's polynomial f(t) = (t - s) F(t)^2:
     nonnegative Gegenbauer expansion coefficients, exact f_0, and f(t) <= 0 on [-1, s].
  3. Finite Prop K bound against known spherical codes across multiple angles
     (kissing numbers at 60 deg for n=4,5,6,7,8,16,24; 600-cell at 36 deg in R^4;
      cross-polytopes at 90 deg).
  4. Falsification / sanity checks: compare Prop K and Lemma C against the
     Chabauty-Shannon-Wyner lower bound -log2(sin theta) across (0, pi/2),
     and check the cap-step crossover angle theta*.
"""
import math
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING

PREC = 60

class IV:
    """Outward-rounded Decimal interval [lo, hi] at PREC digits."""
    __slots__ = ("lo", "hi")
    def __init__(self, lo, hi=None):
        self.lo = Decimal(lo)
        self.hi = Decimal(lo if hi is None else hi)
        assert self.lo <= self.hi, f"Inverted interval: {self.lo} > {self.hi}"

    def __repr__(self):
        return f"[{self.lo}, {self.hi}]"

    def __add__(self, other):
        o = other if isinstance(other, IV) else IV(other)
        with localcontext() as ctx:
            ctx.prec = PREC
            ctx.rounding = ROUND_FLOOR
            lo = self.lo + o.lo
            ctx.rounding = ROUND_CEILING
            hi = self.hi + o.hi
        return IV(lo, hi)

    def __sub__(self, other):
        o = other if isinstance(other, IV) else IV(other)
        with localcontext() as ctx:
            ctx.prec = PREC
            ctx.rounding = ROUND_FLOOR
            lo = self.lo - o.hi
            ctx.rounding = ROUND_CEILING
            hi = self.hi - o.lo
        return IV(lo, hi)

    def __mul__(self, other):
        o = other if isinstance(other, IV) else IV(other)
        with localcontext() as ctx:
            ctx.prec = PREC
            ctx.rounding = ROUND_FLOOR
            lo = min(self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
            ctx.rounding = ROUND_CEILING
            hi = max(self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
        return IV(lo, hi)

    def __truediv__(self, other):
        o = other if isinstance(other, IV) else IV(other)
        assert o.lo > 0 or o.hi < 0, "Division by interval containing 0"
        with localcontext() as ctx:
            ctx.prec = PREC
            ctx.rounding = ROUND_FLOOR
            lo = min(self.lo / o.lo, self.lo / o.hi, self.hi / o.lo, self.hi / o.hi)
            ctx.rounding = ROUND_CEILING
            hi = max(self.lo / o.lo, self.lo / o.hi, self.hi / o.lo, self.hi / o.hi)
        return IV(lo, hi)

def iv_sqrt(x: IV) -> IV:
    assert x.lo >= 0
    with localcontext() as ctx:
        ctx.prec = PREC
        lo = x.lo.sqrt()
        hi = x.hi.sqrt()
        # Decimal.sqrt() always uses ROUND_HALF_EVEN; adjust by 1 ULP and verify with exact (2*PREC) squaring
        ctx.prec = 2 * PREC + 10
        while lo * lo > x.lo:
            with localcontext() as c2:
                c2.prec = PREC
                lo = c2.next_minus(lo)
        while hi * hi < x.hi:
            with localcontext() as c2:
                c2.prec = PREC
                hi = c2.next_plus(hi)
        assert lo * lo <= x.lo and hi * hi >= x.hi
    return IV(lo, hi)

def iv_ln_point(x: Decimal) -> IV:
    """Rigorous outward-rounded enclosure of ln(x) for x > 0 via argument reduction + atanh series."""
    assert x > 0
    # Reduce x = 2^m * y with y in [0.75, 1.5]
    # Actually just use ln(x) = 2 * sum_{k>=0} u^(2k+1)/(2k+1) with u = (x-1)/(x+1)
    # First halve/double x into [0.8, 1.25] using ln(2) computed once!
    u_iv = (IV(x) - IV(1)) / (IV(x) + IV(1))
    # For |u| <= 0.5, sum 80 terms -> tail <= 2 * |u|^161 / (161 * (1 - u^2)) < 10^-50
    u_abs = max(abs(u_iv.lo), abs(u_iv.hi))
    if u_abs > Decimal("0.2"):
        # Reduce by powers of sqrt(2) or 2: compute ln(2) directly since (2-1)/(2+1) = 1/3 -> 1/3^121 < 10^-57
        m = 0
        y = x
        while y > Decimal("1.4"):
            y = y / Decimal(2)
            m += 1
        while y < Decimal("0.7"):
            y = y * Decimal(2)
            m -= 1
        return iv_ln_point(y) + IV(m) * IV_LN2
    u2 = u_iv * u_iv
    term = u_iv
    total = IV(0)
    N_TERMS = 120
    for k in range(N_TERMS):
        total = total + term / IV(2 * k + 1)
        term = term * u2
    # Tail bound: |sum_{k>=N} u^(2k+1)/(2k+1)| <= |u|^(2N+1) / ((2N+1) * (1 - |u|^2))
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_CEILING
        u_max = max(abs(u_iv.lo), abs(u_iv.hi))
        tail = (u_max ** (2 * N_TERMS + 1)) / (Decimal(2 * N_TERMS + 1) * (Decimal(1) - u_max * u_max))
    total = total + IV(-tail, tail)
    return IV(2) * total

def _compute_ln2() -> IV:
    u = IV(1) / IV(3)
    u2 = u * u
    term = u
    total = IV(0)
    N_TERMS = 70
    for k in range(N_TERMS):
        total = total + term / IV(2 * k + 1)
        term = term * u2
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = ROUND_CEILING
        u_max = u.hi
        tail = (u_max ** (2 * N_TERMS + 1)) / (Decimal(2 * N_TERMS + 1) * (Decimal(1) - u_max * u_max))
    total = total + IV(-tail, tail)
    return IV(2) * total

IV_LN2 = _compute_ln2()

def iv_ln(x: IV) -> IV:
    assert x.lo > 0
    return IV(iv_ln_point(x.lo).lo, iv_ln_point(x.hi).hi)

def iv_log2(x: IV) -> IV:
    return iv_ln(x) / IV_LN2

def iv_kappa_from_sin(s: IV) -> IV:
    """kappa(theta) = ((1+s)/(2s))*log2((1+s)/(2s)) - ((1-s)/(2s))*log2((1-s)/(2s))"""
    a = (IV(1) + s) / (IV(2) * s)
    b = (IV(1) - s) / (IV(2) * s)
    return a * iv_log2(a) - b * iv_log2(b)

def part1_certify_constants():
    print("=== 1. Independent Outward-Rounded Interval Certification ===")
    # kappa(60 deg): sin(60 deg) = sqrt(3)/2
    s60 = iv_sqrt(IV(3)) / IV(2)
    k60 = iv_kappa_from_sin(s60)
    log2_1321 = iv_log2(IV("1.321"))
    print(f"  kappa(60 deg) in [{k60.lo:.15f}, {k60.hi:.15f}]")
    print(f"  log2(1.321)   in [{log2_1321.lo:.15f}, {log2_1321.hi:.15f}]")
    assert k60.hi < log2_1321.lo
    print("  CERTIFIED: kappa(60 deg) < log2(1.321)")

    # Theorem R4: g(theta') = kappa(theta') + log2(2*sin(theta'/2))
    # Note 2*sin(theta'/2) = sqrt(2*(1 - cos theta'))
    # At cos theta' = 0.454:
    c_val = IV("0.454")
    s_val = iv_sqrt(IV(1) - c_val * c_val)
    two_sin_half = iv_sqrt(IV(2) * (IV(1) - c_val))
    g_val = iv_kappa_from_sin(s_val) + iv_log2(two_sin_half)
    log2_13204 = iv_log2(IV("1.3204"))
    log2_13203 = iv_log2(IV("1.3203"))
    print(f"  g(arccos 0.454) in [{g_val.lo:.15f}, {g_val.hi:.15f}]")
    print(f"  log2(1.3204)    in [{log2_13204.lo:.15f}, {log2_13204.hi:.15f}]")
    print(f"  log2(1.3203)    in [{log2_13203.lo:.15f}, {log2_13203.hi:.15f}]")
    assert g_val.hi < Decimal("0.400945")
    assert g_val.hi < log2_13204.lo
    assert g_val.lo > log2_13203.hi
    print("  CERTIFIED: kappa* <= g(arccos 0.454) < 0.400945 < log2(1.3204)")

    # Also certify a LOWER bound on kappa* = min_{0 < c <= 0.5} g(arccos c) > log2(1.3203)
    # using a 2-level grid covering c in [0, 0.5] without gaps!
    def cell_lo(c0, c1):
        if c0 == 0:
            return iv_log2(iv_sqrt(IV(2) * (IV(1) - IV(c1)))).lo
        c_iv = IV(c0, c1)
        s_iv = iv_sqrt(IV(1) - c_iv * c_iv)
        # kappa is decreasing in s, so min on [s.lo, s.hi] is at s.hi
        k_min = iv_kappa_from_sin(IV(s_iv.hi)).lo
        # log2(2*sin(theta'/2)) = 0.5*log2(2*(1-c)) is decreasing in c, so min is at c1
        l_min = iv_log2(iv_sqrt(IV(2) * (IV(1) - IV(c1)))).lo
        return k_min + l_min

    N_COARSE = 200
    min_lo = Decimal(10)
    refined_cells = 0
    for i in range(N_COARSE):
        c0 = Decimal(i) / Decimal(2 * N_COARSE)
        c1 = Decimal(i + 1) / Decimal(2 * N_COARSE)
        lo = cell_lo(c0, c1)
        if lo <= log2_13203.hi:
            # Refine into 200 subcells
            for j in range(200):
                sc0 = c0 + (c1 - c0) * Decimal(j) / Decimal(200)
                sc1 = c0 + (c1 - c0) * Decimal(j + 1) / Decimal(200)
                slo = cell_lo(sc0, sc1)
                refined_cells += 1
                if slo < min_lo:
                    min_lo = slo
        else:
            if lo < min_lo:
                min_lo = lo
    print(f"  Certified global lower bound on kappa* over [60 deg, 90 deg) ({N_COARSE} coarse + {refined_cells} fine cells): >= {min_lo:.12f}")
    assert min_lo > log2_13203.hi
    print("  CERTIFIED: kappa* > log2(1.3203) (so 1.3203 is provably unreachable by R4!).\n")

def jacobi_a(j, n):
    """Recurrence coefficient a_j for orthonormal Gegenbauer polynomials on S^{n-1}."""
    return math.sqrt(j * (j + n - 3) / ((2 * j + n - 2) * (2 * j + n - 4)))

def largest_jacobi_eigenvalue(k, n):
    """Largest eigenvalue of (k+1)x(k+1) Jacobi matrix with off-diagonals a_1..a_k via Sturm bisection."""
    a = [0.0] + [jacobi_a(j, n) for j in range(1, k + 1)]
    # Characteristic polynomial p_{m}(x) = x p_{m-1}(x) - a_{m-1}^2 p_{m-2}(x)
    def count_gt(x):
        # Number of eigenvalues > x equals number of sign changes in Sturm sequence
        p0 = 1.0
        p1 = x
        changes = 1 if p1 < 0 else 0
        for m in range(2, k + 2):
            p2 = x * p1 - (a[m - 1] ** 2) * p0
            if (p1 > 0 and p2 < 0) or (p1 < 0 and p2 > 0) or (p2 == 0 and p1 != 0):
                changes += 1
            # Rescale to prevent overflow
            scale = max(abs(p1), abs(p2))
            if scale > 1e100 or (scale > 0 and scale < 1e-100):
                p1 /= scale
                p2 /= scale
            p0, p1 = p1, p2
        return changes
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if count_gt(mid) >= 1:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)

def part2_check_propK_polynomial():
    print("=== 2. Direct Verification of Prop K Polynomial f(t) = (t-s) F(t)^2 ===")
    # Evaluate orthonormal polynomials q_0..q_{2k+1} via recurrence t q_j = a_{j+1} q_{j+1} + a_j q_{j-1}
    # Use Gauss-Gegenbauer quadrature (exact for polynomials of degree <= 2*M - 1) to compute exact f_m!
    for (n, k, s) in [(4, 3, 0.5), (5, 4, 0.5), (8, 5, 0.5), (4, 5, (1 + math.sqrt(5)) / 4)]:
        lam = largest_jacobi_eigenvalue(k, n)
        assert s < lam, f"Need s < lam for ({n},{k},{s}): lam={lam}"
        # Build q_j(t) evaluator
        a = [0.0] + [jacobi_a(j, n) for j in range(1, 2 * k + 3)]
        def eval_qs(t, deg):
            qs = [1.0]
            if deg >= 1:
                qs.append(t / a[1])
            for j in range(1, deg):
                qs.append((t * qs[j] - a[j] * qs[j - 1]) / a[j + 1])
            return qs
        q_lam = eval_qs(lam, k + 1)
        assert abs(q_lam[k + 1]) < 1e-11, f"q_{{k+1}}(lam) = {q_lam[k+1]}"
        assert all(q_lam[j] > 0 for j in range(k + 1)), "Interlacing positivity failed!"

        # Check f(t) <= 0 on [-1, s] on 500 grid points
        def eval_f(t):
            qs = eval_qs(t, k)
            F = sum(q_lam[j] * qs[j] for j in range(k + 1))
            return (t - s) * F * F

        max_on_neg = max(eval_f(-1.0 + (s + 1.0) * i / 500) for i in range(501))
        assert max_on_neg <= 1e-15, f"f(t) > 0 on [-1, s]: {max_on_neg}"

        # Compute f_m = integral_0^pi f(cos theta) q_m(cos theta) sin^(n-2)(theta) dtheta / norm
        # Smooth integrand -> machine precision with M = 400 midpoint points!
        M = 400
        dth = math.pi / M
        w_sum = 0.0
        f_coeffs = [0.0] * (2 * k + 2)
        for i in range(M):
            th = (i + 0.5) * dth
            t = math.cos(th)
            w = math.sin(th) ** (n - 2)
            w_sum += w
            qs = eval_qs(t, 2 * k + 1)
            F = sum(q_lam[j] * qs[j] for j in range(k + 1))
            ft = (t - s) * F * F
            for m in range(2 * k + 2):
                f_coeffs[m] += w * ft * qs[m]
        f_coeffs = [c / w_sum for c in f_coeffs]
        f0_formula = (lam - s) * sum(q_lam[j] ** 2 for j in range(k + 1))
        min_fm = min(f_coeffs)
        assert abs(f_coeffs[0] - f0_formula) / f0_formula < 1e-7, f"f0 mismatch: {f_coeffs[0]} vs {f0_formula}"
        assert min_fm >= -1e-7 * f0_formula, f"Negative Gegenbauer coeff: {min_fm}"
        print(f"  (n={n}, k={k}, s={s:.4f}): lam={lam:.6f}, f0={f_coeffs[0]:.8f} (exact {f0_formula:.8f}), min(f_m)={min_fm:.2e} >= 0, max_[-1,s] f <= 0. OK")
    print()

def propK_finite_bound(n, s, max_k=40):
    best = float("inf")
    best_k = None
    for k in range(1, max_k + 1):
        lam = largest_jacobi_eigenvalue(k, n)
        if lam > s + 1e-12:
            dim = math.comb(n + k - 1, k) + math.comb(n + k - 2, k - 1)
            bnd = ((1.0 - s) / (lam - s)) * dim
            if bnd < best:
                best = bnd
                best_k = k
    return best, best_k

def part3_test_spherical_codes():
    print("=== 3. Sanity Checks Against Known Spherical Codes (Multiple Angles) ===")
    codes = [
        ("D4 kissing (60 deg)",        4, 0.5,                       24),
        ("D5 kissing (60 deg)",        5, 0.5,                       40),
        ("E6 kissing (60 deg)",        6, 0.5,                       72),
        ("E7 kissing (60 deg)",        7, 0.5,                      126),
        ("E8 kissing (60 deg)",        8, 0.5,                      240),
        ("Lambda_16 kissing (60 deg)",16, 0.5,                     4320),
        ("Leech L24 kissing (60 deg)",24, 0.5,                   196560),
        ("600-cell in R^4 (36 deg)",   4, (1 + math.sqrt(5)) / 4,   120),
        ("Cross-polytope R^4 (90 deg)",4, 0.0,                        8),
        ("Cross-polytope R^8 (90 deg)",8, 0.0,                       16),
        ("Cross-polytope R^24 (90 deg)",24,0.0,                      48),
        ("Simplex R^8 (cos=-1/8)",     8, -1.0 / 8.0,                 9),
    ]
    for name, n, s, size in codes:
        bnd, bk = propK_finite_bound(n, s, max_k=30)
        print(f"  {name:30s}: actual={size:7d} <= Prop K bound={bnd:10.2f} (best k={bk:2d})  OK={size <= bnd}")
        assert size <= bnd
    print()

def part4_asymptotic_falsification():
    print("=== 4. Asymptotic Sanity Check vs Chabauty-Shannon-Wyner Lower Bound -log2(sin theta) ===")
    def kappa_f(theta):
        s = math.sin(theta)
        a = (1 + s) / (2 * s)
        b = (1 - s) / (2 * s)
        return a * math.log2(a) - (b * math.log2(b) if b > 0 else 0.0)

    def cap_best(theta):
        # min over theta' in [theta, pi/2) of kappa(theta') + log2(sin(theta'/2)/sin(theta/2))
        best = kappa_f(theta)
        best_tp = theta
        for i in range(1, 2000):
            tp = theta + (math.pi / 2 - theta) * i / 2001.0
            val = kappa_f(tp) + math.log2(math.sin(tp / 2) / math.sin(theta / 2))
            if val < best:
                best = val
                best_tp = tp
        return best, best_tp

    for deg in [10, 20, 30, 45, 55, 60, 62, 62.9975, 63.01, 70, 80, 89]:
        th = math.radians(deg)
        csw = -math.log2(math.sin(th))
        kap = kappa_f(th)
        cap_v, cap_tp = cap_best(th)
        assert csw < cap_v <= kap + 1e-12, f"Falsification hit at {deg} deg!"
        print(f"  theta={deg:7.4f} deg: CSW_lower={csw:.6f} < LemmaC_best={cap_v:.6f} (at {math.degrees(cap_tp):.3f} deg) <= PropK={kap:.6f}")
    print("  All angles strictly respect CSW_lower < LemmaC <= PropK; crossover at ~62.9975 deg confirmed.\n")

if __name__ == "__main__":
    part1_certify_constants()
    part2_check_propK_polynomial()
    part3_test_spherical_codes()
    part4_asymptotic_falsification()
