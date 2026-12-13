"""Cheap necessary conditions for a prime solution of Erdős #307 (anatomy/NOTE-4.md; CLAIMS.md rows cited).

Use these to reject a candidate support S = P u Q, or a split (P, Q), before any expensive test. Each check returns
(ok, reason). Every condition is NECESSARY; passing them all proves nothing. Status of each input is given in brackets
(LEAN, REFEREED, EXACT as in CLAIMS.md; CA = computer-assisted, not independently refereed).

Support level (no split needed):
  mass         Sum 1/p > 2 (AM-GM) [LEAN, C3]
  size         |S| >= 60 [LEAN, C3, Bonfioli];  if 2 not in S: |S| >= 1414 [LEAN, C56];  max S >= 577 [REFEREED, C57]
  mod8         T' = 5 (mod 8) if 2 in S, T' = 2 (mod 8) if not, where T' = M^2 + N^2 at a solution [square gate]
  legendre     ((T/p)/p) = +1 for every odd p in S [C56]
  mod4count    if 2 in S: #{odd p in S, p = 1 mod 4} = 2 (mod 4) [LEAN, C82 item 7]
  square_gate  T' + 2T and T' - 2T are both squares (decides every split at once) [NOTE-4 section 2.1]
Split level:
  parity       2 in P => |Q| even [LEAN, C82 item 1];  2 not in P u Q => |P|, |Q| odd [LEAN, C40]
  q_side       Q determines P: M = N' (= A(Q)); then P must be the prime set of M and M' = N  [C2]
               cheap form: for every small prime l | N', need N = (N'/l) mod l and l^2 not dividing N'
  small_side   2 in P, |Q| = 2  => |S| >= 114,916,200 [EXACT, NOTE-4 section 6.1]
               2 in P, |Q| = 4  => |S| >= 145 and max Q > 10^360 [CA, NOTE-4 section 6.2]; and the shape:
                                   |P| <= 207 => Q contains 3, 5, 7;  |P| <= 408 => 3, 5;  |P| <= 13,747 => 3 [CA]

Run: python3 -I filters.py --selftest
"""
import os
import sys
from math import isqrt, prod

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arith307 import MA, SMALL_PRIMES, legendre  # noqa: E402


def _TTp(S):
    T, Tp = MA(S)
    return T, Tp


def mass(S):
    T, Tp = _TTp(S)
    return Tp > 2 * T, 'Sum 1/p must exceed 2'


def size(S):
    if len(S) < 60:
        return False, '|S| >= 60'
    if 2 not in S and len(S) < 1414:
        return False, 'all-odd support needs |S| >= 1414'
    if max(S) < 577:
        return False, 'max S >= 577'
    return True, 'size floors'


def mod8(S):
    T, Tp = _TTp(S)
    want = 5 if T % 2 == 0 else 2
    return Tp % 8 == want, "T' = %d (mod 8)" % want


