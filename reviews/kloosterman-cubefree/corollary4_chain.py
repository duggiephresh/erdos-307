# Exponent bookkeeping for Corollary 4 of kloosterman/CUBEFREE.md (not a proof).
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
