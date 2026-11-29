"""review_attack.py -- referee's adversarial abstract configurations for the TREE7 tree (own code, exact integer levels).

Model: levels in units of 1/U (U = 1000).  A member is a list of prime levels (ties = distinct primes).  Lemma 1 is imposed
at every binding cutoff: for each prime p (merged order), mass of all primes of a and b below p >= p - 1 - TOL.
k_model = 3 (kappa = level of the 3rd largest prime).  Each member also carries enough mass that Fact L's size argument is
meaningful (total mass >> every window).  Rows in TREE7 order: T, W(b), W(a), J(b), J(a), LL.
For each accepted configuration we check, on the configuration itself:
  - the row trichotomy for Y relative to W_X (divisor / jumper / light) is exhaustive and exclusive (by exact subset sums);
  - J(X): Lemma U on Y (own additive implementation), facts T1-T4, and the ACTUAL credit
        level(d) + max_{f | X_{<p0}} min(phi, pi0 - phi)  >=  (3/4) level(D0) - slack  >= (3/4) B_X - slack;
  - LL: Fact L (kappa_Y >= B_X for both X), and the ACTUAL credit phi_Y + min(phi_X, zeta - phi_X) >= zeta - slack,
        X = member with smaller part at zeta = min(B_a, B_b); and zeta >= kappa_X - 4e1 for both X;
  - the per-row proof saving (with the configuration's kappa) >= c - slack.
slack = a few TOL units (the model's o(1)).  Families: random; kappa_X just above 1/(2c); Y's small mass just outside W_X on
both sides; equal kappas; extremely unequal kappas; X with only k-1 primes above a tiny k-th prime.
Run: nice -n 19 python3 -I -B review_attack.py [N]
"""
from fractions import Fraction as F
import random, sys

U = 1000; TOL = 2; E1 = 1; KM = 3
c = F(122472, 100) # in units (c*U)
SLACK = 4 * TOL + 2
PAD = 12000

def mass(xs): return sum(xs)

def sums_bits(xs, cap):
    bits = 1; mask = (1 << (cap + 1)) - 1
    for p in xs:
        if p <= cap: bits |= (bits << p) & mask
    return bits

