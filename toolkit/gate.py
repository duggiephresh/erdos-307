"""Square-gate test for an unsplit support, and recovery of a split from its gap (anatomy/NOTE-4.md section 2).

For a set S of distinct primes put T = prod S and T' = sum T/p (the arithmetic derivative). Then:

  * gate(S): S carries a split (P, Q) with T' = M^2 + N^2 (M = prod P > N = prod Q) if and only if T' + 2T = u^2 and
    T' - 2T = v^2; then M = (u + v)/2, N = (u - v)/2. On such a split A = N + jM and B = M - jN for one integer j, and
    (P, Q) is a solution of #307 exactly when j = 0. If 2 < sum 1/p < 2.5 then j is 0 or 1. One isqrt decides all
    2^(|S|-1) splits at once. No support of fewer than 60 primes passes (minimal59.py; C3).
  * ratio_gate(S, a, b): the necessary condition for a solution at ratio r = a/b, namely that (bT')^2 - 4abT^2 is a square
    (at a solution it equals (b(AN - BM))^2). Useful to test the code on the known solutions at r < 1.
  * recover(S, D): for ANY split (P, Q) of S with gap D = MN - AB, AN and BM are the two roots of z^2 - T'z + T(T - D).
    So (S, D) determines the split up to exchanging P and Q; recover returns it, or None if no split of S has gap D.

Run: python3 -I gate.py --selftest
     python3 -I gate.py 2 3 5 7 11 13            (prints the gate verdict for a support)
"""
import os
import sys
from math import gcd, isqrt, prod

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arith307 import MA, frame, is_square


def derivative(S):
    return MA(S)[1]


def gate(S, Tp=None):
    """Return None if the support S fails the square gate, else dict(M, N, P, Q, j, window).

    Tp may be supplied to test the algebra on synthetic values; by default it is the derivative of prod S.
    """
    S = sorted(S)
    T = prod(S)
    if Tp is None:
        Tp = derivative(S)
    up, um = Tp + 2 * T, Tp - 2 * T
    if um <= 0:
        return None
    u, v = isqrt(up), isqrt(um)
    if u * u != up or v * v != um:
        return None
    M, N = (u + v) // 2, (u - v) // 2
    assert M * N == T and gcd(M, N) == 1
    P = [p for p in S if M % p == 0]
    Q = [q for q in S if N % q == 0]
    Mv, Av = MA(P)
    jM = Av - N
    j = jM // Mv if jM % Mv == 0 else None
    window = 2 * T < Tp and 2 * Tp < 5 * T  # 2 < sum 1/p < 5/2
    return dict(M=M, N=N, P=P, Q=Q, j=j, window=window, solution=(j == 0))


def ratio_gate(S, a, b):
    """Necessary condition at ratio a/b: (bT')^2 - 4abT^2 is a perfect square."""
    T = prod(S)
    Tp = derivative(S)
    return is_square((b * Tp) ** 2 - 4 * a * b * T * T)


def recover(S, D):
    """Return (P, Q) with gap MN - AB = D, from the support and D alone, or None."""
    S = sorted(S)
    T = prod(S)
    Tp = derivative(S)
    disc = Tp * Tp - 4 * T * (T - D)
    if disc < 0 or not is_square(disc):
        return None
    w = isqrt(disc)
    if (Tp + w) % 2:
        return None
    for root in ((Tp + w) // 2, (Tp - w) // 2):  # one root is AN: divisible by every prime of Q, by no prime of P
        Q = [p for p in S if root % p == 0]
        P = [p for p in S if root % p != 0]
        if frame(P, Q)['D'] == D:  # either side may be empty (then the root AN or BM is 0)
            return P, Q
    return None


def _selftest():
    import random
    rnd = random.Random(307)
    primes = [p for p in range(2, 400) if all(p % d for d in range(2, isqrt(p) + 1))]
    # recover: every random split is recovered from (support, gap)
    for _ in range(2000):
        k = rnd.randint(2, 14)
        S = sorted(rnd.sample(primes, k))
        i = rnd.randint(1, k - 1)
        rnd.shuffle(S)
        P, Q = sorted(S[:i]), sorted(S[i:])
        D = frame(P, Q)['D']
        got = recover(S, D)
        assert got is not None and {tuple(got[0]), tuple(got[1])} == {tuple(P), tuple(Q)}
    # recover: splits with an empty side (the root AN = 0 is divisible by every prime of S)
    for _ in range(200):
        S = sorted(rnd.sample(primes, rnd.randint(1, 10)))
        got = recover(S, frame([], S)['D'])
        assert got is not None and {tuple(got[0]), tuple(got[1])} == {(), tuple(S)}
    # gate algebra on synthetic values T' = M^2 + N^2 (no genuine prime support below 60 primes passes)
    for _ in range(500):
        k = rnd.randint(2, 12)
        S = sorted(rnd.sample(primes, k))
        i = rnd.randint(1, k - 1)
        M, N = prod(S[:i]), prod(S[i:])
        g = gate(S, Tp=M * M + N * N)
        assert g is not None and {g['M'], g['N']} == {M, N}
        assert gate(S, Tp=M * M + N * N + 2) is None
    # genuine small supports never pass
    for _ in range(2000):
        S = sorted(rnd.sample(primes, rnd.randint(2, 20)))
        assert gate(S) is None
    # the ratio gate passes on known prime solutions at r < 1 (and fails after changing one prime)
    known = [('1/29', [2, 3, 7, 71], [29, 2953]), ('1/19', [2, 3, 7, 61], [19, 2543]),
             ('1/19', [5, 7, 61], [13, 19, 59]),
             ('1/2', [2, 5, 13, 37691, 627920955477149], [3, 7, 11, 23, 43, 103, 101585879582567])]
    for r, P, Q in known:
        a, b = map(int, r.split('/'))
        f = frame(P, Q)
        assert b * f['A'] * f['B'] == a * f['M'] * f['N']
        assert ratio_gate(P + Q, a, b) and not ratio_gate(P[:-1] + [P[-1] + 2] + Q, a, b)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ratio-1-2', 'solutions.csv')
    if os.path.exists(path):
        rows = [r for r in open(path).read().split('\n')[1:] if r.strip()]
        for row in rows:
            _, rt, Ps, Qs = row.split(',')
            a, b = map(int, rt.split('/'))
            assert ratio_gate([int(x) for x in (Ps + ' ' + Qs).split()], a, b), row
        print('solutions.csv: ratio gate holds on all %d rows' % len(rows))
    print('gate selftest: OK')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--selftest':
        _selftest()
    elif len(sys.argv) > 1:
        S = [int(x) for x in sys.argv[1:]]
        print(gate(S) or 'fails the square gate (no split of this support has T\' = M^2 + N^2)')
    else:
        print(__doc__)