def legendre_gate(S):
    T = prod(S)
    for p in S:
        if p > 2 and legendre(T // p, p) != 1:
            return False, '((T/%d)/%d) = -1' % (p, p)
    return True, 'Legendre gate'


def mod4count(S):
    if 2 not in S:
        return True, 'not applicable (2 not in S)'
    c1 = sum(1 for p in S if p % 4 == 1)
    return c1 % 4 == 2, '#{p = 1 mod 4} = 2 (mod 4)'


def square_gate(S):
    T, Tp = _TTp(S)
    up, um = Tp + 2 * T, Tp - 2 * T
    ok = um > 0 and isqrt(up) ** 2 == up and isqrt(um) ** 2 == um
    return ok, "T' +- 2T squares"


def parity(P, Q):
    if 2 in Q:
        P, Q = Q, P
    if 2 in P:
        return len(Q) % 2 == 0, '2 in P => |Q| even'
    return len(P) % 2 == 1 and len(Q) % 2 == 1, 'all odd => |P|, |Q| odd'


def q_side(Q, small=SMALL_PRIMES):
    """Necessary conditions on Q alone (P is then forced to be the prime set of N')."""
    N, Np = MA(Q)
    for l in small:
        if Np % l == 0:
            if l in Q:
                return False, "l = %d divides both N and N'" % l
            if Np % (l * l) == 0:
                return False, "N' is not squarefree (%d^2)" % l
            if (N - Np // l) % l:
                return False, "M' = N fails mod %d (need N = M/l mod l)" % l
    return True, 'q_side cheap test'


def small_side(P, Q):
    if 2 in Q:
        P, Q = Q, P
    if 2 not in P:
        return True, 'not applicable'
    k = len(P) + len(Q)
    Qs = sorted(Q)
    if len(Q) == 2 and k < 114916200:
        return False, '|Q| = 2 needs |P u Q| >= 114,916,200'
    if len(Q) == 4:
        if k < 145:
            return False, '|Q| = 4 needs |P u Q| >= 145 (computer-assisted)'
        if Qs[-1] <= 10 ** 360:
            return False, '|Q| = 4 needs max Q > 10^360 (computer-assisted)'
        kp = len(P)
        if kp <= 207 and Qs[:3] != [3, 5, 7]:
            return False, '|P| <= 207 forces Q to start 3, 5, 7 (computer-assisted)'
        if kp <= 408 and Qs[:2] != [3, 5]:
            return False, '|P| <= 408 forces Q to start 3, 5 (computer-assisted)'
        if kp <= 13747 and Qs[0] != 3:
            return False, '|P| <= 13,747 forces 3 in Q (computer-assisted)'
    return True, 'small-side floors'


SUPPORT_CHECKS = (mass, size, mod8, mod4count, legendre_gate, square_gate)


def check_support(S):
    """Run the support-level checks cheapest first; return the first failure or (True, 'all passed')."""
    for fn in SUPPORT_CHECKS:
        ok, why = fn(S)
        if not ok:
            return False, fn.__name__ + ': ' + why
    return True, 'all support checks passed (necessary conditions only)'


def check_split(P, Q):
    for fn in (parity, small_side):
        ok, why = fn(P, Q)
        if not ok:
            return False, fn.__name__ + ': ' + why
    for side in (Q, P):
        ok, why = q_side(side)
        if not ok:
            return False, 'q_side: ' + why
    return check_support(sorted(P + Q))


def _selftest():
    import random
    from arith307 import primes_up_to
    rnd = random.Random(307)
    pr = primes_up_to(3000)
    # 1. implications between the support checks on random supports of mass > 2:
    #    square gate => mod8 and Legendre (both are consequences of T' = M^2 + N^2); mod8 + Legendre => mod4count when 2 in S
    n = 0
    for _ in range(3000):
        S = sorted(set([2] + rnd.sample(pr[:130], rnd.randint(100, 125))))
        if not mass(S)[0]:
            continue
        n += 1
        g, m8, lg, m4 = square_gate(S)[0], mod8(S)[0], legendre_gate(S)[0], mod4count(S)[0]
        assert not g  # no gate exists at this size in practice; the identity below is the real test
        if m8 and lg:
            assert m4
    assert n > 500
    # 2. on synthetic gates (T' replaced by M^2 + N^2, one of M, N even) the mod-8 value is 5 and M^2 + N^2 is a
    #    nonzero square mod every odd p in S; for the true derivative, T' = T/p (mod p) for every p in S. Together these
    #    are the proof that the square gate implies the Legendre gate.
    for _ in range(2000):
        S = sorted(rnd.sample(pr[1:300], rnd.randint(3, 15)) + [2])
        i = rnd.randint(1, len(S) - 1)
        Mv, Nv = prod(S[:i]), prod(S[i:])
        T, Tp_syn = Mv * Nv, Mv * Mv + Nv * Nv
        assert Tp_syn % 8 == 5
        assert all(legendre(Tp_syn, p) == 1 for p in S if p > 2)
        Tp = MA(S)[1]
        assert all((Tp - T // p) % p == 0 for p in S)
    # 3. q_side rests on M' = M/l (mod l) for every prime l | M (M squarefree): check on random squarefree M
    for _ in range(2000):
        P = sorted(rnd.sample(pr, rnd.randint(1, 12)))
        Mv, Mp = MA(P)
        assert all((Mp - Mv // l) % l == 0 for l in P)
    # 4. parity and small-side rules
    assert parity([2, 3], [5, 7])[0] and not parity([2, 3], [5])[0] and parity([3], [5, 7, 11])[0]
    assert not small_side([2] + pr[1:100], [101, 103])[0]
    assert not small_side([2] + pr[4:140], [3, 5, 7, 10 ** 300 + 7])[0]
    print('filters selftest: OK (%d random supports of mass > 2 checked)' % n)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--selftest':
        _selftest()
    elif len(sys.argv) > 1:
        S = sorted(int(x) for x in sys.argv[1:])
        print(check_support(S))
    else:
        print(__doc__)
