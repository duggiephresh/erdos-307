"""K1 numerical checks. Run: python3 -I check.py"""
import random, math, sys
sys.set_int_max_str_digits(0)
from fractions import Fraction
import os
# path to a checkout of github.com/duggiephresh/unit-fraction-solutions (default: sibling of this repo)
UFS = os.environ.get("UFS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "unit-fraction-solutions"))

def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

def prod(xs):
    p = 1
    for x in xs: p *= x
    return p
def sgn4(a): return 1 if a % 4 < 2 else -1
def cnt3(S): return sum(1 for x in S if x % 4 == 3)
def cnt35(S): return sum(1 for x in S if x % 8 in (3, 5))
def A(S):
    N = prod(S); return sum(N // x for x in S)

def recip_identity(S):
    N = prod(S)
    rhs = 1
    for x in S:
        rhs *= jacobi((N // x) % x, x)
    return sgn4(cnt3(S)) == rhs

def general_mod8(S, v):
    N = prod(S); c = A(S) - v * N; m = len(S); a = cnt3(S)
    return (m - (v + (c - 1) * N + 2 * a + (-1) ** a)) % 8 == 0

fails = 0
def check(name, ok):
    global fails
    print(("OK   " if ok else "FAIL ") + name)
    if not ok: fails += 1

# --- published examples
G = [int(l) for l in open(UFS + "/odd-giuga/odd_giuga_sequence.txt") if l.strip()]
Z = [int(l) for l in open(UFS + "/odd-znam/odd_znam_solution.txt") if l.strip()]
NG = prod(G); vG, rG = divmod(A(G) - 1, NG)
check(f"Giuga-26: sum N/x = v N + 1 exactly, v={vG}", rG == 0)
check(f"Giuga-26: |S|={len(G)} = v+1 mod 8; a={cnt3(G)} in {{0,1}} mod 4", len(G) % 8 == (vG + 1) % 8 and cnt3(G) % 4 < 2)
check("Giuga-26: reciprocity sum rule identity", recip_identity(G))
check("Giuga-26: general mod-8 law (c=1)", general_mod8(G, vG))
NZ = prod(Z); vZ, rZ = divmod(A(Z) + 1, NZ)
check(f"Znam-24: sum N/x + 1 = v N exactly, v={vZ}", rZ == 0)
check(f"Znam-24: |S|={len(Z)} = v-1 mod 8; a={cnt3(Z)} in {{0,3}} mod 4", len(Z) % 8 == (vZ + 7) % 8 and cnt3(Z) % 4 in (0, 3))
check("Znam-24: reciprocity sum rule identity", recip_identity(Z))
check("Znam-24: general mod-8 law (c=-1)", general_mod8(Z, vZ))
# Proper subsets of Giuga/Znam with value shifted are NOT examples; skip.

# --- random odd pairwise coprime sets
random.seed(20261128)
def rand_coprime_set(k, B):
    S = []
    while len(S) < k:
        x = random.randrange(3, B, 2)
        if all(math.gcd(x, y) == 1 for y in S): S.append(x)
    return S

ok1 = ok2 = ok3 = ok4 = True; ntest = 0
for _ in range(20000):
    k = random.randint(1, 12); S = rand_coprime_set(k, random.choice([50, 1000, 10**6]))
    ntest += 1
    ok1 &= recip_identity(S)
    ok2 &= general_mod8(S, random.randint(-5, 5))
    N, T, m, a, b = prod(S), sum(S), len(S), cnt3(S), cnt35(S)
    ok3 &= (N - ((-1) ** a + 4 * b)) % 8 == 0 and (T - (m + 6 * a + 4 * b)) % 8 == 0
    ok4 &= (A(S) - N * (T + 8 * b)) % 16 == 0 and (N * N - (1 + 8 * b)) % 16 == 0
check(f"random ({ntest}): reciprocity sum rule identity sgn4(a) = prod J(c_i|x_i)", ok1)
check(f"random ({ntest}): general mod-8 law |S| = v+(c-1)N+2a+(-1)^a", ok2)
check(f"random ({ntest}): N = (-1)^a+4b, T = |S|+6a+4b (mod 8)", ok3)
check(f"random ({ntest}): A = N(T+8b), N^2 = 1+8b (mod 16)", ok4)

# Hypotheses imposed modulo x_i: exhaustive odd pairwise coprime triples/quadruples < 150 whose
# residues prod_{j!=i} x_j mod x_i are all in {+1,-1}: check sgn4(a) = prod_{c_i=-1} chi4(x_i).
from itertools import combinations
odds = list(range(3, 150, 2)); hits = {"mixed": 0, "+1": 0, "-1": 0}; okc = True
def chi4(x): return 1 if x % 4 == 1 else -1
for k in (3, 4):
    for S in combinations(odds if k == 3 else odds[:35], k):
        if any(math.gcd(x, y) != 1 for x, y in combinations(S, 2)): continue
        r = residues(S) if False else [(prod(S) // x) % x for x in S]
        if not all(ri in (1, x - 1) for ri, x in zip(r, S)): continue
        hits["mixed"] += 1
        rhs = 1
        for ri, x in zip(r, S):
            if ri == x - 1 and x > 2: rhs *= chi4(x)
        okc &= sgn4(cnt3(S)) == rhs
        if all(ri == 1 for ri in r): hits["+1"] += 1; okc &= cnt3(S) % 4 in (0, 1)
        if all(ri == x - 1 for ri, x in zip(r, S)): hits["-1"] += 1; okc &= cnt3(S) % 4 in (0, 3)
check(f"exhaustive residue-(+-1) sets {hits}: sum rule with c_i = +-1", okc and hits["mixed"] > 0)

# --- two-set (all odd): congruence hypotheses A(P)=M(Q), A(Q)=M(P) imposed mod 16
hits = 0; okP = True
for _ in range(400000):
    k1 = random.choice([1, 3, 5, 7]); k2 = random.choice([1, 3, 5, 7])
    U = rand_coprime_set(k1 + k2, 400)
    P, Q = U[:k1], U[k1:]
    if (A(P) - prod(Q)) % 16 or (A(Q) - prod(P)) % 16: continue
    hits += 1
    N = prod(P) * prod(Q); a = cnt3(U); s = (-1) ** a
    okP &= (sum(P) - N) % 16 == 0 and (sum(Q) - N) % 16 == 0
    okP &= (len(P) - (2 * cnt3(P) + s + 4 * cnt35(Q))) % 8 == 0
    okP &= (len(Q) - (2 * cnt3(Q) + s + 4 * cnt35(P))) % 8 == 0
check(f"two-set mod-16 hypotheses imposed ({hits} hits): T(P)=T(Q)=N mod 16, card laws mod 8", okP and hits > 0)

# --- two-set with 2 in P: P = {2} u P', hypotheses A(P)=M(Q), A(Q)=M(P) imposed mod 16,
# Jacobi law sgn4(a') = (-1)^{b'} on U' = P' u Q imposed as a filter
hits = [0, 0]; ok2 = True
for _ in range(600000):
    k1 = random.randint(0, 7); k2 = random.choice([2, 4, 6])
    U = rand_coprime_set(k1 + k2, 400)
    Pp, Q = U[:k1], U[k1:]; P = [2] + Pp
    if (A(P) - prod(Q)) % 16 or (A(Q) - prod(P)) % 16: continue
    a1, b1 = cnt3(U), cnt35(U); s1 = (-1) ** a1
    ok2 &= (sum(Q) - (2 * s1 + 8 * (b1 + cnt35(Q)))) % 16 == 0      # T(Q) law mod 16
    ok2 &= (len(Pp) - a1) % 2 == 0                                    # n' = a' mod 2
    ok2 &= (sum(Pp) - ((s1 - 1) // 2 + 2 * b1)) % 4 == 0             # T(P') law mod 4
    ok2 &= (prod(Q) - prod(Pp) * (1 + 2 * sum(Pp))) % 16 == 0         # R17 identity
    hits[0] += 1
    if sgn4(a1) == (-1) ** b1:
        hits[1] += 1
        ok2 &= (sum(Pp) + a1) % 4 == 0                                # T(P') = -a' mod 4
        ok2 &= (len(Q) - (2 * s1 + 2 * cnt3(Q) + 4 * cnt35(Q))) % 8 == 0
        ok2 &= (len(U) - a1) % 4 == 2                                 # R12 cnt1 law
check(f"two-set with 2 in P ({hits[0]} mod-16 hits, {hits[1]} also Jacobi): T(Q), T(P') laws", ok2 and hits[1] > 0)

# --- mass bound: smallest all-odd sizes (pairwise coprime => replace each element by a prime factor)
M_ = 300000
sieve = bytearray([1]) * M_; sieve[0] = sieve[1] = 0
for q in range(2, int(M_ ** 0.5) + 1):
    if sieve[q]: sieve[q*q::q] = bytearray(len(sieve[q*q::q]))
oddp = [q for q in range(3, M_) if sieve[q]]
pre = [0.0]
for q in oddp: pre.append(pre[-1] + 1.0 / q)
n = next(n for n in range(len(oddp)) if pre[n] ** 2 / 4 >= 1)
print(f"mass bound: all-odd coprime (P,Q) needs |P|+|Q| >= {n} (AM-GM on the first n odd primes)")
for k in (3, 5, 7, 9, 11):
    need = 1 / pre[k]
    j = next(j for j in range(k, len(oddp)) if pre[j] - pre[k] >= need)
    print(f"  |P|={k}: max sum_P = {pre[k]:.3f}, so |Q| >= {j - k}")
print("FAILURES:", fails)
