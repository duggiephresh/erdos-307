# Model (NOT a proof): exponent LP for the one-prime method, with and without "free (greedy) windows".
# Savings in units of S. Pair (alpha, beta) = levels of P+(b), P+(a). s(t) = 1/(2t) (Psi at true size).
import numpy as np
from scipy.optimize import linprog
def s(t): return 1/(2*t) if t < 1e6 else 0.0
def inner_old(a, b):
    # max t s.t. t <= sa+ga, t <= sa+a-2ga-gb, t <= sb+gb, t <= sb+b-ga-2gb, ga,gb>=0 ; vars (ga,gb,t)
    sa, sb = s(a), s(b)
    A = [[-1,0,1],[2,1,1],[0,-1,1],[1,2,1]]
    ub = [sa, sa+a, sb, sb+b]
    r = linprog([0,0,-1], A_ub=A, b_ub=ub, bounds=[(0,None),(0,None),(None,None)], method='highs')
    return -r.fun
def F_old(a, b): return max(s(a), s(b), inner_old(a, b))
def free(a, b):  # Count1': divisor of a in (D1, 2R D1] (greedy), variable p; mirror Count2'
    return max(s(a) + max(0, (a-b)/2), s(b) + max(0, (b-a)/2))
def F_new(a, b): return max(F_old(a, b), free(a, b))
c = np.sqrt(3/8)
# Prop 5 check: alpha -> infinity
print('Prop5: inf_beta F_old(inf,beta) =', min(F_old(1e7, b) for b in np.linspace(0.5, 3, 2501)), ' c =', c)
grid = np.round(np.arange(0.40, 6.0001, 0.01), 4)
best_old, best_new = (9, None), (9, None)
for a in grid:
    for b in grid:
        if b < a: continue  # symmetric
        fo = F_old(a, b); fn = max(fo, free(a, b))
        if fo < best_old[0]: best_old = (fo, (a, b))
        if fn < best_new[0]: best_new = (fn, (a, b))
for a in [1e7]:
    for b in grid:
        fn = F_new(a, b)
        if fn < best_new[0]: best_new = (fn, (a, b))
print('old bounded-grid min', best_old)
print('new min', best_new)
# refine around new min
a0, b0 = best_new[1]
fine = [(F_new(a, b), a, b) for a in np.arange(a0-0.02, a0+0.02, 0.0005) for b in np.arange(b0-0.02, b0+0.02, 0.0005)]
print('refined', min(fine))
# diagonal profile
for t in [0.8, 0.9, 1.0, 1.1, 1.2, 1.3]:
    print('diag', t, round(F_old(t, t), 5))
