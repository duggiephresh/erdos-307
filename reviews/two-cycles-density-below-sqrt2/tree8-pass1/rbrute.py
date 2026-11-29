"""rbrute.py -- referee's own exact brute force of the combinatorial inputs of TREE8 (Lemma U consequences).
Independent implementation of the Lemma U construction (TREE5 §3) on real squarefree integers; all comparisons exact
(integers / Fractions).  Checks, for every jumper Y of a window [A, B]:
  U1 d | Y, d < A ; U2 Y_{<p0} = t, t*B < A*p0 ; U3 p0 < q_j < ... < q_1, q_i*A > B ; U4 D0 = p0 q1..qj > B
  "q1 below top": Y_{<=q1} = h1*q1 < A^2 (so q1 < r_k(Y) once Y/(top k-1 primes) >= A^2)
  Fact N' structure: every prime r of Y with r > q1 is coprime to t and r*t is NOT in [A, B]
  (J2) j >= 2: (d/t)^6 p0^3 > D0^5   (i.e. sigma + pi/2 > (5/6) ell),  and ell > log B
  (M2) j = 1, |Pi| >= 2: t p0^2 < A
  (S1) j = 1, |Pi| = 1: p0 < q1, (d/t)^4 p0^2 > D0^3 (rho + pi/2 > (3/4) ell)
Controls (must FAIL somewhere): (J2) with 6/7; (S1) with 5/6 (S1 is genuinely weaker than J2); (M2) with t p0^3 < A.
Mutation (must FAIL somewhere): p0 := max Pi in (M2).
Windows: wide (B = A^theta, theta in (1.05, 4)) and narrow (theta in (1.001, 1.05)), A up to 10^7.
"""
import random, sys
from fractions import Fraction as F
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
N_IT = int(sys.argv[2]) if len(sys.argv) > 2 else 200000

def primes(n):
    s = bytearray([1])*(n+1); s[0:2] = b'\x00\x00'
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
PR = primes(3000)

def prod(xs):
    r = 1
    for x in xs: r *= x
    return r

def has_div_in(ps, A, B):
    # exact: is there a divisor e of prod(ps) with A <= e <= B ?  (subset products, pruned above B)
    vals = {1}
    for p in ps:
        new = set()
        for v in vals:
            w = v*p
            if w <= B: new.add(w)
        vals |= new
    return any(A <= v for v in vals)

def lemmaU(ps, A, B):
    """ps increasing primes; A < B Fractions. Own implementation of TREE5's construction."""
    Ai, Bi = A, B; G = list(ps); qs = []
    while True:
        acc = 1; q = None
        for p in G:
            acc *= p
            if acc >= Ai: q = p; break
        if q is None: return ('noq', None)
        h = [p for p in G if p < q]
        qs.append(q)
        Ai, Bi = Ai/q, Bi/q
        g = [p for p in h if p <= Bi]
        if prod(g) < Ai:
            Pi = [p for p in h if p > Bi]
            return ('ok', dict(qs=qs, t=g, Pi=Pi, h=h))
        G = g

st = dict(jump=0, J2=0, M2=0, S1=0, viol=0, cJ2=0, cS1=0, cM2=0, mut=0, narrow=0)
viol_examples = []
def V(name, ps, A, B):
    st['viol'] += 1
    if len(viol_examples) < 10: viol_examples.append((name, ps, float(A), float(B)))

for it in range(N_IT):
    narrow = random.random() < 0.4
    m = random.randint(3, 12)
    pool = PR[:random.choice([30, 80, 200, 430])]
    ps = sorted(random.sample(pool, min(m, len(pool))))
    A = F(random.randint(20, 10**7))
    th = random.uniform(1.001, 1.05) if narrow else random.uniform(1.05, 4.0)
    B = F(int(float(A)**th) + random.randint(1, 5))
    if B <= A: continue
    Y = prod(ps)
    if prod([p for p in ps if p <= B]) < A: continue          # light
    if has_div_in(ps, A, B): continue                         # has a divisor in the window
    stt, D = lemmaU(ps, A, B)
    if stt != 'ok' or not D['Pi']:
        V('U0', ps, A, B); continue
    st['jump'] += 1; st['narrow'] += narrow
    qs, t, Pi, h = D['qs'], D['t'], D['Pi'], D['h']
    p0 = min(Pi); T = prod(t); Q = prod(qs); d = T*Q; D0 = p0*Q; j = len(qs)
    if not (Y % d == 0 and d < A): V('U1', ps, A, B)
    if not (prod([p for p in ps if p < p0]) == T and T*B < A*p0): V('U2', ps, A, B)
    if not (all(qs[i] > qs[i+1] for i in range(j-1)) and p0 < qs[-1] and all(q*A > B for q in qs)): V('U3', ps, A, B)
    if not (D0 > B and Y % D0 == 0): V('U4', ps, A, B)
    q1 = qs[0]
    if not (prod([p for p in ps if p <= q1]) < A*A): V('q1top', ps, A, B)
    for r in ps:
        if r > q1:
            if T % r == 0 or (A <= r*T <= B): V("N'", ps, A, B)
    if j >= 2:
        st['J2'] += 1
        if not (Q**6 * p0**3 > D0**5): V('J2', ps, A, B)
        if not (Q**14 * p0**7 > D0**12): st['cJ2'] += 1
    elif len(Pi) >= 2:
        st['M2'] += 1
        if not (T*p0*p0 < A): V('M2', ps, A, B)
        if not (T*p0**3 < A): st['cM2'] += 1
        if not (T*max(Pi)**2 < A): st['mut'] += 1
    else:
        st['S1'] += 1
        if not (p0 < q1 and Q**4 * p0**2 > D0**3): V('S1', ps, A, B)
        if not (Q**6 * p0**3 > D0**5): st['cS1'] += 1

print('jumpers %d (narrow windows %d): S1 %d, M2 %d, depth>=2 %d' % (st['jump'], st['narrow'], st['S1'], st['M2'], st['J2']))
print('violations of U1-U4, q1-below-top, N\' structure, (J2), (M2), (S1 3/4): %d' % st['viol'])
for e in viol_examples: print('  VIOL', e)
print('CONTROL (J2) with 6/7 fails: %d (must be > 0)' % st['cJ2'])
print('CONTROL (S1) with 5/6 fails: %d (must be > 0)' % st['cS1'])
print('CONTROL (M2) t p0^3 < A fails: %d (must be > 0)' % st['cM2'])
print('MUTATION p0 := max Pi in (M2) fails: %d (must be > 0)' % st['mut'])
good = st['viol'] == 0 and st['cJ2'] > 0 and st['cS1'] > 0 and st['cM2'] > 0 and st['mut'] > 0
print('RESULT', 'PASS' if good else 'FAIL')
