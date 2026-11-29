"""ref_sim.py -- referee's independent adversarial simulation of the TREE7 tree (written without reading tree7_sim.py
beyond its docstring).  Levels are integers in units of 1/U.  A member = small primes + a body (one or two levels, each
replicated so the body mass exceeds every window: the stand-in for ~L/S primes) + KM top primes.  Lemma 1 at every
cutoff is imposed as the chain condition  mass(a_<p) + mass(b_<p) >= p - TOL  for every non-top prime p (cutoff p-1).
Checks on every accepted configuration:
  coverage (exactly one of T, W(b), W(a), J(b), J(a), LL);
  W: the divisor found satisfies H1 (d <= B_X <= kappa_X - 2e1);
  J: Lemma U run on Y (index-based, own implementation from TREE5 Sec.3 text): U0 sanity, T1-T4, d < A, p0 < A,
     pin-cutoff Pi0 > 0 (p0 > B - A), H1 (d < A_X <= kappa_X - 3e1), and the Lemma-7 pin claim:
     max_{f | X_<p0} min(phi, pi0 - phi) >= pi0/2 - tau/2 - TOL; credit lam_D + pin >= 3/4 l - TOL >= 3/4 B_X - TOL;
  LL: Fact L (kappa_Y >= B_X), Lemma 1 at zeta (phi_a + phi_b >= zeta - TOL), H1 (Y_<=zeta < A_X), credit >= zeta - TOL;
  every row's proof bound >= c_model - TOL', where c_model accounts for the model's larger e1.
Run: nice -n 19 python3 -I -B ref_sim.py N seed
"""
import random, sys
from fractions import Fraction as F
U = 10000; E1 = 2; TOL = 4; KM = 3
C = F(sys.argv[3]) if len(sys.argv) > 3 else F(122472, 100000)
MUT = sys.argv[4] if len(sys.argv) > 4 else ''
N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
KSTAR = 8165   # sqrt(2/3)

def sums_bits(levels, cap):
    bits = 1; mask = (1 << (cap + 1)) - 1
    for p in levels:
        if p <= cap: bits = bits | ((bits << p) & mask)
    return bits
def has_sum(levels, lo, hi):           # lo, hi integers (units), inclusive
    if hi < 0: return None
    lo = max(lo, 0)
    b = sums_bits(levels, hi) >> lo
    if b == 0: return None
    return lo + (b & -b).bit_length() - 1   # smallest sum in window
