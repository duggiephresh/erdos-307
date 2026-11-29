# Exact checks of every theta-dependent condition in ELEMENTARY_ONE.md sections 3-4 at theta = c.
from fractions import Fraction as F
from math import isqrt

M = F(10); ETA = F(1, 10); TENTH = F(1, 10)

def sqrt_encl(n, scale=10**30):
    # enclose sqrt(n) for rational n: lo <= sqrt(n) <= hi
    num = n.numerator * scale * scale; den = n.denominator
    r = isqrt(num // den)
    return F(r, scale), F(r + 2, scale)

def run(c, name):
    print(f"=== theta = {name} = {c} = {float(c)} ===")
    out = []
    def chk(label, ok, val):
        out.append(ok); print(f"  {'OK  ' if ok else 'FAIL'} {label:62s} {float(val):+.6f}")
    # preamble ELEM l.131
    print(f"  ELEM eta=(1-theta)/4 = {float((1-c)/4):+.6f}  (negative: artefact, replaced by eta=1/10)")
    l0 = 1 / (2 * c)
    chk("T3: l0-0.1 > 0 (Lemma 0 range [l0-0.1,M] in (0,inf))", l0 - TENTH > 0, l0 - TENTH)
    chk("T3: s(l0-0.1) = 1/(2(l0-0.1)) > theta", 1 / (2 * (l0 - TENTH)) > c, 1 / (2 * (l0 - TENTH)) - c)
    chk("T3: s(l0) = theta (identity)", 1 / (2 * l0) == c, 1 / (2 * l0) - c)
    # Case 1 window gamma = theta - s(t_b), t_b in (l0, M): gamma in (0, theta) and <= M+1
    chk("Case1/Prop3.1: gamma < theta <= M+1 (D1 <= e^{11S})", c <= M + 1, M + 1 - c)
    # Case 1 margins, ELEM l.144-145, as functions of t: m1(t) = (t-1)^2/(2t)+1-theta, m2(t) = t+1/t-2theta
    d = c * c - 1
    lo, hi = sqrt_encl(d)
    r1lo, r1hi = c - hi, c - lo; r2lo, r2hi = c + lo, c + hi
    print(f"  roots of t^2-2theta t+1: r1 in [{float(r1lo):.10f},{float(r1hi):.10f}], r2 in [{float(r2lo):.10f},{float(r2hi):.10f}]")
    m1 = lambda t: (t - 1) ** 2 / (2 * t) + 1 - c
    m2 = lambda t: t + 1 / t - 2 * c
    chk("Case1 margin l.144 at t=1 (ELEM claims >= 4eta > 0)", m1(F(1)) >= 0, m1(F(1)))
    chk("Case1 margin l.145 at t=1 (ELEM claims >= 8eta > 0)", m2(F(1)) >= 0, m2(F(1)))
    chk("Case1 margin l.144 at t=r1lo (outside band)", m1(r1lo) >= 0, m1(r1lo))
    chk("Case1 margin l.144 at t=r2hi (outside band)", m1(r2hi) >= 0, m1(r2hi))
    chk("Case1 margin l.145 = 2*margin l.144 (identity, t=7/5)", m2(F(7,5)) == 2 * m1(F(7,5)), m2(F(7,5)) - 2*m1(F(7,5)))
    chk("T3 threshold l0 < r1 (no gap between T3 and band)", l0 < r1lo, r1lo - l0)
    # Case 2 (i), ELEM l.150-151
    chk("Case2(i): range M-2theta-eta >= 0 nonempty", M - 2 * c - ETA >= 0, M - 2 * c - ETA)
    chk("Case2(i): M-mu-theta >= theta+eta at mu=M-2theta-eta (identity)", M - (M - 2*c - ETA) - c == c + ETA, F(0))
    chk("Case2(i): F' window start theta <= M+1", c <= M + 1, M + 1 - c)
    # Case 2 (ii), ELEM l.152-154
    chk("Case2(ii) Count1: M-3theta >= theta", M - 3 * c >= c, M - 3 * c)
    chk("Case2(ii) Count2: M-5theta-eta >= theta", M - 5 * c - ETA >= c, M - 5 * c - ETA)
    chk("Case2(ii) Count2: M-5theta-eta >= theta+eta (ELEM's form)", M - 5 * c - ETA >= c + ETA, M - 5*c - 2*ETA - c)
    chk("Case2(ii)/3: windows 3theta <= M+1", 3 * c <= M + 1, M + 1 - 3 * c)
    chk("Case2(ii): branch nonempty M-2theta-eta < M", M - 2*c - ETA < M, 2*c + ETA)
    # Case 3, ELEM l.156
    chk("Case3: M-3theta >= theta", M - 3 * c >= c, M - 4 * c)
    return all(out[i] for i in range(len(out)) if i not in (4, 5)) , (out[4], out[5])

for c, n in [(F(26, 25), "1.04 (BASE)"), (F(10773, 10000), "1.0773 (TREE2)"), (F(10774, 10000), "1.0774 (control)")]:
    allok, case1_t1 = run(c, n)
    print(f"  => all non-Case-1-band conditions OK: {allok};  Case 1 margins at t=1 hold: {case1_t1}\n")
