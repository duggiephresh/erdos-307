"""ref_lemmaN.py -- referee's own brute force for TREE4 Lemma N inputs (N1), (N2).  Written from scratch.

Typing follows the PROOF of Lemma S' step by step (g = h_{<=B/q}; g < A/q -> count primes of h above B/q;
g > B/q -> second jump q', h' = g_{<q'}, g' = h'_{<=B''}, ...), NOT a test of candidate type conditions.
Every type-defining inequality of Lemma S' is then re-verified, and (N1), (N2) tested exactly.

Exact arithmetic: integers (A, B rational) via Fraction / int; abstract instances as integer LEVELS (scaled logs).
(N2) exact: S1:  max(d^4, d^4 p0^2/t^4) > B^3 ;  S2,T:  max(d^4, d^4 p0^2/t^4) * A > B^4.
Controls (must fail somewhere): C1 modulus h = X_{<q} in (N2) [S1]; C2 sharper constants (S1: 0.76 log B;
S2/T: log B - 0.24 log A); C3 B^3 < A^4 (typing must fail somewhere).
Run: nice -n 19 python3 -I -B ref_lemmaN.py > ref_lemmaN.out
"""
from fractions import Fraction as Fr
from itertools import combinations
import random, math, sys

# ---------------- primality ----------------
def is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def next_prime(y):
    y = max(2, int(y))
    while not is_prime(y): y += 1
    return y

# ---------------- ops ----------------
class MulOps:
    one = 1
    mul = staticmethod(lambda x, y: x * y)
    div = staticmethod(lambda x, y: Fr(x) / Fr(y))
class AddOps:
    one = 0
    mul = staticmethod(lambda x, y: x + y)
    div = staticmethod(lambda x, y: x - y)

def prod(O, xs):
    r = O.one
    for x in xs: r = O.mul(r, x)
    return r

def has_div_in(O, primes, A, B):
    sm = [p for p in primes if p <= B]
    sums = {O.one}
    for p in sm:
        new = set()
        for s in sums:
            v = O.mul(s, p)
            if v <= B: new.add(v)
        sums |= new
    return any(A <= s <= B for s in sums)

def classify(O, primes, A, B):
    """primes sorted distinct. None if hypotheses fail; else (type, data) or ('FAIL', why)."""
    if has_div_in(O, primes, A, B): return None
    sm = [p for p in primes if p <= B]
    if prod(O, sm) < A: return None
    pre = O.one; q = None
    for p in sm:
        if O.mul(pre, p) >= A: q = p; break
        pre = O.mul(pre, p)
    hpr = [p for p in primes if p < q]; h = prod(O, hpr)
    if not (h < A and q < A and O.mul(h, q) > B and O.mul(q, A) > B): return ('FAIL', 'S0')
    Ap, Bp = O.div(A, q), O.div(B, q)
    gpr = [p for p in hpr if p <= Bp]; g = prod(O, gpr)
    if g < Ap:
        big = [p for p in hpr if p > Bp]
        if len(big) == 1:
            P = big[0]
            ok = Bp < P < q and g < Ap and O.mul(q, q) > B
            return ('S1', dict(t=g, tpr=gpr, p0=P, q=q, h=h, hpr=hpr)) if ok else ('FAIL', 'S1 ineq')
        if len(big) == 2:
            P1, P2 = big
            ok = Bp < P1 < P2 < q and g < Ap
            # q > B/sqrt(A):  q^2 A > B^2  (mult.)  /  2q + a > 2b (levels)
            ok = ok and (O.mul(O.mul(q, q), A) > O.mul(B, B))
            return ('S2', dict(t=g, tpr=gpr, p0=P1, q=q, h=h, hpr=hpr)) if ok else ('FAIL', 'S2 ineq')
        return ('FAIL', 'm=%d' % len(big))
    if g > Bp:
        pre = O.one; qp = None
        for p in gpr:
            if O.mul(pre, p) >= Ap: qp = p; break
            pre = O.mul(pre, p)
        hp_pr = [p for p in gpr if p < qp]; hp = prod(O, hp_pr)
        qq = O.mul(q, qp); App, Bpp = O.div(A, qq), O.div(B, qq)
        gp_pr = [p for p in hp_pr if p <= Bpp]; gp = prod(O, gp_pr)
        if not gp < App: return ('FAIL', "g' >= A''")
        Pi = [p for p in hp_pr if p > Bpp]
        if len(Pi) != 1: return ('FAIL', "m'=%d" % len(Pi))
        P = Pi[0]
        if sorted(hpr) != sorted(gp_pr + [P, qp]): return ('FAIL', "M' > 1")
        ok = (O.div(B, A) < qp < Ap) and (Bpp < P < qp) and gp < App and all(p <= Bpp for p in gp_pr)
        return ('T', dict(t=gp, tpr=gp_pr, p0=P, q=q, qp=qp, h=h, hpr=hpr)) if ok else ('FAIL', 'T ineq')
    return ('FAIL', 'g in [A/q, B/q]')

