"""ref_adv.py -- adversarial level-profile search against Lemma T's savings at the binding band (c = 1.2071, e1 = 1e-6, beta ~ 1).

For a jumper X (levels exact Fractions, A = w1, B = w2 of the band), the adversary chooses Y freely, i.e. chooses which case of
Lemma T applies.  The saving Lemma T's proof delivers is therefore
    min( case (i): K + l ,  case (ii): 1/(2 min(l + 2e1, beta + eps)) + tau + log(d/t)/S + pi0/2 - tau/2 )
(the case (ii) term is Lemma N' with the WORST pin allowed by its proof; l = level(D0) exactly, i.e. ignoring the dyadic o(1)).
We minimise this over (1) random jumpers, (2) a hill-climb on structured families (S1, S2, deep nests) and report the minimum vs c.
Uses Lemma U from ref_brute.py (referee's implementation).
"""
from fractions import Fraction as Fr
import random, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ref_brute import lemma_U, is_jumper

c = Fr(12071, 10000); e1 = Fr(1, 10**6); eps = e1 / 2

def band(beta):
    zc = min(beta, 1 / (2 * c - beta)); w2 = zc - 2 * e1; w1 = c - 1 / (2 * beta) + e1
    return w1, w2, Fr(1, 2) / (beta + eps)

def savings(levels, beta):
    w1, w2, K = band(beta)
    U = lemma_U(levels, w1, w2, True)
    t, p0, qs = U['t'], U['p0'], U['qs']
    l = p0 + sum(qs); tau = sum(t); dt = sum(qs)
    lam = l + 2 * e1
    s1 = K + l
    sm = min(lam, beta + eps)
    s2 = 1 / (2 * sm) + tau + dt + p0 / 2 - tau / 2
    return s1, s2, U

def rand_jumper(rnd, w1, w2):
    z = w2 - w1
    while True:
        size = rnd.randint(2, 9)
        vals = set()
        while len(vals) < size:
            m = rnd.random()
            if m < 0.2: v = z * Fr(rnd.randint(1, 10**6), 10**6)
            elif m < 0.9: v = w1 * Fr(rnd.randint(1, 10**6), 10**6)
            else: v = w2 + Fr(rnd.randint(1, 10**6), 10**6)
            vals.add(v)
        vals = sorted(vals)
        if is_jumper(vals, w1, w2, True): return vals

def s1_family(w1, w2, P, q, tau):
    # S1: t (one tiny prime of level tau or none), P < q, P + q > B, t + q < A, P > B - q
    vals = [P, q, w2 + Fr(1, 3)]
    if tau > 0: vals.append(tau)
    return sorted(vals)

if __name__ == '__main__':
    rnd = random.Random(7)
    worst = []
    for beta in [Fr(1), Fr(999994, 10**6), Fr(9, 10), Fr(8165, 10000), Fr(12, 10), Fr(6, 10), Fr(18, 10)]:
        w1, w2, K = band(beta)
        best = None
        n = 0
        for _ in range(4000):
            vals = rand_jumper(rnd, w1, w2)
            s1, s2, U = savings(vals, beta); n += 1
            m = min(s1, s2)
            if best is None or m < best[0]: best = (m, s1, s2, vals, (U['j'], len(U['Pi'])))
        # structured S1 sweep near the balanced point and near the T2 point
        for Pn in range(1, 200):
            for qn in range(1, 200):
                P = w1 * Fr(Pn, 200); q = w1 * Fr(qn, 200)
                if not (P < q < w1 and P + q > w2): continue
                vals = s1_family(w1, w2, P, q, Fr(0))
                if not is_jumper(vals, w1, w2, True): continue
                s1, s2, U = savings(vals, beta); m = min(s1, s2)
                if m < best[0]: best = (m, s1, s2, vals, (U['j'], len(U['Pi'])))
        # hill climb from best
        cur = list(best[3])
        for it in range(3000):
            new = list(cur)
            i = rnd.randrange(len(new))
            new[i] = max(Fr(1, 10**9), new[i] + Fr(rnd.randint(-10**4, 10**4), 10**7))
            new = sorted(set(new))
            if not is_jumper(new, w1, w2, True): continue
            s1, s2, U = savings(new, beta); m = min(s1, s2)
            if m < best[0]:
                best = (m, s1, s2, new, (U['j'], len(U['Pi']))); cur = new
        print('beta=%.6f w1=%.6f w2=%.6f K=%.6f : min over jumpers of min(case i, case ii) = %.6f  (case i %.6f, case ii %.6f) '
              'margin vs c %+.6f ; type %s ; levels %s' % (float(beta), float(w1), float(w2), float(K), float(best[0]), float(best[1]),
              float(best[2]), float(best[0] - c), best[4], [round(float(v), 5) for v in best[3]]))
        worst.append(best[0] - c)
    print('overall min margin %+.6f  (>= 0 means no adversarial jumper found below c)' % float(min(worst)))
    print('analytic floor: min(K + w2, sqrt(3/2) - 3e1/2) - c at beta=1: %+.6f' %
          (min(float(band(Fr(1))[1] + band(Fr(1))[2]), math.sqrt(1.5) - 1.5e-6) - float(c)))
