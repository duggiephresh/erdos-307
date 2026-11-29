"""ref_adv.py -- referee's adversarial level-model search for TREE8 Layer 0 (independent of tree8_sim.py).

Model: a member = list of distinct prime levels (units of S); the k_model largest are its top primes; kappa = smallest top
level.  Lemma 1 imposed at every cutoff z in [ZFLOOR, max level): lev(a_{<=z}) + lev(b_{<=z}) >= z - TOL.
Configurations are generated BASE the Layer-0 binding point kappa* = sqrt(3/5) and around role switches
(kappa_Y near A_X, near B_X; mu + tau near A_X / B_X; S1 <-> M2 <-> J2 by moving P_2 / q_2 across thresholds).
For every configuration that reaches row JL or JJ we check, exactly as the proof uses them:
  (U1)-(U4), (M2), (J2) for the jumper's Lemma U data (index-based construction, subset sums for divisor questions);
  Fact L, Fact N, Fact N', "q1 below the top";  JJ: tau_U + tau_V >= pi_U;
  and the row's proof bound (max(T', CJ) with CJ as in Lemma CJ, J2 by T', JJ average) >= c - TOL_C.
The model's own epsilon is e1m = 0.002 (so bounds may fall below c by O(e1m); we report the minimum and the configuration).
"""
import random, itertools, math, sys

C = 1.29099
E1 = 0.002
KM = 3
TOL = 0.003
ZFLOOR = 0.03
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
N = int(sys.argv[2]) if len(sys.argv) > 2 else 40000


def lev_le(xs, z): return sum(v for v in xs if v <= z + 1e-12)


def has_div_in(xs, A, B):
    sums = {0.0}
    for v in sorted(xs):
        if v > B: break
        sums |= {s + v for s in sums if s + v <= B + 1e-12}
    return any(A - 1e-12 <= s <= B + 1e-12 for s in sums)


def lemma1_ok(a, b):
    cuts = sorted(set(a + b))
    top = max(cuts)
    for z in [ZFLOOR] + [v - 1e-9 for v in cuts] + cuts:
        if z < ZFLOOR or z >= top: continue
        if lev_le(a, z) + lev_le(b, z) < z - TOL: return False
    return True


def kappa(xs): return sorted(xs)[-KM]


def window(kX): return C - 1 / (2 * kX), kX - 2 * E1


def lemma_U(n, A, B):
    """index-based Lemma U on level list n (distinct levels).  Returns dict or None if not a jumper."""
    n = sorted(n)
    if lev_le(n, B) < A or has_div_in(n, A, B): return None
    G = list(n); Ai, Bi = A, B; qs = []
    while True:
        acc = 0.0; q = None
        for v in sorted(G):
            acc += v
            if acc >= Ai - 1e-12: q = v; break
        if q is None: return {'bad': 'no q'}
        qs.append(q)
        h = [v for v in G if v < q]
        Ai, Bi = Ai - q, Bi - q
        g = [v for v in h if v <= Bi + 1e-12]
        if sum(g) >= Ai - 1e-12:
            G = g; continue
        t = g; Pi = [v for v in h if v > Bi + 1e-12]
        return {'q': qs, 't': sum(t), 'tprimes': t, 'Pi': Pi, 'p0': min(Pi) if Pi else None}


def gen_member(kap, rng, kind):
    """kind: 'X' (light-ish: small dense part + top), 'Y' (jumper: t, P, q(s), top)."""
    top = sorted(kap + abs(rng.gauss(0, 0.004)) * (i > 0) + 0.0007 * i for i in range(KM))
    small = []
    s = rng.uniform(0.02, 0.06)
    tot = rng.uniform(0.15, 0.5)
    while sum(small) < tot:
        small.append(s); s *= rng.uniform(1.15, 1.9)
    if kind == 'X':
        return sorted(set(round(v, 6) for v in small + top))
    return small, top


def rand_config(rng):
    kX = rng.choice([math.sqrt(0.6), rng.uniform(0.6, 1.0), math.sqrt(0.6) + rng.gauss(0, 0.01)])
    AX, BX = window(kX)
    # mu: near kappa (branch B), near A_X (Aii/Ai), or random
    mode = rng.random()
    if mode < 0.45: mu = kX + rng.uniform(-3 * E1, 2 * E1)
    elif mode < 0.75: mu = AX - abs(rng.gauss(0, 0.01))
    else: mu = rng.uniform(1 / (2 * C) + 0.01, kX + 2 * E1)
    X = gen_member(kX, rng, 'X')
    # jumper Y: t (tiny primes), p0 (and maybe P2), q1 (and maybe q2), top at mu
    tau = rng.choice([0.0, rng.uniform(0, 0.2), max(0.0, BX - mu + rng.uniform(0, 0.01))])
    tp = []
    if tau > 0:
        s = rng.uniform(0.01, 0.04)
        while sum(tp) < tau - 1e-9: tp.append(min(s, tau - sum(tp))); s *= 1.7
    typ = rng.choice(['S1', 'S1', 'M2', 'J2'])
    rho = rng.uniform(BX / 2, min(AX - tau, BX)) if AX - tau > BX / 2 else BX / 2
    pi = max(BX - rho + rng.uniform(0, 0.02), max(tp, default=0) + 0.01)
    pi = min(pi, rho - 0.001)
    Y = tp + [pi, rho]
    if typ == 'M2': Y.append(pi + rng.uniform(0.0005, 0.05))
    if typ == 'J2': Y.append(rho - rng.uniform(0.0005, 0.05))
    top = sorted(mu + 0.0007 * i + abs(rng.gauss(0, 0.003)) * (i > 0) for i in range(KM))
    Y = sorted(set(round(v, 6) for v in Y + top))
    return kX, X, Y


