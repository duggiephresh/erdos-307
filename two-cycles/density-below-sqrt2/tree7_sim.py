"""tree7_sim.py -- TREE7: end-to-end test of the case tree on abstract configurations (exact integer levels).

Model.  A member = sorted list of prime levels, integers in units of 1/1000 (so 1000 = level 1).  Each member gets a
"body" of NB = 25 primes (the real members have ~L/S primes; 25 makes every member's mass >> every window), two top
primes, and small primes; an interleaved chain at the bottom.  Lemma 1 is imposed at every cutoff Z = p - 1 (p any prime
of either member):  mass(X_{<=Z}) + mass(Y_{<=Z}) >= Z - TOL.  Configurations violating it are rejected (they are not
cycles).  Divisor questions are decided exactly by subset-sum bitsets.  k_model = 3 (kappa = level of the 3rd largest).

For every accepted configuration the TREE7 tree is run in its order (T, W(b), W(a), J(b), J(a), LL) and:
  * coverage: exactly one row fires;
  * the row's GUARANTEED bound (the one used in the proof) is compared with the row's ACTUAL count value computed on the
    configuration (what the count really saves there):
      W(X):  actual = s_X + level(d) for the best divisor d of Y in W_X   >= s_X + A_X = c
      J(X):  Lemma U on Y w.r.t. W_X; actual = s_X + level(d) + max_f min(phi, pi0 - phi) (f over divisors of X_{<p0})
             proof bound: credit >= (3/4) level(D0) >= (3/4) B_X     [checks (T4) + the Lemma-7 choice of f in the model]
      LL:    count the member with the smaller part at zeta = min(B_X, B_Y); actual credit = delta + min(phi, zeta - phi)
             proof bound: credit >= zeta >= kappa_X - 4 e1          [also checks: light => kappa_Y > B_X]
    with tolerance TOL (the model's stand-in for o(1)).
CONTROL (must fail): constructed Lemma-T'-extremal configurations at c = 1.25 > sqrt(3/2): row J must miss c.
MUTATION (must fail): in LL count the member with the LARGER part: the bound credit >= zeta must fail somewhere.
Run: nice -n 19 python3 -I -B tree7_sim.py > tree7_sim.out
"""
from fractions import Fraction as F
import random, sys

U = 1000          # units per level 1
TOL = 3           # o(1) stand-in, in units
E1 = 2            # epsilon_1 in units
NB = 25
KM = 3            # k in the model

# ---- Lemma U (decompose copied verbatim in logic from TREE5/brute_univ.py, additive levels) ----
def subset_sums(ps, cap):
    bits = 1
    mask = (1 << (cap + 1)) - 1
    for p in ps:
        if p <= cap: bits |= (bits << p) & mask
    return bits

def has_sum_in(ps, lo, hi):
    """exists a subset sum s of ps with lo <= s <= hi (integers)."""
    if hi < 0: return False
    lo = max(lo, 0)
    bits = subset_sums([p for p in ps if p <= hi], hi)
    window = ((1 << (hi + 1)) - 1) ^ ((1 << lo) - 1)
    return (bits & window) != 0

def decompose(ps, A, B):
    """ps sorted increasing; A, B Fractions (levels in units). Jumper decomposition (TREE5 Lemma U), index-based so
    that distinct primes sharing a model level are ordered by position (real primes are distinct)."""
    Ai, Bi = A, B
    S = list(ps)
    qs = []
    def jump(S, Ai):
        acc = 0
        for i, p in enumerate(S):
            acc += p
            if acc >= Ai: return i
        return None
    i = jump(S, Ai)
    while True:
        q = S[i]; h = S[:i]
        qs.append(q)
        Ai, Bi = Ai - q, Bi - q
        g = [p for p in h if p <= Bi]
        if sum(g) < Ai:
            return dict(qs=qs, t=g, Pi=[p for p in h if p > Bi])
        S = g
        i = jump(S, Ai)
        if i is None: return None

def lemma1_ok(a, b):
    allp = sorted(set(a + b))
    for p in allp:
        Z = p - 1
        if Z < 1: continue
        if sum(x for x in a if x <= Z) + sum(x for x in b if x <= Z) < Z - TOL: return False
    return True

def kappa(m): return sorted(m)[-KM]

