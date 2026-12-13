"""One-step closing of a parent (P, Q) by one added prime on each side (anatomy/NOTE-4.md section 1).

Given disjoint sets P, Q of primes (or pairwise-coprime integers > 1) and a target ratio a/b (default 1), decide whether
there are primes p, q, not in P u Q, with (Sum_{P+p} 1/x)(Sum_{Q+q} 1/x) = a/b.

Notation: M = prod P, A = M * Sum_P 1/x, N = prod Q, B = N * Sum_Q 1/x, T = MN.
  ratio 1:   gap D = MN - AB. Appending p to P and q to Q gives the child gap d = Dpq - ANp - MBq - MN, and
             (Dp - MB)(Dq - AN) = T^2 + Dd  (the play identity). For primes the frame (C2) forces the closers
                 p = (N^2 + MB)/D,   q = (M^2 + AN)/D,
             and when gcd(D, MN) = 1 one of the two divisibilities implies the other.
  ratio a/b: D_r = aMN - bAB, X = bMB, Y = bAN, Z = bMN; the child gap is D_r pq - Xq - Yp - Z, and it vanishes iff
                 (D_r p - X)(D_r q - Y) = XY + D_r Z = ab T^2,
             so every closing pair comes from a divisor of ab T^2 (enumerated here; T's primes are known).

Primality: 'prime' is proved for numbers below 3.3e24; above that the verdict is a BPSW probable prime and is flagged as
such (confirm with a proving program, e.g. PARI/GP isprime, before claiming anything).

Run: python3 -I closing.py --selftest
     python3 -I closing.py --P 2 3 7 --Q 29 --ratio 1/29
     python3 -I closing.py --P 2 3 5 --Q 7 11            (ratio 1)
"""
import argparse
import os
import sys
from math import gcd, prod

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arith307 import MA, frame, primality  # noqa: E402


def forced_closers(P, Q):
    """Ratio 1. Return a report dict for the forced closers of (P, Q)."""
    f = frame(P, Q)
    M, A, N, B, D = f['M'], f['A'], f['N'], f['B'], f['D']
    rep = dict(ratio='1', M=M, A=A, N=N, B=B, D=D, closes=False)
    if D == 0:
        rep['note'] = 'D = 0: (P, Q) is already a solution'
        return rep
    if D < 0:
        rep['note'] = 'D < 0: the forced closers are negative; no one-step close'
        return rep
    X, Y = N * N + M * B, M * M + A * N
    rep.update(X=X, Y=Y, unit=gcd(D, M * N) == 1, x_integral=X % D == 0, y_integral=Y % D == 0)
    if X % D or Y % D:
        rep['note'] = 'forced closers not integral'
        return rep
    x, y = X // D, Y // D
    used = set(P) | set(Q)
    rep.update(p=x, q=y, p_status=primality(x), q_status=primality(y))
    rep['closes'] = (x > 1 and y > 1 and x != y and x not in used and y not in used
                     and rep['p_status'] != 'composite' and rep['q_status'] != 'composite')
    rep['note'] = 'one-step close' if rep['closes'] else 'integral closers, but not two added primes'
    return rep


def _factor_small(n, bound=10 ** 6):
    fac, k = {}, 2
    while k * k <= n and k <= bound:
        while n % k == 0:
            fac[k] = fac.get(k, 0) + 1
            n //= k
        k += 1
    if n > 1:
        if k * k <= n:
            raise ValueError('could not factor %d by trial division' % n)
        fac[n] = fac.get(n, 0) + 1
    return fac


def ratio_closers(P, Q, a, b, max_divisors=2 * 10 ** 6):
    """Ratio a/b. Return a list of (p, q, p_status, q_status) closing pairs of primes not in P u Q."""
    M, A = MA(P)
    N, B = MA(Q)
    T = M * N
    Dr, X, Y, Z = a * M * N - b * A * B, b * M * B, b * A * N, b * M * N
    R = X * Y + Dr * Z
    assert R == a * b * T * T
    if Dr == 0:
        return []
    fac = {}
    for s in list(P) + list(Q):
        for pr, e in _factor_small(s).items():
            fac[pr] = fac.get(pr, 0) + 2 * e
    for pr, e in _factor_small(a * b).items():
        fac[pr] = fac.get(pr, 0) + e
    ndiv = prod(e + 1 for e in fac.values())
    if ndiv > max_divisors:
        raise ValueError('ab T^2 has %d divisors; raise max_divisors to enumerate them' % ndiv)
    divs = [1]
    for pr, e in fac.items():
        divs = [dv * pr ** i for dv in divs for i in range(e + 1)]
    used = set(P) | set(Q)
    out = []
    for dv in divs:
        for delta in (dv, -dv):
            num_p, num_q = X + delta, Y + R // delta
            if num_p % Dr or num_q % Dr:
                continue
            p, q = num_p // Dr, num_q // Dr
            if p < 2 or q < 2 or p == q or p in used or q in used:
                continue
            sp, sq = primality(p), primality(q)
            if sp != 'composite' and sq != 'composite':
                out.append((p, q, sp, sq))
    return sorted(set(out))


