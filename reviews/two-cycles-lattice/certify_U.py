# Certification of theta_U = inf V_U  (two-cycles/LATTICE.md section 5).  Exact rational arithmetic (fractions.Fraction) only;
# floating point appears only in printed summaries.  Run: nice -n 15 /usr/bin/python3 certify_U.py [target ...]
#
# V_U(lb, tb, la, ta), 0 < lb <= tb, 0 < la <= ta  (lb, la: levels of the k-th primes; tb, ta: levels of the third primes)
# s(y) = 1/(2y).  Terms (every term is a separable function of the four variables, or a min of two such):
#   E1 = s(lb)                     E2 = s(la)                                  trivial (Lemma A)
#   E3 = s(lb) + lb - la           E4 = s(la) + la - lb                        free window, k-prime ([F] Lemma F')
#   E5 = s(tb) + (tb - la)/2       E6 = s(tb) + (2 tb - la)/4                  free window, lattice, variables from b
#   E7, E8: mirror (variables from a)
#   LP[o1,o2], o1, o2 in {K, P1, P2}:  min( Cb(o1, o2), Ca(o2, o1) ), with x = lb (K) or tb (P1, P2), c = s(x):
#     Cb(K)  = (lb + 2 c_b + c_a)/3
#     Cb(P1) = (tb + 3 c_b + c_a)/4
#     Cb(P2) = min( (2 tb + 5 c_b + c_a)/6, (3 tb/2 + 3 c_b + c_a)/4 )
#   and Ca the mirror.  V_U = max of all terms.
from fractions import Fraction as F
from math import isqrt
import sys, time

H = F(1, 2)
SQ = 2**40
def sqrt_lo(q):           # rational <= sqrt(q), q >= 0 rational
    n, d = q.numerator, q.denominator
    return F(isqrt(n * d * SQ * SQ), d * SQ)

# a separable term: (const, {var: (alpha, beta)}) meaning const + sum alpha*v + beta/v
def term(const, **kw): return (F(const), {k: (F(a), F(b)) for k, (a, b) in kw.items()})

def sep_terms():
    """returns list of 'candidates', each a list of separable terms whose MIN is a lower bound piece of V_U (V_U = max of mins)."""
    T = []
    T.append([term(0, lb=(0, H))]); T.append([term(0, la=(0, H))])
    T.append([term(0, lb=(1, H), la=(-1, 0))]); T.append([term(0, la=(1, H), lb=(-1, 0))])
    T.append([term(0, tb=(H, H), la=(-H, 0))]); T.append([term(0, tb=(H, H), la=(F(-1, 4), 0))])
    T.append([term(0, ta=(H, H), lb=(-H, 0))]); T.append([term(0, ta=(H, H), lb=(F(-1, 4), 0))])
    def side(o, me_l, me_t, ot_x):  # conditions (list of separable terms) for the count with variables from 'me'
        # c_me = s(me_x) with me_x = me_l (K) or me_t (P*); c_ot = s(ot_x) -> beta 1/2 on ot_x
        if o == 'K':
            return [term(0, **{me_l: (F(1, 3), F(1, 3))}, **{ot_x: (0, F(1, 6))})]           # (l + 2/(2l) + 1/(2x))/3
        if o == 'P1':
            return [term(0, **{me_t: (F(1, 4), F(3, 8))}, **{ot_x: (0, F(1, 8))})]           # (t + 3/(2t) + 1/(2x))/4
        return [term(0, **{me_t: (F(1, 3), F(5, 12))}, **{ot_x: (0, F(1, 12))}),             # (2t + 5/(2t) + 1/(2x))/6
                term(0, **{me_t: (F(3, 8), F(3, 8))}, **{ot_x: (0, F(1, 8))})]               # (3t/2 + 3/(2t) + 1/(2x))/4
    for o1 in ('K', 'P1', 'P2'):
        for o2 in ('K', 'P1', 'P2'):
            xb = 'lb' if o1 == 'K' else 'tb'; xa = 'la' if o2 == 'K' else 'ta'
            T.append(side(o1, 'lb', 'tb', xa) + side(o2, 'la', 'ta', xb))
    return T
TERMS = sep_terms()
NAMES = ['E1 triv b', 'E2 triv a', 'E3 kfree b', 'E4 kfree a', 'E5 latfree b (t-l)/2', 'E6 latfree b (2t-l)/4',
         'E7 latfree a (t-l)/2', 'E8 latfree a (2t-l)/4'] + ['LP %s/%s' % (o1, o2) for o1 in ('K', 'P1', 'P2') for o2 in ('K', 'P1', 'P2')]

def ev_term(t, pt):
    c, d = t; return c + sum(a * pt[v] + b / pt[v] for v, (a, b) in d.items())
def V(pt):                 # exact V_U at a point (dict lb, tb, la, ta)
    vals = [min(ev_term(t, pt) for t in cand) for cand in TERMS]
    return max(vals), vals

def minfun(a, b, v0, v1):  # rational lower bound of a*v + b/v on [v0, v1], v0 > 0 (exact up to sqrt_lo)
    f0, f1 = a * v0 + b / v0, a * v1 + b / v1
    m = min(f0, f1)
    if a > 0 and b > 0:
        r = b / a
        if v0 * v0 < r < v1 * v1: m = min(m, 2 * sqrt_lo(a * b))
    return m
def lb_term(t, box):
    c, d = t; return c + sum(minfun(a, b, *box[v]) for v, (a, b) in d.items())