def has_div_in(xs, lo, hi):
    lo_i = max(0, -(-lo.numerator // lo.denominator)) if isinstance(lo, F) else max(0, lo)
    hi_i = int(hi) if not isinstance(hi, F) else hi.numerator // hi.denominator
    if hi_i < lo_i: return False
    bits = sums_bits(xs, hi_i)
    win = ((1 << (hi_i + 1)) - 1) ^ ((1 << lo_i) - 1)
    return bits & win != 0

def lemma1_ok(a, b):
    allp = sorted([(p, 0) for p in a] + [(p, 1) for p in b])
    cum = 0; i = 0
    while i < len(allp):
        p = allp[i][0]
        if cum < p - 1 - TOL: return False
        j = i
        while j < len(allp) and allp[j][0] == p: cum += p; j += 1
        i = j
    return True

def kappa(m): return sorted(m)[-KM]

def decompose(ps, A, B):
    """additive Lemma U, index-based ties (ps sorted increasing)."""
    S = list(range(len(ps))); Ai, Bi = A, B; qs = []
    while True:
        acc = 0; qi = None
        for idx in S:
            acc += ps[idx]
            if acc >= Ai: qi = idx; break
        if qi is None: return None
        h = [idx for idx in S if idx < qi]
        qs.append(qi); q = ps[qi]
        Ai, Bi = Ai - q, Bi - q
        g = [idx for idx in h if ps[idx] <= Bi]
        if sum(ps[i] for i in g) >= Ai:
            S = g; continue
        Pi = [idx for idx in h if ps[idx] > Bi]
        if not Pi: return 'PI_EMPTY'
        p0i = min(Pi)
        t = sum(ps[i] for i in g)
        return dict(t=t, tidx=g, p0=ps[p0i], p0i=p0i, qs=[ps[i] for i in qs], qidx=qs,
                    d=t + sum(ps[i] for i in qs), D0=ps[p0i] + sum(ps[i] for i in qs))

def window(kap):
    A = c - F(U * U, 2 * kap); B = F(kap - 2 * E1)
    return A, B

stats = {}
def bump(k, v=1): stats[k] = stats.get(k, 0) + v
bad = []

def analyse(a, b, fam):
    a = sorted(a); b = sorted(b)
    if not lemma1_ok(a, b): bump('rejected_lemma1'); return
    bump('accepted'); bump('fam_' + fam)
    ka, kb = kappa(a), kappa(b)
    if ka <= c and False: pass
    # row T
    if F(U * U, 2 * ka) >= c or F(U * U, 2 * kb) >= c:
        bump('row_T'); return
    mem = {'a': a, 'b': b}; kap = {'a': ka, 'b': kb}
    W = {X: window(kap[X]) for X in 'ab'}
    other = {'a': 'b', 'b': 'a'}
    status = {}
    for X in 'ab':
        Y = mem[other[X]]; A, B = W[X]
        assert 0 < A < B, (A, B)
        hasd = has_div_in(Y, A, B)
        small = mass([p for p in Y if p <= B])
        jump = (not hasd) and small >= A
        light = (not hasd) and small < A
        if hasd + jump + light != 1: bad.append(('trichotomy', fam, a, b));
        status[X] = 'W' if hasd else ('J' if jump else 'L')
    # rows in order
    if status['b'] == 'W': bump('row_Wb'); return
    if status['a'] == 'W': bump('row_Wa'); return
    for X in ('b', 'a'):
        if status[X] == 'J':
            bump('row_J' + X)
            Xm = mem[X]; Ym = mem[other[X]]; A, B = W[X]
            r = decompose(Ym, A, B)
            if r is None or r == 'PI_EMPTY': bad.append(('lemmaU', fam, r, a, b)); return
            okT1 = r['D0'] > B; okT2 = 2 * r['p0'] < r['D0']
            okT3 = r['d'] < A and sum(p for i, p in enumerate(Ym) if p < r['p0']) <= r['t'] + 0 and r['p0'] > B - A
            # n_{<p0} = t (index based: primes strictly below p0 in level, plus tied ones before p0i, are t's)
            below = sorted(i for i, p in enumerate(Ym) if i < r['p0i'])
            okT3b = below == sorted(r['tidx']) or sum(Ym[i] for i in below) == r['t']
            if not (okT1 and okT2 and okT3 and okT3b): bad.append(('T1-3', fam, r, a, b))
            if not (4 * (r['d'] - r['t']) + 2 * r['p0'] > 3 * r['D0']): bad.append(('T4', fam, r))
            pi0 = r['p0']
            fs = [p for p in Xm if p < pi0]
            bits = sums_bits(fs, pi0); best = None
            for phi in range(pi0 + 1):
                if bits >> phi & 1:
                    v = min(phi, pi0 - phi)
                    if best is None or v > best: best = v
            credit = r['d'] + best
            bump('J_minmargin_vs_3/4D0', 0)
            m1 = credit - F(3, 4) * r['D0']; m2 = credit - F(3, 4) * B
            stats['J_min_credit-3/4D0'] = min(stats.get('J_min_credit-3/4D0', 10**9), m1)
            if m1 < -SLACK or m2 < -SLACK: bad.append(('J_credit', fam, float(m1), float(m2), r, a, b))
            sav = F(U * U, 2 * kap[X]) + F(3, 4) * (kap[X] - 2 * E1)
            stats['J_min_proofsaving-c'] = min(stats.get('J_min_proofsaving-c', 10**9), sav - c)
            if sav < c - SLACK: bad.append(('J_saving', fam, float(sav)))
            return
    # LL: both light
    bump('row_LL')
    for X in 'ab':
        if not (kap[other[X]] >= W[X][1]): bad.append(('FactL', fam, X, ka, kb))
    zeta = min(W['a'][1], W['b'][1])
    for X in 'ab':
        if zeta < kap[X] - 4 * E1: bad.append(('zeta', fam, X))
    pa = mass([p for p in a if p <= zeta]); pb = mass([p for p in b if p <= zeta])
    X, Y = ('a', 'b') if pa <= pb else ('b', 'a')
    phX, phY = min(pa, pb), max(pa, pb)
    credit = phY + min(phX, zeta - phX)
    stats['LL_min_credit-zeta'] = min(stats.get('LL_min_credit-zeta', 10**9), credit - zeta)
    if credit < zeta - SLACK: bad.append(('LL_credit', fam, float(credit - zeta)))
    sav = F(U * U, 2 * kap[X]) + zeta
    if sav < c - SLACK: bad.append(('LL_saving', fam, float(sav)))

def chain(n, start, top, rng, bias=None):
    """merged sequence obeying Lemma 1 by construction, assigned to a/b; returns (a, b)."""
    a, b = [], []; cum = 0; p = start
    seq = []
    for _ in range(n):
        hi = min(cum + 1 + TOL, top)
        lo = max(1, p)
        if lo > hi: lo = hi
        p = rng.randint(lo, hi) if bias is None else bias(lo, hi, rng)
        seq.append(p); cum += p
    return seq

def assign(seq, rng, pa=0.5):
    a, b = [], []
    for p in seq: (a if rng.random() < pa else b).append(p)
    return a, b

def body(lo, hi, n, rng): return [rng.randint(lo, hi) for _ in range(n)]

def main(N):
    rng = random.Random(1129)
    for it in range(N):
        fam = rng.choice(['random', 'kappa_low', 'edge_out', 'equal', 'unequal', 'few_top', 'balancedJ'])
        if fam == 'random':
            seq = chain(rng.randint(12, 30), 1, rng.randint(500, 4000), rng)
            a, b = assign(seq, rng, rng.random())
            a += body(1, max(a + [2]), 6, rng) if False else []
            # tops
            a += [rng.randint(300, 4000) for _ in range(3)]; b += [rng.randint(300, 4000) for _ in range(3)]
        elif fam == 'kappa_low':
            k0 = 409 + rng.randint(0, 40)    # kappa_X just above 1/(2c) = 408.26 units
            seq = chain(rng.randint(10, 25), 1, k0 - 1, rng)
            a, b = assign(seq, rng, rng.random())
            a += [k0, k0 + rng.randint(0, 3000), k0 + rng.randint(0, 6000)]
            b += [rng.randint(409, 3000) for _ in range(3)]
        elif fam == 'edge_out':
            # Y's small primes clustered just below A_X and its next primes just above B_X
            kX = rng.randint(450, 2500); A, B = window(kX)
            Ai, Bi = int(A), int(B)
            seq = chain(rng.randint(8, 20), 1, max(2, Ai // 2), rng)
            X, Y = assign(seq, rng, rng.random())
            Y += [Bi + rng.randint(1, 30) for _ in range(rng.randint(0, 3))]
            X += [kX, kX + rng.randint(0, 2000), kX + rng.randint(0, 4000)]
            Y += [rng.randint(Bi + 1, Bi + 2000) for _ in range(3)]
            a, b = (X, Y) if rng.random() < 0.5 else (Y, X)
        elif fam == 'equal':
            k0 = rng.randint(420, 2000)
            seq = chain(rng.randint(10, 28), 1, k0 - 1, rng)
            a, b = assign(seq, rng, rng.random())
            a += [k0, k0 + rng.randint(0, 50), k0 + rng.randint(0, 3000)]
            b += [k0, k0 + rng.randint(0, 50), k0 + rng.randint(0, 3000)]
        elif fam == 'unequal':
            k1, k2 = rng.randint(410, 700), rng.randint(3000, 9500)
            seq = chain(rng.randint(10, 28), 1, k1 - 1, rng)
            a, b = assign(seq, rng, rng.random())
            a += [k1, k1 + rng.randint(0, 9000), k1 + rng.randint(0, 9000)]
            seq2 = chain(rng.randint(3, 8), k1, k2 - 1, rng)
            b += [p for p in seq2 if p < k2]
            b += [k2, k2 + rng.randint(0, 400), k2 + rng.randint(0, 400)]
        elif fam == 'few_top':
            # X has k-1 = 2 large primes and a tiny k-th largest prime (row T expected), or k-th at ~0.41
            kt = rng.choice([rng.randint(5, 300), rng.randint(405, 420)])
            seq = chain(rng.randint(8, 20), 1, kt, rng)
            a, b = assign(seq, rng, rng.random())
            a = [p for p in a if p <= kt] + [kt, rng.randint(2000, 9000), rng.randint(2000, 9000)]
            b += [rng.randint(409, 3000) for _ in range(3)]
        else:  # balancedJ: the TREE7 Sec. 8 extremal shape, perturbed
            k0 = 816 + rng.randint(-30, 30)
            A, B = window(k0)
            seq = chain(rng.randint(10, 22), 1, 408 + rng.randint(-20, 5), rng)
            X, Y = assign(seq, rng, 0.8)
            X += [k0, k0 + rng.randint(0, 100), k0 + rng.randint(0, 100)]
            Y += [407 + rng.randint(-5, 5), 408 + rng.randint(-5, 5)]
            Y += [814 + rng.randint(-5, 20) for _ in range(3)]
            a, b = (Y, X)
        if min(len(a), len(b)) < KM: bump('too_few'); continue
        # padding (the real members have total log ~ L >> S): primes at levels in [kappa-1, kappa] (ties allowed, below
        # r_k in the real order), until mass without the top k-1 primes >= PAD.  This is the most adversarial padding:
        # it does not change any part below kappa - 1.
        for m in (a, b):
            m.sort(); kap0 = m[-KM]
            while mass(m) - sum(m[-(KM - 1):]) < PAD: m.append(max(1, kap0 - rng.randint(0, 1))); m.sort()
        analyse(a, b, fam)

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
main(N)
for k_ in sorted(stats): print('%-28s %s' % (k_, float(stats[k_]) if isinstance(stats[k_], F) else stats[k_]))
print('problems:', len(bad))
for x in bad[:15]: print('  ', x)
print('RESULT', 'NO BREAK FOUND' if not bad else 'PROBLEMS')