def _selftest():
    from fractions import Fraction as Fr
    # 1. ratio a/b: deleting the largest prime of each side of a known solution, the closer recovers it
    known = [('1/29', [2, 3, 7, 71], [29, 2953]), ('1/19', [2, 3, 7, 61], [19, 2543]),
             ('1/19', [2, 3, 11, 17], [19, 1103]), ('1/19', [5, 7, 61], [13, 19, 59]),
             ('1/7', [2, 113, 1153], [7, 13, 17, 601]),
             ('1/2', [2, 5, 13, 37691, 627920955477149], [3, 7, 11, 23, 43, 103, 101585879582567])]
    for r, P, Q in known:
        a, b = map(int, r.split('/'))
        assert Fr(MA(P)[1], MA(P)[0]) * Fr(MA(Q)[1], MA(Q)[0]) == Fr(a, b), (r, P, Q)
        got = ratio_closers(P[:-1], Q[:-1], a, b)
        assert any((p, q) == (P[-1], Q[-1]) for p, q, _, _ in got), (r, P, Q, got)
    # 2. ratio 1 against the general enumeration at a = b = 1, on random small parents: the frame forces the closers,
    #    so every closing pair of primes found by the divisor enumeration must be the forced pair.
    #    This comparison is vacuous on these parents: none has a closing pair (a hit would be a solution of #307).
    #    It is kept as a consistency check of the code; the comparison is non-vacuous only at other ratios (steps 1
    #    and 5). At ratio 1 the forced-closer formula rests on the algebra (anatomy/NOTE-4.md section 1.2).
    import random
    rnd = random.Random(307)
    primes = [p for p in range(2, 120) if primality(p) == 'prime']
    hits1 = 0
    for _ in range(300):
        S = rnd.sample(primes, rnd.randint(2, 7))
        i = rnd.randint(1, len(S) - 1)
        P, Q = sorted(S[:i]), sorted(S[i:])
        rep = forced_closers(P, Q)
        allpairs = ratio_closers(P, Q, 1, 1)
        for p, q, _, _ in allpairs:
            assert rep['closes'] and (p, q) == (rep['p'], rep['q'])
        hits1 += len(allpairs)
    print('ratio-1 comparison: 300 random parents, %d closing pairs (expected 0; the step is a consistency check only)'
          % hits1)
    # 3. integral forced closers give an exact product 1 (here with the closer 1, the 1-allowed sibling)
    P, Q = [3, 11, 331], [5, 1559]
    rep = forced_closers(P, Q)
    assert rep['x_integral'] and rep['y_integral'] and (rep['p'], rep['q']) == (1, 2) and not rep['closes']
    assert (Fr(1) + sum(Fr(1, x) for x in P)) * (Fr(1, 2) + sum(Fr(1, x) for x in Q)) == 1
    # 4. the two divisibilities agree whenever gcd(D, MN) = 1 (random parents)
    for _ in range(3000):
        S = rnd.sample(primes, rnd.randint(2, 8))
        i = rnd.randint(1, len(S) - 1)
        f = frame(S[:i], S[i:])
        D = f['D']
        if D <= 0 or gcd(D, f['M'] * f['N']) != 1:
            continue
        X, Y = f['N'] ** 2 + f['M'] * f['B'], f['M'] ** 2 + f['A'] * f['N']
        assert (X % D == 0) == (Y % D == 0)
    # 5. if the repository's table of solutions at other ratios is present, recover every row within the divisor cap
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ratio-1-2', 'solutions.csv')
    if os.path.exists(path):
        rows = [r for r in open(path).read().split('\n')[1:] if r.strip()]
        found = capped = 0
        for row in rows:
            _, rt, Ps, Qs = row.split(',')
            a, b = map(int, rt.split('/'))
            P, Q = sorted(map(int, Ps.split())), sorted(map(int, Qs.split()))
            try:
                got = ratio_closers(P[:-1], Q[:-1], a, b)
            except ValueError:
                capped += 1
                continue
            assert any((p, q) == (P[-1], Q[-1]) for p, q, _, _ in got), row
            found += 1
        print('solutions.csv: %d rows recovered, %d over the divisor cap' % (found, capped))
    print('closing selftest: OK')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--P', type=int, nargs='*', default=[])
    ap.add_argument('--Q', type=int, nargs='*', default=[])
    ap.add_argument('--ratio', default='1')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    if args.selftest:
        _selftest()
        return
    a, b = (map(int, args.ratio.split('/')) if '/' in args.ratio else (int(args.ratio), 1))
    if (a, b) == (1, 1):
        for k, v in forced_closers(args.P, args.Q).items():
            print('%s: %s' % (k, v))
    else:
        pairs = ratio_closers(args.P, args.Q, a, b)
        print('closing pairs (p into P, q into Q):', pairs if pairs else 'none')


if __name__ == '__main__':
    main()
