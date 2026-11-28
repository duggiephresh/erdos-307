# Sanity: LOW on a degenerate box equals the exact V at that point (so the certifier is not vacuous),
# and LOW(box) <= V(pt) at random points of random boxes.
import sys, random
from fractions import Fraction as F
sys.argv = ['x', '1']
src = open('indep_certify2.py').read().split('# --- reductions')[0]
exec(src)
random.seed(9); eq = 0; bad = 0
for _ in range(500):
    lb = F(random.randint(600, 3500), 1000); la = F(random.randint(600, 3500), 1000)
    tb = lb + F(random.randint(0, 800), 1000); ta = la + F(random.randint(0, 800), 1000)
    if LOW(((lb, lb), (tb, tb), (la, la), (ta, ta))) == V(lb, tb, la, ta): eq += 1
for _ in range(3000):
    b = []
    for k in range(4):
        a = F(random.randint(600, 3500), 1000); b.append((a, a + F(random.choice([1, 10, 100, 500]), 1000)))
    for _ in range(5):
        p = [x0 + (x1 - x0) * F(random.randint(0, 100), 100) for x0, x1 in b]
        if p[1] < p[0] or p[3] < p[2]: continue
        if V(*p) < LOW(tuple(b)): bad += 1
print('degenerate boxes with LOW == V exactly: %d/500;  soundness violations: %d (3000 boxes x 5 pts)' % (eq, bad))
