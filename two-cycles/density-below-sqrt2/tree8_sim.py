"""tree8_sim.py -- TREE8: end-to-end test of the Layer-0 and Layer-1 case trees on abstract configurations.

Model (as TREE7/tree7_sim.py): a member = sorted list of prime levels, integers in units of 1/1000.  Bodies of NB = 25
primes, two top primes, small primes.  Lemma 1 is imposed at every cutoff Z = p - 1:  mass(a_{<=Z}) + mass(b_{<=Z}) >= Z - TOL;
violating configurations are rejected.  Divisor questions: exact subset sums.  k_model = 3.  e1 = E1 units, o(1) = TOL units.

Layer-0 tree (PROOF.md Sec. 4): T, W(b), W(a), then  a jumper for W_b:  b light for W_a -> JL(b), else JJ;
                                                       b jumper for W_a (a light for W_b) -> JL(a);  else LL.
For every accepted configuration:
  * coverage: exactly one row;
  * structural facts used by the proof:  Fact L (X light for W_Y => kappa_X >= B_Y), Fact N / N' (r_k(Y), r_k(Y) t not in W_X),
    (T1)-(T4), |Pi| >= 2 => 2 pi + tau <= A_X, depth >= 2 => sigma + pi/2 >= (5/6) B_X, JJ: tau_U + tau_V >= pi_U;
  * every count's ACTUAL value on the configuration (computed exactly as the count is defined) versus the FORMULA the proof
    uses for it:  T'  >= s_X + sigma + pi/2 + tau/2;   CJ >= s_Y + (min(2 rho, zeta) - tau)  [S1]  /  (min(2 pi, zeta) - tau) [j=1];
    (tolerance for CJ: TOL + 2 units = the Lemma-1 slack plus two unit losses from the model's cutoffs p - 1, q - 1)
    and the row's certified combination (S1: max >= (2/3)T'_f + (1/3)CJ_f; JJ: max >= (1/2)(s_V + B_V) + (1/2)(s_U + (3/4)B_U));
  * Layer 1: row J value max(T', J^vdC) >= s_X + kappa_X - 4 e1.
CONTROL: a constructed Lemma-1-consistent JL-S1 configuration at kappa = sqrt(3/5): its row value is ~ sqrt(5/3) (< 1.30).
MUTATIONS (must fail somewhere): (M1) the S1 formula min(2 rho, zeta) - tau used for |Pi| >= 2;  (M2) the CJ formula without
  the -tau;  (M3) LL counting the larger part (TREE7's mutation).
Run: nice -n 19 python3 -I -B tree8_sim.py 30000 > tree8_sim.out
"""
from fractions import Fraction as F
import random, sys

U = 1000; TOL = 3; E1 = 2; NB = 25; KM = 3
C0 = F(129099, 100)       # Layer 0 c in units
C1 = F(141420, 100)       # Layer 1 c in units

def subset_bits(ps, cap):
    bits = 1; mask = (1 << (cap + 1)) - 1
    for p in ps:
        if p <= cap: bits |= (bits << p) & mask
    return bits
def has_sum_in(ps, lo, hi):
    if hi < 0: return False
    lo = max(lo, 0)
    bits = subset_bits([p for p in ps if p <= hi], hi)
    return (bits & (((1 << (hi + 1)) - 1) ^ ((1 << lo) - 1))) != 0

def decompose(ps, A, B):
    """TREE5 Lemma U, index-based (as TREE7)."""
    Ai, Bi = A, B; S = list(ps); qs = []
    def jump(S, Ai):
        acc = 0
        for i, p in enumerate(S):
            acc += p
            if acc >= Ai: return i
        return None
    i = jump(S, Ai)
    while True:
        q = S[i]; h = S[:i]; qs.append(q)
        Ai, Bi = Ai - q, Bi - q
        g = [p for p in h if p <= Bi]
        if sum(g) < Ai: return dict(qs=qs, t=g, Pi=[p for p in h if p > Bi])
        S = g; i = jump(S, Ai)
        if i is None: return None

def lemma1_ok(a, b):
    for p in sorted(set(a + b)):
        Z = p - 1
        if Z >= 1 and sum(x for x in a if x <= Z) + sum(x for x in b if x <= Z) < Z - TOL: return False
    return True

