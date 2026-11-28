# Exponent checks: savings (coefficient of S = sqrt(log x log2 x)) for the gap-proposition windows.
import numpy as np
from scipy.optimize import linprog
c = np.sqrt(3/8); a0 = np.sqrt(2/3); BIG = 10.0
def terms(al, be, ga, gb):
    sm_a = al <= BIG; sm_b = be <= BIG          # smooth-cofactor count used only for <= e^{10S}
    sa = 1/(2*al) if sm_a else 0.0; sb = 1/(2*be) if sm_b else 0.0
    return [sa+ga, sa+al-2*ga-gb, sb+gb, sb+be-ga-2*gb]   # Count1 (1/D1, D2/P), Count2 (1/E1, E2/R)
def claim_gammas(al, be):
    ga = c-1/(2*al) if al <= BIG else c
    gb = c-1/(2*be) if be <= BIG else c
    return ga, gb
# 1. claimed parameters: min saving over a grid, incl. Case 3/4 (alpha or beta > 10)
grid = np.concatenate([np.linspace(a0+1e-9, BIG, 1500), [10.0001, 12, 20, 50, 200]])
worst = (9, None)
for al in grid:
    for be in grid:
        ga, gb = claim_gammas(al, be)
        assert ga >= -1e-12 and gb >= -1e-12
        m = min(terms(al, be, ga, gb))
        if m < worst[0]: worst = (m, al, be)
print(f"c = {c:.6f}; Case 1 saving 1/(2 a0) = {1/(2*a0):.6f}")
print(f"claimed choice: min saving over grid = {worst[0]:.6f} at alpha={worst[1]:.4f}, beta={worst[2]:.4f}; min/c = {worst[0]/c:.6f}")
# 2. method optimum: for each (alpha,beta) maximise min over terms by LP in (ga, gb, t)
def best(al, be):
    sa = 1/(2*al) if al <= BIG else 0.0; sb = 1/(2*be) if be <= BIG else 0.0
    # maximise t s.t. t <= each term, ga, gb >= 0
    A = [[-1,0,1],[2,1,1],[0,-1,1],[1,2,1]]; b = [sa, sa+al, sb, sb+be]
    r = linprog([0,0,-1], A_ub=A, b_ub=b, bounds=[(0,None),(0,None),(None,None)])
    return r.x[2]
for a0t in [a0, 0.80, 0.78]:
    g = np.concatenate([np.linspace(a0t+1e-9, BIG, 300), [10.0001, 20, 100]])
    w = min(best(al, be) for al in g for be in g)
    print(f"z0 exponent {a0t:.4f}: Case1 saving {1/(2*a0t):.6f}; LP worst-case window saving {w:.6f}; overall {min(w,1/(2*a0t)):.6f}")