def ceilF(x): return -((-x.numerator) // x.denominator)
def floorF(x): return x.numerator // x.denominator

class Member:
    def __init__(s, small, body, top):
        s.small = sorted(small); s.body = sorted(body); s.top = sorted(top)
        s.kappa = s.top[0]
        reps = []
        for b in s.body: reps += [b] * (10 * U // b + 3)
        # all primes as (level, id), sorted; ids break ties (real primes are distinct)
        allp = [(p, 0, i) for i, p in enumerate(s.small)] + [(p, 1, i) for i, p in enumerate(reps)] + \
               [(p, 2, i) for i, p in enumerate(s.top)]
        s.primes = sorted(allp)
    def mass_le(s, z):  return sum(p for p, _, _ in s.primes if p <= z)
    def levels_le(s, z): return [p for p, _, _ in s.primes if p <= z]

def window(X):
    kap = F(X.kappa, U)
    if kap <= 1 / (2 * C): return None
    A = (C - 1 / (2 * kap)) * U; B = F(X.kappa - 2 * E1)
    return A, B

def lemmaU(Y, A, B):
    G = list(Y.primes); Ai, Bi = A, B; qs = []
    for _ in range(200):
        acc = 0; qi = None
        for i, pr in enumerate(G):
            acc += pr[0]
            if acc >= Ai: qi = i; break
        assert qi is not None, 'U0: q_i does not exist'
        q = G[qi]; h = G[:qi]
        assert q[0] < Ai and sum(p for p, _, _ in h) < Ai and sum(p for p, _, _ in h) + q[0] > Bi, 'U0 fails'
        qs.append(q); Ai -= q[0]; Bi -= q[0]
        g = [pr for pr in h if pr[0] <= Bi]
        if sum(p for p, _, _ in g) >= Ai:
            G = g; continue
        Pi = [pr for pr in h if pr[0] > Bi]
        assert Pi, 'Pi empty'
        return g, qs, min(Pi)
    raise RuntimeError('depth')

stats = dict(T=0, Wb=0, Wa=0, Jb=0, Ja=0, LL=0, rejected=0)
viol = []; worst = {}
def note(row, val):
    if row not in worst or val < worst[row][0]: worst[row] = (val, cur)

def chain_ok(a, b):
    tops = set((p, 2, i) for p, k_, i in a.primes if k_ == 2) | set((p, 2, i) for p, k_, i in b.primes if k_ == 2)
    allp = sorted([(pr, 'a') for pr in a.primes] + [(pr, 'b') for pr in b.primes])
    mass = 0
    for pr, who in allp:
        if pr[1] != 2 and pr[0] > 50 and pr[0] > mass + TOL: return False
        mass += pr[0]
        if mass > 12 * U: return True
    return True

def gen_struct():
    def pick_kappa():
        r = random.random()
        if r < 0.5: return KSTAR + random.randint(-300, 300)
        if r < 0.6: return int(U / (2 * float(C))) + random.randint(1, 60)
        if r < 0.7: return 7071 + random.randint(-200, 200)
        return random.randint(4100, 25000)
    ka = pick_kappa()
    kb = ka + random.choice([0, 1, 2, 3, -1, -2, -3, 4, -4, 5, -5]) if random.random() < 0.5 else pick_kappa()
    def win(kap):
        kf = F(kap, U)
        if kf <= 1 / (2 * C): return None
        return int((C - 1 / (2 * kf)) * U), kap - 2 * E1
    wa, wb = win(ka), win(kb)
    if wa is None or wb is None: return None
    small = {'a': [], 'b': []}
    # one member dense ("supplier"), the other sparse, or both moderate
    dense = random.choice('ab')
    for w in 'ab':
        Aot, Bot = (wb if w == 'a' else wa)     # window this member's divisors must face
        if w == dense or random.random() < 0.3:
            target = random.randint(Aot // 3, max(Aot // 3 + 1, Aot + Aot // 4))
            seed = random.randint(5, 40); small[w] += [2] * (5 * seed); m = 10 * seed
            while m < target:
                p = min(m + random.randint(-TOL, TOL), target - m + random.randint(0, 30))
                p = max(p, 11); small[w].append(p); m += p
        else:
            small[w] += [2] * random.randint(0, 15)
            pool = [Bot // 2, Bot // 2 + random.randint(-20, 20), (Bot - Aot) + random.randint(0, 40), Aot // 2,
                    random.randint(1, Aot), KSTAR // 2 + random.randint(-10, 10)]
            for _ in range(random.choice([1, 2, 2, 3])):
                small[w].append(max(11, random.choice(pool)))
    def body(kap, Bot):
        r = random.random()
        if r < 0.6: return [random.randint(min(kap, Bot + 1), kap)]
        if r < 0.8: return [kap]
        return sorted(set([random.randint(max(20, kap // 3), kap), kap]))
    ba = body(ka, wb[1]); bb = body(kb, wa[1])
    topa = [ka] + [random.randint(ka, min(10 * U, ka + random.choice([1, 50, 3000]))) for _ in range(KM - 1)]
    topb = [kb] + [random.randint(kb, min(10 * U, kb + random.choice([1, 50, 3000]))) for _ in range(KM - 1)]
    return Member(small['a'], ba, topa), Member(small['b'], bb, topb)

def gen():
    if random.random() < 0.8:
        r = gen_struct()
        if r is not None: return r
    mode = random.random()
    # kappa choices, adversarial near thresholds
    def pick_kappa():
        r = random.random()
        if r < 0.35: return KSTAR + random.randint(-150, 150)
        if r < 0.45: return int(U / (2 * float(C))) + random.randint(-3, 40)
        if r < 0.55: return 7071 + random.randint(-100, 100)
        return random.randint(3000, 30000)
    ka = pick_kappa()
    r = random.random()
    kb = ka + random.choice([0, 1, 2, 3, -1, -2, -3, 2 * E1, -2 * E1]) if r < 0.4 else pick_kappa()
    kb = max(kb, 1000)
    pool = []
    for kap in (ka, kb):
        kf = F(kap, U)
        if kf > 1 / (2 * C):
            A = int((C - 1 / (2 * kf)) * U); B = kap - 2 * E1
            pool += [A, B, A // 2, B // 2, B - A, (B - A) // 2, (B - A) // 2 + 1, B // 2 + 1, A - 1, A + 1, B + 1, B - 1,
                     kap // 2, kap // 3, (3 * A) // 4]
    pool += [KSTAR // 2, 4080, 4083, 4090]
    pool = [p for p in pool if p > 0]
    small = {'a': [], 'b': []}
    seed = {'a': random.randint(0, 60), 'b': random.randint(1, 60)}
    for w in 'ab': small[w] += [2] * (5 * seed[w])     # dense seed (level 0.0002 primes: o(1))
    mass = 10 * (seed['a'] + seed['b'])
    nsmall = random.randint(0, 9)
    levels = sorted(random.choice(pool) + random.randint(-5, 5) if random.random() < 0.7 else random.randint(20, 9000)
                    for _ in range(nsmall))
    for p in levels:
        if p <= 0: continue
        if p > mass + TOL: continue
        small[random.choice('ab')].append(p); mass += p
    def body_for(kap):
        nb = random.choice([1, 1, 2])
        cands = [p for p in pool if p <= kap] + [kap, kap - random.randint(0, 50), random.randint(max(1, kap // 4), kap)]
        return sorted(set(max(20, min(kap, random.choice(cands))) for _ in range(nb)))
    ba = body_for(ka); bb = body_for(kb)
    lo = min(ba[0], bb[0])
    if lo > mass + TOL:                                  # lowest body must satisfy the chain
        cap = mass + TOL
        if ba[0] <= bb[0]: ba = sorted(set([max(20, min(cap, ka))] + ba[1:]))
        else: bb = sorted(set([max(20, min(cap, kb))] + bb[1:]))
    lo = min(ba[0], bb[0])
    # mid primes: anywhere in [lo, own kappa] (chain automatic above the lowest body)
    for w, kap in (('a', ka), ('b', kb)):
        for _ in range(random.choice([0, 0, 1, 2, 3])):
            p = random.choice(pool) + random.randint(-5, 5) if random.random() < 0.7 else random.randint(lo, max(lo, kap))
            if lo <= p <= kap: small[w].append(p)
    topa = [ka] + [random.randint(ka, min(10 * U, ka + random.choice([1, 50, 3000]))) for _ in range(KM - 1)]
    topb = [kb] + [random.randint(kb, min(10 * U, kb + random.choice([1, 50, 3000]))) for _ in range(KM - 1)]
    return Member(small['a'], ba, topa), Member(small['b'], bb, topb)

cmodel = C - F(3, 2) * F(E1, U)   # rows use e1 = E1/U in the model; J min = sqrt(3/2) - 1.5 e1_model
cmodel = min(cmodel, F(3, 2) ** 0 * C)  # (kept explicit)
acc = 0
for it in range(N):
    a, b = gen()
    if not chain_ok(a, b): stats['rejected'] += 1; continue
    acc += 1; cur = (a.small, a.body, a.top, b.small, b.body, b.top)
    rows = []
    wa, wb = window(a), window(b)
    if wa is None or wb is None:
        stats['T'] += 1
        X = a if wa is None else b
        note('T', F(U, 2 * X.kappa) - C if X.kappa * 2 * C > U else F(0)); continue
    # row W(b): a has a divisor in W_b
    def W(Y, X, w):
        A, B = w
        d = has_sum(Y.levels_le(floorF(B)), ceilF(A), floorF(B))
        return d
    d = W(a, b, wb)
    if d is not None:
        stats['Wb'] += 1
        if not (d <= b.kappa - 2 * E1): viol.append(('W H1', cur))
        note('W', F(U, 2 * b.kappa) + F(d, U) * 0 + (wb[0] / U) - C); continue
    d = W(b, a, wa)
    if d is not None:
        stats['Wa'] += 1
        if not (d <= a.kappa - 2 * E1): viol.append(('W H1', cur))
        note('W', F(U, 2 * a.kappa) + wa[0] / U - C); continue
    def J(Y, X, w, tag):
        A, B = w
        if Y.mass_le(floorF(B)) < A: return False
        t, qs, p0 = lemmaU(Y, A, B)
        if MUT == 'tbig': t = [pr for pr in Y.primes if pr < qs[-1]]
        tau = sum(p for p, _, _ in t); Q = sum(q[0] for q in qs); dl = tau + Q; D0 = p0[0] + Q
        # exact (index-based) facts, and level facts with TOL slack for equal model levels (real primes distinct)
        reasons = []
        if not D0 > B: reasons.append('T1 D0>B')
        if not 2 * p0[0] < D0 + TOL: reasons.append('T2')
        if not dl < A: reasons.append('d<A')
        if not p0 < qs[-1]: reasons.append('p0<qj(index)')
        if not p0[0] > B - A - TOL: reasons.append('p0>B/A')
        if not 4 * (dl - tau) + 2 * p0[0] > 3 * D0 - 2 * TOL: reasons.append('T4')
        if not p0[0] < A: reasons.append('p0<A')
        below = [pr for pr in Y.primes if pr < p0]
        if sorted(below) != sorted(t): reasons.append('Y_<p0 = t')
        okT = not reasons
        if not okT: viol.append(('T1-T4/U ' + tag, cur, reasons))
        if not (dl < A and A <= X.kappa - 3 * E1): viol.append(('J H1', cur))
        pi0 = p0[0] - 1
        g = [p for p, _, _ in X.primes if p <= pi0]
        bits = sums_bits(g, pi0); best = 0; s = 0; bb_ = bits
        while bb_:
            low = (bb_ & -bb_).bit_length() - 1
            best = max(best, min(low, pi0 - low)); bb_ &= bb_ - 1
        if MUT == 'fwhole': best = min(sum(g), pi0 - sum(g))
        if best < F(pi0, 2) - F(tau, 2) - TOL: viol.append(('J pin (Lemma 7)', cur, best, pi0, tau))
        credit = dl + best
        if credit < F(3, 4) * D0 - TOL or credit < F(3, 4) * B - TOL: viol.append(('J credit', cur))
        bound = F(U, 2 * X.kappa) + F(3, 4) * (X.kappa - 2 * E1) / U
        note('J', bound - C + F(3, 2) * F(E1, U))      # structural row value, with model e1 compensated
        note('J_actual', F(U, 2 * X.kappa) + F(credit, U) - C)
        return True
    if J(a, b, wb, 'Jb'): stats['Jb'] += 1; continue
    if J(b, a, wa, 'Ja'): stats['Ja'] += 1; continue
    stats['LL'] += 1
    Ab, Bb = wb; Aa, Ba = wa
    if not (a.kappa >= Bb - TOL and b.kappa >= Ba - TOL): viol.append(('Fact L', cur))
    zeta = floorF(min(Ba, Bb))
    pa, pb = a.mass_le(zeta), b.mass_le(zeta)
    if pa + pb < zeta - TOL: viol.append(('LL Lemma1', cur))
    X, Y, px, py, AX = (a, b, pa, pb, Aa) if (pa <= pb) != (MUT == 'LLlarger') else (b, a, pb, pa, Ab)
    if not (py < AX): viol.append(('LL H1', cur))
    credit = py + min(px, zeta - px)
    if credit < zeta - TOL: viol.append(('LL credit', cur))
    note('LL', F(U, 2 * X.kappa) + F(credit, U) - C)

print('configurations generated %d, accepted %d (chain/Lemma-1 rejected %d)' % (N, acc, stats['rejected']))
print('rows:', {k: v for k, v in stats.items() if k != 'rejected'})
print('violations: %d' % len(viol))
for v in viol[:10]: print('  ', v[0], v[2:] if len(v) > 2 else '', str(v[1])[:300])
for r, (v, cfg) in sorted(worst.items()):
    print('worst %-9s value - c = %+.6f   cfg %s' % (r, float(v), str(cfg)[:200]))