def kappa(m): return sorted(m)[-KM]

def tprime(X, Y, D, s):
    """actual Lemma T' value (count X, modulus d = t q1..qj, pin a divisor of X_{<p0}) and its formula."""
    t, qs, Pi = D['t'], D['qs'], D['Pi']; p0 = min(Pi)
    d = sum(t) + sum(qs); g = [p for p in X if p < p0]
    bits = subset_bits(g, sum(g))
    gain = max(min(v, p0 - v) for v in range(0, sum(g) + 1) if bits >> v & 1)
    sigma, tau = sum(qs), sum(t)
    return s + F(d + gain, U), s + F(sigma, U) + F(p0, 2 * U) + F(tau, 2 * U)

def cj(X, Y, D, sY, zeta, AY, mutate=None):
    """actual CJ value (count the jumper Y; modulus X_{<=zeta}; pins p0 at q1 - 1 and q1 at zeta, or p0 at zeta)."""
    t, qs, Pi = D['t'], D['qs'], D['Pi']; p0 = min(Pi); q1 = qs[0]
    tau = sum(t); rho = q1; pi = p0
    delta = sum(p for p in X if p <= zeta)
    adm = delta < AY
    if q1 <= zeta:
        gain = max(0, min(pi, (q1 - 1) - pi)) + max(0, min(rho, zeta - rho))
    elif p0 <= zeta:
        gain = max(0, min(pi, zeta - pi))
    else:
        gain = 0
    actual = sY + F(delta + gain, U)
    s1 = (len(qs) == 1 and len(Pi) == 1)
    if s1 or mutate == 'M1': G = min(2 * rho, zeta) - tau
    else: G = min(2 * pi, zeta) - tau
    if mutate == 'M2': G += tau
    return actual, sY + F(G, U), adm

