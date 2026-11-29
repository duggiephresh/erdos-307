"""brute_chain.py -- test of Lemma 7' (TREE3.md Sec. 2): if the primes r_1<...<r_t of a squarefree N satisfy
r_j <= K * r_1...r_{j-1} for every j (empty product 1), then consecutive divisors of N have ratio <= K.
Control: drop the hypothesis for one prime (must produce violations).  Exact integers.
Run: nice -n 19 python3 -I -B brute_chain.py > brute_chain.out"""
import random
P = [p for p in range(2, 5000) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
def divisors(ps):
    ds = [1]
    for p in ps: ds += [d * p for d in ds]
    return sorted(ds)
def maxratio(ps):
    ds = divisors(ps); return max(ds[i + 1] / ds[i] for i in range(len(ds) - 1))
random.seed(3); inst = viol = cinst = cviol = 0
for _ in range(20000):
    K = random.randint(2, 60); ps = []; pre = 1
    while len(ps) < random.randint(2, 9):
        cand = [p for p in P if p <= K * pre and (not ps or p > ps[-1])]
        if not cand: break
        p = random.choice(cand); ps.append(p); pre *= p
    if len(ps) < 2: continue
    inst += 1
    if maxratio(ps) > K: viol += 1
    # control: append a prime far above K*pre
    big = [p for p in P if p > K * pre * 3]
    if big:
        cinst += 1
        if maxratio(ps + [big[0]]) > K: cviol += 1
print('Lemma 7\': %d instances, violations %d ; control (one prime > K*prefix): %d instances, ratio > K in %d' % (inst, viol, cinst, cviol))
