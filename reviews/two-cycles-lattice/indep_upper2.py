# minimiser on the single-level slice t=lambda by nested ternary search (exact rationals), then exact UB.
import sys
from fractions import Fraction as F
sys.argv = ['x', '1']
exec(open('indep_certify.py').read().split('# --- interval lower bound')[0])
def tern(f, a, b, it):
    for _ in range(it):
        m1 = a + (b - a) / 3; m2 = b - (b - a) / 3
        if f(m1) <= f(m2): b = m2
        else: a = m1
        a = a.limit_denominator(10**14); b = b.limit_denominator(10**14)
    return (a + b) / 2
def inner(hh): return tern(lambda l: V(l, l, hh, hh), F(11, 10), F(125, 100), 60)
hh = tern(lambda hh: V(inner(hh), inner(hh), hh, hh), F(15, 10), F(158, 100), 45)
l = inner(hh); v = V(l, l, hh, hh)
print('slice min: l=%.12f h=%.12f  V=%.13f' % (float(l), float(hh), float(v)))
print('UB: V_U(l,l,h,h) <= 0.8004464898 :', v <= F('0.8004464898'))
import random; random.seed(5); worse = 0
for _ in range(2000):
    d = [F(random.randint(-10**5, 10**5), 10**10) for _ in range(2)]; dt = [F(random.randint(0, 10**5), 10**10) for _ in range(2)]
    L, Hh = l + d[0], hh + d[1]
    if V(L, L + dt[0], Hh, Hh + dt[1]) < v - F(1, 10**12): worse += 1
print('random perturbations (|d|<=1e-5) below found min by >1e-12:', worse)