def run_tree(a, b, c, layer, mutate=None):
    mem = {'a': sorted(a), 'b': sorted(b)}; other = {'a': 'b', 'b': 'a'}
    kap = {X: kappa(mem[X]) for X in mem}
    s = {X: F(U, 2 * kap[X]) for X in mem}                    # 1/(2 kappa), as a level
    Aw = {X: c - s[X] * U for X in mem}                       # units
    Bw = {X: kap[X] - 2 * E1 for X in mem}
    out = dict(viol=[])
    def V(msg): out['viol'].append(msg)
    for X in mem:
        if kap[X] <= U / (2 * c): out.update(row='T'); return out
    for X in ('b', 'a'):
        Y = other[X]; lo = int(-(-Aw[X] // 1)); hi = int(Bw[X] // 1)
        if lo <= hi and has_sum_in(mem[Y], lo, hi): out.update(row='W'); return out
    jumper = {X: sum(p for p in mem[other[X]] if p <= Bw[X]) >= Aw[X] for X in mem}   # jumper[X]: other[X] jumper for W_X
    if layer == 1:
        for X in ('b', 'a'):
            if jumper[X]:
                Y = other[X]; D = decompose(mem[Y], Aw[X], Bw[X]); p0 = min(D['Pi'])
                tp, _ = tprime(mem[X], mem[Y], D, s[X])
                ell = p0 + sum(D['qs'])
                vdc = s[X] + F(ell, U) if (ell - F(p0, 2) <= kap[X] - 4 * E1 and kap[X] <= 2 * U) else 0
                val = max(tp, vdc)
                if val < s[X] + F(kap[X] - 4 * E1 - TOL, U): V('L1 J bound')
                out.update(row='J', val=val, bound=s[X] + F(kap[X] - 4 * E1, U)); return out
    if jumper['b'] or jumper['a']:
        if jumper['b'] and jumper['a']:
            Ds = {X: decompose(mem[other[X]], Aw[X], Bw[X]) for X in mem}    # Ds[X]: decomposition of other[X] for W_X
            # U := the member with the smaller gap prime (its decomposition is w.r.t. W_V)
            p = {other[X]: min(Ds[X]['Pi']) for X in mem}                    # p[M] = gap prime of member M
            Um = min(mem, key=lambda M: (p[M], M)); Vm = other[Um]
            tauU = sum(Ds[Vm]['t']); tauV = sum(Ds[Um]['t'])
            if tauU + tauV < p[Um] - TOL - 1: V('JJ tau')   # cutoff p_U - 1 loses one unit
            vals = [tprime(mem[X], mem[other[X]], Ds[X], s[X])[0] for X in mem]
            bound = F(1, 2) * (s[Vm] + F(Bw[Vm], U)) + F(1, 2) * (s[Um] + F(3, 4) * F(Bw[Um], U))
            if max(vals) < bound - F(TOL, U): V('JJ bound')
            out.update(row='JJ', val=max(vals), bound=bound); return out
        X = 'b' if jumper['b'] else 'a'; Y = other[X]
        # X is light for W_Y here (else JJ)
        if sum(p for p in mem[X] if p <= Bw[Y]) >= Aw[Y]: V('JL: X not light')
        if kap[X] < Bw[Y] - TOL: V('Fact L')
        D = decompose(mem[Y], Aw[X], Bw[X]); t, qs, Pi = D['t'], D['qs'], D['Pi']; p0 = min(Pi)
        tau, sigma = sum(t), sum(qs); ell = p0 + sigma; mu = kap[Y]
        if not (ell > Bw[X] and 2 * p0 < ell and sum(t) + sigma < Aw[X] and sigma + F(p0, 2) > F(3, 4) * ell): V('T1-T4')
        if Aw[X] + TOL < mu < Bw[X] - TOL: V('Fact N')
        if Aw[X] + TOL < mu + tau < Bw[X] - TOL: V("Fact N'")
        typ = 'S1' if (len(qs) == 1 and len(Pi) == 1) else ('M2' if len(qs) == 1 else 'J2')
        if typ == 'M2' and 2 * p0 + tau > Aw[X] + TOL: V('M2 2pi+tau<=A')
        tp, tpf = tprime(mem[X], mem[Y], D, s[X])
        if tp < tpf - F(TOL, U): V("T' formula")
        if typ == 'J2':
            if F(sigma) + F(p0, 2) < F(5, 6) * Bw[X] - TOL: V('J2 5/6')
            out.update(row='JL-J2', val=tp, bound=s[X] + F(5, 6) * F(Bw[X], U)); return out
        zeta = Bw[Y]
        cjv, cjf, adm = cj(mem[X], mem[Y], D, s[Y], zeta, Aw[Y], mutate=mutate)
        if not adm: V('CJ modulus not admissible')
        if cjv < cjf - F(TOL + 2, U): V('CJ formula' + ('' if not mutate else ' (mutated %s)' % mutate))
        val = max(tp, cjv)
        comb = F(2, 3) * tpf + F(1, 3) * cjf
        if typ == 'S1' and val < comb - F(TOL + 2, U): V('S1 combination')
        out.update(row='JL-' + typ, val=val, bound=comb if typ == 'S1' else None); return out
    zeta = min(Bw['a'], Bw['b'])
    phi = {X: sum(p for p in mem[X] if p <= zeta) for X in mem}
    X = min(mem, key=lambda X: (phi[X], X)) if mutate != 'M3' else max(mem, key=lambda X: (phi[X], X))
    Y = other[X]
    credit = phi[Y] + min(phi[X], zeta - phi[X])
    if credit < zeta - TOL: V('LL credit' + (' (mutated)' if mutate else ''))
    if kap[Y] < Bw[X] - TOL or kap[X] < Bw[Y] - TOL: V('LL Fact L')
    out.update(row='LL', val=s[X] + F(credit, U), bound=s[X] + F(zeta, U)); return out

# ---------------- generators ----------------
def chain(top, owners, gap=1.0):
    a, b = [], []; tot = 0
    while tot < top:
        p = max(1, int(tot * gap)) if tot else 1
        (a if random.random() < owners else b).append(p); tot += p
    return a, b

def gen_JL(c):
    """X (counted by T') with a small part; Y a jumper for W_X of type S1 / |Pi|>=2 / depth 2; mu ~ kappa or mu < A_X."""
    kx = random.randint(560, 1100)
    Ax = int(c - F(500000, kx)); Bx = kx - 2 * E1
    typ = random.choice(['S1', 'S1', 'M2', 'J2'])
    tau = random.choice([0, random.randint(0, 40), random.randint(0, 160)])
    if typ == 'S1':
        P = random.randint(max(1, Bx // 2 - 60), Bx // 2 + 5); q = max(P + 1, Bx - P + random.randint(1, 25))  # distinct levels (real primes are distinct)
        Ysm = [P, q]
    elif typ == 'M2':
        P1 = random.randint(max(2, (Ax - tau) // 4), max(3, (Ax - tau) // 2 - 2)); P2 = P1 + random.randint(1, 30)
        q = max(P2 + 1, Bx - P1 + random.randint(1, 20)); Ysm = [P1, P2, q]
    else:
        P = random.randint(max(2, Bx // 4), max(3, Bx // 3 + 10)); q2 = P + random.randint(1, 30)
        q1 = max(q2 + 1, Bx - P - q2 + random.randint(1, 20)); Ysm = [P, q2, q1]
    # Y's t: a few small primes of total ~tau, all below min(Ysm)
    t = []
    while sum(t) < tau:
        t.append(random.randint(1, max(1, min(tau - sum(t), min(Ysm) // 3 + 1))))
    if random.random() < 0.6: ky = kx + random.randint(-2, 3)
    else:
        hi_ = max(421, Ax - tau - 1); ky = random.randint(min(hi_ - 1, max(420, Ax - tau - 120)), hi_)
    Y = t + Ysm + [ky + random.randint(0, 2) for _ in range(NB)] + [random.randint(max(ky, 2200), 3000) for _ in range(2)]
    # X's small part: a gappy chain covering Lemma 1 below the Y-structure
    top = random.randint(max(5, min(Ysm) - tau - 10), max(6, min(Ysm) + 40))
    gapf = random.choice([1.0, 1.0, 0.5])
    xs, _ = chain(top, 1.0, gapf)
    if random.random() < 0.5 and tau > 20:   # gaps of size ~ tau (as Lemma 7 allows)
        xs = [max(1, tau)] * max(1, (top + tau - 1) // max(1, tau))
    X = xs + [kx + random.randint(0, 2) for _ in range(NB)] + [random.randint(max(kx, 2200), 3000) for _ in range(2)]
    return (sorted(X), sorted(Y)) if random.random() < 0.5 else (sorted(Y), sorted(X))

def gen_JJ(c):
    """both members jumpers for each other's windows (S1-like small structures on both sides)."""
    k = random.randint(560, 1100); ky = k + random.randint(-2, 2)
    out = []
    Ps = []
    for kk in (k, ky):
        B = kk - 2 * E1
        P = random.randint(max(2, B // 2 - 50), B // 2); q = max(P + 1, B - P + random.randint(1, 20)); Ps.append((P, q))
    top = random.randint(max(5, min(Ps)[0] - 40), min(Ps)[0] - 1)
    xs, ys = chain(top, random.random(), random.choice([1.0, 0.6]))
    X = xs + list(Ps[0]) + [k + random.randint(0, 2) for _ in range(NB)] + [random.randint(2200, 3000) for _ in range(2)]
    Y = ys + list(Ps[1]) + [ky + random.randint(0, 2) for _ in range(NB)] + [random.randint(2200, 3000) for _ in range(2)]
    return sorted(X), sorted(Y)

def gen_mixed(c):
    ka = random.randint(420, 1300); kb = ka + random.choice([0, random.randint(-8, 8), random.randint(-300, 300)])
    kb = max(420, kb)
    ca, cb = chain(random.randint(20, 900), random.random())
    a, b = list(ca), list(cb)
    for (m, kk) in ((a, ka), (b, kb)):
        m += [kk + random.randint(0, random.choice([0, 3, 20])) for _ in range(NB)] + [random.randint(kk, 3000) for _ in range(2)]
        for _ in range(random.randint(0, 4)): m.append(random.randint(1, kk))
    return sorted(a), sorted(b)

def gen_LL(c):
    kx = random.randint(430, 1400); ky = kx + random.randint(-4, 4)
    xs, ys = chain(random.randint(20, max(21, kx - 10)), random.random())
    X = xs + [kx + random.randint(0, 3) for _ in range(NB)] + [random.randint(kx, 3000) for _ in range(2)]
    Y = ys + [ky + random.randint(0, 3) for _ in range(NB)] + [random.randint(ky, 3000) for _ in range(2)]
    return sorted(X), sorted(Y)

def simulate(layer, c, N, seed):
    random.seed(seed)
    stats = {}; worst = {}; nacc = 0; viols = []; vals = {}
    gens = [gen_JL, gen_JL, gen_mixed, gen_LL, gen_JJ]
    for it in range(N):
        a, b = gens[it % 5](c)
        if not lemma1_ok(a, b): continue
        nacc += 1
        o = run_tree(a, b, c, layer)
        r = o['row']; stats[r] = stats.get(r, 0) + 1
        if o['viol']: viols.append((r, o['viol'], a, b))
        if 'val' in o:
            v = o['val'] - c / U
            if r not in vals or v < vals[r][0]: vals[r] = (v, float(o['val']))
            if o.get('bound') is not None:
                m = o['val'] - o['bound']
                if r not in worst or m < worst[r]: worst[r] = m
    return nacc, stats, worst, viols, vals

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
for layer, c in ((0, C0), (1, C1)):
    nacc, stats, worst, viols, vals = simulate(layer, c, N, 20261129 + layer)
    print('=== LAYER %d tree at c = %.5f : %d configurations accepted (Lemma 1 at every cutoff) ===' % (layer, float(c / U), nacc))
    print('rows fired:', dict(sorted(stats.items())))
    for r in sorted(worst): print('  row %-6s worst (actual count value - proof bound) = %+.4f' % (r, float(worst[r])))
    for r in sorted(vals): print('  row %-6s smallest row value - c = %+.4f (value %.4f)' % (r, float(vals[r][0]), vals[r][1]))
    print('violations of structural facts / count formulas (beyond TOL): %d' % len(viols))
    for v in viols[:3]: print('  EXAMPLE', v[0], v[1])
    print()

# ---------------- CONTROL ----------------
print('=== CONTROL: constructed JL-S1 configuration at kappa = 0.775 (Layer-0 binding point, kappa* = sqrt(3/5)) ===')
X = sorted([130, 130] + [775] * NB + [2500, 2600])
Y = sorted([1, 1, 2, 4, 8, 16, 32, 64] + [386, 387] + [773] * NB + [2700, 2800])     # t = 128 (chain), P = 386, q = 387
print('Lemma 1 at every cutoff:', lemma1_ok(X, Y))
for cc in (C0, F(1300 * 1)):
    o = run_tree(X, Y, cc, 0)
    print('  c = %.5f : row %s, row value %.5f, c - value = %+.5f, violations %s %s' %
          (float(cc / U), o['row'], float(o['val']), float(cc / U - o['val']), o['viol'],
           'CONTROL FAILS AS REQUIRED' if cc / U > o['val'] and cc > C0 else ''))
o = run_tree(X, Y, C1, 1)
print('  Layer 1 at c = %.5f : row %s, value %.5f (bound %.5f)' % (float(C1 / U), o['row'], float(o['val']), float(o['bound'])))
print()
# ---------------- MUTATIONS ----------------
for mut, label in (('M1', 'S1 formula min(2rho, zeta) - tau used for |Pi| >= 2'), ('M2', 'CJ formula without -tau'),
                   ('M3', 'LL counts the larger part')):
    random.seed(7); nv = 0; nn = 0
    for it in range(6000):
        a, b = (gen_JL if mut != 'M3' else gen_LL)(C0)
        if not lemma1_ok(a, b): continue
        o = run_tree(a, b, C0, 0, mutate=mut)
        if mut == 'M1' and o['row'] != 'JL-M2': continue
        if mut == 'M2' and not o['row'].startswith('JL-') or (mut == 'M2' and o['row'] == 'JL-J2'): continue
        if mut == 'M3' and o['row'] != 'LL': continue
        nn += 1
        if any('mutated' in v for v in o['viol']): nv += 1
    print('MUTATION %s (%s): applicable cases %d, violated %d  (must be > 0)' % (mut, label, nn, nv))
