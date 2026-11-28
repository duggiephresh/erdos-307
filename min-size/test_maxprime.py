# brute-force cross-check of the DFS pruning on small instances with a lowered mass target
import itertools, sys
from fractions import Fraction
from sympy import primerange
sys.path.insert(0, '.')
import maxprime
def brute(X, TGT):
    ps = list(primerange(3, X+1)); cnt = 0
    for r in range(len(ps)+1):
        for S in itertools.combinations(ps, r):
            U = (2,)+S
            if sum(Fraction(1,p) for p in U) <= TGT: continue
            N = 1
            for p in U: N *= p
            if all(pow((N//l) % l, (l-1)//2, l) == 1 for l in S): cnt += 1
    return cnt
for X, T in [(40, 1.2), (50, 1.3), (60, 1.25), (70, 1.4), (80,1.45)]:
    st = maxprime.run(X, verbose=False, TGT=T)
    b = brute(X, T)
    print(X, T, 'dfs exact-mass leaves', st['exact'], 'brute', b)
    assert st['exact'] == b
print('OK')