def CJ_value(Y, X, U, kY):
    """proof bound of Lemma CJ (as stated) on actual levels."""
    zeta = kY - 2 * E1
    tau = U['t']; pi = U['p0']; qs = U['q']; rho1 = qs[0]; rhoj = qs[-1]; sig = sum(qs)
    G = [min(2 * pi, zeta) - tau]
    if rho1 <= zeta:
        G.append((pi - tau) + max(0, min(pi, rhoj - pi)) + min(sig, zeta - sig))
        if len(qs) == 1 and len(U['Pi']) == 1: G.append(min(2 * rho1, zeta) - tau)
    elif len(qs) == 1 and len(U['Pi']) == 1:
        G.append(min(2 * rho1, zeta) - tau)
    return 1 / (2 * kY) + max(G)


stats = {}; worst = {}; viol = []
for it in range(N):
    rng = random
    kX, X, Y = rand_config(rng)
    if rng.random() < 0.5: a, b = X, Y
    else: a, b = Y, X
    if not lemma1_ok(a, b): stats['rej_L1'] = stats.get('rej_L1', 0) + 1; continue
    ka, kb = kappa(a), kappa(b)
    if min(ka, kb) <= 1 / (2 * C): stats['T'] = stats.get('T', 0) + 1; continue
    Aa, Ba = window(ka); Ab, Bb = window(kb)
    if has_div_in(a, Ab, Bb) or has_div_in(b, Aa, Ba): stats['W'] = stats.get('W', 0) + 1; continue
    ja = lev_le(a, Bb) >= Ab; jb = lev_le(b, Ba) >= Aa
    row = {(True, False): 'JL(b)', (True, True): 'JJ', (False, True): 'JL(a)', (False, False): 'LL'}[(ja, jb)]
    stats[row] = stats.get(row, 0) + 1
    if row == 'LL':
        # Fact L both ways
        for (P_, kP, Q_, kQ) in ((a, ka, b, kb), (b, kb, a, ka)):
            if kP < window(kQ)[1] - 1e-9: viol.append(('FactL-LL', a, b))
        v = min(1 / (2 * ka) + min(Ba, Bb), 1 / (2 * kb) + min(Ba, Bb))
        worst['LL'] = min(worst.get('LL', 9), v); continue
    def dataU(Yv, kXv):
        AX, BX = window(kXv); U = lemma_U(Yv, AX, BX)
        return AX, BX, U
    if row == 'JJ':
        Aa_, Ba_, Ua = dataU(a, kb); Ab_, Bb_, Ub = dataU(b, ka)
        if Ua is None or Ub is None or 'bad' in Ua or 'bad' in Ub: viol.append(('U-JJ', a, b)); continue
        if Ua['p0'] < Ub['p0']: U, V, kU, kV, BU, BV = Ua, Ub, ka, kb, Bb, Ba   # U = member with smaller gap prime
        else: U, V, kU, kV, BU, BV = Ub, Ua, kb, ka, Ba, Bb
        if U['t'] + V['t'] < U['p0'] - TOL: viol.append(('JJ-tau', a, b))
        # T' credits: count V with U's data, count U with V's data
        TV = 1 / (2 * kV) + sum(U['q']) + U['p0'] / 2 + U['t'] / 2
        TU = 1 / (2 * kU) + sum(V['q']) + V['p0'] / 2 + V['t'] / 2
        worst['JJ'] = min(worst.get('JJ', 9), max(TV, TU)); continue
    if row == 'JL(b)': Yv, Xv, kYv, kXv = a, b, ka, kb
    else: Yv, Xv, kYv, kXv = b, a, kb, ka
    AX, BX, U = dataU(Yv, kXv)
    if U is None or 'bad' in U: viol.append(('U', Xv, Yv)); continue
    AY, BY = window(kYv)
    tau, pi, qs = U['t'], U['p0'], U['q']; sig = sum(qs); ell = pi + sig
    typ = 'S1' if len(qs) == 1 and len(U['Pi']) == 1 else ('M2' if len(qs) == 1 else 'J2')
    zX = BX - AX
    chk = {
        'U1': tau + sig < AX + 1e-9, 'U2': tau < pi - zX + 1e-9, 'U3': all(pi < q for q in qs) and all(q > zX - 1e-9 for q in qs),
        'U4': ell > BX - 1e-9, 'FactL': kYv <= kXv + 2 * E1 + 1e-9,
        'FactN': kYv < AX + 1e-9 or kYv > BX - 1e-9, 'FactNp': kYv + tau < AX + 1e-9 or kYv + tau > BX - 1e-9,
        'q1top': qs[0] < kYv, 'lightmod': lev_le(Xv, BY) < AY,
    }
    if typ == 'M2': chk['M2'] = 2 * pi + tau < AX + 1e-9
    if typ == 'J2': chk['J2'] = sig + pi / 2 > 5 * ell / 6 - 1e-9
    bad = [kk for kk, vv in chk.items() if not vv]
    if bad: viol.append((bad, typ, Xv, Yv))
    T = 1 / (2 * kXv) + sig + pi / 2 + tau / 2
    val = T if typ == 'J2' else max(T, CJ_value(Yv, Xv, U, kYv))
    key = 'JL-' + typ
    if val < worst.get(key, (9,))[0]: worst[key] = (val, round(kXv, 4), round(kYv, 4), round(tau, 4), round(pi, 4), [round(q, 4) for q in qs])

print('referee adversarial level model: c = %.5f, model e1 = %.3f, k_model = %d, N = %d' % (C, E1, KM, N))
print('row counts:', stats)
for kk in sorted(worst): print('  %-6s min proof bound = %s' % (kk, worst[kk]))
print('violations of facts used by the proof:', len(viol))
for v in viol[:10]: print('  ', v)