def lg(O, x):  # log in common units
    return math.log(x) if O is MulOps else float(x)

def test(O, typ, D, primes, A, B):
    """Return dict of results."""
    t, p0, q = D['t'], D['p0'], D['q']
    dpr = D['tpr'] + ([q] if typ != 'T' else [D['qp'], q])
    d = prod(O, dpr)
    below = [p for p in primes if p < p0]
    # gap prime facts (Lemma S'):  n_{<p0} = t, t < (A/B) p0, p0 > B/A
    gap_ok = (prod(O, below) == t) and (O.mul(t, B) < O.mul(A, p0)) and (O.mul(p0, A) > B)
    # (N1): d | n squarefree, d < A, every prime of n below p0 divides d (so n_{<=Z} = d_{<=Z} for all Z < p0)
    n1 = len(set(dpr)) == len(dpr) and set(dpr) <= set(primes) and d < A and set(below) <= set(dpr) \
         and all((p in primes) for p in dpr if p < p0)
    # (N2) exact
    if O is MulOps:
        d4 = Fr(d) ** 4; lhs4 = max(d4, d4 * Fr(p0) ** 2 / Fr(t) ** 4)
        n2 = lhs4 > Fr(B) ** 3 if typ == 'S1' else lhs4 * Fr(A) > Fr(B) ** 4
    else:
        lhs4 = 4 * d + max(0, 2 * p0 - 4 * t)
        n2 = lhs4 > 3 * B if typ == 'S1' else lhs4 > 4 * B - A
    lA, lB = lg(O, A), lg(O, B)
    L = lg(O, d) + max(0.0, 0.5 * lg(O, p0) - lg(O, t))
    rhs = 0.75 * lB if typ == 'S1' else lB - 0.25 * lA
    slack = (L - rhs) / lA
    # controls
    if typ == 'S1':
        Lh = lg(O, D['h']) + max(0.0, 0.5 * lg(O, p0) - lg(O, t))
        c1 = (Lh - 0.75 * lB) / lA < -1e-12
        c2 = (L - 0.76 * lB) / lA < -1e-12
    else:
        c1 = None
        c2 = (L - (lB - 0.24 * lA)) / lA < -1e-12
    return dict(gap=gap_ok, n1=n1, n2=n2, slack=slack, c1=c1, c2=c2)

