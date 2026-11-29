"""stage_a7.py -- TREE7 Stage A: TREE6's rows at beta = 1 for c just above (1+sqrt2)/2, and where TREE6's limit
configurations land in the TREE7 tree.  Exact Fractions.
Run: nice -n 19 python3 -I -B stage_a7.py > stage_a7.out
"""
from fractions import Fraction as F

e1, eps = F(1, 10**5), F(5, 10**6)
def tree6(c, b):
    zc = min(b, 1 / (2 * c - b)); w2 = zc - 2 * e1; w1 = c - 1 / (2 * b) + e1; z0 = w2 - w1; K = 1 / (2 * (b + eps))
    return dict(zc=zc, w2=w2, w1=w1, z0=z0, K=K,
                F=b / 2 + 1 / (2 * zc) - c, ord=w2 - w1, I1=z0 - 3 * e1, IIa=w1 + K - c, IIIb=w2 + K - c,
                T3=K + F(3, 4) * (b + eps - 2 * e1) - c, T2=F(3, 2) - (c + F(3, 2) * e1) ** 2)

print('=== TREE6 rows at beta = 1 (the band of beta = 1) ===')
for c in (F(121, 100), F(122472, 100000)):
    d = tree6(c, F(1))
    print('c = %.5f : z_cut %.6f w2 %.6f w1 %.6f z0 %+.6f K %.6f' % tuple(float(x) for x in (c, d['zc'], d['w2'], d['w1'], d['z0'], d['K'])))
    for nm in ('F', 'IIa', 'ord', 'I1', 'IIIb', 'T2', 'T3'):
        v = d[nm]; print('    %-5s %+.6f  %s' % (nm, float(v), 'ok' if v >= 0 else 'FAILS'))
    print('    old LL / Lemma T(i) count with standard variables: K + w2 + 2e1 = %.6f (needs c = %.5f)' % (float(d['K'] + d['w2'] + 2 * e1), float(c)))
    # extent of the bad set of beta (z0 <= 3e1)
    bad = [F(j, 10000) for j in range(5000, 20000) if tree6(c, F(j, 10000))['z0'] <= 3 * e1]
    if bad: print('    TREE6 windows fail (z0 <= 3e1) for beta in [%.4f, %.4f] (grid 1e-4)' % (float(min(bad)), float(max(bad))))

print()
print('=== TREE5 Sec. 11 limit configuration (beta = 1, c = 1.21) in the TREE7 tree ===')
c = F(121, 100); d = tree6(c, F(1))
kap = F(1)                                 # bodies at level 1: the k-th largest prime of each member has level 1
A = c - 1 / (2 * kap); B = kap - 2 * e1
mid_a = d['w2'] + F(3, 2) * e1             # a's k "mid" primes
# interleaved doubling chain from 1e-7, total z_cut (a and b alternate); a's elements:
ch = []; tot = F(0); x = F(1, 10**7)
while tot + x <= d['zc']:
    ch.append(x); tot += x; x = tot
fa = ch[0::2]; fb = ch[1::2]
best = max(fa)
print('kappa_a = kappa_b = 1 ; W_b = W_a = [%.6f, %.6f]' % (float(A), float(B)))
print("a's mid prime %.6f + a's largest chain prime %.6f = %.6f in W_b: %s" % (float(mid_a), float(best), float(mid_a + best), A <= mid_a + best <= B))
print('=> row W(b): count b (top variables at level 1), modulus that divisor: guaranteed saving c = %.4f (with its box as class datum: %.6f)'
      % (float(c), float(1 / (2 * kap) + mid_a + best)))
print('   (old count with standard variables at z_cut: K + w2 + 2e1 = %.6f < c)' % float(d['K'] + d['w2'] + 2 * e1))

print()
print('=== reference profile X1 (unequal bodies 0.5708 / 0.7873) at c = 1.22472 ===')
c = F(122472, 100000)
sa, sb = F(22833, 40000), F(78727, 100000)
t0 = F(13, 400)
Ab, Bb = c - 1 / (2 * sb), sb - 2 * e1
print('kappa_a = %.5f, kappa_b = %.5f ; W_b = [%.5f, %.5f]' % (float(sa), float(sb), float(Ab), float(Bb)))
v = sa + t0
print("a's body prime + a's tail prime t0: %.5f in W_b: %s  => row W(b), saving c" % (float(v), Ab <= v <= Bb))
print('kappa_a < B_b, so a_{<=B_b} contains all but < k primes of a: a is never light w.r.t. W_b (rows W(b)/J(b) only)')
