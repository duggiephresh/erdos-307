# Referee tests on the census pickles. Both signs: + (#313 side, a), - (Giuga side, b).
import pickle, math, random, itertools, sys
from fractions import Fraction
big = pickle.load(open('/tmp/ref_census_10000000.pkl','rb'))
X = 10**7
def a_of(ps, sign):
    m = math.prod(ps)
    if len(ps) == 1:
        return m-1 if sign > 0 else 1
    s = sum(m//q for q in ps); inv = pow(s, -1, m)
    return (-inv) % m if sign > 0 else inv % m
# 0. definition cross-check: c*(m/q) = -/+1 mod q and least c with c*sum1/q +/- 1/m integer (small m)
bad = 0
for (m, j, ap, am, ps) in big[:20000]:
    for q in ps:
        if (ap*(m//q)+1) % q or (am*(m//q)-1) % q: bad += 1
    S = sum(Fraction(1, q) for q in ps)
    if m < 3000:
        cp = next(c for c in range(1, m) if (c*S + Fraction(1, m)).denominator == 1)
        cm = next(c for c in range(1, m) if (c*S - Fraction(1, m)).denominator == 1)
        if cp != ap or cm != am: bad += 1
print('0 definition/brute cross-check failures:', bad)
# 1. Lemma D both signs: all divisors of m for m <= 2e5, plus 20000 random m <= 1e7
random.seed(1)
sample = [t for t in big if t[0] <= 200000] + random.sample(big, 20000)
fails = {1: 0, -1: 0}; pairs = 0
for (m, j, ap, am, ps) in sample:
    for r in range(1, j+1):
        for sub in itertools.combinations(ps, r):
            d = math.prod(sub); t = m//d; pairs += 1
            for sign, c in ((1, ap), (-1, am)):
                if (c*t - a_of(list(sub), sign)) % d: fails[sign] += 1
print('1 Lemma D pairs', pairs, 'fails', fails)
# 2. Lemma P (+) and analogue (-) ; W' every proper divisor e both signs; S consecutive divisors
def check_all(m, j, c, ps, sign):
    out = {}
    p = ps[-1]; s = m//p
    out['P'] = p <= c*s + (1 if sign > 0 else -1) if not (sign < 0 and c*s - 1 == 0) else True
    w = True
    for r in range(0, j):
        for sub in itertools.combinations(ps, r):
            e = math.prod(sub); rest = [q for q in ps if q not in sub]
            bound = (c*len(rest) + (1 if sign > 0 else 0))*e
            if min(rest) > bound: w = False
    out['W'] = w
    H = j*c + (1 if sign > 0 else 0)
    divs = sorted(math.prod(sub) for r in range(j+1) for sub in itertools.combinations(ps, r))
    worst = max(divs[i+1]/divs[i] for i in range(len(divs)-1))
    out['S'] = worst <= H; out['ratio'] = worst/H
    return out
for sign in (1, -1):
    cnt = {'P': 0, 'W': 0, 'S': 0}; worst = 0; n = 0
    for (m, j, ap, am, ps) in big:
        if m > 2*10**6: break
        c = ap if sign > 0 else am
        o = check_all(m, j, c, ps, sign); n += 1
        for k in cnt:
            if not o[k]: cnt[k] += 1
        worst = max(worst, o['ratio'])
    print('2 sign', sign, 'm<=2e6 composite squarefree:', n, 'failures', cnt, 'worst ratio/H %.3f' % worst)
# 3. counts
def count(sign, C=None, tau=None, Xmax=X):
    k = 0
    for (m, j, ap, am, ps) in big:
        if m > Xmax: break
        c = ap if sign > 0 else am
        if C is not None and c <= C: k += 1
        if tau is not None and c**round(1/tau) <= m if tau in (0.25, 1/3, 0.5) else (tau is not None and c <= m**tau): k += 1
    return k
for sign in (1, -1):
    print('3 sign', sign, 'N(C;1e7) for C=1,2,10,100,1000:', [count(sign, C=C) for C in (1, 2, 10, 100, 1000)])
    for tau in (0.25, 1/3, 0.5):
        print('   N_tau', round(tau, 3), [count(sign, tau=tau, Xmax=10**e) for e in (4, 5, 6, 7)])
print('   a=1 list', [t[0] for t in big if t[2] == 1])
print('   weak Giuga (b=1) list', [t[0] for t in big if t[3] == 1])
# 4. Theorem B bound vs data, both signs (J=8 at 1e7)
J = 8
for sign in (1, -1):
    for C in (1, 10, 100):
        H = J*C + (1 if sign > 0 else 0)
        print('4 sign', sign, 'C', C, 'bound (2C+1)sqrt(XH)+C(H+1) = %.0f' % ((2*C+1)*math.sqrt(X*H) + C*(H+1)), 'actual', count(sign, C=C))
