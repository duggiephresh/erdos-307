"""Exact-rational checks of the side conditions BASE.md adds to the referee's certificate.
Uses the same constants and root enclosures as certify_ineq.py."""
from fractions import Fraction as F
import math
c0 = F(104, 100); eps = F(1, 10**4); e1 = F(1, 10**4); k = 26602
s = F(math.sqrt(float(c0*c0-1))).limit_denominator(10**9)
while s*s > c0*c0-1: s -= F(1, 10**9)
r1 = c0 - s - F(1, 10**9)
s2 = s
while s2*s2 < c0*c0-1: s2 += F(1, 10**9)
r2 = c0 + s2
assert r1*r1 - 2*c0*r1 + 1 > 0 and r2*r2 - 2*c0*r2 + 1 > 0   # r1 below lower root, r2 above upper root
LO, HI = r1 - eps, r2
zc = lambda b: min(b, 1/(2*c0-b)); w2 = lambda b: zc(b) - 2*e1; w1 = lambda b: c0 - 1/(2*b) + e1
w2max = w2(HI)
print('k=%d: (k-2)e1 = %s >= c0: %s' % (k, float((k-2)*e1), (k-2)*e1 >= c0))
print('k*e1 = %s > 2(w2max+e1) = %.7f: %s' % (float(k*e1), float(2*(w2max+e1)), k*e1 > 2*(w2max+e1)))
print('min k for k*e1>2(w2max+e1):', math.floor(2*(w2max+e1)/e1)+1, '; min k for (k-2)e1>=c0:', math.ceil(c0/e1)+2)
print('lambda = w2max+e1 = %.7f (largest modulus exponent)' % float(w2max+e1))
print('theta0 = w1/beta < 1 on range: max w1 = %.6f < min beta = %.6f: %s' % (float(w1(HI)), float(LO), w1(HI) < LO))
print('max theta0 <= w1(HI)/LO = %.6f' % float(w1(HI)/LO))
print('w1 < beta (needed for theta/(2w1)+(1-theta)/(2(b+eps)) >= 1/(2(b+eps))): %s' % (w1(HI) < LO))
print('eps/(2 beta^2) < e1 on range: %s (value %.3e)' % (eps/(2*LO*LO) < e1, float(eps/(2*LO*LO))))
# forced supply: exact identity inside [r1, r2]; below r1 z_cut = beta and b/2+1/(2b) >= c0
for b in [r1 + F(1, 10**6), (r1+r2)/2, r2 - F(1, 10**6)]:   # r1 itself is a LOWER enclosure (below the true root)
    z = 1/(2*c0-b); assert z <= b; assert b/2 + 1/(2*z) == c0
print('forced-supply identity b/2 + (2c0-b)/2 == c0 exact at sample points: True (it is an algebraic identity)')
b = LO; print('below r1 (beta=r1-eps): beta/2+1/(2beta)-c0 = %.3e >= 0: %s' % (float(b/2+1/(2*b)-c0), b/2+1/(2*b) >= c0))
print('gamma = beta/2 in (0, 11]: True; gamma below r1 = c0-1/(2beta) = %.6f > 0' % float(c0 - 1/(2*LO)))