class St:
    def __init__(s, name): s.name = name; s.n = {}; s.fail = {}; s.bad = []; s.minsl = {}; s.c1 = 0; s.c2 = {}; s.bnd = {}
    def add(s, O, primes, A, B, boundary=False):
        r = classify(O, primes, A, B)
        if r is None: return
        typ, D = r
        if typ == 'FAIL':
            s.fail[D] = s.fail.get(D, 0) + 1; return
        s.n[typ] = s.n.get(typ, 0) + 1
        if boundary: s.bnd[typ] = s.bnd.get(typ, 0) + 1
        res = test(O, typ, D, primes, A, B)
        if not (res['gap'] and res['n1'] and res['n2']):
            if len(s.bad) < 5: s.bad.append((typ, A, B, primes, res))
            s.fail['VIOLATION'] = s.fail.get('VIOLATION', 0) + 1
        if typ not in s.minsl or res['slack'] < s.minsl[typ]: s.minsl[typ] = res['slack']
        if res['c1']: s.c1 += 1
        if res['c2']: s.c2[typ] = s.c2.get(typ, 0) + 1
    def show(s):
        print('  [%s] typed: %s ; on B^3=A^4: %s' % (s.name, s.n, s.bnd))
        print('     typing failures / violations: %s' % (s.fail if s.fail else 0))
        print('     min (N2) slack in log A units: %s' % {k: '%.3e' % v for k, v in s.minsl.items()})
        print('     control C1 (h instead of d, S1) fails: %d ; control C2 (sharper constant) fails: %s' % (s.c1, s.c2))
        for b in s.bad: print('     BAD', b)
        return s.fail.get('VIOLATION', 0)

SMALLP = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]

def gen_small_int(control):
    st = St('int exhaustive, subsets<=6 of 14 primes' + (' CONTROL' if control else ''))
    pairs = []
    if not control:
        for m in (2, 3, 4): pairs.append((Fr(m ** 3), Fr(m ** 4), True))      # boundary B^3 = A^4 exactly
        for A in (10, 30, 100, 300):
            for r in (Fr(4, 3), Fr(3, 2), Fr(7, 4)):
                B = Fr(math.ceil(A ** float(r) * 1000), 1000)
                if B ** 3 >= Fr(A) ** 4: pairs.append((Fr(A), B, B ** 3 == Fr(A) ** 4))
    else:
        for m in (2, 3, 4): pairs.append((Fr(m ** 3), Fr(m ** 4) - Fr(1, 7), False))
        for A in (10, 30, 100, 300):
            B = Fr(math.floor(A ** 1.25 * 1000), 1000); pairs.append((Fr(A), B, False))
    if control:
        r = classify(MulOps, [2, 3, 5, 29], Fr(31), Fr(5487, 100))
        print('  C3 sample n = 2*3*5*29, A = 31, B = 54.87 (B^3 < A^4):', r if r is None or r[0] == 'FAIL' else r[0])
    for (A, B, bd) in pairs:
        for kk in range(2, 7):
            for comb in combinations(SMALLP, kk):
                st.add(MulOps, list(comb), A, B, bd)
    return st

def lvl_prime(lA, x):
    return next_prime(math.exp(lA * x) * random.uniform(0.999, 1.001))