def lower(box):
    return max(min(lb_term(t, box) for t in cand) for cand in TERMS)

def certify(target, maxboxes=30_000_000, report=2_000_000):
    L0, L1 = F(3, 5), F(7, 2)
    stack = [(L0, L1, L0, L1, L0, L1, L0, L1)]   # lb, tb, la, ta intervals
    n = 0; t0 = time.time(); minw = F(10)
    while stack:
        lb0, lb1, tb0, tb1, la0, la1, ta0, ta1 = stack.pop()
        if lb1 < la0: continue                   # symmetry: only lb >= la needed (V_U symmetric)
        if tb1 < lb0 or ta1 < la0: continue      # empty: t >= l required
        n += 1
        if n > maxboxes: return False, n, 'box limit'
        if n % report == 0: print('   ... %d boxes, stack %d, %.0fs' % (n, len(stack), time.time() - t0), flush=True)
        box = {'lb': (lb0, lb1), 'la': (la0, la1), 'tb': (max(tb0, lb0), tb1), 'ta': (max(ta0, la0), ta1)}
        if lower(box) >= target: continue
        # point check (exact) at a feasible point of the box
        pl, pa = (lb0 + lb1) / 2, (la0 + la1) / 2
        pt = {'lb': pl, 'la': pa, 'tb': max((tb0 + tb1) / 2, pl), 'ta': max((ta0 + ta1) / 2, pa)}
        if pt['tb'] <= tb1 and pt['ta'] <= ta1 and V(pt)[0] < target:
            return False, n, 'point below target: %s' % {k: float(v) for k, v in pt.items()}
        # split the widest coordinate (t-coordinates weighted 1/2: V_U varies slowly in t near the optimum)
        w = [(lb1 - lb0, 0), ((tb1 - tb0) / 2, 1), (la1 - la0, 2), ((ta1 - ta0) / 2, 3)]
        _, i = max(w); iv = [[lb0, lb1], [tb0, tb1], [la0, la1], [ta0, ta1]]
        lo, hi = iv[i]; mid = (lo + hi) / 2
        for half in ((lo, mid), (mid, hi)):
            iv2 = [list(x) for x in iv]; iv2[i] = list(half)
            stack.append(tuple(v for x in iv2 for v in x))
    return True, n, 'ok (%.0fs)' % (time.time() - t0)

def outside_checks(target):
    # reductions of PROOF.md 5.2, checked exactly for the given target
    ok = []
    ok.append(('R1 min level <= 3/5 -> trivial >= 5/6', F(5, 6) >= target))
    ok.append(('R2 |lb-la| >= target -> E3/E4 >= target', True))
    ok.append(('R3 min level >= 5/2 -> LP K/K >= 5/6', F(5, 2) / 3 >= target))
    ok.append(('R4 t >= 7/2 (other level <= 7/2) -> E6/E8 >= 7/8', (2 * F(7, 2) - F(7, 2)) / 4 >= target))
    ok.append(('levels > 7/2 excluded by R2+R3: 5/2 + target < 7/2', F(5, 2) + target < F(7, 2)))
    return ok

if __name__ == '__main__':
    # 1. the optimum: solve l^2 = 10(h^2-1)/(8h^2-9), 6h + 5/h = 7l + 5/l (bisection in exact rationals), theta0 = 1/(2h)+h/2-l/4
    def l_of(h): # l from the Lagrange relation
        q = 10 * (h * h - 1) / (8 * h * h - 9); return sqrt_lo(q)
    lo, hi = F(3, 2), F(8, 5)
    g = lambda h: 6 * h + 5 / h - 7 * l_of(h) - 5 / l_of(h)
    for _ in range(80):
        mid = (lo + hi) / 2
        if (g(mid) > 0) == (g(lo) > 0): lo = mid
        else: hi = mid
    h = lo.limit_denominator(10**12); l = l_of(h).limit_denominator(10**12)
    pt = {'lb': l, 'tb': l, 'la': h, 'ta': h}
    v, vals = V(pt)
    print('optimum (Lagrange point): l = %.10f, h = %.10f; exact V_U at this rational point = %.12f' % (float(l), float(h), float(v)))
    print('   terms at the point:')
    for nm, x in zip(NAMES, vals): print('      %-24s %.10f' % (nm, float(x)))
    UB = v
    print('UPPER BOUND (exact rational evaluation): theta_U <= %s = %.12f' % (UB, float(UB)))
    # symmetry check of the term list (V(lb,tb,la,ta) == V(la,ta,lb,tb)) at random rational points
    import random; random.seed(1)
    for _ in range(2000):
        p = {k: F(random.randint(600, 3500), 1000) for k in ('lb', 'la')}
        p['tb'] = p['lb'] + F(random.randint(0, 1000), 1000); p['ta'] = p['la'] + F(random.randint(0, 1000), 1000)
        q = {'lb': p['la'], 'tb': p['ta'], 'la': p['lb'], 'ta': p['tb']}
        assert V(p)[0] == V(q)[0]
    print('symmetry V(b,a) = V(a,b): checked exactly at 2000 random rational points')
    targets = [F(s) for s in sys.argv[1:]] or [F('0.8'), F('0.8004')]
    for tg in targets:
        print('target %s:' % tg, outside_checks(tg), flush=True)
        ok, n, msg = certify(tg)
        print('CERTIFY V_U >= %s on the reduced domain: %s (%d boxes) %s' % (tg, ok, n, msg), flush=True)
