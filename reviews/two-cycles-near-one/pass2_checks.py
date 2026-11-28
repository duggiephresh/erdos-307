# Exponent bookkeeping only (not proof). Pass 2.
import math
# (iii) Cor 4 exponent chain, for a grid of eta, eps
for eta in [1/22, 1/16, 0.25, 0.5]:
    for eps in [1/12, 0.025, 0.0125, 0.5]:
        k = math.ceil(4/(eta*eps)); ds = eta*2**(-k)/(k+2) if k < 1000 else 0.0
        assert 1/(eta*(k+2)) <= eps/4 + 1e-15          # W <= P^{eps/4}
        assert 1/(k+2) <= eta*eps/4 + 1e-15            # min(eps/4,1/(k+2)) = 1/(k+2)
        assert (2-eps)*(2+eps) <= 4                     # Case A: q1<=P^{2-eps} => q1^{1/2}<=P q1^{-eps/4}
        # delta* <= min(eps/4, eta*eps/2): check in log2 form
        lg = math.log2(eta) - k - math.log2(k+2)
        assert lg <= math.log2(min(eps/4, eta*eps/2))
print("Cor4 chain ok")
# (ii) Lemma 3' assembly: t^{1-g} <= Pmin when t <= Pmin^{1/eta}, g >= 1-eta
for eta in [1/22, 0.25, 0.5]:
    g = 1-eta; assert (1-g)/eta <= 1 + 1e-12
print("Lemma3' assembly ok")
# (v) Theorem T Case 5 value
for eps in [1/12, 0.05, 0.01, 0.001]:
    v = min((1-2*eps)*(1/(2*y)+y/3) for y in [0.5+i*1e-4 for i in range(135001)])
    print("T case5 eps=%.3f min=%.5f  (1-2eps)sqrt(2/3)=%.5f" % (eps, v, (1-2*eps)*math.sqrt(2/3)))
# (vi) S''' Case 5' margins over the forced band
for c in [0.81, 0.9, 0.95, 0.99]:
    xi = (1-c)/8; eps = xi; l0 = 1/(2*c); worst = 1e9; worst_size = 1e9; worst_sav = 1e9
    for i in range(0, 700):
        a = l0 + i*0.02
        for f in [(1-eps), 1.0, 1/(1-eps)]:
            m_ = a*f
            if m_ <= l0 or m_ > 14 or a > 14: continue
            d, e = c - 1/(2*a), c - 1/(2*m_)
            mn = min(a, m_)
            worst = min(worst, (1-eps)*a - (d+e), (1-eps)*m_ - (d+e))   # T_a<=P_k^{1-eps}, T_b<=R_k^{1-eps}
            worst_size = min(worst_size, a - 2/22*(2*d+e), m_ - 2/22*(d+2*e))
            worst_sav = min(worst_sav, 1/(2*a)+d, 1/(2*m_)+e)
    print("S3 c=%.2f smooth-margin min=%.4f (claimed >=14xi=%.4f-o(1)), size-margin min=%.3f, saving min=%.4f" % (c, worst, 14*xi, worst_size, worst_sav))
# Natural limit: max over split gamma_a+gamma_b<=y of min(1/(2y)+gamma) -> 1/(2y)+y/2, min at y=1
print("min_y 1/(2y)+y/2 =", min(1/(2*y)+y/2 for y in [0.3+i*1e-4 for i in range(30000)]))