def gen_target_int(control, trials):
    st = St('int targeted (Miller-Rabin primes, A up to 1e9)' + (' CONTROL' if control else ''))
    random.seed(7 + control)
    for it in range(trials):
        if random.random() < 0.5:
            m = random.randint(30, 1000); A, B = m ** 3, m ** 4 - (random.randint(1, 50) if control else 0); bd = not control
        else:
            A = random.randint(10 ** 5, 10 ** 9)
            r = random.uniform(1.15, 4 / 3) if control else random.uniform(4 / 3, 1.9)
            B = int(A ** r); bd = False
            if (B ** 3 >= A ** 4) == control: continue
        lA = math.log(A); b = math.log(B) / lA
        ty = random.choice(['S1', 'S1x', 'S2', 'T', 'T'])
        u = lambda lo, hi: random.uniform(lo, hi) if hi > lo else None
        lv = []
        if ty in ('S1', 'S1x'):
            rho = u(b / 2, 1) if ty == 'S1' else b / 2 + random.uniform(0, 0.01)     # S1x: extremal P,q ~ sqrt(B)
            pi = u(b - rho, rho) if ty == 'S1' else b - rho + random.uniform(0, 0.01)
            if pi is None: continue
            lv += [rho, pi]; room = 1 - rho; cap = b - rho
        elif ty == 'S2':
            rho = u(b - 0.5, 1)
            if rho is None: continue
            p1 = u(b - rho, min(rho, 0.5));
            if p1 is None: continue
            p2 = u(p1, min(rho, 1 - p1))
            if p2 is None: continue
            lv += [rho, p1, p2]; room = 1 - rho; cap = b - rho
        else:
            rp = u(b - 1, 0.5)
            if rp is None: continue
            rho = u(rp, 1 - rp)
            if rho is None: continue
            pi = u(b - rho - rp, rp)
            if pi is None: continue
            lv += [rho, rp, pi]; room = 1 - rho - rp; cap = b - rho - rp
        # t: a few small primes each <= cap, total < room (best effort, typing decides)
        tt = 0.0
        for _ in range(random.randint(0, 3)):
            x = random.uniform(0.01, max(0.011, min(cap, room - tt) * 0.9))
            if tt + x < room: lv.append(x); tt += x
        for _ in range(random.randint(0, 3)): lv.append(random.uniform(max(lv[0], 0.5), 1.0))   # mid primes in (q, A)
        for _ in range(random.randint(0, 2)): lv.append(b * random.uniform(1.01, 1.5))            # primes above B
        ps = sorted(set(lvl_prime(lA, x) for x in lv))
        st.add(MulOps, ps, A, B, bd)
    return st

def gen_grid(control):
    st = St('levels exhaustive grid' + (' CONTROL' if control else ''))
    if not control:
        cases = [(36, 48, 4), (36, 50, 4), (36, 54, 4), (36, 60, 4), (24, 32, 5), (30, 40, 5)]
    else:
        cases = [(36, 46, 4), (36, 47, 4), (24, 31, 5), (20, 24, 6), (20, 25, 6), (20, 26, 6)]
    for (a, b, kmax) in cases:
        bd = (3 * b == 4 * a)
        levels = list(range(1, b + 1))
        for kk in range(2, kmax + 1):
            for comb in combinations(levels, kk):
                if sum(comb) < a: continue
                st.add(AddOps, list(comb), a, b, bd)
    return st

def gen_rand_levels(control, trials):
    st = St('levels random clustered (D = 10^6)' + (' CONTROL' if control else ''))
    random.seed(99 + control); Dn = 10 ** 6; a = Dn
    for it in range(trials):
        if control: b = random.randint(int(1.1 * Dn), 4 * Dn // 3 - 1 if (4 * Dn) % 3 == 0 else 4 * Dn // 3)
        else: b = 4 * Dn // 3 + (1 if (4 * Dn) % 3 else 0) if random.random() < 0.3 else random.randint(4 * Dn // 3 + 1, 2 * Dn - 1)
        bd = (3 * b == 4 * a)
        lv = set()
        for _ in range(random.randint(2, 8)):
            j = random.randint(-20000, 20000)
            c = random.choice([b // 2, a - b // 2, b - a, a, b - a // 2, a // 2, b // 3, (b - a) // 2, None])
            x = c + j if c is not None else random.randint(1, b)
            if 0 < x <= b: lv.add(x)
        st.add(AddOps, sorted(lv), a, b, bd)
    return st

if __name__ == '__main__':
    viol = 0
    print('MAIN (B^3 >= A^4): expect 0 typing failures and 0 violations of gap facts, (N1), (N2)')
    for st in (gen_small_int(False), gen_target_int(False, 60000), gen_grid(False), gen_rand_levels(False, 150000)):
        viol += st.show() + sum(v for k, v in st.fail.items() if k != 'VIOLATION')
    print('\nCONTROL C3 (B^3 < A^4): typing must fail somewhere')
    for st in (gen_small_int(True), gen_target_int(True, 30000), gen_grid(True), gen_rand_levels(True, 60000)):
        st.show()
    print('\nRESULT main-run violations + typing failures = %d' % viol)
    sys.exit(0 if viol == 0 else 1)
