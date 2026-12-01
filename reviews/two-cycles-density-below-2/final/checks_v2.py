# Final referee: toy-scale exact checks for the second version of the proof of C80 (two-cycles/density-below-2/NOTE.md),
# Lemma Q sec 2.3(iii)-(vi). stdlib only, single thread. Run from this folder: python3 -I -B checks_v2.py > checks_v2.out
import cmath, math, random, itertools
random.seed(20261130)
E = lambda x: cmath.exp(2j * math.pi * x)

def primes(lo, hi):
    return [p for p in range(max(2, lo), hi) if all(p % q for q in range(2, int(p**0.5) + 1))]

# 1. (VdC) single step: |sum F|^2 <= 2N'^2/H + (4N'/H) sum_{1<=t<H} |U_t|
print("== 1. (VdC) single-step inequality ==")
worst = 0.0
for trial in range(3000):
    Np = random.randint(4, 60)
    B = random.randint(2, max(2, Np // 2)); H = random.randint(2, max(2, Np // B))
    if H * B > Np: continue
    kind = trial % 3
    if kind == 0: F = [1.0] * Np
    elif kind == 1: F = [E(random.random()) * random.random() for _ in range(Np)]
    else:
        a = random.random(); F = [E(a * m * m) for m in range(Np)]
    def U(t):
        return sum(F[m + t * B] * F[m].conjugate() for m in range(Np - t * B)) if t * B < Np else 0
    lhs = abs(sum(F)) ** 2
    rhs = 2 * Np**2 / H + (4 * Np / H) * sum(abs(U(t)) for t in range(1, H))
    worst = max(worst, lhs / rhs)
print(f"  max lhs/rhs over trials = {worst:.4f}  (must be <= 1)")

# 2. Holder chain constant: C_{j+1} = 4 sqrt(C_j), C_0 = 1 stays < 16
C = 1.0
for j in range(60): C = 4 * math.sqrt(C)
print(f"== 2. Holder recursion C_j -> {C:.6f} (fixed point 16; monotone from 1) ==")

# 2b. b_{i-1} <= 4 max(h0^-1, b_i)^{1/2} from b^{2p} <= 2^{p-1}(2^p h^-p + 4^p b^p): scan
bad = 0
for p in [1, 2, 4, 8, 16]:
    for h in [2, 3, 10, 100]:
        for b in [i / 200 for i in range(201)]:
            lhs_bound = (2 ** (p - 1) * (2 ** p * h ** -p + 4 ** p * b ** p)) ** (1 / (2 * p))
            if lhs_bound > 4 * max(1 / h, b) ** 0.5 + 1e-12: bad += 1
print(f"  step-constant violations: {bad}")

# 3. Complete sums, type 1 (mod l) and type 2 (mod l^2), K' = 3 (8 shifts), incl. signed pole collisions.
def taus(s):
    K = len(s); out = []
    for eps in itertools.product([0, 1], repeat=K):
        out.append((sum(e * x for e, x in zip(eps, s)), (-1) ** sum(eps)))
    return out

def nondeg(s, l):
    K = len(s)
    for r in range(1, K + 1):
        for E_ in itertools.combinations(range(K), r):
            if sum(s[i] for i in E_) % l == 0: return False
    return True

def Kc(l, e, a, s, y):
    q = l ** e; T = taus(s); tot = 0j
    for z in range(q):
        if any((z + t) % l == 0 for t, _ in T): continue
        ph = sum(sg * pow(z + t, -1, q) for t, sg in T) * a + y * z
        tot += E((ph % q) / q)
    return abs(tot)

print("== 3. Complete sums, K'=3 ==")
Kp = 3
for e in [1, 2]:
    worst = 0.0; ncoll = 0
    for l in primes(5, 60 if e == 1 else 24):
        for trial in range(6):
            while True:
                s = [random.randrange(1, l) for _ in range(Kp)]
                if trial % 2 == 0:  # force a signed collision tau_{100} = tau_{011}
                    s[0] = (s[1] + s[2]) % l
                    if s[0] == 0: continue
                if nondeg(s, l): break
            T = [t % l for t, _ in taus(s)]
            if len(set(T)) < len(T): ncoll += 1
            a = random.randrange(1, l)
            ys = range(l ** e) if l ** e <= 300 else random.sample(range(l ** e), 300)
            m = max(Kc(l, e, a, s, y) for y in ys)
            norm = (2 ** (Kp + 2)) * math.sqrt(l) if e == 1 else (2 ** (Kp + 1)) * l
            worst = max(worst, m / norm)
    print(f"  type-{e}: max |Kc_l| / claimed bound = {worst:.4f} (claimed {'2^{K+2} l^1/2' if e==1 else '2^{K+1} l'}, K=K'); "
          f"{ncoll} t with pole collisions tested")

# 3b. What if l | a (non-unit)?  Then phase is linear only: sum = l*1[y=0]-ish, no sqrt cancellation.
l = 13; s = [1, 2, 4]
print(f"  [l | a] l=13, a=0: max_y |Kc| = {max(Kc(l,1,0,s,y) for y in range(l)):.2f} vs 2^5 sqrt(13) = {32*math.sqrt(13):.1f}"
      " (bound still true here only because K' small; Lemma Q never meets a=0 mod l, see review)")

# 4. Case (B) degeneracy: Pr_t(deg at every l | g) <= (2^K')^{omega(g)} 5^K' / g, t_i uniform on [1,H_i), H_i - 1 >= g/4 ... we test H_i-1 >= g^{1}/4 regime (proof has H-1 >= N^{d/2}/4 > g/4)
print("== 4. Case (B) CRT degeneracy probability ==")
worst = 0.0
for trial in range(40):
    ls = random.sample([3, 5, 7, 11, 13], random.choice([1, 2]))
    g = math.prod(ls); K2 = 2
    Bs = [b for b in [17, 19, 23, 29, 31, 37] if all(b % l for l in ls)][:K2]
    Hs = [random.randint(g // 4 + 2, 2 * g + 2) for _ in range(K2)]
    cnt = tot = 0
    for t in itertools.product(*[range(1, H) for H in Hs]):
        tot += 1
        s = [ti * b for ti, b in zip(t, Bs)]
        if all(not nondeg(s, l) for l in ls): cnt += 1
    bound = (2 ** K2) ** len(ls) * 5 ** K2 / g
    worst = max(worst, (cnt / tot) / bound)
print(f"  max Pr / bound = {worst:.4f} (must be <= 1)")

# 5. Constants in (vii)/2.4 / application: k*eta*log N with k = K0/delta, logN = S/(2c)
c = 1.9; cp = 0.49; eps = (1 - 2 * cp) / 2; M = 6 * c + 2; lam = c; Lam = 2 * c * (c + M); K = 6 * Lam + 4
K0 = 2 ** (K + 9) * c * (2 * lam + 2 * M + c) / eps
print(f"== 5. c={c}: K={K:.1f}, K0 = 2^{math.log2(K0):.1f}; k*eta*logN/S = {K0*eps/2**(K+8)/(2*c):.4f} vs 2lam+2M+c = {2*lam+2*M+c:.4f}")
print(f"  Row N: d <= N^(1+2c*lam) needs Lam >= 1+2c^2: Lam={Lam:.2f}, 1+2c^2={1+2*c*c:.2f};"
      f" proof's d <= e^((lam+M+1)S) vs N^Lam >= e^((c+M)S): exponent {lam+M+1:.2f} > {c+M:.2f} (written step false, conclusion true)")