def run_tree(a, b, c, mutate_LL=False):
    """returns (row, actual_value, proof_bound, extra) ; levels as Fractions of 1."""
    mem = {'a': sorted(a), 'b': sorted(b)}
    kap = {X: F(kappa(mem[X])) for X in mem}               # units
    s = {X: U / (2 * kap[X]) for X in mem}                  # 1/(2 kappa) as a level (kappa in units -> kappa/U)
    Aw = {X: c * U - s[X] * U for X in mem}                 # A_X in units
    Bw = {X: kap[X] - 2 * E1 for X in mem}                  # B_X in units
    other = {'a': 'b', 'b': 'a'}
    for X in mem:
        if kap[X] <= U / (2 * c): return ('T', s[X], s[X], X)
    for X in ('b', 'a'):                                    # W(b), W(a)
        Y = other[X]; lo = int(-(-Aw[X] // 1)); hi = int(Bw[X] // 1)
        if lo <= hi and has_sum_in(mem[Y], lo, hi):
            # best divisor level in the window (actual), proof uses A_X
            bits = subset_sums([p for p in mem[Y] if p <= hi], hi)
            best = max(v for v in range(lo, hi + 1) if bits >> v & 1)
            return ('W(%s)' % X, s[X] + F(best, U), s[X] + Aw[X] / U, X)
    for X in ('b', 'a'):                                    # J(b), J(a)
        Y = other[X]
        if sum(p for p in mem[Y] if p <= Bw[X]) >= Aw[X]:
            D = decompose(mem[Y], Aw[X], Bw[X])
            assert D is not None
            t, qs, Pi = D['t'], D['qs'], D['Pi']
            if not Pi:
                print('DEBUG', Y, mem[Y], float(Aw[X]), float(Bw[X]), D); raise SystemExit
            p0 = min(Pi); d = sum(t) + sum(qs); D0 = p0 + sum(qs)
            g = [p for p in mem[X] if p < p0]
            bits = subset_sums(g, sum(g))
            gain = max(min(v, p0 - v) for v in range(0, sum(g) + 1) if bits >> v & 1)
            credit = F(d + gain, U)
            bound = F(3, 4) * F(D0, U)
            return ('J(%s)' % X, s[X] + credit, s[X] + F(3, 4) * Bw[X] / U, (X, credit, bound, D0 > Bw[X]))
    # LL
    zeta = min(Bw['a'], Bw['b'])
    phi = {X: sum(p for p in mem[X] if p <= zeta) for X in mem}
    X = min(mem, key=lambda X: (phi[X], X)) if not mutate_LL else max(mem, key=lambda X: (phi[X], X))
    Y = other[X]
    credit = F(phi[Y] + min(phi[X], zeta - phi[X]), U)
    light_ok = kap[Y] > Bw[X] - TOL and kap[X] > Bw[Y] - TOL
    return ('LL', s[X] + credit, s[X] + zeta / U, (X, credit, zeta / U, light_ok))

def chain(top, owners):
    """interleaved doubling chain: each new prime = 1 + total so far, until total >= top; random owners."""
    a, b = [], []; tot = 0
    while tot < top:
        p = max(1, tot)
        (a if random.random() < owners else b).append(p); tot += p
    return a, b

def gen():
    ka = random.choice([random.randint(410, 1400), random.randint(780, 860)])
    kb = ka + random.choice([0, 0, random.randint(-6, 6), random.randint(-300, 300)])
    kb = max(410, kb)
    top = random.randint(20, 900)
    ca, cb = chain(top, random.random())
    a, b = list(ca), list(cb)
    for (m, kk) in ((a, ka), (b, kb)):
        spread = random.choice([0, 3, 20, 100])
        m += [kk + random.randint(0, spread) for _ in range(NB)]
        m += [random.randint(kk, 3000), random.randint(kk, 3000)]
        cc = F(12247, 1000)
        Ak = int(1224.7 - 500000 / kk)
        pts = [Ak // 2, kk // 2, kk - Ak // 2, Ak, kk - 4, Ak - 1, (kk - 4) // 2 + 1, kk // 3]
        for _ in range(random.randint(0, 4)):
            m.append(max(1, random.choice(pts) + random.randint(-15, 15)))
    a = sorted(a); b = sorted(b)        # distinct primes may share a level
    return a, b


def gen_J():
    """perturbations of the Lemma-T'-extremal family: Y a jumper w.r.t. W_X, X with a dense small part."""
    kx = random.randint(430, 1400)
    ky = kx + random.randint(-6, 3)
    Ax = int(1224.7 - 500000 / kx); Bx = kx - 2 * E1
    lo_ = max(5, Bx // 2 - 40); top = random.randint(lo_, max(lo_ + 1, Ax - 2))
    xs, ys = chain(top, random.choice([1.0, 0.95, 0.85]))
    j = random.choice([1, 1, 2])
    Pl = random.randint(max(2, Bx // 2 - 30), Bx // 2 + 5)
    ql = Bx - Pl + random.randint(1, 30)
    Y = ys + [Pl, ql] + ([random.randint(ql, max(ql + 1, Ax - 1))] if j == 2 else [])
    Y += [ky + random.randint(0, 2) for _ in range(NB)] + [random.randint(ky, 3000) for _ in range(2)]
    X = xs + [kx + random.randint(0, 2) for _ in range(NB)] + [random.randint(kx, 3000) for _ in range(2)]
    return (sorted(X), sorted(Y)) if random.random() < 0.5 else (sorted(Y), sorted(X))

def gen_LL():
    """both bodies at (nearly) the same level, both small parts below the windows' lower ends."""
    kx = random.randint(430, 1400); ky = kx + random.randint(-4, 4)
    top = random.randint(20, max(21, kx - 10))
    xs, ys = chain(top, random.random())
    X = xs + [kx + random.randint(0, 3) for _ in range(NB)] + [random.randint(kx, 3000) for _ in range(2)]
    Y = ys + [ky + random.randint(0, 3) for _ in range(NB)] + [random.randint(ky, 3000) for _ in range(2)]
    return sorted(X), sorted(Y)

random.seed(20261129)
GENS = [gen, gen_J, gen_LL]
c = F(12247, 10000)
stats = {}; worst = {}; nacc = 0; bad = []
for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 12000):
    a, b = GENS[it % 3]()
    if not lemma1_ok(a, b): continue
    nacc += 1
    row, actual, bound, extra = run_tree(a, b, c)
    key = row[0] if row[0] in 'TWJ' else row
    stats[key] = stats.get(key, 0) + 1
    if key == 'J':
        X, credit, b34, D0gtB = extra
        if not D0gtB or credit < b34 - F(TOL, U) or actual < bound - F(TOL, U): bad.append((row, a, b, float(actual), float(bound)))
    elif key == 'LL':
        X, credit, z, light_ok = extra
        if not light_ok or credit < z - F(TOL, U): bad.append((row, a, b, float(actual), float(bound)))
    elif key == 'W':
        if actual < bound: bad.append((row, a, b, float(actual), float(bound)))
    m = actual - bound
    if key not in worst or m < worst[key][0]: worst[key] = (m, float(actual), float(bound))
print('accepted configurations (Lemma 1 at every cutoff): %d' % nacc)
print('rows fired: %s' % stats)
for kk, (m, ac, bd) in sorted(worst.items()):
    print('  row %-3s worst (actual - proof bound) = %+.4f   (actual %.4f, bound %.4f)' % (kk, float(m), ac, bd))
print('violations of the proof bounds (beyond TOL): %d' % len(bad))
for e in bad[:3]: print('  EXAMPLE', e)

# ---- CONTROL: Lemma-T'-extremal configuration, at c = 1.25 (must fail row J) and at c = 1.2247 (value printed) ----
print()
X_chain = [1, 1, 2, 4, 8, 16, 32, 64, 128, 152]       # b's small part (dense, total 408)
bconf = sorted(X_chain + [816] * NB + [1500, 1600])
aconf = sorted([407, 408] + [814] * NB + [1700, 1800])
print('T-prime-extremal configuration: Lemma 1 at every cutoff:', lemma1_ok(aconf, bconf))
for cc in (F(12247, 10000), F(125, 100)):
    row, actual, bound, extra = run_tree(aconf, bconf, cc)
    print('  c = %.4f : row %s, count value %.5f, proof bound %.5f, c - value = %+.5f  %s' %
          (float(cc), row, float(actual), float(bound), float(cc - actual),
           ('CONTROL FAILS AS REQUIRED' if cc > F(1225, 1000) else '(model: e1 = 0.002, unit 0.001; the proof bound is what is tested)') if actual < cc else ''))
# the alternative count on the same configuration (count the jumper a: modulus b's small part, pin on q):
ka = F(kappa(aconf), U); sa = 1 / (2 * ka)
alt = sa + F(sum(X_chain), U) + F(min(408, 814 - 4 - 408), U)
print('  alternative count (count a = the jumper; modulus b_{<B} = %d units; pin on q at zeta = B_a): %.5f' % (sum(X_chain), float(alt)))

# ---- MUTATION: LL counting the larger part ----
random.seed(5); mb = 0; mn = 0
for it in range(6000):
    a, b = gen_LL()
    if not lemma1_ok(a, b): continue
    row, actual, bound, extra = run_tree(a, b, c, mutate_LL=True)
    if row == 'LL':
        mn += 1
        X, credit, z, lo = extra
        if credit < z - F(TOL, U): mb += 1
print('MUTATION (LL counts the larger part): LL cases %d, bound violated %d  (must be > 0)' % (mn, mb))
